# Method — Multi-Objective ICU Triage Optimization

## Problem

Choose an alert threshold for a hypotension warning (MAP < 65 mmHg within 4 hours) when
missed events and false alerts are both costly and no exchange rate between them is given.

## Method

1. A gradient-boosted risk model from `2.0-Healthcare-Ai-Systems/2-icu-early-warning`
   scores each half-hour of ICU charting. Features use only values charted up to that time.
2. 60 thresholds are swept for the model and 60 for the baseline. Each gives a
   sensitivity and a count of false alerts per 100 observations.
3. The settings are pooled. A setting is dominated when another is at least as good on
   both measures and better on one.
4. For a required sensitivity, the setting with the fewest false alerts that meets it is
   chosen for each system, and the two are compared.
5. For triage, a fixed number of review slots is filled by risk or by expected benefit.
   **The benefit values are simulated**, so that part shows the mechanism only.

## Baseline

A single threshold on current mean arterial pressure.

## Evaluation protocol

Patients are split 70/30 by `subject_id`; no patient is on both sides. The comparison is
repeated over 20 splits (seeds 0 to 19) and reported as a mean and range.

## Limitations

- 97 patients from one institution, with no external validation.
- Repeated observations from one patient are correlated, and the 20 splits reuse the
  same patients. The range is not a confidence interval.
- Alert burden is counted per observation, not by clustering or time of day.

## Reproduction

```bash
# needs 2.0-Healthcare-Ai-Systems cloned beside this repository
pip install -r requirements.txt
python -m pytest tests/ -q
python -m data.fetch
python -m src.seed_sweep       # 20 splits -> results/seed-sweep.json
python -m src.demo --real      # the measured run -> results/latest-real.json
```
