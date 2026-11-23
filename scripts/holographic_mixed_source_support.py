#!/usr/bin/env python3
"""Replay the saved post-derivation source-support geometry diagnostic."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT/'data/derived/holographic-mixed-modular-kernel-v1'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def calculate():
    R = math.tan(math.pi/8)
    v, _ = np.polynomial.legendre.leggauss(96)
    s = v+1
    phi = 2*math.pi*np.arange(256)/256
    rows = []
    for T in (.5, 1., 2., 3.):
        zeta = np.exp(-(T+s[:, None])+1j*phi[None, :])
        w = 1j*(zeta-1)/(zeta+1)
        eta = (R+w)/(R-w)
        a = -np.angle(eta)/(2*math.pi)
        m = math.tanh(T/2)
        bound = math.atan(m*(m*m-R*R)/(2*R))/math.pi if m > R else None
        rows.append({'T': T, 'minimum_sample_a': float(np.min(a)),
                     'maximum_sample_a': float(np.max(a)),
                     'minimum_sample_interpair_power': float(2*np.min(a)-.5),
                     'analytic_interpair_lower_bound': bound,
                     'passes_analytic_support_gate': m > R,
                     'sample_checks_bound': bool(2*np.min(a)-.5 >= bound) if bound is not None else None,
                     'real_eta_identity_max_abs_error': float(np.max(abs(eta.real-(R*R-abs(w)**2)/abs(R-w)**2)))})
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=DIRECTORY/'source-support-replay.json')
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    original = DIRECTORY/'source-support-audit.json'
    document = ROOT/'docs/holographic_mixed_source_contour_20261024.md'
    saved = json.loads(original.read_text())
    rows = calculate()
    passed = rows == saved['rows'] and sha(document) == saved['source_document_sha256']
    report = {'scope': 'Replay of a sampled geometry diagnostic; analytic inequality remains the continuum support argument.',
              'inputs': {str(p.relative_to(ROOT)): sha(p) for p in (Path(__file__).resolve(), original, document)},
              'rows': rows, 'exact_row_replay': rows == saved['rows'],
              'source_document_unchanged': sha(document) == saved['source_document_sha256'],
              'pass': passed}
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'report': str(args.out), 'sha256': sha(args.out), 'pass': passed}))
    raise SystemExit(0 if passed else 2)
