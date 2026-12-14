#!/usr/bin/env python3
"""Weighted 1-5 scoring plus "what would change the winner" rows.

Usage: python3 score.py scores.json

scores.json:
{
  "options": ["A1 Staff pick", "A2 System picks", "A3 ID + DOB", "A4 Member search"],
  "criteria": [
    {"key": "cf", "name": "Client friendly", "weight": 25, "scores": [3, 5, 3, 3]},
    {"key": "eb", "name": "Easy to build",   "weight": 25, "scores": [3, 5, 4, 3]}
  ],
  "scenarios": [
    {"label": "Build speed first", "weights": {"eb": 40, "cf": 15}},
    {"label": "A2 data unreliable", "scores": {"rp": {"1": 1}}}
  ]
}

A scenario's "weights" replaces only the named weights. Its "scores" maps a
criterion key to {option index: new score}. Weights must sum to 100.
Prints one JSON object: base totals and each scenario's totals and leader.
"""
import json
import sys

TIE = 1.0


def totals(criteria, weights, scores):
    n = len(criteria[0]["scores"])
    return [round(sum(weights[c["key"]] * scores[c["key"]][i] for c in criteria) / 5, 1) for i in range(n)]


def leader(options, t):
    order = sorted(range(len(t)), key=lambda i: -t[i])
    first, second = order[0], order[1]
    if t[first] - t[second] <= TIE:
        return f"{options[first]} and {options[second]} (tied)"
    return options[first]


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    options, criteria = spec["options"], spec["criteria"]
    problems = []
    for c in criteria:
        if len(c["scores"]) != len(options):
            problems.append(f"{c['key']}: {len(c['scores'])} scores for {len(options)} options")
        if any(s not in (1, 2, 3, 4, 5) for s in c["scores"]):
            problems.append(f"{c['key']}: scores must be whole numbers 1 to 5")
    if problems:
        sys.exit("\n".join(problems))

    base_w = {c["key"]: c["weight"] for c in criteria}
    base_s = {c["key"]: list(c["scores"]) for c in criteria}
    if sum(base_w.values()) != 100:
        sys.exit(f"base weights sum to {sum(base_w.values())}, not 100")

    base = totals(criteria, base_w, base_s)
    out = {"base": {"totals": base, "leader": leader(options, base)}, "scenarios": []}
    for sc in spec.get("scenarios", []):
        w = {**base_w, **sc.get("weights", {})}
        if sum(w.values()) != 100:
            sys.exit(f"scenario {sc['label']!r}: weights sum to {sum(w.values())}, not 100")
        s = {k: list(v) for k, v in base_s.items()}
        for key, changes in sc.get("scores", {}).items():
            for idx, val in changes.items():
                s[key][int(idx)] = val
        t = totals(criteria, w, s)
        out["scenarios"].append({"label": sc["label"], "totals": t, "leader": leader(options, t)})
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
