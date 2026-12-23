# extra-ransom

A personal static site — build-log and knowledge base covering split-cane bamboo fly-rod making, plus fishing trips, woodworking, coffee roasting, hydroponics, electronics, home projects and food. Live at https://www.extra-ransom.net.

## Project Structure

```
extra-ransom/
├── astro.config.mjs          # Astro + Starlight config (site, sidebar, redirects, edit link, link validator)
├── package.json / package-lock.json
├── tsconfig.json
├── src/
│   ├── content.config.ts     # Starlight docs collection + front-matter schema
│   ├── components/SiteChangelog.astro # whole-site changelog built from git history, rendered by content/docs/changelog.mdx (/changelog/)
│   ├── redirects.json        # old URL -> new URL (Hugo aliases, rodmaking/fishing merge)
│   ├── styles/custom.css     # theme tweaks (palette, fonts, hero, white drawings in dark mode)
│   └── content/docs/
│       ├── index.mdx         # home page (splash)
│       └── docs/             # all content, served at /docs/...
│           ├── equipment.md  # draft
│           ├── rods-and-fishing/
│           │   ├── making/   # rod making: tapers, Morgan Hand Mill, printable tools, binders/, builds/
│           │   └── trips/    # fishing trip dossiers
│           ├── woodworking/  # furniture-plans/ (dimensioned plans), shop/ (benches, kiln, jigs, printed tools), household/ (plant hangers, filter stands, yard builds), kitchen/, vernacular-furniture/
│           ├── coffee-roasting/
│           ├── hydroponics/
│           ├── electronics/  # e-ink frames, LED candlestick, Meshtastic repeater, homelab
│           ├── home-and-outdoors/ # barrel sauna, water filtration, pickleball paddles, printed fixtures
│           └── food-and-drink/    # recipes, meal-prep/
├── public/                   # copied verbatim to the site root (Astro `public/`)
│   ├── static/               # binary assets (photos, PDFs, STLs, SVG drawings) -> /static/<topic>/...
│   ├── goat/                 # static SVG diagrams -> /goat/...
│   ├── warbirds/             # standalone page "Mustang & Company" (plain HTML/CSS/JS)
│   ├── salamanders/          # standalone page "Salamanders of Western North Carolina" (+ methods.html)
│   ├── frame-calc/           # standalone "Picture Frame Calculator" (js/calc.js math, js/app.js UI)
│   ├── plant-picker/         # standalone "Tower Plant Picker" (js/data.js is generated, js/app.js UI)
│   ├── cross-country/        # standalone 2027 Airstream trip: Leaflet map + itinerary (js/app.js) rendered from js/stops.js; coastal/ is the alternate route (js/stops-coastal.js)
│   └── norway/               # standalone Norway trip pages
├── workers/
│   ├── eink-frame/           # Cloudflare Worker + D1 API for the e-ink gift frames (wrangler, not CI)
│   └── rv-temp/              # Cloudflare Worker + D1 for the RV temperature sensor (firmware: tommyorndorff/rv-sensor; not deployed by CI)
├── firmware/
│   ├── eink-frame/           # PlatformIO firmware for the frames (FireBeetle 2 ESP32-E + Waveshare 7.5″ V2; not deployed)
│   ├── fluid-bed-roaster/    # PlatformIO firmware for the 1 lb fluid-bed coffee roaster (ESP32 + 2× MAX31856, Artisan TC4 serial; not deployed)
│   ├── led-candlestick/      # PlatformIO firmware for the LED candlestick lamp (FireBeetle 2 ESP32-E, touch dimmer; not deployed)
│   └── ph-ec-meter/          # PlatformIO firmware for the hydroponics pH/EC meter (ESP32 + ADS1115 + OLED; not deployed)
├── tools/                    # generators and tests, not deployed
│   ├── salamanders/photos.py # iNaturalist photo fetch/review/install + credits.js sync
│   ├── frame-calc/calc.test.js # `node --test tools/frame-calc/calc.test.js` — math tests for the frame calculator
│   └── woodworking/          # SVG drawing generators for the furniture plans (see Content Conventions)
├── docs/aws-oidc-setup.md    # GitHub OIDC role + deploy policy setup
└── .github/workflows/        # workflow.yml (Deploy), pr-checks.yml, link-check.yml
```

## Tech Stack

