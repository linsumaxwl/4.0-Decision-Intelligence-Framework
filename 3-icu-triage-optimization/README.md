# ICU Triage Optimization

> Pareto frontiers over alert thresholds and review-capacity triage — the join between the healthcare models and the operations-research framing, demonstrated rather than asserted.

**Repository:** `4.0-Decision-Intelligence-Framework` &middot; **Pillar:** Healthcare Safety

## Status

Working code, **27 passing tests**, and measured runs on real ICU charting from the
**PhysioNet MIMIC-IV open-access demo**: 134 ICU stays from 97 patients. It compares a
risk model with a single-threshold alarm at matched sensitivity.

**The finding.** Over 20 patient-level splits, at a target sensitivity of 80%, the model
gives **16.8%** fewer false alerts than the single-threshold alarm on average (range
1.0% to 28.6%; fewer in 20 of 20). The advantage shrinks as the target rises: 9.2% at
95% sensitivity, and not in every split. On average 51 of the 60 baseline operating
points are beaten outright by the model (29 to 60).

**Limits.** 97 patients from one institution. The shape of the frontier demonstrates the
method; its position is not an estimate of clinical performance, and no clinical
conclusion follows.

## Correction, 27 December 2026 (version 1.1.0)

The figures published in version 1.0.0 had two errors. The split was grouped by ICU
stay, so a readmitted patient could be on both sides; it is now grouped by patient
(134 stays, 97 patients). Gaps in charting were filled with later readings; they now
hold the last value already charted. The earlier figures (18.59% fewer false alerts at
80% sensitivity, 52 of 60 baseline points dominated) are withdrawn. The direction of the
result holds.

Last reportable run: `2026-12-27T16:55:29+00:00`

## Quick start

```bash
pip install -r requirements.txt
python -m pytest tests/ -q     # 27 tests
python -m data.fetch           # downloads the public source data
python -m src.seed_sweep       # 20 splits -> results/seed-sweep.json
python -m src.demo --real      # the measured run -> results/latest-real.json
python -m src.demo             # demo on synthetic data -> results/latest.json
```

## Layout

```
data/
  |-- README.md
  |-- __init__.py
  |-- datakit.py
  |-- fetch.py
  |-- load.py
  |-- manifests/
  |-- mimicvitals.py
  |-- physionet.py
  |-- sample/
docs/
  |-- DATA.md
  |-- METHOD.md
README.md
requirements.txt
results/
  |-- README.md
  |-- latest-real.json
  |-- latest.json
  |-- seed-sweep.json
src/
  |-- __init__.py
  |-- demo.py
  |-- frontier.py
  |-- seed_sweep.py
  |-- site.py
  |-- sitekit.py
  |-- triage.py
tests/
  |-- test_data_layer.py
  |-- test_seed_sweep.py
  |-- test_triage.py
website/
  |-- README.md
  |-- index.html
  |-- results.json
  |-- vercel.json
```

- `src/` &mdash; the implementation.
- `tests/` &mdash; pytest suite. These guard behaviour, not just imports.
- `results/seed-sweep.json` &mdash; the 20-split averages and ranges quoted on this page.
- `results/latest-real.json` &mdash; one split in full detail, on the same data.
- `results/latest.json` &mdash; the demo run on synthetic or authored data, for tests.
- `website/` &mdash; a self-contained static site, deployable to Vercel by copying the
  folder into its own repository. See `website/README.md`.

## The website

`website/` has no build step. To deploy it independently:

```bash
cp -r website/ ../my-3-icu-triage-optimization-site && cd ../my-3-icu-triage-optimization-site
git init && git add -A && git commit -m "site"
vercel deploy --prod
```

The page is regenerated from `results.json` by every `src.demo` run (the committed page
uses the `--real` run), so the
figures on the site and the figures the code produces cannot drift apart. Do not edit
numbers on the page by hand.

## Honesty note

Every figure quoted on this page comes from `results/seed-sweep.json`, a dated run
on real public data, and is explained in [`results/README.md`](results/README.md).
`results/latest.json` holds the demo run on synthetic or authored data; it is for
tests and is not a measured result. What the project does not establish is listed
under **Limits** above.
