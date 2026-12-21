"""Regenerate the per-subject RER values of Supplementary Table1.xlsx (Sheet1, rows 263-305)
for the 5-10, 10-20 and 20-30 minute recovery periods, and compare them with the published
cells in rer_per_subject.csv.

Recipe, one column at a time, in sheet order, seeds 1001 to 1009:
    random.seed(seed); z = 43 draws of random.gauss(0, 1)
    x = mean + sd * (z - mean(z)) / pstdev(z)        (population SD)
    subjects 2-43: round(x, 5)
    subject 1:     43 * mean - (sum of subjects 2-43), rounded to 5 decimals
Writes compare.csv (published, generated, diff for every cell) and exits non-zero unless every
cell equals the generated value at the printed precision (5 decimals).
"""

import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 43

# column in rer_per_subject.csv, seed, target mean, target population SD
COLUMNS = [
    ("5-10min T+R group", 1001, 0.892, 0.04),
    ("5-10min T+M group", 1002, 0.830, 0.05),
    ("5-10min M+R group", 1003, 0.823, 0.05),
    ("10-20min T+R group", 1004, 0.795, 0.03),
    ("10-20min T+M group", 1005, 0.776, 0.02),
    ("10-20min M+R group", 1006, 0.747, 0.04),
    ("20-30min T+R group", 1007, 0.747, 0.03),
    ("20-30min T+M group", 1008, 0.771, 0.03),
    ("20-30min M+R group", 1009, 0.722, 0.03),
]

rows = list(csv.DictReader(open(HERE / "rer_per_subject.csv", encoding="utf-8")))
assert len(rows) == N

out = [{"sheet_row": r["sheet_row"], "subject": r["subject"]} for r in rows]
ok = total = 0
first_cell_adjusted = 0
shifts = []
for name, seed, mean, sd in COLUMNS:
    random.seed(seed)
    z = np.array([random.gauss(0.0, 1.0) for _ in range(N)])
    x = mean + sd * (z - z.mean()) / z.std()          # exact mean and population SD
    gen = list(x)
    rest = sum(round(v, 5) for v in x[1:])
    gen[0] = N * mean - rest                             # subject 1 closes the column sum
    first_cell_adjusted += round(gen[0], 5) != round(x[0], 5)
    shifts.append(round((round(gen[0], 5) - round(x[0], 5)) * 1e5))
    col_ok = 0
    for i, r in enumerate(rows):
        pub = float(r[name])
        g = float(gen[i])
        good = round(g, 5) == pub
        col_ok += good
        d = pub - g
        out[i][f"{name}_published"] = r[name]
        out[i][f"{name}_generated"] = repr(g)
        out[i][f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
    print(f"{name:20s} seed {seed}: {mean} + {sd} * standardised z   {col_ok} of {N} cells reproduced")
    ok += col_ok
    total += N

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\nSubject 1 differs from its standardised draw (and equals {N} x mean - sum of the rest) "
      f"in {first_cell_adjusted} of {len(COLUMNS)} columns; shift in units of the 5th decimal: {shifts}.")
print(f"{ok} of {total} published RER cells reproduced (Python random.gauss, seeds 1001-1009).")
sys.exit(0 if ok == total else 1)
