"""Acquire pinned plotting sources; extract notebook code without execution."""
import hashlib
import json
from pathlib import Path
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data/raw/gw190521-spectral-inventory-v1"
OUT = ROOT / "data/raw/gw190521-plot-contract-v1"
FILES = ["figures/PlotFigures1andS4.ipynb", "figures/figure3_script.py",
         "figures/figure4_script.py", "figures/plot_S6_S7.sh"]


def main():
    tree = json.loads((BASE/"tree.json").read_text())
    commit = json.loads((BASE/"commit.json").read_text())["sha"]
    entries = {x["path"]: x for x in tree["tree"]}
    assert sum(entries[p]["size"] for p in FILES) < 5*1024*1024
    if "--acquire" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=False)
        records = []
        for p in FILES:
            url = f"https://raw.githubusercontent.com/gwastro/BH-Spectroscopy-GW190521/{commit}/{p}"
            with urlopen(url, timeout=60) as response:
                b = response.read(entries[p]["size"]+1)
            assert len(b) == entries[p]["size"]
            blob = hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
            assert blob == entries[p]["sha"]
            name = Path(p).name
            (OUT/name).write_bytes(b)
            records.append(dict(path=name, url=url, bytes=len(b), git_blob=blob,
                                sha256=hashlib.sha256(b).hexdigest()))
        (OUT/"receipt.json").write_text(json.dumps(records, indent=2)+"\n")
    records = json.loads((OUT/"receipt.json").read_text())
    for r in records:
        b = (OUT/r["path"]).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r["sha256"]
    notebook = json.loads((OUT/"PlotFigures1andS4.ipynb").read_text())
    cells = [dict(index=i, source="".join(c["source"])) for i,c in enumerate(notebook["cells"])
             if c["cell_type"] == "code"]
    extracted = OUT/"code_cells.json"
    if "--acquire" in sys.argv:
        extracted.write_text(json.dumps(cells, indent=2)+"\n")
    else:
        assert json.loads(extracted.read_text()) == cells
    print(json.dumps(dict(bytes=sum(r["bytes"] for r in records), cells=len(cells))))


if __name__ == "__main__":
    main()
