---
title: 'Homelab GitOps: Replace Argo CD with Flux'
date: 2026-12-12T00:00:00.000Z
sidebar:
  order: 11
---

A migration plan for an Ubuntu homelab server running Kubernetes (k3s or similar) with Argo CD, moving to Flux for lighter GitOps. The cluster keeps running its workloads the whole time: Flux is installed beside Argo CD, each app is handed over one at a time, and Argo CD is removed last.

> **Status (2026-12-12):** a plan, not yet run. The commands follow the Argo CD and Flux documentation but have not been tried on this server, so read each `--dry-run` or `kubectl get` result before moving to the next step. See [Open questions](#open-questions).

## Why Flux is lighter

Argo CD runs a server, a repo server, an application controller, Redis, Dex and an ApplicationSet controller, plus a web UI. Flux is a set of small controllers with no UI and no database. For a single-node homelab the saving is memory and moving parts, and the cost is losing the Argo CD web UI (`flux get all -A` and `flux logs` replace it).

| | Argo CD | Flux (trimmed) |
|---|---|---|
| Pods | 6–7 | 3 (source, kustomize, helm controllers) |
| Web UI | yes | none |
| Unit of deployment | `Application` | `Kustomization` or `HelmRelease` |
| Git source | repo credentials in Argo CD | `GitRepository` object |

## The one rule: never cascade-delete

An Argo CD `Application` carries a finalizer. Deleting it the normal way **deletes every resource it deployed**. For every app below, remove the finalizer or delete non-cascading before you delete the `Application`. If you skip this, the app's pods, services and volume claims go with it.

## Before you start

1. Confirm `kubectl` works against the cluster from the machine you will run commands on, and install the Flux CLI (`flux --version`, then `flux check --pre`).
2. Note how Argo CD was installed, because the removal step depends on it: raw `install.yaml` manifest or Helm chart (`helm list -n argocd`).
3. Back up the Argo CD objects:

   ```bash
   kubectl get applications,applicationsets,appprojects -n argocd -o yaml > argocd-backup.yaml
   kubectl get secrets -n argocd -l argocd.argoproj.io/secret-type -o yaml > argocd-secrets-backup.yaml
   ```

   The second file holds repo credentials. Keep it out of git.
4. List what each app points at, since each one becomes a Flux object:

   ```bash
   kubectl get applications -n argocd \
     -o custom-columns=NAME:.metadata.name,REPO:.spec.source.repoURL,PATH:.spec.source.path,CHART:.spec.source.chart,NS:.spec.destination.namespace
   ```

   Sort the list into plain manifests or Kustomize (path in git), Helm chart from a repo, and app-of-apps or `ApplicationSet` generators.
5. Pick the git repo and branch Flux will watch. Using the repo Argo CD already watches is the easy case: the manifests stay where they are.

## Step 1: Install Flux next to Argo CD

Bootstrap writes Flux's own manifests into the git repo and then manages itself from there. Leaving out the notification controller and the image automation controllers keeps it small:

```bash
export GITHUB_TOKEN=<token with repo scope>
flux bootstrap github \
  --owner=<github user or org> \
  --repository=<repo> \
  --branch=main \
  --path=clusters/homelab \
  --personal \
  --components=source-controller,kustomize-controller,helm-controller
```

Check it:

```bash
flux check
kubectl get pods -n flux-system
```

Flux now watches `clusters/homelab/` in the repo. It does not touch your apps yet, because nothing there points at them.

If the server cannot reach GitHub's API, `flux install --components=…` plus a hand-made `GitRepository` and `Kustomization` does the same job without a bootstrap commit.

## Step 2: Hand over one app at a time

Start with the least important app. For each one:

**a. Stop Argo CD from fighting Flux.** Turn off auto-sync so Argo CD stops reverting Flux's changes:

```bash
kubectl patch application <app> -n argocd --type merge -p '{"spec":{"syncPolicy":null}}'
```

**b. Delete the Argo CD `Application` without deleting its resources.** Remove the finalizer first, then delete:

```bash
kubectl patch application <app> -n argocd --type json \
  -p '[{"op":"remove","path":"/metadata/finalizers"}]'
kubectl delete application <app> -n argocd
kubectl get all -n <app namespace>     # everything must still be there
```

If the app came from an app-of-apps or an `ApplicationSet`, delete that parent first (same finalizer step), or it recreates the child.

**c. Write the Flux object.** For an app that is plain manifests or Kustomize in git, add `clusters/homelab/<app>.yaml`:

```yaml
apiVersion: kustomize.toolkit.fluxcd.io/v1
kind: Kustomization
metadata:
  name: <app>
  namespace: flux-system
spec:
  interval: 10m
  sourceRef:
    kind: GitRepository
    name: flux-system
  path: ./<same path the Application used>
  prune: true
  wait: true
```

For an app that was a Helm chart, create a `HelmRepository` and a `HelmRelease` with the same chart version and the same values the Application carried:

```bash
flux create source helm <repo> --url=<chart repo url> --export > clusters/homelab/<repo>-source.yaml
flux create helmrelease <app> --source=HelmRepository/<repo> --chart=<chart> \
  --chart-version=<same version> --target-namespace=<ns> --values=values.yaml \
  --export > clusters/homelab/<app>.yaml
```

Argo CD renders a chart with `helm template` and applies the output, so the cluster has no Helm release for it. A new `HelmRelease` installs one, and Helm refuses to take over objects it did not create. Two ways round that: switch the app to plain manifests first (`helm template … > manifests.yaml` committed to git, then use the Kustomization above), or accept a short outage and let the `HelmRelease` replace the app after you delete it.

**d. Commit, push, and watch it reconcile:**

```bash
git add clusters/homelab && git commit -m "Hand <app> to Flux" && git push
flux reconcile kustomization flux-system --with-source
flux get kustomizations
kubectl get pods -n <app namespace>
```

The app is handed over when `READY` is `True` and the pods have not restarted. Flux adopts objects that already exist with a server-side apply, so the pods should keep running.

Argo CD leaves `app.kubernetes.io/instance` labels and `argocd.argoproj.io/tracking-id` annotations on what it deployed. They do nothing once Argo CD is gone, so they can stay.

## Step 3: Secrets

Flux has no secret plugin of its own. If the repo holds secrets, use one of:

- **SOPS with age** (built into the kustomize controller): encrypt the secret files in git and give Flux the age key as a Secret in `flux-system`.
- **Sealed Secrets or External Secrets**, if you already run one of them. They are ordinary cluster resources, so Flux deploys them like any other app.

If Argo CD used the Vault plugin or a similar render-time plugin, those apps need one of the options above before step 2.

## Step 4: Remove Argo CD

Do this only when `kubectl get applications -n argocd` is empty and `flux get kustomizations -A` shows every app ready for a day or so.

```bash
# installed from the manifest
kubectl delete -n argocd -f <the install.yaml you applied>
# or installed with Helm
helm uninstall argocd -n argocd

# then the CRDs, which neither path reliably removes
kubectl delete crd applications.argoproj.io applicationsets.argoproj.io appprojects.argoproj.io
kubectl delete namespace argocd
```

Delete the CRDs only after every `Application` is gone: removing the CRD removes all Applications, and with their finalizers still on, that would take the workloads with them. Also remove Argo CD's ingress or port-forward and its DNS entry.

## Step 5: Check the end state

```bash
flux get all -A                       # everything Ready
kubectl get pods -A | grep -v Running # nothing stuck
kubectl api-resources | grep argoproj # empty
```

Then do a small real change, such as bumping an image tag in git, to confirm that a push is picked up within the `interval`. To pick it up sooner, run `flux reconcile source git flux-system`.

## Rollback

Until step 4, Argo CD still has its CRDs and the backup file holds every `Application`. To go back for one app, set `spec.prune: false` on its Flux `Kustomization` (pruning is what deletes the app's objects when the Kustomization goes away; for a `HelmRelease`, delete it only after the app is safe to lose, or `flux suspend` it instead), delete the Kustomization, then `kubectl apply` that app's entry from `argocd-backup.yaml`. After step 4, reinstall Argo CD from the same manifest or chart, then apply the backup.

## Open questions

- Which Kubernetes distribution and which Argo CD install method the server uses (decides the removal commands in step 4).
- Whether any app is an `ApplicationSet` or app-of-apps, and so needs its parent removed first.
- Whether any app uses a render-time secrets plugin.
- Whether a Helm app can tolerate the short outage a `HelmRelease` replacement needs, or must be converted to plain manifests first.
- Flux bootstrap flags and the CRD names are from the docs, not from this cluster: run `flux bootstrap --help` and `kubectl get crd | grep argoproj` before copying them.

## Sources

- [Flux: bootstrap with GitHub](https://fluxcd.io/flux/installation/bootstrap/github/) ([archive](https://web.archive.org/web/2024/https://fluxcd.io/flux/installation/bootstrap/github/))
- [Flux: Kustomization API](https://fluxcd.io/flux/components/kustomize/kustomizations/) ([archive](https://web.archive.org/web/2024/https://fluxcd.io/flux/components/kustomize/kustomizations/))
- [Flux: migrate to Flux](https://fluxcd.io/flux/migration/) ([archive](https://web.archive.org/web/2024/https://fluxcd.io/flux/migration/))
- [Argo CD: Applications and finalizers](https://argo-cd.readthedocs.io/en/stable/user-guide/app_deletion/) ([archive](https://web.archive.org/web/2024/https://argo-cd.readthedocs.io/en/stable/user-guide/app_deletion/))
