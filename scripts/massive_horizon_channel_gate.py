#!/usr/bin/env python3
"""Source-backed channel-domain checks, not a quantum stress response."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://arxiv.org/pdf/gr-qc/0211053v1'
DIRECTORY = ROOT/'data/raw/massive-horizon-channel-v1'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def source(fetch=False):
    path = DIRECTORY/'castineiras_0211053v1.pdf'
    receipt = DIRECTORY/'receipt.json'
    if fetch and not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            raw = response.read()
            final_url = response.url
        if not raw.startswith(b'%PDF'):
            raise ValueError('Source is not a PDF')
        DIRECTORY.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        receipt.write_text(json.dumps(dict(url=URL, final_url=final_url,
            retrieved_utc=datetime.now(timezone.utc).isoformat(),
            bytes=len(raw), sha256=sha(raw)), indent=2)+'\n')
    metadata = json.loads(receipt.read_text())
    raw = path.read_bytes()
    if sha(raw) != metadata['sha256'] or len(raw) != metadata['bytes']:
        raise ValueError('Source hash/length mismatch')
    return metadata


def calculate():
    metadata = source()
    r, M, m = sp.symbols('r M m', positive=True)
    L = sp.symbols('L', nonnegative=True)
    f = 1-2*M/r
    potential = f*(m*m+L/r**2+2*M/r**3)
    horizon = sp.limit(potential, r, 2*M, dir='+')
    infinity = sp.limit(potential, r, sp.oo)
    slope = sp.simplify(sp.diff(potential,r).subs(r,2*M))
    expected_slope = (4*M*M*m*m+L+1)/(8*M**3)
    # A global omega>=m cutoff would incorrectly remove this allowed horizon wave.
    example = dict(M=1, m=1, omega=sp.Rational(1,2))
    horizon_k2 = example['omega']**2
    infinity_k2 = example['omega']**2-example['m']**2
    checks = dict(horizon_zero=horizon==0, infinity_mass=infinity==m*m,
                  slope_matches=sp.simplify(slope-expected_slope)==0,
                  submass_horizon_oscillatory=bool(horizon_k2>0),
                  submass_infinity_evanescent=bool(infinity_k2<0))
    return dict(status='KNOWN_CHANNEL_DOMAIN_GATE_NOT_STRESS_KERNEL', source=metadata,
                source_equations=[4,5,13], potential=str(potential),
                horizon_limit=str(horizon), infinity_limit=str(infinity),
                horizon_radial_slope=str(slope), checks=checks,
                example_k_squared=[str(horizon_k2),str(infinity_k2)],
                all_checks_pass=all(checks.values()),
                script_sha256=sha(Path(__file__).read_bytes()),
                gravitational_response=None, new_physics_claim=False)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    args = parser.parse_args()
    source(args.fetch_source)
    report = calculate()
    output = ROOT/'data/derived/massive-horizon-channel-v1/report.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Channel checks failed')