- **Astro 7** static site generator with **Starlight** (docs theme), Markdown/MDX content collection. No Hugo, no Go.
- **Pagefind** search (built in by Starlight; indexed at build time into `dist/pagefind/`).
- **starlight-links-validator**: `npm run build` fails on a broken internal link. Standalone pages and assets (`/warbirds/**`, `/salamanders/**`, `/norway/**`, `/cross-country/**`, `/frame-calc/**`, `/static/**`, `/goat/**`) are excluded because they are not Starlight pages.
- **Static SVG diagrams** under `public/goat/` (originally GoAT ASCII art, rendered once).
- Hosted on **AWS S3** (`s3://www.extra-ransom.net`) behind **CloudFront** (`E2498U24MEPPED`); mirrored to **GitHub Pages** via `peaceiris/actions-gh-pages`.
- Node 22 (CI uses Node 22; `package-lock.json` is the source of truth for dependencies).

## Development

```bash
npm ci            # install (use `npm install` when changing dependencies)
npm run dev       # dev server -> http://localhost:4321
npm run build     # production build -> dist/ (Pagefind index + link validation)
npm run preview   # serve dist/ locally
make serve        # build, then preview (same as the two lines above); `make run` is an alias
```

`dist/`, `.astro/` and `node_modules/` are git-ignored; `public/` is source and is tracked.

There is no manual deploy path any more (the old `hugo deploy` flow is gone): deploys happen from CI on push to `main`. To deploy by hand, build and run the same two `aws s3 sync` passes shown in `.github/workflows/workflow.yml` with the `extra-ransom` AWS profile.

## Content Conventions

