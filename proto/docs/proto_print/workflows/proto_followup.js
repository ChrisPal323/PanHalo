export const meta = {
  name: 'proto-followup',
  description: 'P1 printed test version: one follow-up job on a closed package, on the lead\'s ruling',
  phases: [{ title: 'Follow-up', detail: 'a ruled change in one package, proved and written into its hand-over', model: 'opus' }],
}

const REPO = '/home/user/PanHalo'

const COMMON = `You are an engineer on a hardware project: prototype P1, a glass pan lid with a battery fume extractor on top (a fan in a drum pulls cooking fumes through a filter cartridge; a twist-off upper lid sits on a hub in the glass). The repository is ${REPO} (git, branch main). The released design "r4" (CadQuery 2 model in proto/cad/p1) is drawn for machined aluminium and sintered nylon. THIS ROUND makes a printed test version: every custom part redrawn so that the founder can print it in PLA on his own FDM printer (bed 350 mm class, nozzle 0.4, layer 0.2, slicer supports OFF) and assemble a working lid first try. Other engineers work in the same working tree at the same time, each on another package.

BINDING, read first and in full: proto/docs/proto_print/DEFINITION.md (rules, packages, who is master at each interface, baseline for your package, what you deliver) and proto/docs/proto_print/LEAD_NOTES.md (read it again before each commit: the lead adds rulings). Then the docstrings of proto/cad/p1/fdm/tools.py and fdm/printcheck.py (the shared tools; do not edit them, fdm/slicecheck.py or the definition).

HOW THE MODEL WORKS: proto/cad/p1/lib.py (Part, ring, cylinder, box, sector, fuse_all, cut_all, common_volume, min_distance), assembly.py (module list; each r4 module has build(P) returning (parts, derived)), review/r4_tools.py (build(["module", ...]) gives the r4 parts of chosen modules; picture(), section_items()), bought/ (fasteners.py, hardware.py, motor.py, battery.py, connectors.py: the bought parts as solids), boards.py (the two circuit boards). Frame: z up, z 0 = the glass's outer surface at r 46, the pan's seat plane is z -73, angles counter-clockwise from +x seen from above, +y is the back (USB), -y is the cook. NOBODY EDITS THE r4 MODEL OR ITS PARAMETERS: your package module may call the r4 builders, override r4 parameters in its own process before building, and cut, add or replace geometry on the results.

RULES OF WORK
- Work from proto/cad/p1. Every python run: bash -c "ulimit -v 4500000; timeout <seconds> python3 ..." ; one python job at a time; never run checks.py, export.py, the whole assembly, a ray test or a whole-lid sweep.
- Small steps, each written down and tested before the next: do not think for long without writing. In the first ten minutes: read the binding files, build your r4 parts once, print their boxes, look at one picture each. Then ONE PART AT A TIME: (1) write five lines in your hand-over: print position, what hangs, what you change, which faces are functional; (2) model it; (3) run your package for that part with slicer=False until printcheck passes; (4) look at its picture (Read the PNG) and at a picture from below if it has supports; (5) add its check rows; (6) commit. Start with your simplest part so that the pipeline runs, then the hardest.
- Measure on the solids, never assume a number from a document: the r4 documents are background, the built r4 solids are the truth.
- Plain words, short sentences, numbers with units. Mark estimates "(est.)". Never claim a check you did not run. Never write AI model names or AI tool names into any project file. No web searches.
- Commit after each finished part: git add <your files only>; git commit -m "..."; do not push. Log line at start, at each commit and at the end:  echo "- $(date -u +%H:%M) <job name>: <what is done, what is next>" >> ${REPO}/proto/docs/proto_print/LOG.md  (include LOG.md in your commits).
- Your final message is read by the lead engineer, not by the founder: 150 to 250 words of facts (what was done with numbers, what was verified and how, what was NOT done or not checked, what the lead must rule on).`


const pkg = args.pkg
const job = args.job
const text = args.text
const PROMPT = `${COMMON}

YOUR JOB (job name: ${job}): a follow-up on package "${pkg}", which is modelled, checked and corrected (proto/cad/p1/fdm/pkg_${pkg}.py, proto/docs/proto_print/HANDOVER_${pkg}.md, CHECK_${pkg}.md). Read the hand-over and LEAD_NOTES.md in full first. You may edit only: fdm/pkg_${pkg}.py, files it writes under fdm/out/, HANDOVER_${pkg}.md, LOG.md (append). Change only what is asked; everything else of the package stays as it is.

WHAT TO DO
${text}

THEN run the package as its hand-over says (all commands) to 0 FAILED with the slicer on, look at the pictures of the parts you changed, and bring the hand-over up to date (numbers, the sections other packages read, one line per change under a heading "Follow-up of 2 December"). Aim to finish in 35 minutes. Last log line: "${job}: FINISHED". Your final message: what was changed (numbers), what was verified, what the lead must know.`

phase('Follow-up')
const r = await agent(PROMPT, { label: job, phase: 'Follow-up', model: 'opus', effort: 'high' })
return { job, result: r }
