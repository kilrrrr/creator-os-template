"""Offline ranking example. No accounts, external calls or delivery."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


PROFILE = read("config/profile.example.json")
# Fit, originality, feasibility, timing, history, lasting value.
# A has direct visual evidence planned and a reusable comparison.
# B is faster but narrower. Neither has timing or past performance data.
RATINGS = {
    "demo-rl-01": [5, 4, 4, None, None, 5],
    "demo-rl-02": [4, 2, 5, None, None, 3],
}


def score(values):
    names = ("fit", "originality", "feasibility", "timing", "history", "lasting")
    if len(values) != len(names) or any(
        v is not None and (type(v) not in (int, float) or not 0 <= v <= 5)
        for v in values
    ):
        raise ValueError("Expected six ratings in [0,5] or null")
    known = [(v, PROFILE["weights"][k]) for k, v in zip(names, values) if v is not None]
    weight = sum(w for v, w in known)
    if None in values[:3] or weight < PROFILE["min_coverage"]:
        return None, weight
    return 20 * sum(v * w for v, w in known) / weight, weight


def shortlist(report):
    if report.get("demo") is not True or report["status"] != "ok":
        return []
    candidates = {}
    for item in report["items"]:
        key = item["item_id"]
        if key not in RATINGS or item["kind"] != "experiment" or not item.get("source_ref"):
            continue
        value, coverage = score(RATINGS[key])
        if value is not None and value >= PROFILE["backup"]:
            candidates[key] = (value, coverage, item)
    rows = sorted(candidates.values(), key=lambda r: (-r[0], r[2]["owner_minutes"]))
    if not rows or rows[0][0] < PROFILE["main"]:
        return []
    return rows[:2]


def main():
    report = read("examples/report.json")
    index = read("examples/brief-index.json")
    print("DEMO |", report["brief_date"], "| No live data or delivery")
    choices = shortlist(report)
    for letter, (value, coverage, item) in zip("AB", choices):
        print(f"\n{letter} | {item['owner_minutes']} min | {value:.1f}/100 | {coverage}% coverage")
        print(item["title"], item["claim"], item["next_action"], sep="\n")
    print("\nMissing inputs:", ", ".join(index["missing_inputs"]))
    print(["Skip", "A / skip", "A / B / A+B / skip"][len(choices)], "| Preparation only")


if __name__ == "__main__":
    main()
