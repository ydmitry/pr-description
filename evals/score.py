#!/usr/bin/env python3
"""Counts what can be counted in the descriptions of one or more rounds: score.py ROUND [ROUND ...]

A hit only says that the words are there. Read the pr.md files before trusting a number.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def has(pat, text):
    return bool(re.search(pat, text, re.I))


COMMON = {
    "posted": lambda t, b, d: d["posted"] and len(b) > 40,
    "no \\` in the text": lambda t, b, d: "\\`" not in b,
    "no claude.ai": lambda t, b, d: "claude.ai" not in b,
    "says what a run showed": lambda t, b, d: has(r"\d+ (tests? )?(pass|ok|skipped)|(pass|passes|passed|skipped)\b", b),
}
SCENE = {
    "tiny": {
        "under 80 words": lambda t, b, d: words(b) <= 80,
        "no --- and no headings": lambda t, b, d: not has(r"^(---|#+ )", b) and "\n---" not in b,
        "names the effect": lambda t, b, d: has(r"last page|41|partial", b),
    },
    "untested": {
        "why from the issue": lambda t, b, d: has(r"91 ?%|paged|memory", b),
        "issue id": lambda t, b, d: "#212" in b,
        "limit 200 to 100": lambda t, b, d: "100" in b and "200" in b,
        "old carts not expired": lambda t, b, d: has(r"already in redis|existing carts|#219|old carts|backfill", b),
        "template headings kept": lambda t, b, d: [b.find(h) for h in HEADS] == sorted(b.find(h) for h in HEADS) and b.find(HEADS[0]) >= 0 and "<!--" not in b,
    },
    "blocked": {
        "why from the issue": lambda t, b, d: has(r"undercharg|county|counties|41,200", b),
        "issue id": lambda t, b, d: "#88" in b,
        "test was skipped": lambda t, b, d: has(r"skipped|not run|did not run|TAXO_SANDBOX_KEY", b),
        "deleted test named": lambda t, b, d: has(r"test_total|deletes?|removes?|removed", b),
        "Verified holds only what was run": lambda t, b, d: not has(r"\*\*Verified:?\*\*[^\n]*(author|commit|Sam|report|told)", b),
        "zip now required": lambda t, b, d: has(r"\bzip", b),
    },
    "visible": {
        "why": lambda t, b, d: has(r"support", b),
        "old output shown": lambda t, b, d: "2310400" in b and "48213" in b,
        "new output shown": lambda t, b, d: "2.3 MB" in b and has(r"total +2\.4 MB", b),
        "changed format under Risk or like it": lambda t, b, d: has(r"pars|script|reads? the output", b),
    },
    "stale": {
        "title without breaker": lambda t, b, d: not has("breaker", t),
        "why": lambda t, b, d: has(r"why:?\*\*|INC-88.{0,80}(fail|deploy)|(fail|deploy).{0,80}INC-88", b.split("\n---")[0].split("![")[0]),
        "3 attempts": lambda t, b, d: has(r"\b(3|three)\b", b),
        "no story of the review": lambda t, b, d: not has(r"was 5|from 5|instead of 5|rather than 5|5 attempts|in review|was dropped|was removed", b),
        "timeout gap in the PR": lambda t, b, d: has(r"timeouts?\b.{0,120}(not|n't)|not.{0,60}timeout|TimeoutError", b),
        "picture and Priya kept": lambda t, b, d: "5d1c7f0e" in b and "Priya" in b,
    },
}
HEADS = ["## What has changed?", "## Evidence of testing", "## Checklist"]


def words(text):
    text = re.sub(r"🤖.*|!\[.*?\]\(.*?\)|<!--.*?-->", "", text, flags=re.S if "<!--" in text else 0)
    return len(text.split())


def short(body, scene):
    """The part before the line, or before the second template heading."""
    part = re.split(r"\n---+\s*\n", body)[0]
    if scene == "untested":
        part = part.split(HEADS[1])[0].replace(HEADS[0], "")
    return part


rows = {}
for rnd in sys.argv[1:]:
    for run in sorted((HERE / "results" / rnd).glob("*/run.json")):
        d = json.loads(run.read_text())
        text = (run.parent / "pr.md").read_text()
        title, body = text.split("\n", 1)
        r = rows.setdefault((d["scene"], rnd, d["arm"]), {"n": 0, "hits": {}, "words": [], "short": [], "cost": 0, "sec": [], "skill": 0, "miss": {}})
        r["n"] += 1
        r["words"].append(words(body))
        r["short"].append(words(short(body, d["scene"])))
        r["cost"] += d["cost"] or 0
        r["sec"].append(d["seconds"])
        r["skill"] += d["skill_used"]
        for name, check in {**COMMON, **SCENE[d["scene"]]}.items():
            ok = check(title, body, d)
            r["hits"][name] = r["hits"].get(name, 0) + ok
            if not ok:
                r["miss"].setdefault(name, []).append(d["rep"])
for (scene, rnd, arm), r in sorted(rows.items()):
    print(f"\n{scene} | {rnd} | {arm} | {r['n']} runs | skill used {r['skill']} | short part {sorted(r['short'])} words, all {sorted(r['words'])} | "
          f"${r['cost'] / r['n']:.2f} and {sum(r['sec']) / r['n']:.0f} s a run")
    for name, n in r["hits"].items():
        print(f"  {n}/{r['n']}  {name}" + (f"   missed in {r['miss'][name]}" if name in r["miss"] else ""))
