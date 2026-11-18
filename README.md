# Reproducing data in "Application of adaptive deep learning-based automatic segmentation in radiomics model for preoperative WHO/ISUP grading of clear cell renal cell carcinoma: a retrospective comparative study with manual segmentation" with a random number generator

**Summary**
- The sheet "Time comparison" of the paper's raw-data spreadsheet (Supplemental Information 4) lists, for 30 cases, the minutes spent on manual and on automatic tumour segmentation. 57 of its 60 cells are reproduced by one seeded NumPy program.
- Recipe: `np.random.seed(0)`, then `np.random.normal(6.5, 2.1, 30)` (printed to 0.01 min) for the manual column, then `np.random.normal(80.5, 10.5, 30)` seconds (rounded to 0.05 s, divided by 60) for the automatic column. The automatic column reproduces 30 of 30, the manual column 27 of 30.
- The paper presents these as recorded delineation times: "with the time spent delineating each tumor recorded". It does not say they were simulated.
- The paper's headline time comparison (7.07 ± 2.01 min vs 1.29 ± 0.16 min, t = −15.54) is recomputed from this sheet, including the three manual cells that the generator does not reproduce.

## Paper

Hongqing Zhu, Zhihui Chen, Jianbo Zhang, Moran Yang, Kangchen Gu, Wenxia Bao, Yinlai Du, Sihui Hou, Wenjun Yao. "Application of adaptive deep learning-based automatic segmentation in radiomics model for preoperative WHO/ISUP grading of clear cell renal cell carcinoma: a retrospective comparative study with manual segmentation". *PeerJ* 14, e21022 (2026). DOI: [10.7717/peerj.21022](https://doi.org/10.7717/peerj.21022). Europe PMC: [PMC13034870](https://europepmc.org/article/PMC/PMC13034870).

## Dataset

Supplemental Information 4 (`peerj-14-21022-s004.xlsx`, sheet "Time comparison": `Case`, `Manual segmentation(min)`, `Automatic segmentation(min)`, 30 rows) is described as: "Raw data. Clinical data = Case clinical baseline data. DICE = Similarity of pre-trained nnunet model segmentation of in-house tumor CT images. Time comparison = Time spent on automatic vs. manual segmentation." The sheet is transcribed in `PeerJ-2026-PMC13034870-10.7717--peerj.21022-segmentation-times.csv`.

What the Methods (Tumor segmentation) say: "Thirty cases were randomly selected from the test cohort, and two radiologists, one with over 10 years of experience in diagnostic imaging and the other with <10 years, independently delineated the tumors on the cases displayed on a computer screen, with the time spent delineating each tumor recorded. (2) The same 30 tumors were segmented using nnU-Net, and the time taken was recorded."

Results: "the average time for nnU-Net was (1.29 ± 0.16) min per tumor, while the average time for radiologists was (7.07 ± 2.01) min. This difference was statistically significant (t = −15.54, P < 0.01)."

Data availability: "The raw measurements and code are available in the Supplemental Files."

Random-number wording in the paper concerns the random choice of the 30 cases, the 4:1 training/test split and nnU-Net data augmentation. Nothing describes simulated or generated times.

## Finding

```python
import numpy as np
np.random.seed(0)
manual_min = np.round(np.random.normal(6.5, 2.1, 30), 2)          # 'Manual segmentation(min)'
auto_sec   = np.round(np.random.normal(80.5, 10.5, 30) * 20) / 20  # seconds, 0.05 s steps
auto_min   = auto_sec / 60                                          # 'Automatic segmentation(min)'
```

- The two columns come from consecutive stretches of one stream (draws 0–29 and 30–59), as if one program seeded once and drew both columns in order.
- Manual: a normal distribution with mean 6.5 and SD 2.1 min. 27 of 30 printed values equal the draw rounded to 0.01 (six of them print with one decimal, e.g. 10.2, because the second decimal is 0).
- Automatic: the cells are seconds divided by 60 (e.g. 82.15 s is stored as 1.36916666666667). Every one of the 30 values × 60 is a multiple of 0.05 s, which is also what rounding the draws of N(80.5, 10.5) to 0.05 s gives. 30 of 30 reproduce.
- Both columns are reproduced to the stated precision, not just correlated: `diff` in `compare.csv` is the published value minus the unrounded draw and stays within half the rounding step.
- The paper does not say the times were simulated.

Run `python replay.py`. It prints, as its last line:

```
57 of 57 claimed cells reproduced (3 of 60 cells set aside, see README).
```

## Published vs generated values

Built from `compare.csv`. Manual: minutes. Automatic: seconds (the cell × 60 for "published"; the unrounded draw for "generated"; the cell equals the draw rounded to 0.05 s). The three manual cells in italics do not match.

<table>
<tr><th rowspan="2">Case</th><th colspan="2">Manual segmentation (min)</th><th colspan="2">Automatic segmentation (s)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>10.2</td><td>10.2045</td><td>82.15</td><td>82.13</td></tr>
<tr><td>2</td><td>7.34</td><td>7.3403</td><td>84.45</td><td>84.47</td></tr>
<tr><td>3</td><td>8.56</td><td>8.5553</td><td>71.20</td><td>71.18</td></tr>
<tr><td>4</td><td><i>5.33</i></td><td><i>11.2059</i></td><td>59.70</td><td>59.70</td></tr>
<tr><td>5</td><td>10.42</td><td>10.4219</td><td>76.85</td><td>76.85</td></tr>
<tr><td>6</td><td>4.45</td><td>4.4477</td><td>82.15</td><td>82.14</td></tr>
<tr><td>7</td><td>8.5</td><td>8.4952</td><td>93.40</td><td>93.42</td></tr>
<tr><td>8</td><td>6.18</td><td>6.1821</td><td>93.10</td><td>93.12</td></tr>
<tr><td>9</td><td>6.28</td><td>6.2832</td><td>76.45</td><td>76.43</td></tr>
<tr><td>10</td><td>7.36</td><td>7.3623</td><td>77.35</td><td>77.33</td></tr>
<tr><td>11</td><td>6.8</td><td>6.8025</td><td>69.50</td><td>69.49</td></tr>
<tr><td>12</td><td>9.55</td><td>9.5540</td><td>65.60</td><td>65.59</td></tr>
<tr><td>13</td><td>8.1</td><td>8.0982</td><td>62.60</td><td>62.58</td></tr>
<tr><td>14</td><td>6.76</td><td>6.7555</td><td>101.00</td><td>100.98</td></tr>
<tr><td>15</td><td>7.43</td><td>7.4321</td><td>75.15</td><td>75.15</td></tr>
<tr><td>16</td><td>7.2</td><td>7.2007</td><td>75.90</td><td>75.90</td></tr>
<tr><td>17</td><td>9.64</td><td>9.6376</td><td>67.35</td><td>67.35</td></tr>
<tr><td>18</td><td>6.07</td><td>6.0692</td><td>88.65</td><td>88.66</td></tr>
<tr><td>19</td><td>7.16</td><td>7.1574</td><td>63.55</td><td>63.55</td></tr>
<tr><td>20</td><td>4.71</td><td>4.7064</td><td>78.25</td><td>78.27</td></tr>
<tr><td>21</td><td><i>2.33</i></td><td><i>1.1387</i></td><td>71.10</td><td>71.10</td></tr>
<tr><td>22</td><td>7.87</td><td>7.8726</td><td>84.55</td><td>84.56</td></tr>
<tr><td>23</td><td>8.32</td><td>8.3153</td><td>75.15</td><td>75.14</td></tr>
<tr><td>24</td><td>4.94</td><td>4.9415</td><td>68.10</td><td>68.10</td></tr>
<tr><td>25</td><td><i>5.22</i></td><td><i>11.2665</i></td><td>80.20</td><td>80.20</td></tr>
<tr><td>26</td><td>3.45</td><td>3.4458</td><td>85.00</td><td>85.00</td></tr>
<tr><td>27</td><td>6.6</td><td>6.5961</td><td>81.20</td><td>81.20</td></tr>
<tr><td>28</td><td>6.11</td><td>6.1069</td><td>83.70</td><td>83.68</td></tr>
<tr><td>29</td><td>9.72</td><td>9.7188</td><td>73.85</td><td>73.84</td></tr>
<tr><td>30</td><td>9.59</td><td>9.5857</td><td>76.70</td><td>76.69</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The paper's summary statistics come from the whole sheet.** Manual 7.073 ± 2.015 and automatic 1.291 ± 0.160 min (paper: 7.07 ± 2.01 and 1.29 ± 0.16). The paired t-test gives t = −15.547 (paper: −15.54); an independent-samples t-test gives −15.670. The generated manual draws alone would have mean 7.43 and SD 2.31, so the published summary does include the three cells that differ from the draws.
2. **Resolution of the automatic column.** 30 of 30 values × 60 are multiples of 0.05 s. If those were free two-decimal seconds, about one in five would be (1.1e-21 for all 30).
3. **The three set-aside manual cells coincide with the only draws beyond ±2 SD.** Cases 4, 21 and 25 have draws 11.21 (z = +2.24), 1.14 (z = −2.55) and 11.27 (z = +2.27); the published values are 5.33, 2.33 and 5.22. The 27 matching draws all have |z| ≤ 1.87, and none of the 30 automatic draws exceeds |z| = 1.98.
4. **The other sheets are consistent with the paper's text.** Dice: n = 405, mean 0.842, SD 0.149 (paper: 0.842 ± 0.149). Clinical data age: 57.19 ± 13.02 (training, n = 324) and 59.80 ± 11.31 (test, n = 81), equal to Table 1.

## Not explained

- **Manual cases 4, 21 and 25** (5.33, 2.33, 5.22 min). They differ from the draws at those positions and equal no draw in positions 0–59 at 0.01 min. Positions 30–59 are used by the automatic column. A neutral possibility is that these three values were changed after drawing (observation 3); this is not shown.
- **Two radiologists.** The Methods describe two radiologists timing each tumour, but the sheet has one manual column. How that column relates to the two raters is not stated.
- **Automatic times.** Nothing in the paper explains a 0.05 s resolution in the automatic times or why they are stored as seconds divided by 60.
- **Other columns.** The Dice column (405 values) and the `R(mm)` column of "Clinical data" (405 values) gave no generator hit in the saved screens (`screen/out_dice`, `screen/out_R_mm`; CPU screen, main index). The other "Clinical data" columns were not screened.

## Open checks

- Supplemental Information 2 ("Code for segmentation and modeling") was not examined: it may show how the timing numbers were produced.
- The categorical and integer columns of "Clinical data" (and the VBA and Analysis ToolPak indexes) were not screened.
- No earlier version (preprint, thesis) of this work was looked for beyond the article itself.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Generator: legacy NumPy `RandomState(0)` (Mersenne Twister), `normal` draws in the "even" alignment (the polar method consumes the stream in pairs; 30 draws are 15 pairs, so the second call continues exactly where the first stopped, with no cached value in between).
- The screen's own report for the manual column was positions 4–23 with 19 values (case 21 was left out by its fit). Extending the same stream to positions 0–29 gives 27 of 30; the automatic column was found by screening it separately (`screen/out_auto_seconds`, 8 of 30 values at first, the full 30 by `replay.py`).
- `screen/` holds the CSVs and `rngdetect screen` outputs for the columns screened here (CPU, no GPU).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-14-21022-s004.xlsx [Time comparison], column 'Manual segmentation(min)' | `np.random.seed(0)`, then `np.random.normal(6.5, 2.1, 24)` | — | 4–23 | 19 of 19 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PeerJ-2026-PMC13034870-10.7717--peerj.21022-segmentation-times.csv` | the "Time comparison" sheet, transcribed |
| `replay.py` | regenerates the 60 cells with NumPy and compares them; writes `compare.csv` |
| `compare.csv` | published, generated and diff for each cell |
| `checks.py` | summary statistics, rounding patterns, other sheets vs the paper |
| `screen/` | CSVs and saved `rngdetect screen` output |
| `requirements.txt`, `.gitignore` | dependencies; `sources/` (a local copy of the spreadsheet) is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This study has received funding from the University Natural Science Research Project of Anhui Province (2024AH050796) and the Research Fund of the Anhui Institute of Translational Medicine (2021zhyx-C45). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
