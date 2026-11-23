#!/usr/bin/env python3
"""Exact reflected-source boundary powers B3/B4; no domain or physics fit."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "data/derived/holographic-bulk-integrated-modular-charge-20261025/boundary-algebra-v1.json"
NOTE = ROOT / "docs/holographic_bulk_integrated_charge_bounds_20261025.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if REPORT.exists():
        raise SystemExit("Frozen report exists; preserve it, do not overwrite.")
    import sympy as s
    t, x = s.symbols("t x", real=True)
    z, a = s.symbols("z a", positive=True)
    coord = (t, x, z)
    metric = s.diag(-1, 1, 1)/z**2
    inverse = s.diag(-1, 1, 1)*z**2
    l0, l1, l2, c0, c1, c2 = [s.Function(n)(x) for n in ("l0", "l1", "l2", "c0", "c1", "c2")]
    base = l0+t*l1+t*t*l2/2
    sub = c0+t*c1+t*t*c2/2
    fields = [z**s.Rational(3, 2)*(base+z*z*sub),
              z**s.Rational(3, 2)*(base.subs(t, -t)+z*z*sub.subs(t, -t))]
    tau = s.zeros(3, 3)
    for field in fields:
        grad = [s.diff(field, v) for v in coord]
        scalar = sum(inverse[i, j]*grad[i]*grad[j] for i in range(3) for j in range(3))
        scalar -= s.Rational(3, 4)*field**2
        for i in range(3):
            for j in range(3):
                tau[i, j] -= s.sqrt(2)*(grad[i]*grad[j]-metric[i, j]*scalar/2)
    tau = tau.applyfunc(s.expand)
    aa = 2*l0**2
    aa_x = s.diff(aa, x)
    aa_tt = 4*(l1**2+l0*l2)
    bb = 2*(l2*s.diff(l0, x)+l1*s.diff(l1, x))
    cc = 2*(l1**2+s.diff(l0, x)**2)
    f0 = (a*a-x*x)/(2*a)
    checks = {}
    target = {(0, 0): -3*s.sqrt(2)*aa/4,
              (1, 1): 3*s.sqrt(2)*aa/4,
              (2, 2): -3*s.sqrt(2)*aa/2,
              (1, 2): -3*s.sqrt(2)*aa_x/4}
    for (i, j), expected in target.items():
        power = 2 if (i, j) == (1, 2) else 1
        actual = s.expand(tau[i, j].subs(t, 0)).coeff(z, power)
        checks[f"stress_leading_{i}{j}"] = s.simplify(actual-expected) == 0
    dz = s.expand(s.diff(tau[0, 2], t).subs(t, 0)).coeff(z, 2)
    checks["normal_momentum_time_derivative"] = s.simplify(dz+3*s.sqrt(2)*aa_tt/4) == 0
    xi = [s.pi*(a*a-t*t-x*x-z*z)/a, -2*s.pi*t*x/a, -2*s.pi*t*z/a]
    jj = []
    for i in (1, 2):
        mixed = sum(xi[c]*s.diff(tau[0, i], coord[c])
                    + tau[c, i]*s.diff(xi[c], t)
                    + tau[0, c]*s.diff(xi[c], coord[i]) for c in range(3))
        jj.append(s.expand(z*mixed.subs(t, 0)))
    jx = 2*s.pi*s.sqrt(2)*(-f0*bb+(x*cc+3*aa_x/4)/a)
    jz = 3*s.sqrt(2)*s.pi/2*(-f0*aa_tt+(x*aa_x+3*aa)/a)
    checks["integrated_charge_x_leading"] = s.simplify(jj[0].coeff(z, 4)-jx) == 0
    checks["integrated_charge_z_leading"] = s.simplify(jj[1].coeff(z, 3)-jz) == 0
    checks["no_lower_charge_x_power"] = all(s.simplify(jj[0].coeff(z, n)) == 0 for n in range(4))
    checks["no_lower_charge_z_power"] = all(s.simplify(jj[1].coeff(z, n)) == 0 for n in range(3))
    checks["subleading_scalar_data_cancel_from_leading_charge"] = not any(
        expr.has(v) for expr in (s.simplify(jj[0].coeff(z, 4)), s.simplify(jj[1].coeff(z, 3)))
        for v in (c0, c1, c2))
    data = {"created_utc": datetime.now(timezone.utc).isoformat(),
            "scope": "Exact B3/B4 coefficients for a general reflected scalar boundary jet, not convergence or source limits.",
            "sympy_version": s.__version__, "all_pass": all(checks.values()),
            "checks": checks,
            "input_hashes": {str(p.relative_to(ROOT)): sha(p) for p in (NOTE, Path(__file__).resolve())},
            "numerical_source_campaign": False}
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({"report": str(REPORT.relative_to(ROOT)),
                      "all_pass": data["all_pass"], "checks": checks}, indent=2))
    return 0 if data["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
