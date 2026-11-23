"""Pin a small configuration subset; do not download posterior collections."""
import configparser
import hashlib
import json
from pathlib import Path
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/gw190521-spectral-inventory-v1"
REPO = "gwastro/BH-Spectroscopy-GW190521"
FILES = ["README.md", "configuration/agnostic/AGNOSTIC-06MS.ini",
         "configuration/kerr/220_330/KERR-220_330-06MS.ini",
         "configuration/nongr/NONGR-220_330-06MS.ini"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    if "--acquire" in sys.argv:
        RAW.mkdir(parents=True, exist_ok=False)
        records = []

        def fetch(url, name):
            with urlopen(url, timeout=30) as response:
                b = response.read(1024*1024+1)
                assert len(b) <= 1024*1024
                path = RAW / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b)
                records.append(dict(url=url, path=name, sha256=sha(b), bytes=len(b)))
                return b

        commit = json.loads(fetch(f"https://api.github.com/repos/{REPO}/commits/main", "commit.json"))
        tree = json.loads(fetch(f"https://api.github.com/repos/{REPO}/git/trees/{commit['commit']['tree']['sha']}?recursive=1", "tree.json"))
        assert not tree.get("truncated")
        entries = {x["path"]: x for x in tree["tree"]}
        for name in FILES:
            b = fetch(f"https://raw.githubusercontent.com/{REPO}/{commit['sha']}/{name}", name)
            assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest() == entries[name]["sha"]
        (RAW/"receipt.json").write_text(json.dumps(records, indent=2)+"\n")
    records = json.loads((RAW/"receipt.json").read_text())
    for r in records:
        b = (RAW/r["path"]).read_bytes()
        assert sha(b) == r["sha256"] and len(b) == r["bytes"]
    configs = {}
    for name in FILES[1:]:
        parser = configparser.ConfigParser(interpolation=None, allow_no_value=True)
        parser.read(RAW/name)
        configs[name] = {s: dict(parser[s]) for s in parser.sections()}
    report = dict(commit=json.loads((RAW/"commit.json").read_text())["sha"],
                  bytes=sum(r["bytes"] for r in records), configs=configs)
    target = RAW/"config_inventory.json"
    if "--acquire" in sys.argv:
        target.write_text(json.dumps(report, indent=2)+"\n")
    else:
        assert json.loads(target.read_text()) == report
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
