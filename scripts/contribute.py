"""Offline briefs and notes. Only the queue command contacts GitHub."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BRIEFS = ROOT / "docs" / "challenges"
FIELDS = (
    "Question and assumptions",
    "What I tried",
    "First verdict and evidence",
    "How to reproduce or challenge it",
    "Prior exposure, assistance and credit",
    "What changes next",
)


REPO = "rflpd/quantum-gravity-research"


def public_page(page):
    """Read only public metadata. Never request secrets or login details."""
    from urllib.request import Request, urlopen
    url = f"https://api.github.com/repos/{REPO}/issues?state=open&sort=created&direction=asc&per_page=100&page={page}"
    req = Request(url, headers={"User-Agent": "Project-Einstein-contributor"})
    with urlopen(req, timeout=15) as response:
        return json.load(response)


def queue(challenge=None, fetch=public_page):
    """GitHub's issues endpoint includes pull requests. Titles are untrusted."""
    page = 1
    seen = set()
    while True:
        items = fetch(page)
        if not isinstance(items, list):
            raise ValueError("Expected a public GitHub issues page.")
        for item in items:
            number = int(item["number"])
            if number in seen:
                continue
            seen.add(number)
            title = item["title"]
            if challenge and not title.lower().startswith(f"[{challenge.lower()}]"):
                continue
            pr = "pull_request" in item
            yield {"number": number, "type": "PR" if pr else "issue",
                   "title": title, "author": (item.get("user") or {}).get("login"),
                   "labels": [l["name"] for l in item["labels"]],
                   "updated": item["updated_at"],
                   "url": f"https://github.com/{REPO}/{'pull' if pr else 'issues'}/{number}"}
        if len(items) < 100:
            break
        page += 1


def cards():
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(BRIEFS.glob("*.md"))}


def slug(text):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,62}", text):
        raise ValueError("Use a short name with letters, numbers, underscores or hyphens.")
    return text


def start(root, card, author, attempt, revision):
    folder = root / "docs" / "experiments" / slug(author)
    path = folder / (slug(card) + "-" + slug(attempt) + ".md")
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("The note must stay inside the checkout.")
    folder.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        out.write(f"# {card} / {attempt}\n\n[Brief](../../challenges/{card}.md)\n\n")
        out.write(f"Starting commit `{revision}`\n")
        for title in FIELDS:
            out.write(f"\n## {title}\n\nTODO\n")
    return path


def missing(text):
    sections = {}
    for piece in re.split(r"^## ", text, flags=re.M)[1:]:
        title, _, body = piece.partition("\n")
        sections[title.strip()] = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
    return [f for f in FIELDS if not sections.get(f) or "TODO" in sections[f]]


def main():
    data = cards()
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list").add_argument("--json", action="store_true")
    board = commands.add_parser("queue", help="Read open issues and PRs from public GitHub")
    board.add_argument("challenge", nargs="?", choices=list(data))
    board.add_argument("--json", action="store_true")
    for verb in ("show", "start"):
        sub = commands.add_parser(verb)
        sub.add_argument("challenge", choices=list(data))
        if verb == "start":
            sub.add_argument("handle")
            sub.add_argument("attempt", help="short name for this approach")
    commands.add_parser("check").add_argument("note", type=Path)
    args = parser.parse_args()
    if args.action == "queue":
        try:
            rows = list(queue(args.challenge))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"Could not read the public queue ({exc}). See docs/WORK_QUEUE.md.") from exc
        if args.json:
            print(json.dumps(rows, indent=2))
        elif not rows:
            print("No matching open issues or PRs. Untagged work may exist.")
        else:
            for row in rows:
                title = "".join(c if c.isprintable() else " " for c in row["title"])
                print(f"{row['type']} #{row['number']}  {title}  {row['url']}")
    elif args.action == "list":
        if args.json:
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            for name, brief in data.items():
                print(f"{name:14} {brief.splitlines()[0].lstrip('# ')}")
    elif args.action == "show":
        print(data[args.challenge])
    elif args.action == "start":
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        file = start(ROOT, args.challenge, args.handle, args.attempt, revision)
        print(file.relative_to(ROOT))
    else:
        errors = missing(args.note.read_text(encoding="utf-8"))
        if errors:
            print("Unfinished sections", *errors, sep="\n- ")
            return 1
        print("All sections present. Evidence still needs independent review.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