- All pages live under `src/content/docs/` (Starlight content collection). Pages under `src/content/docs/docs/<section>/` are served at `/docs/<section>/<page>/`; the home page is `src/content/docs/index.mdx` (splash template, hand-written HTML). A directory's landing page is its `index.md`.
- Front matter: `title`, optional `date`, `draft: true`, and `sidebar: { order: N }` (lower = higher in the sidebar; this replaced Hugo's `weight:`). A few pages still carry a legacy `weight:` key — it is accepted by `src/content.config.ts` but does nothing.
- The sidebar is defined in `astro.config.mjs`: each section lists its own pages (sorted by `sidebar.order`, then filename; drafts skipped) and its subdirectories become labelled, collapsed groups. A new page in an existing directory shows up automatically; a new *subdirectory* needs a `sub(...)` entry there.
- `draft: true` pages are left out of the build and the sidebar (`equipment.md` is the current draft). `npm run dev` also skips them.
- Content is **plain Markdown (or MDX for the home page), tables, static SVG diagrams, and raw `<details>` HTML**. No Starlight components are used in the docs pages; prefer blockquotes over callouts to keep pages portable.
- **Diagrams are static SVGs committed under `public/goat/`** and embedded as `![diagram](/goat/<name>.svg)`. They were rendered once from GoAT ASCII art when the site moved off Hugo; there is no converter any more, so editing a diagram means editing or regenerating the SVG. To make a new one from ASCII art: `go install github.com/blampe/goat/cmd/goat@latest`, then `goat diagram.txt > public/goat/<name>.svg` (inch marks as `″`, not `"`), and embed it as an image.
- Pages live at the same URLs as under the old Hugo site, except rodmaking and fishing, which merged into `/docs/rods-and-fishing/{making,trips}/`. Old URLs and Hugo aliases redirect via `src/redirects.json` (Astro writes meta-refresh pages); add a line there whenever you move or rename a published page.
- External links pair with a Wayback Machine archive URL for archival discipline (the `https://web.archive.org/web/2024/<url>` form redirects to the latest snapshot). Exception: shopping-list product links (retail pages with photos) go unpaired, since they're rarely archived and a dead archive link fails the external link check.
- Tapers are stored as Markdown tables within page content.
- **Furniture plans** (`src/content/docs/docs/woodworking/furniture-plans/`) are dimensioned, true-scale builds. Plans copied from a maker's piece label every number **(stated)** (from the maker), **(derived)** (worked out so the stated ones close) or **(est.)** (measured off photos), and end with an "Open questions" list. The tag legend, sources and generator script names live in a trailing HTML comment (machine-readable `provenance:` block at the end of each plan), not in a visible section. Their drawings are **SVGs generated by `tools/woodworking/*_drawings.py`** into `public/static/woodworking/` (`python3 tools/woodworking/<name>_drawings.py`) — edit the constants in the script and re-run rather than hand-editing the SVGs, and embed them as `[![alt](/static/woodworking/x.svg)](/static/woodworking/x.svg)`. The scripts share one `Drawing` helper (`modern_craftsman_drawings.py`); drawings have a white background so they read in dark mode. Prefer SVGs over ASCII diagrams for plans — those are hard to read at this scale. For print-at-1:1 templates, `python3 tools/woodworking/print_tiles.py <svg> --ppi <px per inch> [--grid] [--crop x,y,w,h]` tiles an SVG into letter sheets (1″ grid option, overlap guides, scale bar) as `<name>-print.pdf` (needs `rsvg-convert`); `--ppi` is the scale constant (`s`/`S`/`K`/`P`) in the matching `*_drawings.py`.
- **3D-printed shop tools** (`src/content/docs/docs/woodworking/shop/printed-tools.md`): STLs, preview PNGs and the parametric `generate_woodworking_stls.py` live together in `public/static/woodworking-3d/` (served at `/static/woodworking-3d/…`), like the rodmaking set in `rod-tools-3d/`. Edit the parameter block and re-run (`pip install manifold3d trimesh numpy matplotlib`); the script validates each part watertight.
- **Roubo workbench** (`src/content/docs/docs/woodworking/shop/roubo-workbench.md`): designed, not built. Drawings from `tools/woodworking/roubo_workbench_drawings.py` (inches; asserts Benchcrafted's Retro and Classic Tail Vise minimums, that the ¾″ dog row clears the leg tenons and that the slot clears the second leg; it also prints the cut list, board feet and the dog-hole positions). Change a constant and re-run, then update the page's Dimensions, dog-row, board-feet and cut-list tables by hand. Tail-vise and Retro figures come from the Benchcrafted manuals (Oct 2018 / Oct 2025); the Retro mortise width, cavity size, prices, drying weeks and species weights are (est.), so keep those tags.
- **Cabinet-base workbench** (`src/content/docs/docs/woodworking/shop/cabinet-workbench.md`): designed, not built; the Roubo's lighter sibling (60″ × 24″ × 35″, 3″ solid top, slim legs, a plywood drawer case in the base, flush front, Benchcrafted Classic Leg Vise on a necked chop, no tail vise but a pocket reserved for a Veritas Inset Vise; end frames glued, long stretchers bolted with Benchcrafted barrel nuts so the base knocks down). Drawings from `tools/woodworking/cabinet_workbench_drawings.py` (inches; asserts the Crisscross minimums, that the chop clears the left drawers, that the rail tenons clear the Crisscross mortise, that the stretcher bolts and barrel nuts clear every mortise, that runner dados never meet in the divider and that the holes miss the legs; prints the cut list, board feet by species and rough thickness (maple top and chop; cherry base and drawer fronts, from two 8/4 boards the owner has), plywood use, weight and the board widths the drawers and peg holes support). `cabinet_workbench_sheets.py` imports those constants and writes the printable 24″ × 18″ working drawings (three `cabinet-bench-sheet-*.svg` and one PDF; needs `rsvg-convert`; bump its `REV` date). Re-run both, then update the page's Dimensions, cut-list, board-feet and call-sheet tables by hand. Maker figures are (stated) from the Classic Leg Vise (Feb 2025) and Inset Vise instructions; the Pekovich figures were read off the owner's photo; weights, movement, prices and the SYP alternative are (est.), so keep those tags. The page ends with a lumber-yard call sheet that must keep matching the board-feet table.
- **Solar kiln** (`src/content/docs/docs/woodworking/shop/solar-kiln.md`): designed, not built; a scale-down of Virginia Tech's solar kiln (Publication 420-030) sized for the Roubo workbench's 2×12 pine. Drawings from `tools/woodworking/solar_kiln_drawings.py` (inches; asserts the 1 ft clearance, that the pile and the door fit, and that the pile holds the Roubo load; prints the cut-list, sheet and cfm numbers). Re-run it, then update the page's Numbers, cut-list and BOM tables by hand. Source figures are tagged (stated) (VT 420-030 or Oklahoma State FAPC-161); drying times, the SYP daily-loss ceiling, vent size and prices are (est.), so keep those tags. No published schedule for 2× southern yellow pine was found.
- **Pickleball paddle** (`src/content/docs/docs/home-and-outdoors/pickleball-paddle.md`): designed, not built. Its drawings come from `tools/woodworking/pickleball_paddle_drawings.py` (inches; 1:1 template tiled with `print_tiles.py … --ppi 40 --grid`) and its core and jig STLs from `public/static/woodworking-3d/generate_paddle_stls.py` (mm), which repeats the drawing script's constants, asserts they agree, fit-checks the core pieces and prints the weight budget. Change both scripts together, re-run both, and update the page's Numbers, weight-budget and printed-parts tables by hand. Shopping-list prices are from the 2026-12-11 check († = not confirmed on a product page); keep the rows summing to the printed totals. The bonding method is untested design judgment, so keep the practice-coupon step and the evidence tags when editing.
- **All-printed pickleball paddle** (`src/content/docs/docs/home-and-outdoors/printed-pickleball-paddle.md`): designed, not built; the maple paddle's all-printed companion. Drawings from `tools/woodworking/printed_paddle_drawings.py` (inches), STLs from `public/static/woodworking-3d/generate_printed_paddle_stls.py` (mm), which repeats the drawing script's constants, asserts they agree, checks that a head shell turned over meets the other wall for wall and that the tongue clears its pocket, and prints the weight budget. Change both scripts together, re-run both, and update the page's Numbers, weight-budget, levers and printed-parts tables by hand. The same STLs serve a glued PETG version: the script prints the weight budget for ASA and for PETG, and the page has a PETG section with its own budget and shopping list. Shopping-list prices are from the 2026-12-11 check (all ASA-list rows †); keep both lists summing to their printed totals. The slurry weld, vents and TPU fits are untested design judgment, so keep the test-piece step and the evidence tags when editing.
- **Tamo net** (`src/content/docs/docs/rods-and-fishing/making/accessories/tamo-net.md`): designed, not built. A steam-bent white oak landing net; the net is wood, only the jigs are printed. Drawings and both 1:1 templates (form, handle) come from `tools/woodworking/tamo_net_drawings.py`, which solves the hoop's inside radius from `BAG_RIM` (the Fishpond bag's rim, a retailer figure until measured) and asserts both bends stay at 20× the strip's thickness or more; re-tile the templates with `print_tiles.py … --ppi 40 --grid`. The printed jigs come from `public/static/woodworking-3d/generate_tamo_net_stls.py`, which imports the drawing script (so it needs the repo layout) rather than repeating its constants. Update the page's Numbers table by hand after re-running. The bending form is deliberately plywood, not printed. Keep the test-bend step and the evidence tags when editing.
- **Teardrop net** (`src/content/docs/docs/rods-and-fishing/making/accessories/teardrop-net.md`): designed, not built; the tamo's sibling, drawn from a user-supplied photo (every proportion from it is (est.)). `tools/woodworking/teardrop_net_drawings.py` imports `tamo_net_drawings.py` for the strip section, groove, holes and drawing helpers, and asserts the section matches, so the tamo's drill guide and groove scraper fit. A change to the tamo's `T`/`D` therefore changes this net: re-run both drawing scripts and both STL scripts. It solves the head arc from `BAG_RIM` and the sides' angle from the shoulder width `C_S`. `public/static/woodworking-3d/generate_teardrop_net_stls.py` makes only the handle template and grip gauge. The page links to the tamo for steaming, the test bend and the lacing instead of repeating them.
- **Bamboo net hoop** (`src/content/docs/docs/rods-and-fishing/making/accessories/bamboo-net-hoop.md`): designed, not built; a laminated Tonkin cane hoop for either net (4 × 1/16″, epoxy, outer caul ring). `tools/woodworking/bamboo_hoop_drawings.py` imports both net drawing scripts for the hoop shapes and asserts the laminations add up to their section, so a change to either net changes this page: re-run all three, re-tile both caul templates (`print_tiles.py … --ppi 40 --grid`) and update the strain and Numbers tables by hand. No STLs of its own. Keep the test-lamination step and the evidence tags when editing.
- **Corsi-Rosenthal box** (`src/content/docs/docs/woodworking/household/corsi-rosenthal-box.md`): designed, not built. Drawings from `tools/woodworking/cr_box_drawings.py` (inches; it holds every constant and asserts the post screws land in the ring); the one printed part, `cr_box_corner.stl` (print 8), from `public/static/woodworking-3d/generate_cr_box_stls.py`, which imports the drawing script (so it needs the repo layout) and checks the cup is diagonal-symmetric. A change to the filter size, `PLY`, `CLR` or the cup constants changes both: re-run both and update the page's Numbers and cut-list tables by hand. Fan depth and the plywood's real thickness are (est.) until measured.
- **Cross-country Airstream trip** (`public/cross-country/`, planning notes in `src/content/docs/docs/rods-and-fishing/trips/2027-cross-country-airstream-dossier.md`): a planned May 25 – Aug 28, 2027 drive, designed not booked, in two versions: the original route (`index.html`, stop list `js/stops.js`) and the coastal alternate (`coastal/index.html`, stop list `js/stops-coastal.js`: the California coast, Yosemite from the west, then Missoula and a straight six-day drive home, ending Aug 19). Each stop list sets `window.TRIP` and is the single source for that page's map pins, route lines and itinerary cards; `js/app.js` renders either one and holds the shared highway-waypoint gazetteer. Dates, nights and mileages in the dossier's tables repeat them (the alternate has its own section there), so change both together. Mileages are hand estimates; park and road rules are unverified and carry **VERIFY** chips. Bump the `?v=` on its css/js when they change.
- **Picture Frame Calculator** (`public/frame-calc/`): inches in, member lengths (outside long point, inside at sight and rabbet), cut list, mat BOM out; prints to PDF and embeds a `FC1.…~` reload code that the page can read back from a saved PDF (pdf.js lazy-loaded from cdnjs). Math lives in `js/calc.js` (DOM-free, tested by `tools/frame-calc/calc.test.js`); geometry mirrors `tools/woodworking/picture_frame_drawings.py`. Bump the `?v=` on its css/js when they change.
- **Tower Plant Picker** (`public/plant-picker/`): filter hydroponic plants by category and season, drag them onto a three-tier tower, and check that their pH/PPM ranges overlap. `js/data.js` is generated from the table in `docs/hydroponics/plant-selection.md` by `python3 tools/hydroponics/plant_data.py` (which also holds the plant-to-category map and merges plants that appear on several slides); edit the table or script and re-run rather than hand-editing it. Bump the `?v=` on its css/js when they change.
- **E-ink gift frames** (`src/content/docs/docs/electronics/eink-gift-frames.md`): three parts that must stay in sync — the parametric case (`public/static/eink-frame/generate_eink_frame_stls.py` → STLs + previews; it fit-checks panel/board/battery/adapter against the frame and cover, so edit its parameters and re-run), the firmware (`firmware/eink-frame/`, `EINK_TOKEN=<token> pio run -t upload`; pins in `include/config.h`, root CAs regenerated by `tools/make_roots.sh`), and the worker (`workers/eink-frame/`, route `www.extra-ransom.net/api/eink/*`, admin page served by the worker at `/api/eink/admin`; `npm test`). The worker's JSON payload is the contract between them (documented in its README). Fonts on the frame are Latin-1 only, so the worker runs all text through `latin1Safe()`.
- **Fluid-bed roaster** (`src/content/docs/docs/coffee-roasting/fluid-bed-roaster.md`): its five drawings (section, exploded chamber, 1:1 flat patterns, mains wiring, 24 VAC safety chain) are SVGs written by `public/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py` (standard library only): edit its constants block and re-run `python3 public/static/coffee-roasting/fluid-bed-roaster/generate_roaster_drawings.py`, then rebuild the tiled `roaster-flat-patterns-print.pdf` with `print_tiles.py … --ppi 76.2 --grid`. The firmware is `firmware/fluid-bed-roaster/` (`pio run -t upload` with the roaster's mains unplugged; `pio device monitor` for the console). Every pin number, fan limit and temperature threshold lives in `include/config.h` and must stay in sync with the page's pin, fault and threshold text and with the wiring and safety-chain SVGs; change all three together. The BOM's prices and † marks come from the 2026-12-09 check; keep the table rows summing to the printed subtotals.
- **SR800 upgrades** (`src/content/docs/docs/coffee-roasting/sr800-upgrades.md`): a measure-first plan for the FreshRoast SR800 (extension tube, fan noise, later ESP32 control). Hand-written, with no generator, drawings or firmware. Its record tables (outside measurements, noise, teardown) are blank until filled from the owner's own measurements; do not fill them from other sources, and keep the evidence tags (**(SR500)** for the SR500 teardown, **(unverified)** for search-snippet claims) when editing. The control circuit and firmware are a second pass after the teardown record is filled in, as a port of `firmware/fluid-bed-roaster/`.
- Static assets (images, PDFs, STL previews, regenerated SVG drawings) go in `public/static/<topic>/` and are referenced as `/static/<topic>/filename` (Astro serves `public/` at the site root). The same long cache applies to SVGs (including regenerated furniture drawings and `public/goat/`), so a changed SVG at an unchanged name can look stale in browsers/CloudFront until its cache expires — rename the file or invalidate when it matters.
- **Changelog** (`/changelog/`): generated at build time from `git log` (needs full history, which CI has). It groups commits by month and splits the subject as `Section: what changed (#PR)`, so write commit/PR titles that way. Nothing to maintain by hand.
- New pages: create `src/content/docs/docs/<section>/<name>.md` with `title:` front matter (add `draft: true` while unfinished).
- **Standalone pages** live in `public/<name>/` as self-contained `index.html` + `css/` + `js/` + `assets/` (no build step, relative paths, no Starlight). Astro copies `public/` verbatim and they're linked from the "Standalone pages" grid on `src/content/docs/index.mdx`. The grid also carries an external card for **CaneDNA** (`https://canedna.extra-ransom.net/`, the taper-explorer WASM app from the separate `canedna` repo). Because CI gives `*.css`/`*.js`/`*.svg`/images a 1-year immutable cache, their CSS/JS references carry a `?v=YYYYMMDD` query — bump it whenever those files change. Salamander data lives in `public/salamanders/js/data.js`; photo credits in `assets/img/credits.json`, mirrored to `js/credits.js` by `tools/salamanders/photos.py credits`. **Before changing salamander content, read `public/salamanders/methods.html`** — it records the source hierarchy, deliberate naming/scope decisions, unverified items, and the recurring-checks workbook; keep it in sync when you change data or prose. The warbirds page was built in a separate session and has no methods record; its README-level notes (photo sources, specs caveat) are in the page footer.

## CI/CD

`.github/workflows/workflow.yml` ("Deploy") triggers on push to `main` (and `workflow_dispatch`):
1. Checkout (`fetch-depth: 0`).
2. `actions/setup-node@v4` (Node 22, npm cache), `npm ci`.
3. `npm run build` -> `dist/` (fails on broken internal links).
4. Assume AWS role via **OIDC** (`role-to-assume: …:role/extra-ransom-github-deploy`) — no long-lived keys.
5. Two-pass `aws s3 sync ./dist/ …` (both `--delete`): the first pass sets a 1-year immutable cache on css/js/svg/img/fonts/ico (this covers Astro's hashed `/_astro/` files) but **excludes `pagefind/*`**; the second pass sets `max-age=0, must-revalidate` on everything else and explicitly re-includes `pagefind/*`. Pagefind's files have fixed names (`pagefind.js`, `pagefind-ui.js`, entry json) and change on every build, so they must not be cached as immutable.
6. `aws cloudfront create-invalidation … --paths "/*"`.
7. Deploy `./dist` to the `gh-pages` branch via `peaceiris/actions-gh-pages` with `cname: extra-ransom.net`.

`pr-checks.yml` (build + lychee offline internal-link check on `dist/`) and `link-check.yml` (lychee external link check, config in `.lychee.toml`) also build with Node 22 and check `./dist`.

Auth: GitHub OIDC (IAM role trust), not access-key secrets. See `README.md` and `docs/aws-oidc-setup.md`.

## Known Limitations

- GitHub Actions are pinned to full commit SHAs (version in a trailing comment) as a supply-chain precaution. To bump one, resolve the tag with `git ls-remote --tags https://github.com/<owner>/<repo>.git 'refs/tags/<tag>*'` (use the `^{}` line for annotated tags) and update both the SHA and the comment.
- Diagrams are static SVGs; changing one means editing/regenerating the SVG by hand.
- Link validation covers Starlight pages only; links inside standalone pages are covered only by the lychee jobs.
- Markdown links into `/static/...` assets are not validated (excluded), so a typo'd asset path is only caught by lychee.
- The edit-this-page link on each docs page points at `https://github.com/tommyorndorff/extra-ransom/edit/main/src/content/docs/…`.
- `.gitignore` still contains Node/Gatsby template leftovers; irrelevant entries can be ignored.
- Cloudflare Workers (`workers/`) and firmware are deployed manually and are not part of CI.
