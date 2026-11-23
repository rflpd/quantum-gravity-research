"""Conditional signal loss under an offset/drift nuisance projection."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/raw/cavity-source-pilot-v1/833000_s_874000_s_data_for_fig_2.txt'


def design(t, frequency):
    t = np.asarray(t, dtype=float)
    nuisance = np.column_stack([np.ones(len(t)), (t-t.mean())/np.ptp(t)])
    signal = np.column_stack([np.cos(2*np.pi*frequency*t), np.sin(2*np.pi*frequency*t)])
    q, _ = np.linalg.qr(nuisance)
    residual = signal-q@(q.T@signal)
    return nuisance, signal, residual


def audit(t, frequency):
    nuisance, signal, residual = design(t, frequency)
    # Generalized Rayleigh quotient bounds retained energy for every phase.
    energy = eigh(residual.T@residual, signal.T@signal, eigvals_only=True)
    injected = signal@np.array([.6, -.8])+nuisance@np.array([2., -.7])
    recovered = np.linalg.lstsq(np.column_stack([signal,nuisance]), injected, rcond=None)[0]
    return {'frequency_hz': frequency, 'min_retained_energy': float(energy[0]),
            'max_retained_energy': float(energy[-1]),
            'joint_injection_max_coefficient_error': float(np.max(abs(recovered-np.array([.6,-.8,2.,-.7])))),
            'joint_design_condition': float(np.linalg.cond(np.column_stack([signal,nuisance])))}


def main():
    digest = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    if digest != '70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947':
        raise ValueError('Input changed')
    mask = np.loadtxt(INPUT) != 0
    t = np.arange(len(mask), dtype=float)[mask]
    frequencies = [v/41000 for v in (.1, .25, .5, 1., 2., 10.)]+[.01,.1]
    rows = [audit(t, f) for f in frequencies]
    for row in rows:
        if not (-1e-12 <= row['min_retained_energy'] <= row['max_retained_energy'] <= 1+1e-12):
            raise ValueError('Invalid projection energy')
        if row['joint_injection_max_coefficient_error'] > 1e-9:
            raise ValueError('Synthetic joint fit failed')
    result = {'input_sha256': digest,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope': 'unweighted synthetic projection; not archive preprocessing or instrument response',
              'frequencies_chosen_before_execution': True, 'rows': rows}
    out = ROOT/'data/derived/cavity-drift-response-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
