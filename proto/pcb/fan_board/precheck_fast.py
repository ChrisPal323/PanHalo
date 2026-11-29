"""kpython precheck_fast.py placed.kicad_pcb out.kicad_pcb: the scripted copper (fb_route.power_copper) on a copy of a
placed board, for a quick DRC of the hand-laid lanes without re-running the placement."""
import sys, os
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import fb_route
from fb_routing_base import Ctx
b = pcbnew.LoadBoard(sys.argv[1])
class _BB: pass
bb = _BB(); bb.board = b; bb.pcb_path = sys.argv[2]
c = Ctx(bb)
b.SetLayerType(pcbnew.In1_Cu, pcbnew.LT_POWER)
print("\n".join(fb_route.power_copper(c)))
pcbnew.SaveBoard(sys.argv[2], b)
