"""Conditional local degeneracy control for coincident parity branches."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/edgb-independent-sources-v1/2406.11986v2.html"
KERR = ROOT / "data/derived/edgb-two-mode-response-v1/kerr.json"
OUT = ROOT / "data/derived/edgb-parity-coalescence-v1/report.json"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    receipts = json.loads((SOURCE.parent/"receipt.json").read_text())
    assert sha(SOURCE) == next(r["sha256"] for r in receipts if r["id"] == "2406.11986v2")
    previous = json.loads((KERR.parent/"report.json").read_text())
    assert sha(KERR) == previous["kerr_sha256"]
    soup = BeautifulSoup(SOURCE.read_text(), "html.parser")
    rows = soup.find(id="A2.T1").find_all("tr")
    selected = [r.find_all(["td","th"],recursive=False) for r in rows[1:]
                if r.find_all(["td","th"],recursive=False)[0].get_text(strip=True) == "0.5"]
    assert len(selected) == 1
    cells = selected[0]
    shifts = [complex(cells[i].find("math")["alttext"].replace("i","j"))/16 for i in (3,6)]
    np.testing.assert_allclose(shifts, [(.14312291185082282-.03237775518326025j)/16,
                                      (-.4689206189969932+.05438911010968178j)/16], rtol=1e-14)
    lookup = {(l,a,h):complex(x,y) for l,a,h,x,y in json.loads(KERR.read_text())["values"]}
    w = lookup[2,.5,0]
    dw = (lookup[2,.5,5e-5]-lookup[2,.5,-5e-5])/1e-4
    j = np.array([[-w.real,dw.real],[-w.imag,dw.imag]])
    assert abs(np.linalg.det(j)) > 1e-4
    t = np.linspace(0,100,2001)
    phase = np.exp(-1j*w*t)
    cases = []
    for b in (.7+0j, .7*np.exp(.3j), 0j):
        a = 1+0j
        total = a+b
        d0,d1 = shifts
        effective = (a*d0+b*d1)/total
        fit = np.linalg.solve(j,[effective.real,effective.imag])
        exact_derivative = -1j*t*phase*(a*d0+b*d1)
        nuisance_derivative = -1j*t*phase*total*(-w*fit[0]+dw*fit[1])
        error = float(np.linalg.norm(exact_derivative-nuisance_derivative))
        assert error < 1e-12
        remainder_coefficient = -.5*t*t*phase*(a*b/total)*(d0-d1)**2
        errors = []
        residual_norms = []
        for q in (.04,.02,.01):
            split = a*np.exp(-1j*(w+q*d0)*t)+b*np.exp(-1j*(w+q*d1)*t)
            common = total*np.exp(-1j*(w+q*effective)*t)
            residual = split-common
            residual_norms.append(float(np.linalg.norm(residual)))
            denom = np.linalg.norm(remainder_coefficient)
            errors.append(float(np.linalg.norm(residual/q**2-remainder_coefficient)/denom)
                          if denom else None)
        if b != 0:
            assert errors[2] < errors[1] < errors[0] < .05
            ratios = [residual_norms[i]/residual_norms[i+1] for i in (0,1)]
            assert all(3.9 < r < 4.1 for r in ratios)
        else:
            assert max(residual_norms) < 1e-12
            ratios = None
        cases.append(dict(amplitude_b=[b.real,b.imag], mass_spin_tangent_fit=fit.tolist(),
                          derivative_residual=error, waveform_residual_norms=residual_norms,
                          q_halving_residual_ratios=ratios, second_order_relative_errors=errors))
    result = dict(status="CONDITIONAL_LOCAL_DEGENERACY_NOT_PAPER_REFUTATION",
                  inputs={str(p.relative_to(ROOT)):sha(p) for p in [SOURCE,KERR,Path(__file__)]},
                  spin=.5, q_values=[.04,.02,.01], times=[0,100,2001], cases=cases,
                  assumptions=["Common observed angular/detector response for both branches",
                               "Freely adjustable complex excitation amplitudes, total nonzero",
                               "Single gravitational harmonic, interior mass/spin, GR expansion point"],
                  limitations=["No detector data or likelihood; Euclidean norms have no SNR meaning",
                               "Second-order waveform remainder is for linear-in-q spectral model only",
                               "Higher-order physical spectra and scalar-led modes omitted",
                               "Not a global nonidentifiability theorem at finite coupling"])
    if "--verify" in sys.argv:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open("x") as stream:
            stream.write(json.dumps(result,indent=2)+"\n")
    print(json.dumps(cases,indent=2))


if __name__ == "__main__":
    main()
