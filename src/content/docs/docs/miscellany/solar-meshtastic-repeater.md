---
title: 'Solar Meshtastic Repeater: RAK19007 + RAK4631 on a Post'
date: 2026-12-13T00:00:00.000Z
sidebar:
  order: 12
---

A small solar LoRa node to sit on a post outside the house and relay Meshtastic (or MeshCore) traffic. The brain is a RAK WisBlock **RAK4631** core on a **RAK19007** base board, which already has a Li-ion charger and a solar input, so the electronics are one board, one battery and one small panel. The weatherproof printed case is MakerWorld's [Solar LoRaWan Node V3.2 (Meshtastic / MeshCore)](https://makerworld.com/en/models/2270318-solar-lorawan-node-v3-2-meshtastic-meshcore).

> **Status (2026-12-13):** planning, nothing ordered or printed. The build comes from the model author's *Rak 19007 (including 1W) Assembly Instructions* PDF and the MakerWorld description text (pasted in, since the page refuses automated access). **The description has no slicer settings**: layer height, infill and supports live in the print profiles, which I haven't seen. Check them on the page before printing. See [Open questions](#open-questions).

## Plan

| Item | Choice | Note |
|---|---|---|
| Board | RAK19007 base + RAK4631 core **(stated)** | The PDF is written for the RAK19007; the 1W booster version is optional. |
| Role | Fixed repeater on a post, outside the house **(chosen)** | See [Firmware and settings](#firmware-and-settings). |
| Case | MakerWorld Solar LoRaWan Node V3.2, ASA **(stated: ASA or PETG)** | Waterproof only if printed hot and slow with 3 to 4 perimeters. |
| Antenna version | Decide before printing **(open)** | The model has six bodies: SMA, N-type direct, or "universal" (SMA with room for an N-SMA adaptor), each with or without USB access. |
| Solar | One 107 × 61 mm panel; two in parallel for the 1W booster **(stated)** | Panel wattage is not given in the PDF. |
| Battery | Li-ion pouch, up to 4,000 mAh, about 75 × 43 × 10 mm **(stated)** | JST 2.0 plug; check polarity. |
| Mount | Post bracket **(open)** | The PDF says "bracket of your choice"; the lid has holes for an arm mount. |

For a repeater the 1W booster is optional. It needs the second panel and a bigger battery draw, and is worth deciding on only after seeing how the plain node reaches its neighbours.

## Parts

Quantities are from the PDF. The author links to retailer pages (Amazon, AliExpress); I haven't copied those, so use the PDF or search by the spec. Prices are not checked.

| Part | Qty | Notes |
|---|---|---|
| RAK19007 WisBlock base board | 1 | |
| RAK4631 core module | 1 | Comes with the board's M2.5 screws, which the case inserts are made for. |
| Bluetooth antenna (the small stick-on one) | 1 | Mounts inside the case, as in the author's photo. |
| 915 MHz LoRa antenna | 1 | **(stated)** The author's SMA link is a 915 MHz North America antenna with its SMA cable; or an N-type antenna; or either one plus an N-SMA adaptor, depending on the body you print. |
| Solar panel, 107 × 61 mm | 1 (2 for 1W) | Wire two **in parallel, never in series**: series raises the voltage and can damage the board's charger. |
| Solar input limit | | The RAK19007 solar input **must not exceed 5.5 V**. |
| JST 1.5 connector | 1 | For the board's solar port. Mind the polarity. |
| Round two-wire cable for the panel | | The author salvaged one from an old charger. Round wire is what lets the gland seal. |
| Li-ion battery, 3.7 V, up to 4,000 mAh | 1 | Must fit about 75 × 43 × 10 mm. Fit a JST 2.0 plug if it has none, and note the polarity: the author had to swap the pins on his. |
| M8 nylon cable gland | 1 | For the solar cable. |
| M2.5 × 2.5 heat-set inserts, 3.5 mm OD | 4 | 3 if using the 1W booster (the bottom right one is covered). |
| M3 × 4 heat-set inserts, 4.5 mm OD | 8 | 4 front, 4 back. |
| M3 × 8 stainless machine screws | 8 | Close the case. |
| Solar arm: 2 × M3 × 8 countersunk screws, 2 × M3 × 6 heat-set inserts, 1 × M3 lock nut (nylon), 1 × M3 × 25 screw | | Only for the tilting solar arm. |
| TPU lid gasket | 1 | Printed in TPU, or cut from flexible gasket sheet. |
| O-rings | | One for the SMA connector's rear hex, one for the cable gland, one per lid-hole screw (the model has seats for all three). |
| Silicone adhesive | | Bonds and seals the panel to its frame. The author tested it for over a year. |
| Small zip tie | 1 | 1W version only: holds the IPEX lead near the board so it can't pull loose. |
| M12 × 1.5 × 10 pressure-vent plug | 1 | Optional, in place of the plain USB plug. |
| Post bracket and fasteners | | **(open)** |

## Printing

From the author's notes **(stated)**:

- **Material:** PETG or ASA. The author printed ASA and mounted it outside through summer heat and sun.
- **Settings:** print slower, hotter and with less cooling than usual, with at least 3 to 4 perimeters, so the walls are waterproof.
- **Shrink:** ASA shrinks, and the author's N-type adaptor fit exactly. Yours may need the scale or the slicer's shrink compensation adjusted.
- **TPU-Seal:** print in TPU (or another flexible material), or cut a gasket from sheet.
- **Universal antenna version:** there is a small gear part that press-fits around the SMA end's hex so you can turn the N-SMA adaptor's nut with a screwdriver head. It may need fine tuning to grip.

**What the MakerWorld description says (stated):**

- **Profiles, not loose files.** Each print profile holds every optional part for one board, so pick the **RAK 19007** profile (there is a separate one for the 19007 with the 1W booster). Layer height, infill, supports and orientation are set in the profile, and the description gives none of them; open the profile in the slicer and read it.
- **Tuned for ASA.** The USB-port body's plug is tuned for ASA, so scale it if you print another material. The plug tightens with a standard 17 mm wrench, and a TPU gasket keeps it weather-resistant.
- **M12 pressure vent.** The same opening takes an M12 vent, which plugs the USB port and stops pressure building inside the case.
- **No brass standoffs.** Since V3.0 the internal geometry replaces them.
- **V3.0's new back.** A case back that accepts different mounts, for a variety of uses.
- **Update history:** V3.2 (14 Mar 2026) added the USB-access body and the M12 vent option. 7 May added larger bodies for other boards. 23 May added the RAK 19007 and 19007 + 1W profiles. 27 May added the optional two-panel arrangement to every profile. 7 Jun added an optional solar arm for the common 110 × 60 mm panel.
- **Panel size.** The 7 Jun arm is for 110 × 60 mm panels; the PDF's panel is 107 × 61 mm and the arm it describes is the older one. Check which arm fits the panel you buy.
- **Track record.** The author has run one for over a year, and an earlier version outdoors in rain and sun, and says it still looks new. Printed in ASA.
- **Credits.** Basis of the design: Darkextratoasty. Arm teeth: LupusWorax. N-antenna inspiration: Leuktra.

## Assembly

The PDF's order, condensed. It is a tight fit, so dry-fit before gluing.

1. **Case inserts.** Heat-set the four M2.5 inserts flush in the body (three with the 1W booster). Set the 4 + 4 M3 inserts in the front and back, all flush.
2. **Panel.** Wire the panel with round cable, leaving enough slack for the arm to move. Bond it into its frame with silicone, running a bead around the wire where it leaves, to keep moisture out. For two panels, wire in parallel, glue the bottom one first, arrange the wires, then press-fit the top one and put a little adhesive where the two edges meet. Cure it face down with a weight on it.
3. **Solar arm.** Build with the M3 hardware listed above.
4. **Inside the case.** Stick the Bluetooth antenna in place (its lead runs under the board), fit the M8 gland, and pass the solar cable through it.
5. **Antenna lead.** Prepare the IPEX lead on the board. On the 1W version, zip-tie it to the nearby hole.
6. **Board.** Mount the antenna connector, screw down the board with the M2.5 screws that came with it, and route the antenna cable as flat as it will go. You may need to loosen the connector's nut and twist the cable to lay it flat.
7. **Battery.** Fit the JST 2.0 plug (check polarity), plug in the panel's JST 1.5, and lay the battery in.
8. **Close up.** Seat the TPU gasket in the lid and bring the body to the lid so it stays put, then fit the 8 M3 × 8 screws.
9. **USB option.** Fit the plain plug with its TPU gasket, or an M12 vent plug. Order: plug, gasket, nut, silicone washer against the body, so the plug sits flush with the case's inside edge. Keep the gasket either way.

## Post mounting

The PDF stops at "assemble the case with your bracket of choice", so this part is mine and untested **(chosen)**:

- **Where:** as high and clear as the post allows. Higher helps the radio more than anything else on this page.
- **Panel direction:** south, tilted up from horizontal by about the latitude (roughly 35° in western NC) **(est.)**, clear of the roofline and trees. Winter is the worst month for charging, so size for it.
- **Antenna:** vertical, and a body's length or more away from the panel and the post.
- **Post bracket:** the lid's holes take an arm mount with o-rings under the screws. I haven't seen how the printed arm clamps to a post. Decide between a printed clamp, a pipe-clamp adaptor or a flat plate once I've seen the model's files.
- **Water:** point the cable gland and any USB plug downward, and leave a drip loop in the solar cable.

## Firmware and settings

Not from the PDF. This is general Meshtastic practice and needs checking against the current docs before flashing **(unverified)**:

- Flash Meshtastic to the RAK4631 over USB (the board has a UF2 bootloader) and set the region to **US** (915 MHz).
- For a pure relay, the **Router** or **Repeater** role is the usual choice; Repeater does not appear in the node list. Set one and read what it does in the current docs.
- Set a position once, and turn off anything that wakes the radio needlessly (screen, GPS, telemetry intervals) to save battery.
- Configure it indoors on the bench and leave it running for a day before mounting it.

MeshCore is the alternative firmware the case is also meant for. Pick one before flashing.

## Open questions

- **Slicer settings and licence.** The description gives neither; both are on the MakerWorld page (profile settings, licence box). Comments about fit have not been read.
- **Solar arm.** Two arms are in play: the PDF's and the 7 Jun one for 110 × 60 mm panels. Not checked which comes with the RAK 19007 profile.
- **Which body.** SMA, N-type or universal, with or without USB. A repeater on a post probably wants the N-type or universal, with a separate antenna on a cable or directly on the case. Not decided.
- **1W booster.** It is a different path: second panel, a bigger battery and a bigger load. Check what the legal output limit is for the antenna you pick before enabling it.
- **Panel rating.** The PDF gives only the size, 107 × 61 mm. Look up the voltage (must stay under 5.5 V open circuit) and current on the panel's listing.
- **Run time.** No figures in the PDF. Measure the draw on the bench and compare it with the panel's winter output.
- **Post bracket.** See [Post mounting](#post-mounting).
- **Battery cold limit.** Li-ion should not charge below freezing. The RAK19007's charger may not stop it; check the datasheet, since it gets below freezing here.

## Sources

- Author's *Rak 19007 (including 1W) Assembly Instructions* PDF, read from the downloads folder on 2026-12-13. It carries every figure, order and warning marked **(stated)** above.
- Model page: [Solar LoRaWan Node V3.2 on MakerWorld](https://makerworld.com/en/models/2270318-solar-lorawan-node-v3-2-meshtastic-meshcore). Its description text was pasted in on 2026-12-13 (an automated fetch gets HTTP 403). The page's print profiles, licence and comments have not been read.

## Build log

| Date | Completed | Feedback |
|---|---|---|
| | | |

<!--
machine-readable provenance (not rendered; kept for later regeneration/audit)
provenance:
  tags: [stated, est., chosen, unverified]
  generators: []
  notes: |
    (stated) = from the model author's assembly PDF. (est.) = my rough figure. (chosen) = my plan for this build. (unverified) = general knowledge, not checked against current Meshtastic or RAK docs. The MakerWorld description was pasted in; its profiles, licence and comments were not read.
-->
