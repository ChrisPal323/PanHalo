# Printed test version: the lead's notes for the engineers

Read this file when you start and again before each commit: rulings made while you work are added at the end.

1. The founder's printer has a 350 mm class bed and prints PLA only. Supports are OFF in his slicer: what your STL needs, it carries.
2. Nothing of the r4 model is edited. If an r4 builder cannot give you what you need, build that piece yourself in your package module.
3. The lead pushes to the remote. You commit only your own files (`git add <files>`, never `git add -A`); if git reports `index.lock`, wait five seconds and try again; never rebase, reset, stash, amend or push.
4. One python job at a time, always as `bash -c "ulimit -v 4500000; timeout <seconds> python3 ..."` from `proto/cad/p1`. Never run `checks.py`, `export.py`, the whole `assembly.build()`, a ray test or a sweep of the whole lid: the lead does the whole-lid work.
5. While you iterate on a part, call `run_package(..., slicer=False)` (seconds); the last run of the package is with the slicer.
6. A fastener or insert that is not on BUILD.md's buy list needs the lead's yes: write the question into your hand-over and go on with the nearest listed one.
