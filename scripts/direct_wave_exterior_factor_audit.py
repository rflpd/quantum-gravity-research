"""Order-averaged attribution of a saved discrepancy; not independent validation."""
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from direct_wave_interval_refined_compare import verify


def pair(z):
    return [float(z.real),float(z.imag)]


def main():
    base = Path('data/derived')
    names = ['direct-wave-interval-refined-input-v1','direct-wave-interval-refined-local-v1',
             'direct-wave-interval-refined-comparison-v1']
    paths = [base/n/'report.json' for n in names]
    reports = [verify(p) for p in paths]
    assert reports[0]['gate_pass'] and reports[1]['status']=='complete' and reports[2]['gate_pass']
    nodepath = base/names[0]/'nodes.npz'
    nodes = np.load(nodepath)
    paths.extend([Path(__file__),nodepath,Path('scripts/direct_wave_interval_refined_compare.py')])
    mask = nodes['orders']==64
    weights = nodes['weights'][mask].astype(np.longdouble)
    labels = ['source','jacobian','window','orbital_phase','inverse_wronskian']
    rows = []
    for omega in (.5,-.5):
        lp,ip = [base/name/f'{omega}.npz' for name in names[1:]]
        paths.extend([lp,ip])
        local,independent = np.load(lp),np.load(ip)
        factors = []
        for data,t,p in ((local,nodes['local_times'],nodes['local_phases']),
                         (independent,nodes['times'],nodes['phases'])):
            factors.append([np.asarray(data[k][mask],dtype=np.clongdouble) for k in labels[:3]]+
                           [np.exp(1j*(omega*t-2*p))[mask].astype(np.clongdouble),
                            np.full(mask.sum(),1/complex(data['wronskian']),dtype=np.clongdouble)])
        values = []
        for bits in range(32):
            integrand = np.ones(mask.sum(),dtype=np.clongdouble)
            for j in range(5):
                integrand *= factors[(bits>>j)&1][j]
            values.append(np.sum(weights*integrand,dtype=np.clongdouble))
        contributions = []
        for j,label in enumerate(labels):
            change = np.clongdouble(0)
            for bits in range(32):
                if bits&(1<<j):
                    continue
                k = bits.bit_count()
                weight = math.factorial(k)*math.factorial(4-k)/math.factorial(5)
                change += weight*(values[bits|(1<<j)]-values[bits])
            contributions.append(change)
        observed = values[-1]-values[0]
        closure = float(abs(sum(contributions)-observed))
        case = next(r for r in reports[2]['rows'] if r['omega']==omega)
        replays = [float(abs(values[0]-complex(*case['local_integrals'][-1]))),
                   float(abs(values[-1]-complex(*case['integrals'][-1])))]
        row = dict(omega=omega,observed_difference=pair(observed),
                   reconstructed_local=pair(values[0]),reconstructed_independent=pair(values[-1]),
                   replay_absolute_errors=replays,attribution_closure_error=closure,
                   factors=[dict(name=label,contribution=pair(z),magnitude=float(abs(z)),
                                 standalone_local_swap=pair(values[1<<j]-values[0]))
                            for j,(label,z) in enumerate(zip(labels,contributions))],
                   diagnostic_integrity_pass=bool(closure<1e-17 and max(replays)<1e-15))
        rows.append(row)
    out = base/'direct-wave-exterior-factor-audit-v1'
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,diagnostic_integrity_pass=all(r['diagnostic_integrity_pass'] for r in rows),
                  summation_dtype=str(np.dtype(np.clongdouble)),mantissa_bits=int(np.finfo(np.longdouble).nmant),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='All32 saved-component combinations, Shapley/order-averaged complex attribution. Source factor includes radial and coefficient implementation differences. Mixed components are diagnostics, not an independently computed physical result or rigorous error decomposition.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
