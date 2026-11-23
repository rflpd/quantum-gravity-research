"""Exact saved-number normalization decomposition; no fitted correction."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_isem_grid_compare_v2 import verify


def z(value):
    return mp.mpc(mp.mpf(value[0]),mp.mpf(value[1]))


def pair(value):
    return [float(value.real),float(value.imag)]


def main():
    mp.mp.dps = 80
    base = Path('data/derived')
    names = ['direct-wave-consistent-startup-comparison-v1','direct-wave-consistent-exterior-comparison-v1',
             'direct-wave-consistent-inner-comparison-v1']
    paths = [base/name/'report.json' for name in names]
    reports = [verify(p) for p in paths]
    assert all(r['gate_pass'] for r in reports)
    totalpath = base/'direct-wave-consistent-total-audit-v1/report.json'
    total = verify(totalpath)
    paths.extend([Path(__file__),totalpath,Path('scripts/direct_wave_isem_grid_compare_v2.py')])
    rows = []
    for omega in (.5,-.5):
        lp = base/'direct-wave-consistent-startup-local-v1'/f'{omega}.npz'
        assert verify(lp.parent/'report.json')['status']=='complete'
        paths.extend([lp,lp.parent/'report.json'])
        wl = complex(np.load(lp)['wronskian'])
        exteriorlocal = base/'direct-wave-consistent-exterior-local-v1'/f'{omega}.npz'
        assert verify(exteriorlocal.parent/'report.json')['status']=='complete'
        assert complex(np.load(exteriorlocal)['wronskian'])==wl
        paths.extend([exteriorlocal,exteriorlocal.parent/'report.json'])
        for n in (32,48):
            cases = [r for report in reports for r in report['rows'] if r['omega']==omega and r['N']==n]
            assert len(cases)==4
            files = [base/names[0]/f'{omega}_{n}.npz',base/names[1]/f'{omega}_{n}.npz']
            files.extend(base/names[2]/f'{segment}_{omega}_{n}.npz' for segment in ('nearhorizon','tail'))
            ws = [complex(np.load(p)['wronskian']) for p in files]
            assert all(w==ws[0] for w in ws)
            paths.extend(files)
            wi = ws[0]
            ratio = z([wl.real,wl.imag])/z([wi.real,wi.imag])
            iv = [z(r['integrals'][-1]) for r in cases]
            lv = [z(r['local_integrals'][-1]) for r in cases]
            it,lt = sum(iv),sum(lv)
            residuals = [a-ratio*b for a,b in zip(iv,lv)]
            normalization = (ratio-1)*lt
            difference = it-lt
            closure = abs(difference-normalization-sum(residuals))
            residual_envelope = sum(abs(v) for v in residuals)/abs(lt)
            correlated_envelope = abs(normalization)/abs(lt)+residual_envelope
            original_envelope = sum(abs(a-b) for a,b in zip(iv,lv))/abs(lt)
            normalization_segment_envelope = abs(ratio-1)*sum(abs(v) for v in lv)/abs(lt)
            oldrow = next(r for r in total['rows'] if r['omega']==omega and r['N']==n)
            replay = max(abs(it-z(oldrow['independent_total'])),abs(lt-z(oldrow['local_total'])))
            triangle = abs(difference)/abs(lt)<=correlated_envelope+mp.mpf('1e-60')
            rows.append(dict(omega=omega,N=n,normalization_ratio=pair(ratio),
                             relative_total_difference=float(abs(difference)/abs(lt)),
                             common_normalization_relative_contribution=float(abs(ratio-1)),
                             residual_relative_envelope=float(residual_envelope),
                             correlated_relative_envelope=float(correlated_envelope),
                             original_relative_envelope=float(original_envelope),
                             normalization_only_original_envelope=float(normalization_segment_envelope),
                             residual_segment_differences=[pair(v) for v in residuals],
                             closure_error=mp.nstr(closure,25),total_replay_absolute_error=float(replay),
                             diagnostic_integrity_pass=bool(closure<mp.mpf('1e-60') and replay<mp.mpf('1e-15') and triangle),
                             diagnostic_correlated_threshold_pass=bool(correlated_envelope<mp.mpf('1e-6')),
                             original_case_gate_pass=oldrow['gate_pass']))
    out = base/'direct-wave-normalization-correlation-v1'
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,diagnostic_integrity_pass=all(r['diagnostic_integrity_pass'] for r in rows),
                  original_aggregate_gate_pass=total['gate_pass'],mp_dps=80,
                  identity='I-L = (Wlocal/Windependent-1)*L + sum(I_j-(Wlocal/Windependent)*L_j)',
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Exact decomposition of saved complex integral differences with independently recorded common Wronskians, not fitted. Correlated envelope bounds observed disagreement, not unknown physical/numerical error. Original failed conservative gate preserved; no modified physical result or discovery.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
