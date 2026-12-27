"""Repeat the frontier comparison over 20 patient-level splits.

`results/latest-real.json` draws one frontier from one split. This repeats it for
seeds 0-19 and writes the mean and range to `results/seed-sweep.json`.

    python -m data.fetch
    python -m src.seed_sweep      # needs the 2.0 repository beside this one
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone

import numpy as np

from .demo import ROOT, _frontier_results, _load_icu

SEEDS = tuple(range(20))
LEVELS = ("0.70", "0.80", "0.90", "0.95")


def _spread(v) -> dict:
    v = np.asarray(v, float)
    return {"mean": round(float(v.mean()), 3), "min": round(float(v.min()), 3),
            "max": round(float(v.max()), 3)}


def summarise(rows) -> dict:
    return {
        "false_alert_reduction_pct": {
            q: {**_spread([r["reduction_pct"][q] for r in rows]),
                "splits_with_fewer": int(sum(r["reduction_pct"][q] > 0 for r in rows))}
            for q in LEVELS},
        "baseline_points_dominated": _spread([r["baseline_points_dominated"] for r in rows]),
        "model_points_dominated": _spread([r["model_points_dominated"] for r in rows]),
    }


def run() -> dict:
    sys.path.insert(0, str(ROOT))
    from data.load import load_patients

    m = _load_icu()
    patients, prov = load_patients(m["cohort"], root=ROOT / "data")
    X, y, groups, _ = m["dataset"].build(patients, event="hypotension", horizon_h=4.0)
    key = m["dataset"].FEATURE_NAMES.index("map_mmhg")
    rows = []
    for seed in SEEDS:
        tr, te = m["dataset"].split_by_patient(groups, test_frac=0.3, seed=seed)
        p = m["models"].boosted().fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]
        r = _frontier_results(y[te], p, -X[te][:, key], "")
        rows.append({
            "seed": seed, "n_test_rows": int(te.sum()),
            "reduction_pct": {q: r["governance"][q]["false_alert_reduction_pct"] for q in LEVELS},
            "baseline_points_dominated": r["pooled"]["baseline_points_dominated"],
            "model_points_dominated": r["pooled"]["model_points_dominated"]})
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "is_synthetic": False,
        "data_source": "PhysioNet MIMIC-IV clinical database demo (open access)",
        "n_patients": prov["n_patients_built"], "n_stays": prov["n_stays_built"],
        "seeds": list(SEEDS),
        "note": "The splits reuse the same patients, so the range shows how much "
                "the split matters. It is not a confidence interval.",
        "summary": summarise(rows), "splits": rows,
    }
    (ROOT / "results" / "seed-sweep.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf8")
    return out


if __name__ == "__main__":
    print(json.dumps(run()["summary"], indent=2))
