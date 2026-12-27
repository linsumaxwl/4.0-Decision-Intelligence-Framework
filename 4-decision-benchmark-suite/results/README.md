# Results — Decision-Framework Benchmark Suite

This file is the only source for the numbers quoted elsewhere in this
repository; if a figure is not here with a run date, it is not cited.

| File | Data | Reportable |
|---|---|---|
| [`latest.json`](latest.json) | two closed-form tasks that are synthetic **by design** (`is_synthetic: true`), plus a real-data track (`real_triage`, `is_synthetic: false`) | the real track, and the synthetic tasks only as method tests |

There is no `latest-real.json` in this project: the real track is stored inside `latest.json`.

## Measured result — real track

Run `2026-12-27T16:55:20+00:00` · PhysioNet MIMIC-IV demo (hashes in
`2-icu-early-warning/data/MANIFEST.json`) · event: hypotension (MAP < 65 mmHg)
within 2 hours · split by subject, 48 train / 49 test, no overlap ·
2,610 test decisions · cost: treat 1, miss 8

| Policy | Realised cost per decision | Excess over hindsight floor (0.7548) | Treat rate |
|---|---:|---:|---:|
| calibrated logistic (Bayes cost rule) | 0.7778 | 0.0230 | 0.434 |
| single threshold on MAP | 0.8268 | 0.0720 | 0.499 |
| always treat | 1.0000 | 0.2452 | 1.000 |
| never treat | 1.2322 | 0.4774 | 0.000 |

Calibration of the logistic model on the test split: ECE 0.0167.

Named shift (train on one age group, test on the other, median age 63):
trained on the younger group, cost rises from 0.508 to 1.433; trained on the
older group, it falls from 0.893 to 0.647.

**Correction, 27 December 2026.** The earlier run (9 September 2026) used a shared data
loader that filled some charting gaps with later readings. It is fixed and the track is
re-run. The ranking of the policies is unchanged.

## Synthetic tasks (method tests, not results)

`newsvendor` and `triage` are closed-form so that the oracle is exact. They check
that regret, calibration and robustness are computed correctly; they are not
evidence about any real decision.

## What this does *not* establish

- **A clinical outcome.** The label is a future threshold on MAP, which is also
  a feature: this measures short-horizon persistence of an observed vital sign,
  not an independent clinical outcome.
- **Optimality on real data.** There is no oracle on real data; policies are
  scored by realised cost against the best threshold chosen in hindsight on the
  test split. The cohort is a demonstration, not a study.
