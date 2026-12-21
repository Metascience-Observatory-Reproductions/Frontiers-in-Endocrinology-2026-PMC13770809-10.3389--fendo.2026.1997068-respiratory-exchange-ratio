# Reproducing data in "Resistance training enhances the post-exercise fat oxidation of Tabata-style exercise more than moderate-intensity continuous training in young males with obesity: an acute randomized crossover study" with a random number generator

**Summary**

- 387 per-subject respiratory exchange ratio (RER) values in the paper's supplementary spreadsheet `Table1.xlsx` (Sheet1, rows 263–305: 43 subjects × 9 columns, the 5–10, 10–20 and 20–30 minute recovery periods of all three protocols) equal values generated with Python's `random.gauss`, seeds 1001 to 1009, one seed per column in sheet order.
- Each column's 43 draws are rescaled to an exact target mean and population SD (for example 0.830 and 0.05) and rounded to 5 decimals; subject 1 is then set so that the column sum is exactly 43 × the mean.
- The paper presents these values as measured gas-exchange data: "RER values are reported for each protocol and period (Supplementary Table S1)" (Methods, Physiological indices measurement). It does not say that any values were simulated.
- The other six RER columns (exercise period and 0–5 minute recovery) and eight of the nine heart-rate columns are not reproduced, but have the same pattern of a mean and SD that are exactly round numbers.
- The listed RER values do not agree with the RER implied by the same spreadsheet's per-subject fat and carbohydrate oxidation amounts (correlations between −0.33 and +0.25).

## Paper

