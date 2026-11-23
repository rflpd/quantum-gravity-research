"""Acquire two pinned posterior files and inspect them without executing code."""
import hashlib
import json
from pathlib import Path
import sys
from urllib.request import urlopen
import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PRIOR = ROOT / "data/raw/gw190521-spectral-inventory-v1"
OUT = ROOT / "data/raw/gw190521-posterior-inspection-v1"
FILES = ["posteriors/agnostic/AGNOSTIC-06MS.hdf",
         "posteriors/nongr/NONGR-220_330-06MS.hdf"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def value(v):
    if isinstance(v, bytes):
        return v.decode("utf-8", errors="replace")
    if isinstance(v, np.ndarray):
        return [value(x) for x in v.tolist()] if v.ndim else value(v.item())
    if isinstance(v, np.generic):
        return value(v.item())
    if isinstance(v, (list, tuple)):
        return [value(x) for x in v]
    return v


def main():
    for r in json.loads((PRIOR/"receipt.json").read_text()):
        assert sha((PRIOR/r["path"]).read_bytes()) == r["sha256"]
    commit = json.loads((PRIOR/"commit.json").read_text())["sha"]
    tree = json.loads((PRIOR/"tree.json").read_text())
    entries = {x["path"]: x for x in tree["tree"]}
    assert sum(entries[f]["size"] for f in FILES) <= 32*1024*1024
    if "--acquire" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=False)
        receipts = []
        for name in FILES:
            url = f"https://raw.githubusercontent.com/gwastro/BH-Spectroscopy-GW190521/{commit}/{name}"
            with urlopen(url, timeout=60) as response:
                b = response.read(entries[name]["size"]+1)
            assert len(b) == entries[name]["size"]
            blob = hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
            assert blob == entries[name]["sha"]
            (OUT/Path(name).name).write_bytes(b)
            receipts.append(dict(url=url, path=Path(name).name, bytes=len(b),
                                 sha256=sha(b), git_blob=blob))
        (OUT/"receipt.json").write_text(json.dumps(receipts, indent=2)+"\n")
    receipts = json.loads((OUT/"receipt.json").read_text())
    reports = []
    for r in receipts:
        path = OUT/r["path"]
        b = path.read_bytes()
        assert sha(b) == r["sha256"] and len(b) == r["bytes"]
        report = dict(path=r["path"], attributes={}, objects={}, samples={})
        with h5py.File(path, "r") as f:
            report["attributes"] = {k: value(v) for k, v in f.attrs.items()}

            def inspect(name, obj):
                entry = dict(attributes={k: value(v) for k, v in obj.attrs.items()})
                if isinstance(obj, h5py.Dataset):
                    entry.update(shape=list(obj.shape), dtype=str(obj.dtype))
                    if obj.size <= 30:
                        entry["values"] = value(obj[()])
                    if name.startswith("samples/") and obj.ndim == 1 and obj.dtype.kind in "fiu":
                        a = obj[()]
                        assert np.all(np.isfinite(a))
                        report["samples"][name] = dict(count=len(a),
                            quantiles_unweighted=np.quantile(a, [.05,.5,.95]).tolist(),
                            minimum=float(a.min()), maximum=float(a.max()))
                report["objects"][name] = entry
            f.visititems(inspect)
        reports.append(report)
    result = dict(commit=commit, bytes=sum(r["bytes"] for r in receipts),
                  script_sha256=sha(Path(__file__).read_bytes()), reports=reports,
                  caveat="Unweighted summaries are descriptive until sample-weight semantics verified")
    target = OUT/"inspection.json"
    if "--verify" in sys.argv:
        assert json.loads(target.read_text()) == result
    else:
        with target.open("x") as stream:
            stream.write(json.dumps(result, indent=2)+"\n")
    print(json.dumps(dict(bytes=result["bytes"], reports=[dict(path=r["path"],
                     attributes=r["attributes"], samples=r["samples"],
                     object_names=list(r["objects"])) for r in reports]), indent=2))


if __name__ == "__main__":
    main()
