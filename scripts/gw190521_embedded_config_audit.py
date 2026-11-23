"""Read pickle string literals only; never unpickle the external configuration."""
import configparser
import hashlib
import json
import pickletools
from pathlib import Path
import sys
import h5py

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/gw190521-posterior-inspection-v1"
PRIOR = ROOT / "data/raw/gw190521-spectral-inventory-v1"
OUT = ROOT / "data/derived/gw190521-embedded-config-v1/report.json"


def parse(text):
    p = configparser.ConfigParser(interpolation=None, allow_no_value=True)
    p.read_string(text)
    return {s: {k: " ".join((v or "").split()) for k, v in p[s].items()}
            for s in p.sections()}


def main():
    rows = []
    for receipt in json.loads((RAW/"receipt.json").read_text()):
        path = RAW/receipt["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == receipt["sha256"]
        with h5py.File(path, "r") as f:
            payload = f["config_file/0"][()].tobytes()
            strings = [arg for op, arg, pos in pickletools.genops(payload)
                       if op.name in ("SHORT_BINUNICODE", "BINUNICODE", "BINUNICODE8")]
            configs = [s for s in strings if s.startswith("[data]\n")]
            assert len(configs) == 1
            embedded = parse(configs[0])
            name = path.stem + ".ini"
            matches = list((PRIOR/"configuration").rglob(name))
            assert len(matches) == 1
            assert embedded == parse(matches[0].read_text())
            rows.append(dict(file=path.name, normalized_config_matches=True,
                             sample_count=len(next(iter(f["samples"].values()))),
                             gate_end=embedded["waveform_transforms-t_gate_end"]["t_gate_end"],
                             tc=embedded["waveform_transforms-tc"]["tc"],
                             filetype=f.attrs["filetype"],
                             weight_present="logwt" in f["samples"],
                             pickle_sha256=hashlib.sha256(payload).hexdigest()))
    result = dict(rows=rows, weight_semantics="UNVERIFIED_DO_NOT_REWEIGHT",
                  method="pickletools static opcode/string inspection; no pickle.load",
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if "--verify" in sys.argv:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
