# Results — ICU Triage Optimization

This file is the only source for the numbers quoted elsewhere in this
repository; if a figure is not here with a run date, it is not cited.

| File | Data | Reportable |
|---|---|---|
| [`seed-sweep.json`](seed-sweep.json) | PhysioNet MIMIC-IV clinical database demo, open access, 20 splits | **yes — quote this** |
| [`latest-real.json`](latest-real.json) | the same data, one split (seed 3; file hashes and retrieval times in `data/MANIFEST.json`) | yes, but not alone |
| [`latest.json`](latest.json) | labelled synthetic data, for tests | no |

## Measured result — 20 patient-level splits

Run `2026-12-27T16:55:29+00:00` · 97 patients · 134 ICU stays (140 in file, 6 too short) ·
event: hypotension (MAP < 65 mmHg) within 4 hours

| Target sensitivity | Mean reduction in false alerts | Range | Splits with fewer |
|---|---:|---:|---:|
| 0.70 | 18.3% | 4.4% to 28.1% | 20 of 20 |
| 0.80 | 16.8% | 1.0% to 28.6% | 20 of 20 |
| 0.90 | 11.8% | −1.7% to 22.4% | 19 of 20 |
| 0.95 | 9.2% | −5.8% to 17.9% | 18 of 20 |

Baseline operating points beaten outright by a model point: 51.4 of 60 on average
(29 to 60). Model points beaten by a baseline point: 2.0 of 60 (0 to 10).
The splits reuse the same patients, so the range is not a confidence interval.

## One split in detail (seed 3)

Run `2026-12-27T16:55:24+00:00` · 6,069 test observations, event rate 0.255

**False alerts at matched sensitivity (per 100 observations)**

| Target sensitivity | Model | Baseline | Reduction |
|---|---:|---:|---:|
| 0.70 | 22.49 | 27.55 | 18.36% |
| 0.80 | 30.29 | 37.95 | 20.19% |
| 0.90 | 42.92 | 50.82 | 15.53% |
| 0.95 | 58.63 | 65.12 | 9.97% |

Pooled frontier: 60 of the 60 baseline points are dominated by a model point;
0 of the 60 model points are dominated. Hypervolume 81.83 (model) vs 78.26 (baseline).

## Correction, 27 December 2026 (version 1.1.0)

The figures published in version 1.0.0 had two errors. The split was grouped by ICU
stay, so a readmitted patient could be on both sides; it is now grouped by patient
(134 stays, 97 patients). Gaps in charting were filled with later readings; they now
hold the last value already charted. The earlier figures (18.59% fewer false alerts at
80% sensitivity, 52 of 60 baseline points dominated) are withdrawn. The direction of the
result holds.

## What this does *not* establish

- **Achievable clinical performance.** `cohort_is_a_demonstration_not_a_study`
  is `true`. The frontier is drawn from a model trained on 68 patients:
  its shape demonstrates the method, its position is not an estimate of what a
  deployed system would achieve.
- **Comparability with other projects.** `2.0-Healthcare-Ai-Systems/2-icu-early-warning`
  uses the same cohort and event but reports a calibrated model and a different
  threshold rule, so its percentages are not interchangeable with these.
