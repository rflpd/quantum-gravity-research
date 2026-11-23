"""Cancellation-aware aggregation; component agreement is not total agreement."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_isem_grid_compare_v2 import verify


def main():
    names = ['direct-wave-startup-comparison-v1','direct-wave-interval-refined-comparison-v1',
             'direct-wave-nearhorizon-isem-n48-v2','direct-wave-tail-grid-comparison-v1']
    paths = [Path('data/derived')/name/'report.json' for name in names]
    reports = [verify(p) for p in paths]
    assert all(r['gate_pass'] for r in reports)
    fullpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt_256.json')
    full = json.loads(fullpath.read_text())
    assert hashlib.sha256(fullpath.with_suffix('.npz').read_bytes()).hexdigest()==full['arrays_sha256']
    paths.extend([Path(__file__),Path('scripts/direct_wave_isem_grid_compare_v2.py'),fullpath,fullpath.with_suffix('.npz')])
    rows = []
    for omega in (.5,-.5):
        cases = [next(r for r in report['rows'] if r['omega']==omega and r.get('N',48)==48) for report in reports]
        independent = [complex(*r['integrals'][-1]) for r in cases]
        local = [complex(*r['local_integrals'][-1]) for r in cases]
        zi,zl = sum(independent),sum(local)
        difference = abs(zi-zl)/abs(zl)
        envelope = sum(abs(a-b) for a,b in zip(independent,local))/abs(zl)
        quad = sum(abs(complex(*r['integrals'][-1])-complex(*r['integrals'][0])) for r in cases)/abs(zl)
        row = dict(omega=omega,independent_total=[zi.real,zi.imag],local_total=[zl.real,zl.imag],
                   relative_total_difference=difference,relative_segment_difference_envelope=envelope,
                   relative_summed_quadrature_changes=quad,
                   component_sum_cancellation_ratio=sum(abs(z) for z in local)/abs(zl),
                   gate_pass=all(np.isfinite(x) and x<1e-6 for x in (difference,envelope,quad)))
        if omega==-.5:
            previous = complex(*full['integral'])
            row['local_vs_previous_full_relative_difference'] = abs(zl-previous)/abs(previous)
            row['independent_vs_previous_full_relative_difference'] = abs(zi-previous)/abs(previous)
        rows.append(row)
    out = Path('data/derived/direct-wave-complete-source-audit-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-6,
                  component_reports=names,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Full finite-window source domain at only two frequencies with inherited segment endpoint rounding and independent tail anchor. Observed disagreements/refinements, not rigorous error bounds; not a complete waveform or new physics.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
