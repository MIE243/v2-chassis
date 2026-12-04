# Drawing generator (2026-12-03)

The drawings in `Drawings/` were generated through native COM (pywin32) by a persistent worker attached to SolidWorks 2024.

- `worker.py` / `sw.py` / `swhelpers.py`: the file-queue COM worker (see the header of `sw.py`). Copy the folder to a Windows path, set `PID` and `SRC` (the SW-Macro-Database `code/python` folder holding `swcom.py`) in `sw.py`, then `python3 sw.py start`.
- `drawhelpers.py`: the drawing library. Each job does `exec(open(".../drawhelpers.py").read())` and then calls a builder:
  - `asm_sheet(name, asm, cfg, title, partno, axis, note, angle)`: module sheet (top view, section on the shaft axis, isometric, parts-only BOM with material, balloons);
  - `part_sheet3(name, part, title, partno, data_rows, notes, material, gear)`: part detail sheet (front/top/right projected, isometric, hole callouts, overall and joint-width dimensions, gear data table);
  - `table_sheet(...)`, `make_asm(...)`, `make_parts_asm(...)`: system sheets and the drawing-only assemblies in `Drawings/Assemblies/`;
  - `collisions(drw)`: the overlap check run on every sheet before it is closed.
- Template: `Drawings/Template/v2 Drawing Template.drwdot` (UofT, author GROUP 19, no student number).
