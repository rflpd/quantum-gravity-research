"""Compare saved trajectory increments to unfactored high-precision geodesics."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_interval_refined_compare import verify


def main():
    report_path = Path('data/derived/direct-wave-interval-refined-input-v1/report.json')
    assert verify(report_path)['gate_pass']
    nodepath = report_path.parent/'nodes.npz'
    d = np.load(nodepath)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    indices = [int(np.argmin(abs(d['radii']-r))) for r in (3.5,3.49,3.4,3.,2.5,2.,1.8)]
    radii = d['radii'][indices]
    results = []
    for precision in (60,90):
        with mp.workdps(precision):
            a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
            b = l-a*e
            def rate(r,j):
                delta = r*r-2*r+a*a
                p = e*(r*r+a*a)-a*l
                potential = p*p-delta*(r*r+b*b)
                assert potential>0
                return -(a*b+(r*r+a*a)*p/delta if j==0 else b+a*p/delta)/mp.sqrt(potential)
            start = mp.mpf(float(radii[0]))
            results.append([[mp.nstr(mp.quad(lambda x:rate(x,j),[start,mp.mpf(float(r))]),precision)
                             for j in (0,1)] for r in radii])
    with mp.workdps(90):
        precision_error = max(abs(mp.mpf(a)-mp.mpf(b)) for row1,row2 in zip(*results) for a,b in zip(row1,row2))
        precision_pass = precision_error<mp.mpf('1e-45')
        precision_text = mp.nstr(precision_error,30)
    reference = np.array(results[-1],float)
    trajectories = [np.array([d[t][indices],d[p][indices]]).T for t,p in
                    (('times','phases'),('local_times','local_phases'))]
    errors = [(v-v[0])-reference for v in trajectories]
    rows = [dict(radius=float(r),independent_increment_error=err1.tolist(),
                 local_increment_error=err2.tolist(),
                 independent_negative_frequency_phase_error=float(-.5*err1[0]-2*err1[1]),
                 local_negative_frequency_phase_error=float(-.5*err2[0]-2*err2[1]))
            for r,err1,err2 in zip(radii,*errors)]
    out = Path('data/derived/direct-wave-exterior-phase-increment-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),report_path,nodepath,cpath,Path('scripts/direct_wave_interval_refined_compare.py')]
    report = dict(rows=rows,precision_levels=[60,90],precision_change=precision_text,
                  precision_gate_pass=bool(precision_pass),anchor_radius=float(radii[0]),
                  high_precision_increments=results[-1],
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Increment-only diagnostic at seven saved radii, no fitted physical offset. Anchor subtracted separately from each saved trajectory. Does not establish absolute phase accuracy or replace original component/full-source results.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','high_precision_increments')}),flush=True)


if __name__ == '__main__':
    main()
