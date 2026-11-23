#!/usr/bin/env python3
"""Independent moment quadrature and channel/calibration challenges."""

import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT/'data/derived/cigar-packet-information-v1/report.json'
OUT = REPORT.with_name('audit_20260930.json')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def independent_information(k, band):
    with mp.workdps(40):
        k = mp.mpf(str(k))
        lo, hi = (mp.mpf(str(value)) for value in band)
        mid = (lo+hi)/2
        intervals = [lo, (lo+mid)/2, mid, (mid+hi)/2, hi]

        def envelope(e):
            x = (2*e-hi-lo)/(hi-lo)
            return mp.exp(-1/(1-x*x)) if abs(x) < 1 else mp.mpf(0)

        norm = mp.quad(envelope, intervals)

        def weight(e, environment='equilibrium'):
            p = e*mp.sqrt((k-2)/k)/2
            eta = (mp.cosh(mp.pi*(e/2-p))/mp.cosh(mp.pi*(e/2+p)))**2
            n = 1/mp.expm1(2*mp.pi*e)
            n_out = n if environment == 'equilibrium' else eta*n
            return envelope(e)*eta/((2*n_out+1)*norm)

        def theta(e):
            return -2*mp.im(mp.loggamma(1+1j*e/mp.sqrt(k*(k-2))))

        values = {}
        for environment in ('equilibrium', 'vacuum_horizon'):
            moments = [mp.quad(lambda e: weight(e, environment)*e**power, intervals)
                       for power in range(3)]
            vector = mp.matrix([mp.quad(lambda e: weight(e, environment)*theta(e)*e**power,
                                       intervals) for power in range(2)])
            gram = mp.matrix([[moments[0], moments[1]], [moments[1], moments[2]]])
            coeff = mp.lu_solve(gram, vector)
            squared = mp.quad(lambda e: weight(e, environment)*theta(e)**2, intervals)
            information = 4*(squared-(vector.T*coeff)[0])
            values[environment] = information
        return dict(information=mp.nstr(values['equilibrium'], 30),
                    vacuum_horizon_information=mp.nstr(values['vacuum_horizon'], 30),
                    vacuum_horizon_optimism=float(values['vacuum_horizon']/values['equilibrium']))


def calculate():
    report = json.loads(REPORT.read_text())
    if report['script_sha256'] != sha(ROOT/'scripts/cigar_packet_information.py'):
        raise ValueError('Original calculation changed')
    if report['protocol_sha256'] != sha(ROOT/'docs/cigar_packet_information_protocol_20260930.md'):
        raise ValueError('Protocol changed')
    for path, expected in (
        (ROOT/'data/raw/horizon-phase-v1/2104.07233v3.pdf', report['sources']['cigar_sha256']),
        (ROOT/'data/raw/cigar-packet-information-v1/2608.18162v1.pdf',
         report['sources']['channel_prior_art']['sha256'])):
        if sha(path) != expected:
            raise ValueError('Source changed')
    selected = [(4., [.1, .5]), (5., [.3, 1.]), (8., [.8, 1.8])]
    rows = []
    for k, band in selected:
        match = next(row for row in report['rows'] if row['k'] == k and row['band'] == band and row['order'] == 256)
        result = independent_information(k, band)
        reference = float(result['information'])
        rows.append(dict(k=k, band=band, **result,
                         relative_error=abs(match['information_per_incident']/reference-1)))

    # These tests use the saved model implementation only for channel bookkeeping,
    # not for the independent information integrals above.
    import cigar_packet_information as original
    energy, prob = original.packet((.3, 1.), 128)
    data = original.mode(energy, 5.)
    signal = original.residual_phase(energy, 5.)
    weight = prob*data['eta']/(2*data['thermal']+1)
    projection = original.project_affine(energy, weight, signal)
    scale = np.max(np.abs(signal))
    design = np.column_stack((np.ones_like(energy), energy, signal/scale))
    coefficients, _, _, _ = np.linalg.lstsq(np.sqrt(weight)[:, None]*design,
                                           np.sqrt(weight)*signal, rcond=None)
    residual = signal-design@coefficients
    calibration_information = float(4*np.dot(weight, residual**2))
    unitary_errors = []
    for amplitude, eta in zip(data['R'], data['eta']):
        # Use the gamma amplitude's own modulus for an exact contraction completion.
        s = np.sqrt(1-abs(amplitude)**2)
        matrix = np.array([[amplitude, s], [-s, np.conj(amplitude)]])
        unitary_errors.append(float(np.max(np.abs(matrix@matrix.conj().T-np.eye(2)))))
    maximum = max(row['relative_error'] for row in rows)
    checks = dict(independent_information=maximum < 1e-10,
                  vacuum_horizon=all(row['vacuum_horizon_optimism'] >= 1 for row in rows),
                  calibrated_signal=projection['information'] > 0,
                  arbitrary_phase_unidentifiable=calibration_information < projection['information']*1e-20,
                  passive_completion=max(unitary_errors) < 1e-12)
    return dict(status='SELECTED_PACKET_MOMENT_AND_CALIBRATION_AUDIT',
                report_sha256=sha(REPORT), script_sha256=sha(Path(__file__)),
                mpmath_version=mp.__version__, precision_digits=40, rows=rows,
                maximum_relative_error=maximum, passive_completion_error=max(unitary_errors),
                additional_phase_nuisance_information=calibration_information,
                checks={key: bool(value) for key, value in checks.items()}, all_checks_pass=bool(all(checks.values())),
                limitations=['Only three of nine packet settings independently integrated.',
                             'Same assumed Gaussian physics; high precision does not validate its embedding.',
                             'Vacuum-horizon control retains thermal incident covariance, unlike removing all noise.',
                             'Unknown arbitrary receiver dispersion can imitate the signal exactly.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved packet audit differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Packet audit failed; receipt retained')
