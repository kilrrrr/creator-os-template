"""Validate the public examples and local Markdown links."""
import re
from pathlib import Path
from demo import ROOT, PROFILE, read, score, shortlist

roles = {p.stem for p in (ROOT / "agents").glob("*.md")} - {"README"}
assert len(roles) == 12 and "maestro" in roles
assert PROFILE["account"] is None and PROFILE["account_id"] is None
assert PROFILE["max_proactive_messages_per_day"] == 1
assert not any(v for k, v in PROFILE.items() if k.startswith("auto_"))
assert sum(PROFILE["weights"].values()) == 100
for directory in (ROOT, ROOT / "agents", ROOT / "docs", ROOT / "examples"):
    for path in directory.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', text):
            link = "".join(target).split("#")[0]
            if link and "://" not in link:
                assert (path.parent / link).is_file(), (path, link)

report = read("examples/report.json")
index = read("examples/brief-index.json")
assert report["agent_id"] in roles and index["demo"] is True
assert not index["external_actions_allowed"] and index["delivery_state"] == "draft"
rows = shortlist(report)
assert [(round(v, 1), c) for v, c, item in rows] == [(88.0, 75), (70.7, 75)]
for key, (_, _, item) in zip("AB", rows):
    assert index["choices"][key]["source_ids"] == [item["item_id"]]
    assert index["choices"][key]["minutes"] == item["owner_minutes"]
assert not shortlist(dict(report, status="failed"))
assert not shortlist(dict(report, demo=False))
assert not shortlist(dict(report, items=report["items"][1:]))
assert len(shortlist(dict(report, items=report["items"] * 2))) == 2
assert score([None, 5, 5, 5, 5, 5])[0] is None
assert score([5, 5, 5, None, None, None]) == (100, 70)
print("OK | 12 roles, references, privacy defaults, scoring, choice mapping")
