"""Consistency checks on the per-subject RER and heart-rate values of Supplementary Table1.xlsx.

Reads rer_per_subject.csv, heart_rate_per_subject.csv, supplementary_table_S1.csv and
table5_heart_rate.csv (transcriptions in this repository). Observation 6 also draws Python
random.gauss streams, to show that the six RER columns replay.py does not claim are not the
neighbouring seeds of the same recipe.
"""

import csv
import math
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 43


def load(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def is_round(v, dp, tol=1e-9):
    return abs(v - round(v, dp)) < tol


rer = load("rer_per_subject.csv")
rer_cols = [c for c in rer[0] if c not in ("sheet_row", "subject")]
R = {c: np.array([float(r[c]) for r in rer]) for c in rer_cols}
claimed = rer_cols[6:]   # the nine columns replay.py reproduces

print("1. RER column means and SDs (all 43 subjects)")
print(f"   {'column':28s} {'mean':>10s} {'pop SD':>10s} {'sample SD':>10s}  {'pop SD x sqrt(43/42)':>20s}")
n_mean = n_sd = 0
for c in rer_cols:
    y = R[c]
    m, ps, ss = y.mean(), y.std(), y.std(ddof=1)
    n_mean += is_round(m, 3, 1e-6)
    n_sd += is_round(ps, 2, 5e-6)
    print(f"   {c:28s} {m:10.6f} {ps:10.6f} {ss:10.6f}  {round(ps, 2) * math.sqrt(N / (N - 1)):20.6f}")
print(f"   {n_mean} of {len(rer_cols)} columns have a mean within 1e-6 of a 3-decimal value;")
print(f"   {n_sd} of {len(rer_cols)} have a population SD within 5e-6 of a 2-decimal value.")
lo = min(R[c].min() for c in claimed)
hi = max(R[c].max() for c in claimed)
print(f"   The nine reproduced columns range from {lo} to {hi}.")
print(f"   Exceptions: " + ", ".join(c for c in rer_cols if not (is_round(R[c].mean(), 3, 1e-6) and is_round(R[c].std(), 2, 5e-6))))

print("\n2. Column sums equal 43 x a 3-decimal mean")
for c in rer_cols:
    s = R[c].sum()
    print(f"   {c:28s} sum {s:.5f}  43 x {round(s / N, 3):.3f} = {N * round(s / N, 3):.5f}  "
          f"difference {s - N * round(s / N, 3):+.1e}")

print("\n3. Supplementary Table S1 (Table2.docx, 'RER across the entire observation period', mean ± SD) "
      "against the sheet")
s1 = load("supplementary_table_S1.csv")
groups = ["T+R group", "T+M group", "M+R group"]
periods = ["exercise 0-30min", "0-5min", "5-10min", "10-20min", "20-30min"]
agree = 0
for row, p in zip(s1, periods):
    for g in groups:
        pm, psd = [float(t) for t in row[g].split("±")]
        y = R[f"{p} {g}"]
        ok = round(y.mean(), 3) == pm and round(y.std(ddof=1), 2) == psd and round(y.std(), 2) == psd
        agree += ok
        print(f"   {row['period']:30s} {g}: printed {row[g]:14s} sheet {y.mean():.3f} ± {y.std(ddof=1):.4f} "
              f"(population SD {y.std():.4f})  {'agrees' if ok else 'DIFFERS'}")
print(f"   {agree} of 15 printed mean ± SD pairs agree with the sheet at the printed precision.")

print("\n4. RER values above 1.0 (the Methods say 'RER exceeded 1.0 predominantly during the exercise "
      "period and the first minutes of recovery')")
for c in rer_cols:
    print(f"   {c:28s} {int((R[c] > 1.0).sum()):2d} of 43 above 1.0")

print("\n5. Heart rate (sheet rows 216-258, 263-305, 309-351) against Table 5")
hr = load("heart_rate_per_subject.csv")
hr_cols = [c for c in hr[0] if c != "subject"]
t5 = {r["Variable"]: r for r in load("table5_heart_rate.csv")}
n_round = 0
for c in hr_cols:
    y = np.array([float(r[c]) for r in hr])
    group, var = c.split(" (")[0].rsplit(" ", 1)
    printed = t5[var][group]
    pm, psd = [float(t) for t in printed.split("±")]
    rnd = is_round(y.mean(), 2, 1e-6) and is_round(y.std(), 2, 5e-6)
    n_round += rnd
    decimals = sorted({len(r[c].split(".")[1]) if "." in r[c] else 0 for r in hr})
    print(f"   {group} {var:7s} mean {y.mean():9.5f} pop SD {y.std():.6f} sample SD {y.std(ddof=1):.4f}; "
          f"Table 5 {printed:15s} {'agrees' if round(y.mean(), 2) == pm and round(y.std(ddof=1), 2) == psd else 'DIFFERS'}; "
          f"decimals per cell {decimals}")
print(f"   {n_round} of {len(hr_cols)} heart-rate columns have a mean within 1e-6 of a 2-decimal value and a population SD "
      f"within 5e-6 of a 2-decimal value.")

print("\n6. The six RER columns replay.py does not claim, against Python random.gauss seeds 990-1000")
print("   (seeds 1001-1009 give the nine claimed columns in sheet order; these are the seeds just before).")
print("   Largest |correlation| between subjects 2-43 and draws 2-43 of each seed (1.0 would be a match):")
for c in rer_cols[:6]:
    y = R[c][1:]
    best = (0.0, None)
    for seed in range(990, 1001):
        random.seed(seed)
        z = np.array([random.gauss(0.0, 1.0) for _ in range(N)])[1:]
        r = abs(np.corrcoef(y, z)[0, 1])
        best = max(best, (r, seed))
    print(f"   {c:28s} best |r| = {best[0]:.3f} (seed {best[1]})")
own = []
for c, seed in zip(claimed, range(1001, 1010)):
    random.seed(seed)
    z = np.array([random.gauss(0.0, 1.0) for _ in range(N)])[1:]
    own.append(abs(np.corrcoef(R[c][1:], z)[0, 1]))
print(f"   For comparison, the nine claimed columns correlate with their own seeds at |r| = "
      f"{min(own):.8f} or more.")

print("\n7. Listed RER against the RER implied by the sheet's own per-subject fat and carbohydrate amounts")
print("   (Methods, Frayn: CHO = 4.585 VCO2 - 3.2256 VO2; FAT = 1.695 VO2 - 1.701 VCO2; solved for VCO2/VO2.")
print("   Period amounts: exercise = the exercise columns; 10-20 min = 20-minute minus 10-minute recovery;")
print("   20-30 min = 30-minute minus 20-minute recovery. Subject k is taken to be the same person in every block.)")
ox = load("oxidation_per_subject.csv")


def oxcol(group, label):
    key = [k for k in ox[0] if k.startswith(f"{group} {label} (")][0]
    return np.array([float(r[key]) for r in ox])


def implied_rer(fat, cho):
    a = np.array([[1.695, -1.701], [-3.2256, 4.585]])
    vo2, vco2 = np.linalg.solve(a, np.vstack([fat, cho]))
    return vco2 / vo2


for g in groups:
    f = {p: oxcol(g, f"{p} fat") for p in ["exercise period", "10-minute recovery period", "20-minute recovery period", "30-minute recovery period"]}
    c = {p: oxcol(g, f"{p} carbohydrate") for p in f}
    pairs = [("exercise 0-30min", implied_rer(f["exercise period"], c["exercise period"])),
             ("10-20min", implied_rer(f["20-minute recovery period"] - f["10-minute recovery period"],
                                      c["20-minute recovery period"] - c["10-minute recovery period"])),
             ("20-30min", implied_rer(f["30-minute recovery period"] - f["20-minute recovery period"],
                                      c["30-minute recovery period"] - c["20-minute recovery period"]))]
    for p, imp in pairs:
        listed = R[f"{p} {g}"]
        print(f"   {g} {p:17s} listed mean {listed.mean():.3f} ({int((listed > 1).sum()):2d} above 1.0); "
              f"implied median {np.median(imp):.3f} ({int((imp > 1).sum()):2d} above 1.0); "
              f"correlation listed vs implied r = {np.corrcoef(listed, imp)[0, 1]:+.2f}")
