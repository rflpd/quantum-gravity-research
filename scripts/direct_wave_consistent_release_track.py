"""High-precision release-origin pilot for fixed rounded physical constants."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_interval_refined_compare import verify


def solve(c,radii,dps):
    with mp.workdps(dps):
        a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
        root = mp.sqrt(1-a*a)
        rp = 1+root
        p = [e*e-1,mp.mpf(2),a*a*(e*e-1)-l*l,2*(l-a*e)**2]
        rt = mp.findroot(lambda r:mp.polyval(p,r),(mp.mpf('3.54'),mp.mpf('3.55')))
        q = [p[0],p[1]+rt*p[0]]
        q.append(p[2]+rt*q[1])
        assert abs(p[3]+rt*q[2])<mp.mpf(10)**(-dps+10)
        distance = rt-rp
        b = l-a*e
        def rate(y,j):
            gap = distance*mp.exp(-y*y)
            r = rp+gap
            regular = mp.sqrt(-mp.expm1(-y*y))/y if y else mp.mpf(1)
            prefactor = 2/(mp.sqrt(-r*distance*mp.polyval(q,r))*regular)
            cap = e*(r*r+a*a)-a*l
            numerators = (gap*a*b+(r*r+a*a)*cap/(2*root+gap),
                          gap*b+a*cap/(2*root+gap))
            return prefactor*numerators[j]
        values = []
        for radius in radii:
            end = mp.sqrt(mp.log(distance/(mp.mpf(float(radius))-rp)))
            # Fixed breakpoints resolve the slow-motion region without fitting.
            breaks = [mp.mpf(0)]+[mp.mpf(x)/20 for x in range(1,21) if mp.mpf(x)/20<end]+[end]
            values.append([mp.nstr(mp.quad(lambda y:rate(y,j),breaks),dps) for j in (0,1)])
        return dict(rt=mp.nstr(rt,dps),rp=mp.nstr(rp,dps),coordinates=values)


def main():
    previous_path = Path('data/derived/direct-wave-exterior-phase-increment-v1/report.json')
    previous = verify(previous_path)
    assert previous['precision_gate_pass']
    consistency_path = Path('data/derived/direct-wave-potential-consistency-v1/report.json')
    audit = verify(consistency_path)
    assert audit['precision_gate_pass'] and audit['explanation_gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    radii = [r['radius'] for r in previous['rows']]
    low,high = [solve(c,radii,dps) for dps in (60,90)]
    with mp.workdps(90):
        refinement = max(abs(mp.mpf(a)-mp.mpf(b)) for x,y in zip(low['coordinates'],high['coordinates']) for a,b in zip(x,y))
        increments = [[mp.mpf(z)-mp.mpf(high['coordinates'][0][j]) for j,z in enumerate(row)] for row in high['coordinates']]
        increment_error = max(abs(a-mp.mpf(b)) for x,y in zip(increments,previous['high_precision_increments']) for a,b in zip(x,y))
        gate = refinement<mp.mpf('1e-45') and increment_error<mp.mpf('1e-45')
        metrics = dict(precision_change=mp.nstr(refinement,30),independent_increment_difference=mp.nstr(increment_error,30))
    nodespath = Path('data/derived/direct-wave-interval-refined-input-v1/nodes.npz')
    data = np.load(nodespath)
    rows = []
    for radius,coords in zip(radii,high['coordinates']):
        i = int(np.argmin(abs(data['radii']-radius)))
        assert data['radii'][i]==radius
        target = np.array(coords,float)
        rows.append(dict(radius=radius,consistent_time_phi=target.tolist(),
                         local_minus_consistent=(np.array([data['local_times'][i],data['local_phases'][i]])-target).tolist(),
                         independent_minus_consistent=(np.array([data['times'][i],data['phases'][i]])-target).tolist()))
    out = Path('data/derived/direct-wave-consistent-release-track-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),previous_path,consistency_path,cpath,nodespath,
             Path('scripts/direct_wave_interval_refined_compare.py')]
    report = dict(rows=rows,high_precision=high,precision_levels=[60,90],metrics=metrics,
                  gate_pass=bool(gate),origin=dict(time=0,phi=0,location='Consistent outer turning root for fixed binary64 a,E,L'),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Seven-radius high-precision release-origin pilot. Independent coordinate/radial-variable quadratures agree, but share GR and physical inputs. No source arrays replaced, no full waveform or external validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','high_precision')}),flush=True)


if __name__ == '__main__':
    main()
