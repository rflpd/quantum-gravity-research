#!/usr/bin/env python3
"""Separate high-precision arithmetic audit; shared physical assumptions."""

from datetime import datetime, timezone
import hashlib
import itertools
import json
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT/'data/derived/holographic-btz-information-v1/report.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    mp.mp.dps = 60
    report = json.loads(REPORT.read_text())
    if report['script_sha256']!=sha(ROOT/'scripts/holographic_btz_information_control.py'):
        raise ValueError('Calculation script changed')
    if report['protocol_sha256']!=sha(ROOT/'docs/holographic_information_goal_20260930.md'):
        raise ValueError('Protocol changed')
    if report['source']['sha256']!=sha(ROOT/'data/raw/holographic-btz-information-v1/maldacena_0106112v6.pdf'):
        raise ValueError('Source changed')
    expected = set(itertools.product((1., 3.), (2., 5.), (0., .25, 1., 2.), (0., .7)))
    actual = {(r['beta'], r['dimension'], r['time_ratio'], r['angle']) for r in report['rows']}
    if expected!=actual or len(report['rows'])!=len(expected):
        raise ValueError('Incorrect parameter coverage')
    rows = []
    for row in report['rows']:
        beta, d, time_ratio, angle = [mp.mpf(str(row[key])) for key in ('beta', 'dimension', 'time_ratio', 'angle')]
        time, k = beta*time_ratio, 2*mp.pi/beta

        def image_sum(t, nmax):
            return mp.fsum([(mp.cosh(k*t)+mp.cosh(k*(angle+2*mp.pi*n)))**(-d)
                            for n in range(-nmax, nmax+1)])

        numerator, denominator = image_sum(time, 12), image_sum(0, 12)
        ratio = numerator/denominator
        numeric_error = abs(mp.mpf(row['image12_correlation'])-ratio)/ratio
        # For |n|>N: cosh(k*(angle+2*pi*n)) >= exp(k*(2*pi*|n|-|angle|))/2.
        tail8 = 2*2**d*mp.exp(d*k*abs(angle)-2*mp.pi*k*d*9)/(1-mp.exp(-2*mp.pi*k*d))
        relative_tail_bound = tail8/image_sum(time, 8)+tail8/image_sum(0, 8)
        cutoff_errors = []
        for saved in row['cutoffs']:
            q = mp.mpf(saved['ratio'])**2
            delta = mp.acosh(q*mp.cosh(k*angle)+(q-1)*mp.cosh(k*time))-mp.acosh(q*mp.cosh(k*angle)+q-1)
            cutoff_errors.append(abs(mp.mpf(saved['delta'])-delta))
        rows.append(dict(beta=float(beta), dimension=float(d), time_ratio=float(time_ratio), angle=float(angle),
                         relative_correlator_error=float(numeric_error),
                         image8_relative_tail_bound=mp.nstr(relative_tail_bound, 18),
                         maximum_cutoff_arithmetic_error=float(max(cutoff_errors))))
    maxima = dict(relative_correlator=max(r['relative_correlator_error'] for r in rows),
                  cutoff_arithmetic=max(r['maximum_cutoff_arithmetic_error'] for r in rows),
                  image8_relative_tail_bound=mp.nstr(max(mp.mpf(r['image8_relative_tail_bound']) for r in rows), 18))
    passed = (maxima['relative_correlator']<5e-13 and maxima['cutoff_arithmetic']<1e-10
              and mp.mpf(maxima['image8_relative_tail_bound'])<mp.mpf('1e-12'))
    return dict(status='SEPARATE_60_DIGIT_ARITHMETIC_AND_IMAGE_TAIL_AUDIT',
                created_utc=datetime.now(timezone.utc).isoformat(),
                report_sha256=sha(REPORT), script_sha256=sha(Path(__file__)),
                mpmath_version=mp.__version__, precision_digits=60, cases=len(rows),
                maxima=maxima, rows=rows, all_checks_pass=bool(passed),
                limitations=['Separate arithmetic does not independently validate the holographic dictionary.',
                             'Tail bound uses positivity of this fixed-saddle free-probe image sum.',
                             'No quantum-gravitational loop, late-time completion or astronomical evidence.'])


if __name__=='__main__':
    result = run()
    output = REPORT.with_name('arithmetic_audit_20260930.json')
    if output.exists():
        raise FileExistsError('Preserve the existing audit')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k!='rows'}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Arithmetic audit failed; receipt retained')
