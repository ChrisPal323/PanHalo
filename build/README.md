# build/

Everything behind `BUILD.md` (the one file for building one P1 unit, at the top of the repository).
`make_build_md.py` writes `BUILD.md` and `P1_custom_parts.zip` from the repository's data: run `python3 build/make_build_md.py` after any change.
`assembly_steps.md` is the hand-written step text it pastes into section 3 (lines starting `+ ` are numbered through).
`threads/` holds the simple thread drawings and their `index.csv` (made by the drawings script there).
