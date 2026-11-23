"""Aggregate corrected components with unchanged cancellation-aware checks."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_isem_grid_compare_v2 import verify


def main():
    names = ['direct-wave-consistent-startup-comparison-v1','direct-wave-consistent-exterior-comparison-v1',
             'direct-wave-consistent-inner-comparison-v1']
    paths = [Path('data/derived')/name/'report.json' for name in names]
    reports = [verify(p) for p in paths]
    assert all(r['gate_pass'] for r in reports)
    oldpath = Path('data/derived/direct-wave-complete-source-audit-v1/report.json')
    old = verify(oldpath)
    paths.extend([Path(__file__),oldpath,Path('scripts/direct_wave_isem_grid_compare_v2.py')])
    rows = []
    for omega in (.5,-.5):
        oldrow = next(r for r in old['rows'] if r['omega']==omega)
        for n in (32,48):
            cases = [r for report in reports for r in report['rows'] if r['omega']==omega and r['N']==n]
            assert len(cases)==4
            independent = [complex(*r['integrals'][-1]) for r in cases]
            local = [complex(*r['local_integrals'][-1]) for r in cases]
            zi,zl = sum(independent),sum(local)
            difference = abs(zi-zl)/abs(zl)
            envelope = sum(abs(a-b) for a,b in zip(independent,local))/abs(zl)
            quad = sum(abs(complex(*r['integrals'][-1])-complex(*r['integrals'][0])) for r in cases)/abs(zl)
            localquad = sum(abs(complex(*r['local_integrals'][-1])-complex(*r['local_integrals'][0])) for r in cases)/abs(zl)
            metrics = dict(total_difference=difference,segment_difference_envelope=envelope,
                           summed_quadrature_changes=quad,local_summed_quadrature_changes=localquad)
            rows.append(dict(omega=omega,N=n,independent_total=[zi.real,zi.imag],local_total=[zl.real,zl.imag],
                             metrics=metrics,
                             local_change_from_old_relative=abs(zl-complex(*oldrow['local_total']))/abs(zl),
                             gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics.values())))
    refinement = []
    for omega in (.5,-.5):
        a,b = [complex(*r['independent_total']) for r in rows if r['omega']==omega]
        value = abs(a-b)/abs(b)
        refinement.append(dict(omega=omega,relative_change=value,gate_pass=bool(np.isfinite(value) and value<1e-6)))
    out = Path('data/derived/direct-wave-consistent-total-audit-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,refinement=refinement,relative_threshold=1e-6,
                  gate_pass=all(r['gate_pass'] for r in rows+refinement),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Corrected finite-window total at two frequencies/two N levels. Shared independently checked trajectory; separate radial/source implementations. Original uncorrelated segment-envelope check retained even with coherent normalization. Not rigorous bounds or full waveform validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'}),flush=True)


if __name__ == '__main__':
    main()
