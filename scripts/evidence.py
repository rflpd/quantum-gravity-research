"""Prepare one report locally or group public evidence on a single GitHub issue.

No posting, voting, link fetching, execution of submitted code or AI calls.
"""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
from urllib.request import Request, urlopen

REPO = "rflpd/quantum-gravity-research"
MARK = "einstein-v1"
OUTCOMES = ("counterexample", "failed-replay", "supports", "inconclusive")
RANK = ("disagreement", "counterexample", "failed-replay", "unresolved", "sample")
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")
SHA = re.compile(r"[0-9a-f]{40}")
ARTIFACT = re.compile(r"https://github\.com/[\w.-]+/[\w.-]+/(?:commit/[0-9a-f]{40}|"
                      r"blob/[0-9a-f]{40}/[\w./%+-]+)", re.ASCII)


def report(base, case, method, outcome, evidence):
    if not SHA.fullmatch(base):
        raise ValueError("Use the full lowercase 40-character starting commit.")
    if not all(SLUG.fullmatch(x) for x in (case, method)):
        raise ValueError("Case and method use short lowercase names with digits or hyphens.")
    if outcome not in OUTCOMES:
        raise ValueError("Choose one of " + ", ".join(OUTCOMES))
    if not ARTIFACT.fullmatch(evidence) or len(evidence) > 1024 or "/../" in evidence:
        raise ValueError("Link a public GitHub commit or a file pinned to a full commit.")
    return " ".join((MARK, base, case, method, outcome, evidence))


def comments(issue):
    page = 1
    while True:
        url = (f"https://api.github.com/repos/{REPO}/issues/{issue}/comments"
               f"?per_page=100&page={page}")
        request = Request(url, headers={"User-Agent": "Project-Einstein-evidence"})
        with urlopen(request, timeout=20) as response:
            rows = json.load(response)
        if not isinstance(rows, list):
            raise ValueError("Expected a GitHub comment list.")
        yield from rows
        if len(rows) < 100:
            break
        page += 1


def saved(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        raise ValueError("Use a JSON array of comments or pages.")
    for item in rows:
        if isinstance(item, list):
            yield from item
        else:
            yield item


def priority(outcomes):
    if "supports" in outcomes and outcomes & {"counterexample", "failed-replay"}:
        return "disagreement"
    if "counterexample" in outcomes:
        return "counterexample"
    if "failed-replay" in outcomes:
        return "failed-replay"
    return "unresolved" if "inconclusive" in outcomes else "sample"


def triage(issue, rows):
    """Group by revision and case. Preserve every distinct artifact and source."""
    groups = defaultdict(lambda: defaultdict(set))
    invalid, seen = set(), set()
    for item in rows:
        cid = item["id"]
        if type(cid) is not int or cid < 1 or not isinstance(item["body"], str):
            raise ValueError("Invalid GitHub comment.")
        if cid in seen:
            continue
        seen.add(cid)
        # Only read consecutive report lines from the start of a comment.
        # Prose, quoted reports and fenced code cannot register claims.
        lines = iter(item["body"].strip().splitlines())
        for line in lines:
            fields = line.split()
            if not fields or fields[0] != MARK:
                break
            if len(fields) != 6:
                invalid.add(cid)
                continue
            _, base, case, method, outcome, link = fields
            try:
                report(base, case, method, outcome, link)
            except ValueError:
                invalid.add(cid)
                continue
            groups[base, case][outcome, method, link].add(cid)
    result = []
    for (base, case), records in groups.items():
        routes = {k[0] for k in records}
        evidence = [{"outcome": o, "method": m, "artifact": a, "comments": sorted(ids)}
                    for (o, m, a), ids in sorted(records.items())]
        result.append({"base": base, "case": case, "priority": priority(routes),
                       "evidence": evidence})
    result.sort(key=lambda g: (RANK.index(g["priority"]), g["base"], g["case"]))
    return {"issue": f"https://github.com/{REPO}/issues/{issue}",
            "manual_check": sorted(invalid), "groups": result}


def display(data):
    print(data["issue"])
    for group in data["groups"]:
        print(group["priority"], group["case"], group["base"])
        # Bound the text preview. Keep full provenance in JSON.
        for outcome in OUTCOMES:
            sample = next((e for e in group["evidence"] if e["outcome"] == outcome), None)
            if sample:
                print(" ", outcome, sample["method"],
                      data["issue"] + "#issuecomment-" + str(sample["comments"][0]))
    if data["manual_check"]:
        print("Malformed reports need manual review. See --json for comment IDs.")
    print("Preview only. Inspect all opposing evidence in --json. No votes were cast.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    make = commands.add_parser("report", help="Print one line for a human to inspect and share")
    for name in ("base", "case", "method"):
        make.add_argument(name)
    make.add_argument("outcome", choices=OUTCOMES)
    make.add_argument("evidence")
    read = commands.add_parser("triage", help="Read comments or use a saved snapshot")
    read.add_argument("issue", type=int)
    read.add_argument("--file", type=Path)
    read.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.action == "report":
        print(report(args.base, args.case, args.method, args.outcome, args.evidence))
        return
    if args.issue <= 0:
        parser.error("Use a positive issue number.")
    data = triage(args.issue, saved(args.file) if args.file else comments(args.issue))
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        display(data)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Could not process evidence ({exc}). Check the input or use a saved snapshot.")