Zhuoyue Cheng, Zhiyu Xiang, Yanbai Han, Tengteng Yu, Zhihao Gao, Yongbo Wang, Yiming Han. "Resistance training enhances the post-exercise fat oxidation of Tabata-style exercise more than moderate-intensity continuous training in young males with obesity: an acute randomized crossover study". *Frontiers in Endocrinology* 17 (2026), article 1997068. DOI: [10.3389/fendo.2026.1997068](https://doi.org/10.3389/fendo.2026.1997068). Europe PMC: [PMC13770809](https://europepmc.org/article/PMC/PMC13770809).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary spreadsheet `Table1.xlsx` from the article's [supplementary material](https://www.frontiersin.org/articles/10.3389/fendo.2026.1997068/full#supplementary-material) (also in the PMC Open Access bucket: <https://pmc-oa-opendata.s3.amazonaws.com/PMC13770809.1/Table1.xlsx>). Open `Sheet1` and go to the block headed `RER` in cell M262, rows 263–305 (subjects 1–43 in column M). The reproduced cells are Z263:AB305 (`5-10min`), AE263:AG305 (`10-20min`) and AJ263:AL305 (`20-30min`), each with the columns `T+R group`, `T+M group`, `M+R group`. `rer_per_subject.csv` in this repository is a transcription of the whole block (all 15 RER columns), with the sheet row of every subject.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Endocrinology-2026-PMC13770809-10.3389--fendo.2026.1997068-respiratory-exchange-ratio.git
   cd Frontiers-in-Endocrinology-2026-PMC13770809-10.3389--fendo.2026.1997068-respiratory-exchange-ratio
   ```
3. **Install.** Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The draws come from the standard library's `random` module (Mersenne Twister, `random.seed(int)` and `random.gauss`); NumPy is used only for the mean and SD.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   5-10min T+R group    seed 1001: 0.892 + 0.04 * standardised z   43 of 43 cells reproduced
   5-10min T+M group    seed 1002: 0.83 + 0.05 * standardised z   43 of 43 cells reproduced
   5-10min M+R group    seed 1003: 0.823 + 0.05 * standardised z   43 of 43 cells reproduced
   10-20min T+R group   seed 1004: 0.795 + 0.03 * standardised z   43 of 43 cells reproduced
   10-20min T+M group   seed 1005: 0.776 + 0.02 * standardised z   43 of 43 cells reproduced
   10-20min M+R group   seed 1006: 0.747 + 0.04 * standardised z   43 of 43 cells reproduced
   20-30min T+R group   seed 1007: 0.747 + 0.03 * standardised z   43 of 43 cells reproduced
   20-30min T+M group   seed 1008: 0.771 + 0.03 * standardised z   43 of 43 cells reproduced
   20-30min M+R group   seed 1009: 0.722 + 0.03 * standardised z   43 of 43 cells reproduced

   Subject 1 differs from its standardised draw (and equals 43 x mean - sum of the rest) in 6 of 9 columns; shift in units of the 5th decimal: [-4, 0, 0, -1, -1, -1, 2, 0, -3].
   387 of 387 published RER cells reproduced (Python random.gauss, seeds 1001-1009).
   ```
   Success is the last line `387 of 387 ...` and exit status 0. The script writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into any Python 3 session (no packages needed):
   ```python
   import random, statistics
   random.seed(1002)                                   # 5-10 min, T+M group
   z = [random.gauss(0, 1) for _ in range(43)]
   m, s = statistics.fmean(z), statistics.pstdev(z)
   rer = [round(0.830 + 0.05 * (v - m) / s, 5) for v in z]
   print(rer[:5])
   ```
   It prints `[0.79523, 0.83695, 0.84776, 0.86742, 0.7786]`, the published cells AA263, AA264, AA265, AA266 and AA267 (`5-10min`, `T+M group`, subjects 1–5): 0.79523, 0.83695, 0.84776, 0.86742, 0.7786.

## Dataset

The paper reports a crossover study: "Forty-three male college students with obesity completed each of the three 30-minute exercise protocols in an acute randomized crossover design. Gas exchange indices were continuously monitored during exercise and during a 30-minute recovery period to calculate fat oxidation, carbohydrate oxidation, and energy expenditure" (Abstract, Methods). Gas exchange was measured "using a portable metabolic system (Cosmed K5, Italy) in breath-by-breath mode" (Methods, Physiological indices measurement).

About RER, the same section says: "RER values are reported for each protocol and period (Supplementary Table S1); RER exceeded 1.0 predominantly during the exercise period and the first minutes of recovery." Supplementary Table S1 (in the supplementary file `Table2.docx`) is titled "RER across the entire observation period" and gives mean ± SD for the 15 period × protocol cells, "Data are expressed as mean ± SD. N = 43". The per-subject values behind it are the RER block of `Table1.xlsx`, whose `av` and `sd` rows (306–307) compute `AVERAGE` and `STDEV.S` of each column. The data availability statement reads: "The original contributions presented in the study are included in the article/Supplementary Material."

The only randomness the paper describes is the order of the trials: "each participant randomly drew one order to determine the counterbalanced sequence of their three trials" (Methods, Study design). Statistical analysis used "SPSS 26.0 software" (Methods, Statistical analysis).

## Finding

```python
import random
import numpy as np

N = 43  # participants

# One column per recovery period and protocol, in sheet order (columns Z, AA, AB, AE, AF, AG, AJ, AK, AL).
# Each column: seed, target mean, target SD.
columns = [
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

table = {}
for name, seed, mean, sd in columns:
    # 43 standard normal draws from Python's random module
    random.seed(seed)
    z = np.array([random.gauss(0.0, 1.0) for _ in range(N)])

    # rescale so the column has exactly this mean and (population) SD
    x = mean + sd * (z - z.mean()) / z.std()

    # subjects 2-43: round to 5 decimals
    values = [round(float(v), 5) for v in x]

    # subject 1: whatever makes the column sum equal 43 x mean
    values[0] = round(N * mean - sum(values[1:]), 5)

    table[name] = values

# print the sheet's RER rows 263-305 (subject, then the nine columns)
print("subject," + ",".join(name for name, _, _, _ in columns))
for i in range(N):
    print(str(i + 1) + "," + ",".join(repr(table[name][i]) for name, _, _, _ in columns))
```

- **Distribution.** Each column is 43 standard normal draws, standardised to mean 0 and population SD 1, then scaled to the mean and SD that Supplementary Table S1 prints for that cell (0.892 ± 0.04, 0.830 ± 0.05, …). The resulting values run from 0.64273 to 0.9666.
- **Stream positions.** Every column uses draws 0–42 of its own seed. The seeds are consecutive, 1001 to 1009, in the left-to-right order of the sheet.
- **Subject 1.** Subjects 2–43 are the rounded standardised draws. Subject 1 is 43 × mean minus the sum of the other 42, so the column mean is exactly the target. In 6 of the 9 columns this differs from subject 1's own standardised draw by 1 to 4 units of the fifth decimal.
- **No derived columns.** The sheet has no formulas built on these cells other than the `av`/`sd` rows.
- The paper does not say that any of these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

Subjects 1–3 and 43 of each reproduced column, from `compare.csv` (generated values rounded to the printed 5 decimals). All 387 cells are in `compare.csv`.

<table>
<tr><th rowspan="2">RER column (sheet)</th><th colspan="2">subject 1 (row 263)</th><th colspan="2">subject 2 (row 264)</th><th colspan="2">subject 3 (row 265)</th><th colspan="2">subject 43 (row 305)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>5-10min T+R group</td><td>0.89009</td><td>0.89009</td><td>0.87302</td><td>0.87302</td><td>0.89123</td><td>0.89123</td><td>0.8889</td><td>0.8889</td></tr>
<tr><td>5-10min T+M group</td><td>0.79523</td><td>0.79523</td><td>0.83695</td><td>0.83695</td><td>0.84776</td><td>0.84776</td><td>0.86041</td><td>0.86041</td></tr>
<tr><td>5-10min M+R group</td><td>0.75172</td><td>0.75172</td><td>0.81213</td><td>0.81213</td><td>0.79919</td><td>0.79919</td><td>0.83775</td><td>0.83775</td></tr>
<tr><td>10-20min T+R group</td><td>0.73405</td><td>0.73405</td><td>0.82702</td><td>0.82702</td><td>0.76519</td><td>0.76519</td><td>0.8136</td><td>0.8136</td></tr>
<tr><td>10-20min T+M group</td><td>0.74324</td><td>0.74324</td><td>0.7846</td><td>0.7846</td><td>0.74598</td><td>0.74598</td><td>0.80439</td><td>0.80439</td></tr>
<tr><td>10-20min M+R group</td><td>0.74301</td><td>0.74301</td><td>0.77635</td><td>0.77635</td><td>0.83328</td><td>0.83328</td><td>0.65072</td><td>0.65072</td></tr>
<tr><td>20-30min T+R group</td><td>0.77178</td><td>0.77178</td><td>0.7063</td><td>0.7063</td><td>0.6979</td><td>0.6979</td><td>0.71275</td><td>0.71275</td></tr>
<tr><td>20-30min T+M group</td><td>0.69611</td><td>0.69611</td><td>0.76353</td><td>0.76353</td><td>0.7472</td><td>0.7472</td><td>0.7741</td><td>0.7741</td></tr>
<tr><td>20-30min M+R group</td><td>0.73624</td><td>0.73624</td><td>0.753</td><td>0.753</td><td>0.75383</td><td>0.75383</td><td>0.73126</td><td>0.73126</td></tr>
</table>

## Blocks by seed

One generator (Python's `random.gauss`) and nine seeds; the table is printed by `python readme_tables.py`.

| seed | generator | blocks | cells | draws used (0-based) | where (Sheet1) | recipe |
|---|---|---|---|---|---|---|
| 1001 | Python `random.gauss` | 1 | 43 | 0-42 | Z263:Z305, RER 5-10min T+R group | 0.892 + 0.04 × standardised z |
| 1002 | Python `random.gauss` | 1 | 43 | 0-42 | AA263:AA305, RER 5-10min T+M group | 0.83 + 0.05 × standardised z |
| 1003 | Python `random.gauss` | 1 | 43 | 0-42 | AB263:AB305, RER 5-10min M+R group | 0.823 + 0.05 × standardised z |
| 1004 | Python `random.gauss` | 1 | 43 | 0-42 | AE263:AE305, RER 10-20min T+R group | 0.795 + 0.03 × standardised z |
| 1005 | Python `random.gauss` | 1 | 43 | 0-42 | AF263:AF305, RER 10-20min T+M group | 0.776 + 0.02 × standardised z |
| 1006 | Python `random.gauss` | 1 | 43 | 0-42 | AG263:AG305, RER 10-20min M+R group | 0.747 + 0.04 × standardised z |
| 1007 | Python `random.gauss` | 1 | 43 | 0-42 | AJ263:AJ305, RER 20-30min T+R group | 0.747 + 0.03 × standardised z |
| 1008 | Python `random.gauss` | 1 | 43 | 0-42 | AK263:AK305, RER 20-30min T+M group | 0.771 + 0.03 × standardised z |
| 1009 | Python `random.gauss` | 1 | 43 | 0-42 | AL263:AL305, RER 20-30min M+R group | 0.722 + 0.03 × standardised z |
| **total** | | **9** | **387** | | | |

The seeds increase by one from column to column in sheet order. If the six columns to the left (exercise period and 0–5 minute recovery) had followed the same pattern they would use seeds 995–1000; they do not (see observation 6 below).

## Supporting observations

From `python checks.py`:

1. **Round means and SDs.** 14 of the 15 RER columns have a mean within 1e-6 of a 3-decimal value and a population SD within 5e-6 of a 2-decimal value (for example 0.998 and 0.0500; the sheet's own `STDEV.S` row shows 0.0506 = 0.05 × √(43/42)). The exception is `0-5min M+R group` (mean 0.940881, population SD 0.057942).
2. **Exact column sums.** 12 columns sum to exactly 43 × their 3-decimal mean (difference below 1e-14); two `0-5min` columns differ by 1e-5; `0-5min M+R group` by 5.1e-3.
3. **Supplementary Table S1.** All 15 printed mean ± SD pairs agree with the sheet at the printed precision, with either SD.
4. **Values above 1.0.** In the sheet, 21, 8 and 2 subjects exceed 1.0 during exercise and 7, 8 and 5 in the 0–5 minute period (T+R, T+M, M+R); none do in the reproduced columns.
5. **Heart rate (Table 5).** 8 of the 9 per-subject heart-rate columns have a mean within 1e-6 of a 2-decimal value and a population SD within 5e-6 of a 2-decimal value (for example HRT, T+R group: mean 166.87000, population SD 3.419999), with 3–5 decimals per cell. All nine agree with Table 5. The exception, HRrest of the T+R group, has 7 to 14 decimals per cell.
6. **Neighbouring seeds.** The six unclaimed RER columns correlate with Python `random.gauss` seeds 990–1000 (subjects 2–43) at |r| ≤ 0.407; the nine claimed columns correlate with their own seeds at |r| ≥ 0.99999999.
7. **RER implied by the oxidation data.** Solving the paper's Frayn equations ("Carbohydrate oxidation rate (g/min) = 4.585 * VCO 2 (L/min) - 3.2256 * VO 2 (L/min)"; "Fat oxidation rate (g/min) = 1.695 * VO 2 (L/min) - 1.701 * VCO 2 (L/min)", Methods) for VCO₂/VO₂ from the same spreadsheet's per-subject fat and carbohydrate amounts gives RER values that correlate with the listed RER at r = −0.33 to +0.25 in the nine period × protocol columns checked (exercise, 10–20, 20–30 min). For the exercise period, the implied RER is above 1.0 for no subject in any protocol (medians 0.938, 0.913, 0.909), while the listed RER is above 1.0 for 21, 8 and 2 subjects. This assumes subject k is the same person in every block of the sheet, which the file does not state, and the paper says "Negative fat-oxidation rates were set to zero before integration", which this calculation does not undo.

## No figure comparison

No figure in the article plots RER; the values appear only in `Table1.xlsx` and, as means ± SD, in Supplementary Table S1.

## Not explained

- **The six other RER columns** (P263:R305, exercise period; U263:W305, 0–5 minute recovery; 258 cells) are not reproduced. `rngdetect screen` on subjects 2–43 of these columns found no match against its full index (31 stream types, 1,105 seeds; outputs in `screen/`), and seeds 990–1000 of the same recipe do not fit (observation 6). Five of the six share the round mean and SD of observation 1. They may come from another generator, another seed outside the index, or a different construction; we could not tell.
- **Heart rate.** The nine per-subject heart-rate columns (rows 216–258, 263–305, 309–351) are not reproduced by the screen (`screen/heart_rate_*`), although eight have round means and SDs (observation 5).
- **The rest of the sheet** (per-subject fat, carbohydrate and energy values, rows 2–157; basic information, rows 169–211; RPE) was covered only by the original screen, which reported no other match.

## Open checks

- Search the six unclaimed RER columns and the heart-rate columns with the GPU-only `--deep` passes and with seeds beyond the index, allowing for the subject-1 adjustment.
- Ask whether the per-subject rows of the different blocks of `Table1.xlsx` refer to the same participants in the same order, so that observation 7 can be made exact.

## Technical notes

- `random.gauss` (Python 3) produces normal deviates in pairs (Box–Muller on two `random()` calls) and returns the second of each pair on the next call; `random.seed(n)` resets that cache, so each column starts at the first value of a pair ("even" alignment in `rngdetect`'s naming, `python_random:normal:even`). The values were checked with Python 3.12 and 3.13.
- The screen fitted an ordinary straight line to each column, so it reported only five of the nine columns (`5-10min T+M`, `10-20min M+R` and the three `20-30min` columns) and counted 68 of their cells as near-misses. The near-misses come from fitting through subject 1: with standardisation plus the subject-1 adjustment, all 387 cells reproduce exactly.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.xlsx [Sheet1], column '%fa | `random.seed(1002)`, then 43 × `random.gauss(0.8433149, 0.0463743)` | — | 0–42 | 43 of 43 |
| F2B1 | Table1.xlsx [Sheet1], column 'at  | `random.seed(1006)`, then 43 × `random.gauss(0.7566802502060562, 0.03324045193061091)` | — | 0–42 | 33 of 42 |
| F3B1 | Table1.xlsx [Sheet1], column 'car | `random.seed(1007)`, then 43 × `random.gauss(0.7429748961546833, 0.025967572473941405)` | — | 0–42 | 13 of 42 |
| F4B1 | Table1.xlsx [Sheet1], column 'at  | `random.seed(1008)`, then 43 × `random.gauss(0.773174, 0.030798)` | — | 0–42 | 43 of 43 |
| F5B1 | Table1.xlsx [Sheet1], column 'at  | `random.seed(1009)`, then 43 × `random.gauss(0.7214726804379161, 0.030110959082227447)` | — | 0–42 | 8 of 42 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `rer_per_subject.csv` | transcription of the RER block of `Table1.xlsx`, Sheet1 rows 263–305, all 15 columns |
| `heart_rate_per_subject.csv` | transcription of the nine per-subject heart-rate columns |
| `oxidation_per_subject.csv` | transcription of the per-subject fat and carbohydrate amounts (columns H, J, N, P, T, V, Z, AB of the three group blocks) |
| `supplementary_table_S1.csv` | Supplementary Table S1 (in `Table2.docx`), RER mean ± SD |
| `table5_heart_rate.csv` | heart-rate rows of the article's Table 5 |
| `replay.py` | regenerates the 387 RER cells and writes `compare.csv` |
| `compare.csv` | published, generated and diff for every reproduced cell |
| `checks.py` | observations 1–7 |
| `readme_tables.py` | prints the two README tables from `compare.csv` |
| `screen/` | `rngdetect screen` inputs and outputs for the unreproduced RER and heart-rate columns |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. This research was funded by the National Social Science Foundation of China, grant number 21XTY018."
