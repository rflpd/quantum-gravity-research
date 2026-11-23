"""Summarize the author-intended posterior convention; no gravity fit."""
import hashlib
import json
from pathlib import Path
import sys
import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/gw190521-posterior-inspection-v1"
CODE = ROOT / "data/raw/gw190521-plot-contract-v1"
OUT = ROOT / "data/derived/gw190521-spectral-summary-v1/report.json"


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def summary(a):
    assert np.all(np.isfinite(a))
    return dict(count=len(a), percentiles_5_50_95=np.percentile(a, [5,50,95]).tolist())


def main():
    inputs = {}
    for directory in (RAW, CODE):
        for r in json.loads((directory/"receipt.json").read_text()):
            p = directory/r["path"]
            assert digest(p) == r["sha256"]
            inputs[str(p.relative_to(ROOT))] = digest(p)
    with h5py.File(RAW/"NONGR-220_330-06MS.hdf", "r") as f:
        s = f["samples"]
        f330 = s["f330"][()]*(1+s["delta_f330"][()])
        tau330 = s["tau330"][()]*(1+s["delta_tau330"][()])
        assert np.all(f330 > 75) and np.all(tau330 > 0)
        spin = s["final_spin"][()]
        nongr = dict(corrected_f330_hz=summary(f330), corrected_tau330_seconds=summary(tau330),
                     baseline_f330_hz=summary(s["f330"][()]),
                     baseline_tau330_seconds=summary(s["tau330"][()]),
                     delta_f330=summary(s["delta_f330"][()]),
                     delta_tau330=summary(s["delta_tau330"][()]),
                     reference_spin=summary(spin),
                     reference_spin_fraction_above_0849=float(np.mean(spin > .849)),
                     fraction_above_07=float(np.mean(spin > .7)),
                     logwt_unique_count=int(len(np.unique(s["logwt"][()]))),
                     spectral_correlation=np.corrcoef(np.array([s["f220"][()],s["tau220"][()],f330,tau330])).tolist())
    with h5py.File(RAW/"AGNOSTIC-06MS.hdf", "r") as f:
        s = f["samples"]
        agnostic = {name: summary(s[name][()]) for name in ("f_a","tau_a","f_b","tau_b")}
    report = dict(inputs=inputs, script_sha256=digest(Path(__file__)), nongr=nongr, agnostic=agnostic,
                  convention="Equal stored-row weights, matching pinned author plots; logwt not applied again",
                  scope="Reproduction of released conditional posterior summaries, not an EdGB inference",
                  limitations=["Historical export runtime not independently reconstructed",
                               "Fixed sky and differing gate times retained, not marginalized",
                               "Reference Kerr spin is not physical EdGB spin",
                               "No physical mode assignment made for agnostic frequency bands"])
    if "--verify" in sys.argv:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(report, indent=2)+"\n")
    print(json.dumps(nongr, indent=2))


if __name__ == "__main__":
    main()
