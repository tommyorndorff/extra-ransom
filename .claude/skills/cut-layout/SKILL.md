---
name: cut-layout
description: Make an OptiCutter (opticutter.com cut-list-optimizer) import CSV for a woodworking plan's sheet goods, and turn the optimizer's result into the page's cut-layout drawing and sheet count. Use when asked for a cutting layout, a cut-list file to import, or to reduce sheets for a plan in this repo.
---

# Cut layout (OptiCutter import + layout drawing)

1. **Pick the parts.** Take them from the project's `tools/woodworking/*_drawings.py` constants (the same numbers its cut-list table prints), not from the page text. Sheet goods only, one material per file (¾″ and ¼″ ply are separate). Leave out doors the owner is building as rail and stile, hardwood strips and anything not plywood. Use inches, decimal.
2. **Write the CSV** with `tools/woodworking/optimizer_csv.py` (`write_csv`), into `public/static/woodworking/<project>-opticutter-<material>.csv`. Stock is 96 × 48, kerf 0.125, grain `h` (length along the grain, so no rotation). Set the sheet count to your best guess; the optimizer reports what it really needs.
3. **The import format is strict.** The first column is a key (`N`, `M`, `K`, `S`, `P`, `@`). A plain `Length,Width,Qty,Label` header fails with "Unable to load data from file". Leave the "Generic/Metric" units alone: the numbers are inches either way. If a change breaks the import, fetch the vendor's sample at https://www.opticutter.com/images/public/impex/sheet-import.csv and match it.
4. **The user uploads it** at https://www.opticutter.com/cut-list-optimizer (Import) and sends back a screenshot of the layout. Don't claim a sheet count before that: a hand layout can need more sheets than the optimizer (the closet cabinet needed 2 by hand and 1 in the optimizer).
5. **Redraw the layout** in the project's `cuts()` function from the screenshot: read each part's position and size, convert (the optimizer shows the 96″ across; the drawings show it vertically), keep the overlap and off-sheet assertions, and re-run the script. Then update the page's cut-layout paragraph, the bill of materials (sheet count, total) and the CSV's `S` row, bump the `?v=` on the layout image link, and rebuild any bench PDF.
6. **Say what is tight.** Report the spare width (the closet cabinet's one sheet has about ¾″ across 48″), whether the sheet's factory edges can be trimmed, and what the offcut can still hold.
