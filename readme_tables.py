"""Print the two README tables from compare.csv: published vs generated values, and blocks by seed."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
cols = [k[: -len("_published")] for k in rows[0] if k.endswith("_published")]
show = [0, 1, 2, len(rows) - 1]   # subjects 1, 2, 3 and 43

print("<table>")
print("<tr><th rowspan=\"2\">RER column (sheet)</th>"
      + "".join(f"<th colspan=\"2\">subject {rows[i]['subject']} (row {rows[i]['sheet_row']})</th>" for i in show) + "</tr>")
print("<tr>" + "<th>published</th><th>generated</th>" * len(show) + "</tr>")
for c in cols:
    cells = "".join(f"<td>{rows[i][c + '_published']}</td><td>{round(float(rows[i][c + '_generated']), 5)}</td>" for i in show)
    print(f"<tr><td>{c}</td>{cells}</tr>")
print("</table>")

# blocks by seed (seeds and constants as in replay.py)
src = open(HERE / "replay.py", encoding="utf-8").read()
start = src.index("COLUMNS = [")
COLUMNS = eval(src[start + len("COLUMNS = "): src.index("]\n", start) + 1])
letters = ["Z", "AA", "AB", "AE", "AF", "AG", "AJ", "AK", "AL"]
print()
print("| seed | generator | blocks | cells | draws used (0-based) | where (Sheet1) | recipe |")
print("|---|---|---|---|---|---|---|")
total = 0
for (name, seed, mean, sd), col in zip(COLUMNS, letters):
    n = sum(1 for r in rows if r[name + "_published"] != "")
    total += n
    print(f"| {seed} | Python `random.gauss` | 1 | {n} | 0-{n - 1} | {col}263:{col}305, RER {name} | "
          f"{mean} + {sd} × standardised z |")
print(f"| **total** | | **{len(COLUMNS)}** | **{total}** | | | |")
