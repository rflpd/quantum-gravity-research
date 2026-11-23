#!/usr/bin/env python3
"""Independent numerical expression of selected phase kernels at 60 digits."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT/'data/derived/horizon-phase-v1/report.json'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    mp.mp.dps = 60
    report = json.loads(REPORT.read_text())
    if report['script_sha256']!=sha(ROOT/'scripts/horizon_phase_control.py'):
        raise ValueError('Original script changed')
    if report['protocol_sha256']!=sha(ROOT/'docs/horizon_phase_protocol_20260930.md'):
        raise ValueError('Protocol changed')
    for metadata in report['sources'].values():
        name = metadata['url'].rsplit('/', 1)[-1]+'.pdf'
        if sha(ROOT/'data/raw/horizon-phase-v1'/name)!=metadata['sha256']:
            raise ValueError('Primary source changed')
    expected_keys = {(family, k, s) for family, ks in (('string', (5., 10., 20., 40.)), ('compact_band', (None,)))
                     for k in ks for s in (-2., -.4, 0., .8, 2.)}
    actual_keys = {(row['family'], row['k'], row['s']) for row in report['rows']}
    if expected_keys!=actual_keys or len(report['rows'])!=25:
        raise ValueError('Incomplete phase matrix')
    selected = [row for row in report['rows'] if
                (row['family']=='string' and row['k'] in (5., 20.) and row['s'] in (0., .8))
                or (row['family']=='compact_band' and row['s']==0.)]
    rows = []
    points = [mp.mpf(x) for x in ('0', '.15', '.5', '1', '1.5', '2', '4', '8', '16', '24')]
    for row in selected:
        s = mp.mpf(str(row['s']))
        if row['family']=='string':
            k = mp.mpf(str(row['k']))

            def phase(q):
                return 2*mp.im(mp.loggamma(1+1j*q/k))+2*mp.euler*q/k
        else:
            def phase(q):
                x = 2*(q-1)
                return mp.mpf('.4')*mp.exp(1-1/(1-x*x)) if abs(x)<1 else mp.mpf(0)

        b = mp.quad(lambda q: mp.sin(phase(q)/2)**2/mp.sinh(mp.pi*q)**2 if q else 0, points)
        a = mp.quad(lambda q: q*(mp.cos(phase(q)+q*s)-mp.cos(q*s))/mp.sinh(mp.pi*q) if q else 0, points)
        differences = {name: abs(mp.mpf(row['values'][-1][name])-value) for name, value in (('A', a), ('B', b))}
        relative = {name: difference/abs(value) for (name, difference), value in zip(differences.items(), (a, b))}
        rows.append(dict(family=row['family'], k=row['k'], s=row['s'], A=mp.nstr(a, 35), B=mp.nstr(b, 35),
                         absolute_errors={key: float(value) for key, value in differences.items()},
                         relative_errors={key: float(value) for key, value in relative.items()}))
    # These convergent moments check the large-k coefficients without the gamma series code.
    m6 = mp.quad(lambda q: q**6/mp.sinh(mp.pi*q)**2 if q else 0, [0, 1, 4, 16, mp.inf])
    m7 = mp.quad(lambda q: q**7/mp.sinh(mp.pi*q) if q else 0, [0, 1, 4, 16, mp.inf])
    moments = dict(sixth=mp.nstr(m6, 35), seventh=mp.nstr(m7, 35),
                   sixth_error=float(abs(m6-1/(42*mp.pi))), seventh_error=float(abs(m7-mp.mpf(17)/16)))
    maximum = max(error for row in rows for error in row['relative_errors'].values())
    passed = maximum<1e-8 and max(moments['sixth_error'], moments['seventh_error'])<1e-45
    return dict(status='SELECTED_60_DIGIT_PHASE_KERNEL_AND_MOMENT_AUDIT',
                created_utc=datetime.now(timezone.utc).isoformat(), script_sha256=sha(Path(__file__)),
                report_sha256=sha(REPORT), mpmath_version=mp.__version__, precision_digits=60,
                matrix_cases=25, high_precision_cases=len(rows), rows=rows, moments=moments,
                maximum_relative_kernel_error=maximum, all_checks_pass=bool(passed),
                limitations=['Independent arithmetic, shared free-field and phase-identification assumptions.',
                             'Only five of the25 kernel cases independently integrated at60digits.',
                             'Not a full string-state reconstruction or horizon stress measurement.'])


if __name__=='__main__':
    result = calculate()
    out = REPORT.with_name('audit_20260930.json')
    if out.exists():
        raise FileExistsError('Do not overwrite retained audit')
    out.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Phase audit failed; receipt retained')
