"""The published averages must follow from the splits listed beside them."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.seed_sweep import summarise


def test_summary_matches_the_recorded_splits():
    d = json.loads((ROOT / "results" / "seed-sweep.json").read_text(encoding="utf8"))
    assert [r["seed"] for r in d["splits"]] == d["seeds"]
    assert summarise(d["splits"]) == d["summary"]
