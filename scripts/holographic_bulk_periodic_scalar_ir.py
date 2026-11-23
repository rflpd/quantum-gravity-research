"""Diagnose the periodic scalar zero-mode obstruction to the global H3 source."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.fft import ifft
from holographic_bulk_local_quantum_ward import LocalContraction
from holographic_bulk_regulated_quantum_ward import NORMAL, cross_kernel
from holographic_bulk_heat_preparation import cap_filter


def zero_mode_coefficient(calc):
    q = calc.ky[0]
    phase = np.exp(-1j*(calc.by[:, None]+calc.length/2)*q)
    gy = ifft(phase*np.exp(-.16**2*q*q/2), axis=-1).real/calc.d
    masks = np.stack([cap_filter(calc.xy, int(s)) for s in calc.signs])
    masses = calc.d*np.sum(gy*masks, axis=1)
    return float(NORMAL**2*np.sum(calc.weights*(masses/calc.length**2)**2))


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-periodic-scalar-ir-v1'
    out.mkdir(parents=True, exist_ok=False)
    calc = LocalContraction(source=4, size=65)
    beta = zero_mode_coefficient(calc)
    prediction = -np.sqrt(2)*beta*np.diag([.5, .25, .25])
    rows = []
    for z in (20., 40., 80.):
        stress = calc.fields(z)[0]
        relative = float(np.max(abs(z*stress-prediction[:, :, None, None]))/np.max(abs(prediction)))
        P, Pz = cross_kernel(z, np.array([0.]), calc.weight)
        rows.append(dict(z=z, stress_coefficient_error=relative, P0=float(P[0]), Pz0=float(Pz[0])))
    actual = LocalContraction(source=16, size=129)
    actual_beta = zero_mode_coefficient(actual)
    paths = ['scripts/holographic_bulk_periodic_scalar_ir.py', 'scripts/holographic_bulk_local_quantum_ward.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py']
    report = dict(rows=rows, diagnostic_config=dict(source=4, size=65, length=10.), beta=beta,
                  actual_config=dict(source=16, size=129, length=10.), actual_beta=actual_beta,
                  actual_L2_log_coefficient=.75*actual_beta**2*actual.length**2,
                  obstruction_confirmed=bool(rows[-1]['stress_coefficient_error'] < 1e-8 and actual_beta > 0),
                  scope='Periodic bulk scalar stress is NOT global-H3 L2. Compact extra-trace source unaffected.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not report['obstruction_confirmed']:
        raise SystemExit('Periodic infrared diagnostic inconclusive; report retained.')


if __name__ == '__main__':
    main()
