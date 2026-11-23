"""Local leading-coupling identifiability, not a detector sensitivity forecast."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/derived/edgb-two-mode-response-v1"
SOURCE = ROOT / "data/raw/edgb-spectral-qualification-v1/2207.11267v2.html"
SPINS = [0.2, 0.5, 0.68]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def kerr():
    import qnm
    values = []
    for l in (2, 3):
        mode = qnm.modes_cache(s=-2, l=l, m=l, n=0)
        for a in SPINS:
            for offset in (0, -1e-4, 1e-4, -5e-5, 5e-5):
                w = mode(a=a + offset)[0]
                values.append([l, a, offset, w.real, w.imag])
    print(json.dumps(dict(qnm_version=qnm.__version__, values=values)))


def coefficients():
    from bs4 import BeautifulSoup
    import numpy as np
    soup = BeautifulSoup(SOURCE.read_text(), "html.parser")
    rows = []
    labels = []
    for row in soup.find(id="S4.T5").find_all("tr"):
        cells = row.find_all(["td", "th"], recursive=False)
        label = cells[0].find("math")["alttext"]
        if label == r"r\,A":
            continue
        labels.append(label)
        values = []
        for cell in cells[1:]:
            math = cell.find("math")
            token = math["alttext"] if math else cell.get_text(strip=True)
            match = re.fullmatch(r"(-?\d+(?:\.\d+)?)(?:\\cdot 10\^\{(-?\d+)\})?", token)
            assert match, token
            values.append(float(match[1]) * 10 ** int(match[2] or 0))
        rows.append(values)
    assert labels == [r"0\,0", r"1\,0", r"2a\,0", r"2b\,0",
                      r"0\,2", r"1\,2", r"2a\,2", r"2b\,2"]
    manual = np.array([
        [.37367, -.08896, .59944, -.09270],
        [.06289, .001, .06737, .00065],
        [.03591, .00638, .04755, .00659],
        [.00896, -.00031, .00661, .00006],
        [-.01411, -.00470, -.05463, -.00721],
        [-.01049, .00004, -.02166, .00117],
        [.01340, .00654, .02947, .01777],
        [-.00842, .00319, -.00950, .00043]])
    np.testing.assert_allclose(rows, manual, rtol=1e-14, atol=0)
    matrix = np.array(rows)
    return matrix, matrix[:, 0::2] + 1j * matrix[:, 1::2]


def run():
    import numpy as np
    receipt = json.loads((SOURCE.parent / "receipt.json").read_text())
    assert sha(SOURCE) == next(r["sha256"] for r in receipt if r["path"].endswith(SOURCE.name))
    table, coeff = coefficients()
    cache = OUT / "kerr.json"
    if not cache.exists():
        OUT.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
        result = subprocess.run([str(ROOT / ".tools/direct-wave/bin/python"),
                                 str(Path(__file__).resolve()), "--kerr"],
                                capture_output=True, text=True, timeout=120, env=env, check=True)
        cache.write_text(json.dumps(json.loads(result.stdout), indent=2) + "\n")
    data = json.loads(cache.read_text())
    lookup = {(l, a, h): complex(x, y) for l, a, h, x, y in data["values"]}

    def vec(z):
        return np.column_stack((z.real, -z.imag)).ravel()

    def spectrum(a, q, pade):
        c = coeff[:4] + q * coeff[4:]
        m = np.array([2, 3])
        x, y, z = c[0], m * c[1], c[2] + m*m*c[3]
        return (x*y + (y*y-x*z)*a)/(y-z*a) if pade else x+a*y+a*a*z

    cases = []
    for a in SPINS:
        w = np.array([lookup[l, a, 0] for l in (2, 3)])
        scale = np.abs(vec(w))
        derivatives = [np.array([(lookup[l, a, h]-lookup[l, a, -h])/(2*h)
                                  for l in (2, 3)]) for h in (1e-4, 5e-5)]
        error = float(np.max(np.abs(derivatives[0]-derivatives[1])))
        assert error < 1e-7
        j = np.column_stack((-vec(w), vec(derivatives[1]))) / scale[:, None]
        u, sv, _ = np.linalg.svd(j, full_matrices=False)
        assert sv[-1] > 1e-3
        projector = np.eye(4)-u@u.T
        residuals = []
        for pade in (False, True):
            if pade:
                x, y = coeff[0], np.array([2, 3])*coeff[1]
                z = coeff[2]+np.array([4, 9])*coeff[3]
                dx, dy = coeff[4], np.array([2, 3])*coeff[5]
                dz = coeff[6]+np.array([4, 9])*coeff[7]
                n, d = x*y+(y*y-x*z)*a, y-z*a
                dn = dx*y+x*dy+(2*y*dy-dx*z-x*dz)*a
                response = (dn*d-n*(dy-dz*a))/d**2
            else:
                response = coeff[4]+a*np.array([2, 3])*coeff[5]+a*a*(coeff[6]+np.array([4, 9])*coeff[7])
            fd = (spectrum(a, 1e-5, pade)-spectrum(a, -1e-5, pade))/2e-5
            np.testing.assert_allclose(response, fd, rtol=1e-7, atol=1e-10)
            b = vec(response)/scale
            residual = projector@b
            # Independent least-squares elimination must match SVD projection.
            fit = np.linalg.lstsq(j, b, rcond=None)[0]
            np.testing.assert_allclose(residual, b-j@fit, atol=1e-13)
            single = b[:2]-j[:2]@np.linalg.solve(j[:2], b[:2])
            assert np.linalg.norm(single) < 1e-12
            rank = int(np.linalg.matrix_rank(np.column_stack((j, b)), tol=1e-8))
            residuals.append(residual)
            cases.append(dict(spin=a, approximation="Pade11" if pade else "Taylor2",
                              rank=rank, response=b.tolist(), projected_response=residual.tolist(),
                              surviving_fraction=float(np.linalg.norm(residual)/np.linalg.norm(b)),
                              projected_norm_per_squared_coupling=float(np.linalg.norm(residual)),
                              kerr_derivative_refinement_error=error,
                              single_mode_residual=float(np.linalg.norm(single))))
        cases[-1]["projected_approximation_spread_relative_to_pade"] = float(
            np.linalg.norm(residuals[1]-residuals[0])/np.linalg.norm(residuals[1]))
    report = dict(status="LOCAL_LEADING_RESPONSE_NOT_DETECTABILITY", source_sha256=sha(SOURCE),
                  script_sha256=sha(Path(__file__)), kerr_sha256=sha(cache),
                  qnm_version=data["qnm_version"], table5=table.tolist(), cases=cases,
                  metric="equal fractional errors in real frequency and positive damping rate",
                  coupling="q=(alpha_GB/M^2)^2; one-sided derivative at zero",
                  limitations=["No measured covariance or excitation amplitudes",
                               "No justified non-GR truncation error bound",
                               "Same-source manual/HTML crosscheck is not independent physics validation",
                               "Negative q finite difference is algebraic continuation only"])
    target = OUT / "report.json"
    if "--verify" in sys.argv:
        assert json.loads(target.read_text()) == report
    else:
        with target.open("x") as stream:
            stream.write(json.dumps(report, indent=2) + "\n")
    print(json.dumps(cases, indent=2))


if __name__ == "__main__":
    kerr() if "--kerr" in sys.argv else run()
