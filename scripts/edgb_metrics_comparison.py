"""Compare published independent leading responses at exact shared spins."""
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/edgb-independent-sources-v1"
OLD = ROOT / "data/derived/edgb-two-mode-response-v1"
OUT = ROOT / "data/derived/edgb-metrics-comparison-v1/report.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def vec(z):
    return np.column_stack((z.real, -z.imag)).ravel()


def main():
    source = RAW / "2406.11986v2.html"
    receipt = json.loads((RAW / "receipt.json").read_text())
    assert sha(source) == next(r["sha256"] for r in receipt if r["id"] == "2406.11986v2")
    old = json.loads((OLD / "report.json").read_text())
    assert sha(OLD / "kerr.json") == old["kerr_sha256"]
    assert sha(ROOT / "scripts/edgb_two_mode_response.py") == old["script_sha256"]
    data = json.loads((OLD / "kerr.json").read_text())
    lookup = {(l, a, h): complex(x, y) for l, a, h, x, y in data["values"]}
    soup = BeautifulSoup(source.read_text(), "html.parser")
    selected = {}
    manual = {(2, .2): -.3066709116903176-.05830502121797751j,
              (2, .5): -.4689206189969932+.05438911010968178j,
              (3, .2): -1.1245702806895668-.08525138927080578j,
              (3, .5): -1.720738577576597+.07952486536808223j}
    for l, tid in ((2, "A2.T1"), (3, "A2.T2")):
        table = soup.find(id=tid)
        rows = table.find_all("tr")
        headers = rows[0].find_all(["td", "th"], recursive=False)
        assert headers[6].find("math")["alttext"] == r"\omega^{(1)}_{\rm(P)}"
        assert headers[7].find("math")["alttext"] == r"\delta^{\rm(P)}"
        for row in rows[1:]:
            cells = row.find_all(["td", "th"], recursive=False)
            a = float(cells[0].get_text(strip=True))
            if a not in (.2, .5):
                continue
            token = cells[6].find("math")["alttext"]
            assert re.fullmatch(r"-?\d+\.\d+[+-]\d+\.\d+i", token)
            value = complex(token.replace("i", "j"))
            assert value == manual[l, a]
            uncertainty = cells[7].find("math")["alttext"]
            match = re.fullmatch(r"\((\d+(?:\.\d+)?)\+(\d+(?:\.\d+)?)i\)\\times 10\^\{(-?\d+)\}", uncertainty)
            error = [float(match[i])*10**int(match[3]) for i in (1, 2)] if match else None
            selected[l, a] = dict(mode=f"{l}{l}0", spin=a, table=tid,
                                   row_id=row["id"], raw_frequency=token,
                                   raw_uncertainty=uncertainty, numerical_error_components=error,
                                   converted_response=[value.real/16, value.imag/16])
    assert len(selected) == 4
    results = []
    for a in (.2, .5):
        w = np.array([lookup[l, a, 0] for l in (2, 3)])
        dw = np.array([(lookup[l, a, 5e-5]-lookup[l, a, -5e-5])/1e-4 for l in (2, 3)])
        scale = np.abs(vec(w))
        j = np.column_stack((-vec(w), vec(dw)))/scale[:, None]
        u, _, _ = np.linalg.svd(j, full_matrices=False)
        p = np.eye(4)-u@u.T
        b = vec(np.array([complex(*selected[l, a]["converted_response"]) for l in (2, 3)]))/scale
        residual = p@b
        np.testing.assert_allclose(residual, b-j@np.linalg.lstsq(j, b, rcond=None)[0], atol=1e-13)
        errors = [selected[l, a]["numerical_error_components"] for l in (2, 3)]
        envelope = None
        if all(e is not None for e in errors):
            envelope = (np.abs(p)@(np.array(errors).ravel()/16/scale)).tolist()
        comparisons = []
        for baseline in [c for c in old["cases"] if c["spin"] == a]:
            np.testing.assert_allclose(p@baseline["response"], baseline["projected_response"], atol=1e-13)
            delta = np.array(baseline["projected_response"])-residual
            comparisons.append(dict(approximation=baseline["approximation"],
                                    projected_difference=delta.tolist(),
                                    projected_relative_difference=float(np.linalg.norm(delta)/np.linalg.norm(residual))))
        results.append(dict(spin=a, metrics_response=b.tolist(), projected_response=residual.tolist(),
                            rank=int(np.linalg.matrix_rank(np.column_stack((j, b)), tol=1e-8)),
                            surviving_fraction=float(np.linalg.norm(residual)/np.linalg.norm(b)),
                            numerical_only_component_envelope=envelope, comparisons=comparisons))
    report = dict(status="INDEPENDENT_PUBLISHED_RESPONSE_COMPARISON_NOT_OBSERVATION",
                  inputs={str(p.relative_to(ROOT)): sha(p) for p in
                          [source, RAW/"receipt.json", OLD/"report.json", OLD/"kerr.json", Path(__file__)]},
                  rows=list(selected.values()), results=results,
                  caveats=["METRICS solver not rerun; published independent calculation",
                           "Spin .2 mode330 uncertainty HTML lacks i; not repaired",
                           "Numerical error envelope is not statistical or full theory uncertainty",
                           "No observed covariance or detectable-mode qualification"])
    if "--verify" in sys.argv:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(report, indent=2)+"\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
