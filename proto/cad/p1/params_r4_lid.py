"""PanHalo P1, round r4 (brief 10.15 to 10.22): the filter cartridge's parameters (lower lid: cartridge, basket, their tools). Owner: the cartridge model engineer ONLY.
Definition: proto/docs/r4/R4_cartridge.md.

params.py merges this file into P after its own table:
  P["r4_lid"] = R4          the new values of round r4 (every value with a comment naming its reason)
  P.update(OVERRIDE)         r3 keys of P whose value changes in r4 (key -> new value)
  SUPERSEDED.update(...)     labels of params.check_sources() that r4 changes on purpose (label -> reason), so that the
                             comparison with the r2/r3 definitions' numbers skips them
"""
KEY = "r4_lid"

R4 = dict(
)

OVERRIDE = dict(
)

SUPERSEDED = {
}
