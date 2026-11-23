#!/usr/bin/env python3
"""Measure absolute-kernel contribution for certification planning only."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'scripts/holographic_bulk_n2_coefficient.py'
OUT = ROOT/'data/derived/holographic-n2-coefficient-20261030/absolute-v1.json'
if OUT.exists():
    raise SystemExit('Refusing report overwrite')
spec = importlib.util.spec_from_file_location('n2_original', ROOT/SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
signed_kernel = m.green_direction
m.green_direction = lambda first, direction, second: np.abs(signed_kernel(first, direction, second))
result = m.calculate(center_order=40, plane_order=24, radial_order=24, outer_order=48)
result['absolute_integrand_coefficient'] = result.pop('normal_coefficient')
result['diagnostic_component'] = 'absolute directional Green kernel only'
result['scope'] = ('Absolute integrand magnitude for quadrature/cancellation diagnostics. '
    'This is NOT the signed physical coefficient or a source change, and has no certified error bound.')
self_path = str(Path(__file__).resolve().relative_to(ROOT))
result['input_sha256'][self_path] = hashlib.sha256((ROOT/self_path).read_bytes()).hexdigest()
with OUT.open('x') as handle:
    json.dump(result, handle, indent=2, sort_keys=True)
    handle.write('\n')
print(json.dumps({k: result[k] for k in ['absolute_integrand_coefficient', 'config', 'elapsed_seconds']}, indent=2))
