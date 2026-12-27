# Data — Multi-Objective ICU Triage Optimization

| Field | Value |
|---|---|
| Source | PhysioNet MIMIC-IV clinical database demo (open access) |
| Stays in file / built | 140 / 134 (6 too short) |
| Patients | 97 |
| Grid step | 0.5 h |
| Gap rule | last charted value held; no later value used |
| Licence | PhysioNet open-access demo; no credentialing required |
| Run recorded | 2026-12-27T16:55:24+00:00 |
| File hashes | `provenance` in `results/latest-real.json` |

## Rules for this folder

1. **Never commit raw licensed or patient data.** Commit manifests, checksums,
   and the code that reproduces the pull.
2. **Never ship simulated or sample data under a real number.** If a sample set
   exists so a page renders before a live pull, quarantine it in
   `data/sample/` and label it in the README. Simulated data underneath a real
   number is the sharpest RFE risk in this portfolio.
3. **Record the run.** Every reported scale figure needs a dated run log in
   `results/`.

## Reproduction

```bash
python -m data.fetch
```
