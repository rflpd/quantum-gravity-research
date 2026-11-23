#!/usr/bin/env python3
"""Independent finite-difference and branch controls for n=2 quadrature."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'scripts/holographic_bulk_n2_coefficient.py'
OUT = ROOT/'data/derived/holographic-n2-coefficient-20261030/controls-v2.json'
spec = importlib.util.spec_from_file_location('n2_formula', ROOT/SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
x, y, r, v, step = .32, .19, .27, .14-.08j, 1e-6
p, d = m.forward(r, x, y, v)
fd = (m.forward(r, x+step*v.real, y+step*v.imag)
      -m.forward(r, x-step*v.real, y-step*v.imag))/(2*step)
q = m.forward(.17, -.23, .41)


def direct_green(first, second):
    diff = first-second
    reflected = diff.copy()
    reflected[0] = first[0]+second[0]
    return np.sqrt(first[0]*second[0])/(4*np.pi)*(1/np.linalg.norm(diff)-1/np.linalg.norm(reflected))


fdg = (direct_green(p+step*d, q)-direct_green(p-step*d, q))/(2*step)
analytic = float(m.green_direction(p, d, q[None, :])[0])
x0, r0 = np.sqrt(m.A*m.A-.13**2), 4*.13/np.sqrt(3)
V = m.A*m.A-(x0+.13j)**2
focal, null = m.forward(r0, x0, .13, V)
velocity = (m.forward(r*np.exp(step), x, y)-m.forward(r*np.exp(-step), x, y))/(2*step)
branch_errors = []
for zeta in [complex(.32,.19), complex(-.5,.2), complex(.32,-.19), complex(-.5,-.2)]:
    root = np.sqrt(zeta-m.A)*np.sqrt(zeta+m.A)
    h = (zeta+root)/2
    w = np.log((m.A+zeta)/(m.A-zeta))
    if w.imag < 0:
        w += 2j*np.pi
    expected = m.A/(2*np.tanh((w-1j*np.pi)/4))
    branch_errors.append(float(abs(h-expected)))
errors = dict(map_direction=float(np.linalg.norm(fd-d)), green_direction=abs(fdg-analytic),
    focal_null=float(np.linalg.norm(null)),
    reflection=float(np.linalg.norm(m.forward(r,x,-y)-p*np.array([1,1,-1]))),
    affine_unit_speed=abs(float(np.linalg.norm(velocity)/p[0])-1),
    original_bank_branch=max(branch_errors))
gates = {name: bool(value < (1e-12 if name in ['focal_null','reflection','original_bank_branch'] else 1e-8))
         for name, value in errors.items()}
wrong = analytic-direct_green(p,q)*d[0]/(2*p[0])
gates['dropped_physical_scalar_factor_rejected'] = bool(abs(wrong-fdg) > 1e-6)
paths = [SOURCE, 'scripts/holographic_bulk_n2_coefficient_checks.py']
result = dict(gates=gates, all_pass=all(gates.values()), errors=errors,
    input_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
    scope='Local branch, normalization and derivative diagnostics; no quadrature error bound or coefficient sign certificate.')
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open('x') as handle:
    json.dump(result, handle, indent=2, sort_keys=True)
    handle.write('\n')
print(json.dumps(result, indent=2))
raise SystemExit(0 if result['all_pass'] else 1)
