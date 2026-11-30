# Workflow scripts of round r4

The multi-agent workflows the lead ran in this round, kept so that a later session can re-run a job that was cut off.
Each script holds the full task text of every job (the short form is in `PROGRESS.md`, "Job briefs").

| Script | What it runs | How it was started |
|---|---|---|
| `r4_wave1_links.js` | flow `links`: purchase links R11, then an independent link check (its other flows are superseded by the next script) | `args: {flow: "links"}` |
| `r4_wave1_research_and_definitions.js` | flows `filter` (R12) and `hw` (R13): research; flows `lid`, `joint`, `head`: one design definition each, followed by its first-round review | one workflow per flow (`args: {flow: "..."}`), all at the same time; this machine allows two agents at a time inside one workflow |
| `r4_close.js` | per definition: two more independent reviews (strength, physics and tolerances; the founder's eye and the user's hands), then the closing revision that resolves every finding of all three reviews in the definition itself | `args: {flow: "lid" \| "joint" \| "head"}`, started when the definition is written |
| `r4_model.js` | one work package per run: model to the definition, independent check on the exported files, corrections and documents | `args: {flow: "cart" \| "rim" \| "joint" \| "head" \| "boards"}`; packages with separate files run at the same time |
| `r4_release.js` | flow `integrate`: assembly, full checks, STEP export with read-back, renders; flow `documents`: order package and guides; flow `final`: the final independent check and its corrections | one after the other |

The jobs that run on the main session's model are given the effort level `xhigh` from the closing revisions onward (the first three definitions ran at the session's own level and thought in single steps of 15 to 25 minutes).

**From 30 Nov, about 19:50 UTC (the founder: "use less" of the main session's model): every job names the cheaper model in its call**, including the closing revisions, the independent checks and the final check. The one job left on the main session's model is the joint's closing revision, which was half done at that moment. `r4_close.js` takes `closeOnly: true` (reviews already written); `r4_model.js` takes `from: "check"` or `from: "fix"`.

Model choice per job follows `HANDOFF.md` section 6: the design definitions and the final checks run on the main session's
model (no `model` in the call); research, modelling to a decided design, documents and first-round reviews name the
cheaper model in the call.

