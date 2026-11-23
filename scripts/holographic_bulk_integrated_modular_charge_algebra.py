#!/usr/bin/env python3
"""Exact sign/coordinate checks for M1 and M5--M7, not a domain theorem."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "data/derived/holographic-bulk-integrated-modular-charge-20261025/algebra-v1.json"
NOTE = ROOT / "docs/holographic_bulk_integrated_modular_charge_20261025.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    if REPORT.exists():
        raise SystemExit("Report exists; preserve it and use --verify.")
    import sympy as s
    checks = {}
    p, q = s.symbols("p q", positive=True)
    r0 = s.diag(p, q)
    k0 = s.diag(-s.log(p), -s.log(q))
    obs = s.Matrix(2, 2, s.symbols("o0:4"))
    perturb = s.Matrix(2, 2, s.symbols("x0:4"))
    divided = (s.log(p) - s.log(q)) / (p - q)
    dk = s.Matrix([[-perturb[0, 0] / p, -divided * perturb[0, 1]],
                   [-divided * perturb[1, 0], -perturb[1, 1] / q]])
    lhs = s.I * s.trace(r0 * (obs * dk - dk * obs))
    rhs = s.I * s.trace(perturb * (k0 * obs - obs * k0))
    checks["finite_modular_commutator_sign"] = s.simplify(lhs - rhs) == 0
    adverse = s.simplify(-lhs - rhs)
    checks["reversed_deltaK_sign_rejected"] = adverse != 0

    t, x, z, a = s.symbols("t x z a", real=True, nonzero=True)
    coords = (t, x, z)
    eta = s.diag(-1, 1, 1)
    metric = eta / z**2
    inverse = eta * z**2
    gamma = [[[s.simplify(sum(inverse[d, e] *
        (s.diff(metric[e, b], coords[c]) + s.diff(metric[e, c], coords[b])
         - s.diff(metric[b, c], coords[e])) / 2 for e in range(3)))
        for b in range(3)] for c in range(3)] for d in range(3)]
    ff = [s.Function(name)(t, x, z) for name in ("Ttt", "Ttx", "Ttz", "Txx", "Txz", "Tzz")]
    stress = s.Matrix([[ff[0], ff[1], ff[2]],
                       [ff[1], ff[3], ff[4]],
                       [ff[2], ff[4], ff[5]]])
    div = []
    expected = []
    eta_trace = -ff[0] + ff[3] + ff[5]
    for b in range(3):
        val = sum(inverse[aa, c] * (s.diff(stress[aa, b], coords[c])
            - sum(gamma[d][c][aa] * stress[d, b]
                  + gamma[d][c][b] * stress[aa, d] for d in range(3)))
                  for aa in range(3) for c in range(3))
        target = z**2 * (-s.diff(stress[0, b], t)
             + s.diff(stress[1, b], x) + s.diff(stress[2, b], z)
             - stress[2, b] / z + (eta_trace / z if b == 2 else 0))
        div.append(s.simplify(val))
        expected.append(target)
        checks[f"covariant_conservation_component_{b}"] = s.simplify(val - target) == 0

    tt, xx, xz, zz, ux, uz = [s.Function(name)(x, z)
                              for name in ("A", "B", "C", "D", "U", "V")]
    jet = s.Matrix([[tt, t * ux, t * uz],
                    [t * ux, xx, xz], [t * uz, xz, zz]])
    xi = s.Matrix([s.pi * (a**2-t**2-x**2-z**2)/a,
                   -2*s.pi*t*x/a, -2*s.pi*t*z/a])
    lie = s.zeros(3, 3)
    for aa in range(3):
        for b in range(3):
            lie[aa, b] = s.simplify(sum(
                xi[c]*s.diff(jet[aa, b], coords[c])
                + jet[c, b]*s.diff(xi[c], coords[aa])
                + jet[aa, c]*s.diff(xi[c], coords[b])
                for c in range(3)).subs(t, 0))
    for aa, b in ((0, 0), (1, 1), (1, 2), (2, 2)):
        checks[f"reflected_source_lie_zero_{aa}{b}"] = lie[aa, b] == 0
    lapse = (a**2-x**2-z**2)/(2*a)
    targets = [2*s.pi*(lapse*ux-(x*xx+z*xz+x*tt)/a),
               2*s.pi*(lapse*uz-(x*xz+z*zz+z*tt)/a)]
    for b in (1, 2):
        checks[f"momentum_lie_component_{b}"] = s.simplify(lie[0, b]-targets[b-1]) == 0
    inputs = {str(p.relative_to(ROOT)): sha(p)
              for p in (NOTE, Path(__file__).resolve())}
    report = {"created_utc": datetime.now(timezone.utc).isoformat(),
              "scope": "Exact finite algebra and Poincare stress-coordinate identities only.",
              "sympy_version": s.__version__, "checks": checks,
              "all_pass": all(checks.values()), "input_hashes": inputs,
              "adverse_control_expression": str(adverse),
              "unestablished": ["continuum modular stress domain", "RT traces",
                                "physical gravitational cut", "selected E/L residual",
                                "entropy coefficient", "novel physics"]}
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"report": str(REPORT.relative_to(ROOT)),
                      "all_pass": report["all_pass"], "checks": checks}, indent=2))
    return 0 if report["all_pass"] else 1


def verify():
    data = json.loads(REPORT.read_text())
    checks = {"recorded_checks": all(data["checks"].values()),
              "input_hashes": all((ROOT / p).is_file() and sha(ROOT / p) == h
                                  for p, h in data["input_hashes"].items())}
    print(json.dumps({"all_pass": all(checks.values()), "checks": checks}, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--run", action="store_true")
    group.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    raise SystemExit(verify() if args.verify else run())
