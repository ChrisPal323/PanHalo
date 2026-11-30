# Workflow scripts of round r4

The multi-agent workflows the lead ran in this round, kept so that a later session can re-run a job that was cut off.
Each script holds the full task text of every job (the short form is in `PROGRESS.md`, "Job briefs").

| Script | What it runs | How it was started |
|---|---|---|
| `r4_wave1_links.js` | flow `links`: purchase links R11, then an independent link check (its other flows are superseded by the next script) | `args: {flow: "links"}` |
| `r4_wave1_research_and_definitions.js` | flows `filter` (R12) and `hw` (R13): research; flows `lid`, `joint`, `head`: one design definition each, followed by its first-round review | one workflow per flow (`args: {flow: "..."}`), all at the same time; this machine allows two agents at a time inside one workflow |

Model choice per job follows `HANDOFF.md` section 6: the design definitions and the final checks run on the main session's
model (no `model` in the call); research, modelling to a decided design, documents and first-round reviews name the
cheaper model in the call.
