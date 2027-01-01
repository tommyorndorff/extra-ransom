---
title: Electronics & homelab
sidebar:
  order: 0
  label: Overview
---

Things with a microcontroller, a battery or a server in them: ESP32 gadgets with printed cases and firmware, a solar mesh repeater and a homelab. The hydroponics [pH/EC meter](/docs/hydroponics/ph-ec-meter/) and [grow-light shutter](/docs/hydroponics/light-shutter/), and the [fluid-bed roaster](/docs/coffee-roasting/fluid-bed-roaster/) firmware live with the projects they serve.

## Pages

- [E-ink Poem Frames: Gift Build](/docs/electronics/eink-gift-frames/) — battery e-paper frames that show a daily poem or message under a one-line weather forecast; parts list, 3D-printed case, ESP32 firmware and a Cloudflare Worker
- [Boox Countertop Dashboard: Weather, Calendar and One Stock](/docs/electronics/boox-dashboard/) — a Boox Note Air 3 C color e-ink tablet in a cherry frame on the kitchen counter, showing the weather, the family's iCloud calendar and one stock; frame drawings, cut list and a Cloudflare Worker
- [LED Candlestick: Brass Stem, Printed Base, Touch Collar](/docs/electronics/led-candlestick/) — rechargeable chamberstick-shaped table lamp: printed two-part base, 3/8″ brass tube stem, LED filament in a printed diffuser, and an ESP32 that dims on a touch of the collar; drawings, STLs, generator and firmware
- [LED Candlestick Wiring, Step by Step](/docs/electronics/led-candlestick-wiring/) — the lamp's circuit on a breadboard for a first-timer: which holes are joined, which transistor leg is which, tests at each stage, then the soldered version
- [Solar Meshtastic Repeater: RAK19007 + RAK4631 on a Post](/docs/electronics/solar-meshtastic-repeater/) — planning notes for an outdoor solar LoRa repeater in a printed weatherproof case: parts, print notes, assembly order and post-mounting; built from the model author's assembly PDF
- [Homelab GitOps: Replace Argo CD with Flux](/docs/electronics/argocd-to-flux-homelab/) — plan for moving an Ubuntu homelab Kubernetes server from Argo CD to Flux: install side by side, hand over app by app without cascade-deleting, secrets, removal and rollback
