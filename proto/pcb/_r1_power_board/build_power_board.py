"""Entry point for the power board's build stages (same as `kpython make_board.py`; a separate name so that a
process clean-up aimed at another board's make_board.py does not stop this one).

    PANHALO_E2_PASSES=30 kpython build_power_board.py            full build: place, route, pour, labels
    PANHALO_E2_STAGE=post kpython build_power_board.py           grid router, ground anchors, labels only
    PANHALO_E2_STAGE=silk kpython build_power_board.py           labels only
    PANHALO_STUDY=1 kpython build_power_board.py                 placement study (reports/placement.json)
"""
import os
import runpy

runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_board.py"), run_name="__main__")
