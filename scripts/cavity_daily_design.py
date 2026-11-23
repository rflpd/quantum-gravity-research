"""Timestamp-only daily-envelope subspace comparison; not a signal search."""
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def compare(t, period=86164.0905):
    def basis(p):
        return np.column_stack([np.ones(len(t)), np.cos(2*np.pi*t/p), np.sin(2*np.pi*t/p)])
    sidereal=basis(period)
    solar=basis(86400.)
    qs=np.linalg.qr(sidereal)[0]
    qn=np.linalg.qr(solar)[0]
    residual=qs-qn@(qn.T@qs)
    energies=np.linalg.svd(residual,compute_uv=False)**2
    return {'residual_energy_fractions': sorted(float(v) for v in energies),
            'max_residual_energy_fraction':float(max(energies)),
            'max_pointwise_day_phase_separation_rad':float(2*np.pi*np.ptp(t)*abs(1/period-1/86400.))}


def main():
    paths=[(ROOT/'data/raw/cavity-source-pilot-v1/833000_s_874000_s_data_for_fig_2.txt',833000)]
    receipt=json.loads((ROOT/'data/raw/cavity-holdout-v1/receipt.json').read_text())
    paths += [(ROOT/'data/raw/cavity-holdout-v1'/r['key'],r['start_s']) for r in receipt['files']]
    times=[]
    hashes={}
    for path,start in paths:
        values=np.loadtxt(path)
        times.append((start+np.arange(len(values)))[values!=0])
        hashes[str(path.relative_to(ROOT))]=hashlib.sha256(path.read_bytes()).hexdigest()
    t=np.sort(np.concatenate(times)).astype(float)
    result={'scope':'equal-weight daily-envelope span only; no carrier, baseline geometry, noise or amplitudes',
            'samples':len(t),'span_s':float(np.ptp(t)),
            'periods_s':[86164.0905,86400.], 'all_windows':compare(t),
            'same_period_control':compare(t,86400.),'hashes':hashes,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    if result['same_period_control']['max_residual_energy_fraction']>1e-24:
        raise ValueError('Identical-span control failed')
    if max(abs(np.array(compare(t+10000.)['residual_energy_fractions'])-
               np.array(result['all_windows']['residual_energy_fractions'])))>1e-10:
        raise ValueError('Time-origin invariance failed')
    out=ROOT/'data/derived/cavity-daily-design-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
