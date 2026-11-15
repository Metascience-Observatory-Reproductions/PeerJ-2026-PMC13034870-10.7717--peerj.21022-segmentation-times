"""Consistency checks that need no generator (except 4, which reuses the same seeded draws only to
describe the three set-aside cells). Run: python checks.py"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PeerJ-2026-PMC13034870-10.7717--peerj.21022-segmentation-times.csv")))
man = np.array([float(r["Manual segmentation(min)"]) for r in rows])
aut = np.array([float(r["Automatic segmentation(min)"]) for r in rows])

print("1. Paper's time summary vs the sheet (n = 30)")
print(f"   manual    mean {man.mean():.3f}  SD {man.std(ddof=1):.3f}   paper: 7.07 +/- 2.01 min")
print(f"   automatic mean {aut.mean():.3f}  SD {aut.std(ddof=1):.3f}   paper: 1.29 +/- 0.16 min")
tp, pp = stats.ttest_rel(aut, man)
ti, pi = stats.ttest_ind(aut, man)
print(f"   paired t = {tp:.4f} (p = {pp:.1e});  independent-samples t = {ti:.4f} (p = {pi:.1e});  paper: t = -15.54, P < 0.01")

print("\n2. Rounding patterns")
print(f"   manual: {sum(abs(m*100 - round(m*100)) < 1e-6 for m in man)} of 30 are multiples of 0.01 min; "
      f"{sum(abs(m*10 - round(m*10)) < 1e-6 for m in man)} of 30 have one decimal (trailing zero dropped)")
sec = aut * 60
m05 = sum(abs(s*20 - round(s*20)) < 1e-6 for s in sec)
print(f"   automatic: {m05} of 30 values x 60 are multiples of 0.05 (cells are seconds/60 to 15 digits); "
      f"if seconds were free 2-decimal values only about 1 in 5 would be (chance of 30/30 = {0.2**30:.1e})")
print(f"   automatic: seconds range {sec.min():.2f}-{sec.max():.2f}")

print("\n3. Draws behind the cells (seed 0, np.random.normal)")
z = np.random.RandomState(0).standard_normal(60)
gm = 6.5 + 2.1 * z[:30]
ok = np.abs(man - np.round(gm, 2)) < 1e-9
print(f"   manual: {ok.sum()} of 30 equal the draw rounded to 0.01; |z| of those draws: max {np.abs(z[:30][ok]).max():.2f}")
for i in np.where(~ok)[0]:
    print(f"   case {i+1}: published {man[i]}, draw {gm[i]:.4f} (z = {z[i]:+.2f})")
print(f"   automatic: |z| of the 30 draws: max {np.abs(z[30:60]).max():.2f}")
print(f"   the 3 set-aside draws lie outside {gm[ok].min():.2f}-{gm[ok].max():.2f}, the range of the 27 matching draws; "
      f"the three published values (5.33, 2.33, 5.22) are not equal to any draw 0-59 of this stream at 0.01: "
      f"{[bool(np.any(np.abs(6.5+2.1*z-v) < 0.005) or np.any(np.abs(80.5+10.5*z-v*60) < 0.025)) for v in man[~ok]]}")
print(f"   mean/SD of the 30 generated manual draws: {gm.mean():.2f} / {gm.std(ddof=1):.2f} (published column: {man.mean():.2f} / {man.std(ddof=1):.2f})")
mm = man[ok]
print(f"   mean/SD of the 27 matching published cells: {mm.mean():.2f} / {mm.std(ddof=1):.2f}")

print("\n4. Other sheets of the same workbook vs the paper (values saved in screen/)")
d = np.array([float(r["dice"]) for r in csv.DictReader(open(HERE / "screen" / "dice.csv"))])
print(f"   Dice: n = {len(d)}, mean {d.mean():.3f}, SD {d.std(ddof=1):.3f}   paper: 0.842 +/- 0.149")
c = list(csv.DictReader(open(HERE / "screen" / "age_group.csv")))
for g, ref in (("train", "57.19 +/- 13.02"), ("test", "59.80 +/- 11.31")):
    a = np.array([float(r["age"]) for r in c if r["group"] == g])
    print(f"   Clinical data age, {g}: n = {len(a)}, {a.mean():.2f} +/- {a.std(ddof=1):.2f}   paper Table 1: {ref}")
