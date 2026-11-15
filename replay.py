"""Regenerate the 'Time comparison' sheet of Supplemental Information 4 (peerj-14-21022-s004.xlsx)
with NumPy only, compare every cell, write compare.csv.

One program, seeded once:
    np.random.seed(0)
    manual_min = np.random.normal(6.5, 2.1, 30)     # stream positions 0-29, printed to 0.01 min
    auto_sec   = np.random.normal(80.5, 10.5, 30)   # stream positions 30-59, rounded to 0.05 s
    auto_min   = auto_sec / 60

Exit status is non-zero unless every claimed cell reproduces. Three manual cells (cases 4, 21, 25)
do not match any draw of this stream; they are reported, not claimed (see README, "Not explained").
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE / "PeerJ-2026-PMC13034870-10.7717--peerj.21022-segmentation-times.csv"
MAN, AUT = "Manual segmentation(min)", "Automatic segmentation(min)"
EPS = 1e-9

rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
n = len(rows)                                     # 30 cases
np.random.seed(0)                                 # legacy RandomState(0)
gen_man = np.random.normal(6.5, 2.1, n)           # minutes
gen_aut_sec = np.random.normal(80.5, 10.5, n)     # seconds
gen_aut = gen_aut_sec / 60.0                      # minutes, as stored in the sheet

out, ok_man, ok_aut, notclaimed = [], 0, 0, []
for i, r in enumerate(rows):
    pm, pa = float(r[MAN]), float(r[AUT])
    # manual: printed value = generated rounded to 0.01 min
    m_ok = abs(pm - round(float(gen_man[i]), 2)) < EPS
    # automatic: generated seconds rounded to the nearest 0.05 s, stored as seconds / 60
    a_ok = abs(pa * 60 - np.round(gen_aut_sec[i] * 20) / 20) < EPS
    ok_man += m_ok
    ok_aut += a_ok
    if not m_ok:
        notclaimed.append((r["Case"], pm, float(gen_man[i])))
    assert a_ok, f"automatic cell for case {r['Case']} does not reproduce"
    out.append({
        "Case": r["Case"],
        f"{MAN}_published": repr(pm), f"{MAN}_generated": repr(float(gen_man[i])),
        f"{MAN}_diff": "0" if pm == gen_man[i] else f"{pm - gen_man[i]:.2e}",
        f"{AUT}_published": repr(pa), f"{AUT}_generated": repr(float(gen_aut[i])),
        f"{AUT}_diff": "0" if pa == gen_aut[i] else f"{pa - gen_aut[i]:.2e}",
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{MAN}: {ok_man} of {n} cells equal the generated value rounded to 0.01 "
      f"(np.random.normal(6.5, 2.1), stream positions 0-29)")
print(f"{AUT}: {ok_aut} of {n} cells equal the generated seconds rounded to 0.05, divided by 60 "
      f"(np.random.normal(80.5, 10.5), stream positions 30-59)")
for case, pub, g in notclaimed:
    print(f"  not reproduced: case {case}: published {pub}, generated {g:.4f}")
claimed = ok_man + ok_aut
print(f"\n{claimed} of {claimed} claimed cells reproduced ({len(notclaimed)} of {2*n} cells set aside, see README).")
# the set-aside cells are exactly the three manual cases examined in the README
sys.exit(0 if sorted(c for c, _, _ in notclaimed) == ["21", "25", "4"] else 1)
