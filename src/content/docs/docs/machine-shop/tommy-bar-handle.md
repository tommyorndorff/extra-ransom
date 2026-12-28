---
title: Sherline tommy bar handle
sidebar:
  order: 10
  label: Tommy bar handle
---

A printed accessory for the Sherline lathe and mill. It started as someone else's STL. The only change made here is a wider bore, applied by [`generate_tommy_bar_handle_stl.py`](/static/rod-tools-3d/generate_tommy_bar_handle_stl.py).

**For:** a hex end cap for the Sherline's small tommy bars, so they don't roll off the bench. Glued on, the hex stops the bar rolling.

**Source:** [Sherline Tommy Bar Handle on Printables](https://www.printables.com/model/974448-sherline-tommy-bar-handle) ([archive](https://web.archive.org/web/2024/https://www.printables.com/model/974448-sherline-tommy-bar-handle)). The page blocks automated fetching, so its author, license and notes were not read; check the license there before redistributing the STL. The outer dimensions below are measured from the downloaded file, not taken from the page.

A 15.8 mm hexagonal cap, 6.0 mm across flats (6.9 mm across corners, corners lightly rounded), with a blind Ø4.20 mm bore 12.4 mm deep from one end, rounded bottom, and a small lead-in chamfer at the mouth. The walls at the flats are about 0.9 mm. It is a single watertight body. It prints standing on its closed end with the bore up, no supports.

[`sherline_tommy_bar_handle.stl`](/static/rod-tools-3d/sherline_tommy_bar_handle.stl) · print 1 per bar end · hardware: 5/32″ (3.97 mm) tommy bar, CA or epoxy

> The bars measure 3.97 mm. The downloaded file's bore was 3.97 mm too, which printed too small to take them, so it is now 4.20 mm: printed holes come out under size, and this should leave a snug push fit that glue holds **(est., not test-printed)**. Print one before printing several. If it is still tight, raise `BORE_D` in the script and re-run it; to go smaller, restore the STL from git first.

Print in PETG or PLA, 0.2 mm layers, 3–4 perimeters, 30–40% infill.
