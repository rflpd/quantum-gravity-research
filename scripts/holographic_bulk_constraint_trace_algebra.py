#!/usr/bin/env python3
"""Exact coordinate checks of the actual-source constraint-trace construction."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / "docs/holographic_bulk_actual_constraint_trace_20261025.md"
CUT = ROOT / "docs/holographic_bulk_actual_weight_cut_review_20261025.md"
CONVERSION = ROOT / "docs/holographic_bulk_actual_weight_conversion_review_20261025.md"
REPORT = ROOT / "data/derived/holographic-bulk-actual-source-extension-20261025/constraint-algebra-v1.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    x, z = s.symbols("x z", real=True, positive=True)
    coords = (x, z)
    metric, inverse = s.eye(2)/z**2, s.eye(2)*z**2
    gamma = [[[s.simplify(sum(inverse[a, d]*(s.diff(metric[d, c], coords[b])
              + s.diff(metric[d, b], coords[c])-s.diff(metric[b, c], coords[d]))/2
              for d in range(2))) for c in range(2)] for b in range(2)] for a in range(2)]
    j = s.Matrix([s.Function("jx")(x, z), s.Function("jz")(x, z)])

    def nabla(v):
        return s.Matrix(2, 2, lambda i, k: s.diff(v[k], coords[i])
                        - sum(gamma[a][i][k]*v[a] for a in range(2)))

    def divergence_tensor(tensor):
        return s.Matrix([s.simplify(sum(inverse[a, b]*(s.diff(tensor[a, k], coords[b])
                 - sum(gamma[c][b][a]*tensor[c, k]+gamma[c][b][k]*tensor[a, c]
                       for c in range(2))) for a in range(2) for b in range(2))) for k in range(2)])

    def delta(v):
        return -z**2*(s.diff(v[0], x)+s.diff(v[1], z))

    def star(v):
        return s.Matrix([-v[1], v[0]])

    def d(f):
        return s.Matrix([s.diff(f, x), s.diff(f, z)])

    def curl(v):
        return z**2*(s.diff(v[1], x)-s.diff(v[0], z))

    def a0(f):
        return -z**2*(s.diff(f, x, 2)+s.diff(f, z, 2))+2*f

    def a1(v):
        return d(delta(v))-star(d(curl(v)))+2*v

    def ell(v):
        cov = nabla(v)
        return (cov+cov.T+metric*delta(v)).applyfunc(s.simplify)

    checks = {}
    residual = divergence_tensor(ell(j))+a1(j)
    for i, component in enumerate(("x", "z")):
        checks[f"covariant_div_L_minus_A1_{component}"] = s.simplify(residual[i]) == 0
    expected = s.Matrix([
        -z**2*(s.diff(j[0], x, 2)+s.diff(j[0], z, 2))-2*z*s.diff(j[0], z)+2*z*s.diff(j[1], x)+2*j[0],
        -z**2*(s.diff(j[1], x, 2)+s.diff(j[1], z, 2))-2*z*s.diff(j[1], z)-2*z*s.diff(j[0], x)+2*j[1]])
    for i, component in enumerate(("x", "z")):
        checks[f"hodge_coordinate_operator_{component}"] = s.simplify(a1(j)[i]-expected[i]) == 0
    f, g = s.Function("f")(x, z), s.Function("g")(x, z)
    w = (j-d(f)+star(d(g)))/2
    # With A0 f=delta j and A0 g=*dj, both scalar defects vanish.
    predicted = (-d(a0(f)-delta(j))+star(d(a0(g)-curl(j))))/2
    for i, component in enumerate(("x", "z")):
        checks[f"resolvent_scalar_defect_identity_{component}"] = s.simplify((a1(w)-j-predicted)[i]) == 0

    aa, bb, c, dd = [s.Function(n)(x) for n in ("A", "B", "C", "D")]
    fjet, gjet = z**2*aa+z**4*c, z**2*bb+z**4*dd
    jjet = s.Matrix([z**4*s.Function("j4")(x), z**3*s.Function("j3")(x)])
    wjet = (jjet-d(fjet)+star(d(gjet)))/2
    lj = ell(wjet).applyfunc(s.expand)
    for i, k, val in [(0, 0, 3*aa), (1, 1, -3*aa), (0, 1, -3*bb)]:
        checks[f"forced_metric_boundary_{i}{k}"] = s.simplify(lj[i, k].coeff(z, 0)-val) == 0
    checks["covector_boundary_x"] = s.simplify(s.expand(wjet[0]).coeff(z, 1)+bb) == 0
    checks["covector_boundary_z"] = s.simplify(s.expand(wjet[1]).coeff(z, 1)+aa) == 0
    checks["source_divergence_power"] = s.simplify(s.expand(delta(jjet)).coeff(z, 4)+3*s.Function("j3")(x)) == 0
    ff = s.Function("F")(x, z)
    checks["boundary_remainder_equation_C7a"] = s.simplify(
        a0(z*z*ff)+s.diff(z**4*s.diff(ff, z), z)+z**4*s.diff(ff, x, 2)) == 0
    radius = s.symbols("a", positive=True)
    m_up = s.Matrix([z*x/radius, z*z/radius])
    e_rt = s.Matrix([z*z/radius, -z*x/radius])
    m_down = m_up/z**2
    divergence_surface = z*z*(m_down.T*j)[0]
    curl_surface = z*z*(-m_down[0]*j[1]+m_down[1]*j[0])
    checks["right_restriction_divergence_surface_sign"] = s.simplify(divergence_surface-(m_up.T*j)[0]) == 0
    checks["right_restriction_curl_original_RT_orientation"] = s.simplify(curl_surface-(e_rt.T*j)[0]) == 0

    # A real harmonic function with an L2 gradient on the upper half-plane.
    potential = x/(x*x+(z+1)**2)
    hj = d(potential)
    checks["harmonic_one_form_retained_half"] = all(s.simplify(v) == 0 for v in a1(hj/2)-hj)
    checks["adverse_dropping_identity_loses_harmonic_source"] = (
        s.simplify(delta(hj)) == 0 and s.simplify(curl(hj)) == 0
        and any(s.simplify(v) != 0 for v in hj))

    # AW4-AW8: zero first vector jet still changes normal metric jets.
    eta = s.diag(-1, 1, 1)
    normal_down = s.Matrix([-1, 0, 0])
    forcing = s.Matrix(s.symbols("S_n S_m S_e", real=True))
    mm = s.symbols("M_nn M_nm M_ne M_mm M_me M_ee", real=True)
    mean = s.Matrix([[mm[0], mm[1], mm[2]], [mm[1], mm[3], mm[4]], [mm[2], mm[4], mm[5]]])
    trace = s.trace(eta*mean)
    bar_up = eta*(mean-eta*trace/2)*eta
    dot_h = -normal_down*forcing.T-forcing*normal_down.T
    min_density = sum(bar_up[i, k]*dot_h[i, k] for i in range(3) for k in range(3))/4
    gf_density = -(normal_down.T*bar_up*forcing)[0]/2
    checks["initial_minimal_equals_gauge_flux"] = s.simplify(min_density-gf_density) == 0
    checks["adverse_omitting_gauge_flux_is_not_zero"] = s.simplify(min_density) != 0

    # Actual normalized forcing profile W1-W3 and nonzero threshold W8.
    r = s.symbols("r", positive=True)
    pm = -(r+r*r)*s.exp(-r)/2
    pp = r**3*(r-3)*s.exp(-r)/4
    pt, px = (pp+pm)/2, (pp-pm)/2
    pz = s.I*r*r*(r-1)*s.exp(-r)/4
    norm = s.integrate(s.expand((pt**2+px**2+s.conjugate(pz)*pz)/r), (r, 0, s.oo))
    checks["actual_vector_forcing_norm_141_over_512"] = s.simplify(norm-s.Rational(141, 512)) == 0
    divergence = r*r*(s.I*(-pt+px)+s.diff(pz, r))-r*pz
    checks["actual_vector_forcing_divergence"] = s.simplify(divergence-s.I*r**3*(1+5*r-r*r)*s.exp(-r)/4) == 0
    q1_low = -s.integrate(r*(pt-px), (r, 0, s.oo))/8
    q2_low = s.integrate(r*r*(-s.diff(pt, r)+s.diff(px, r)), (r, 0, s.oo))/8
    checks["nonzero_transverse_threshold_q1_minus"] = s.simplify(q1_low-s.Rational(1, 2)) == 0
    checks["nonzero_transverse_threshold_q2_minus"] = s.simplify(q2_low+1) == 0
    return {"created_utc": datetime.now(timezone.utc).isoformat(),
            "scope": "Exact C2-C9 coordinate/resolvent signs, AW7 initial current cancellation, W1-W3 forcing norm/divergence and W8 threshold coefficients; not analytic convergence or full physical cut matching.",
            "sympy_version": s.__version__, "checks": checks, "all_pass": all(checks.values()),
            "input_hashes": {str(p.relative_to(ROOT)): sha(p) for p in (NOTE, CUT, CONVERSION, Path(__file__).resolve())},
            "numerical_source_campaign": False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("check", "freeze", "verify"))
    args = parser.parse_args()
    if args.mode == "verify":
        data = json.loads(REPORT.read_text())
        checks = {"recorded_checks": data["all_pass"] and all(data["checks"].values()),
                  "input_hashes": all(sha(ROOT/p) == h for p, h in data["input_hashes"].items())}
        print(json.dumps({"all_pass": all(checks.values()), "checks": checks}, indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode == "freeze" and REPORT.exists():
        raise SystemExit("Frozen report exists; preserve it, do not overwrite.")
    data = calculate()
    if args.mode == "freeze":
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({"mode": args.mode, "all_pass": data["all_pass"], "checks": data["checks"]}, indent=2))
    return 0 if data["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
