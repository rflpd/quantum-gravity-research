"""Offline challenge browser and evidence notes. Standard library only."""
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
    for verb in ("show", "start"):
        sub = commands.add_parser(verb)
        sub.add_argument("challenge", choices=list(data))
        if verb == "start":
            sub.add_argument("handle")
            sub.add_argument("attempt", help="short name for this approach")
    commands.add_parser("check").add_argument("note", type=Path)
    args = parser.parse_args()
    if args.action == "list":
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
