"""Release-displacement quadrature independently checks the dense y trajectory."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_consistent_dense_track import constants
from direct_wave_interval_refined_compare import verify
from direct_wave_quadrature_track import QuadratureTrack


def reference(c,target,dps):
    with mp.workdps(dps):
        a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
        rp = 1+mp.sqrt(1-a*a)
        b = l-a*e
        p = [e*e-1,mp.mpf(2),a*a*(e*e-1)-l*l,2*b*b]
        rt = mp.findroot(lambda r:mp.polyval(p,r),(mp.mpf('3.54'),mp.mpf('3.55')))
        first = 3*p[0]*rt*rt+2*p[1]*rt+p[2]
        second = 6*p[0]*rt+2*p[1]
        radius = mp.mpf(target['radius']) if 'radius' in target else rp+mp.mpf(target['gap'])
        end = mp.sqrt(rt-radius)
        def rate(z,j):
            r = rt-z*z
            # Exact cubic Taylor identity cancels the release square root.
            radial_over_z2 = r*(-first+second*z*z/2-p[0]*z**4)
            assert radial_over_z2>0
            delta = (r-rp)*(r-(2-rp))
            cap = e*(r*r+a*a)-a*l
            numerator = a*b+(r*r+a*a)*cap/delta if j==0 else b+a*cap/delta
            return 2*numerator/mp.sqrt(radial_over_z2)
        breaks = [mp.mpf(0),end/2,end*mp.mpf('.9'),end*mp.mpf('.99'),end]
        return [mp.nstr(mp.quad(lambda z:rate(z,j),breaks),dps) for j in (0,1)]


def main():
    densepath = Path('data/derived/direct-wave-consistent-dense-track-v1/report.json')
    assert verify(densepath)['gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    params,_ = constants(c)
    track = QuadratureTrack(params,6.,.0025,48)
    targets = [dict(radius='3.54'),dict(radius='3.5'),dict(gap='0.00001'),dict(gap='2.5e-14')]
    rows = []
    for target in targets:
        low,high = [reference(c,target,dps) for dps in (60,90)]
        with mp.workdps(90):
            change = max(abs(mp.mpf(a)-mp.mpf(b)) for a,b in zip(low,high))
            change_text = mp.nstr(change,30)
            precision_pass = change<mp.mpf('1e-40')
        gap = np.longdouble(target['radius'])-params['rp'] if 'radius' in target else np.longdouble(target['gap'])
        y = np.sqrt(np.log(params['distance']/gap))
        error = abs(track.sol(y)[:2]-np.array(high,float))
        rows.append(dict(target=target,high_precision=high,precision_change=change_text,
                         dense_absolute_errors=error.tolist(),
                         gate_pass=bool(precision_pass and max(error)<1e-11)))
    out = Path('data/derived/direct-wave-consistent-track-crosscheck-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),densepath,cpath,Path('scripts/direct_wave_consistent_dense_track.py'),
             Path('scripts/direct_wave_quadrature_track.py'),Path('scripts/direct_wave_interval_refined_compare.py')]
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),
                  absolute_coordinate_threshold=1e-11,precision_threshold='1e-40',
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Four release-origin probes in z=sqrt(rt-r), physical polynomial Taylor identity, versus dense y track. Same a,E,L and GR, separately formulated quadrature. No radial/source integral validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
