"""Independent high-precision Kerr geodesic increments from a checked anchor."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_quadrature_track import QuadratureTrack


def solve(c,gaps,dps):
    with mp.workdps(dps):
        a,e,l = [mp.mpf(c[k]) for k in ('spin','energy','angular')]
        root = mp.sqrt(1-a*a)
        rp = 1+root
        b = l-a*e
        def rates(u,index):
            gap = mp.exp(u)
            r = rp+gap
            delta = gap*(2*root+gap)
            p = e*(r*r+a*a)-a*l
            potential = p*p-delta*(r*r+b*b)
            assert potential>0
            numerators = (gap*a*b+(r*r+a*a)*p/(2*root+gap),
                          gap*b+a*p/(2*root+gap))
            return -numerators[index]/mp.sqrt(potential)
        anchor = mp.log(mp.mpf(float(gaps[0])))
        rows = []
        for gap in gaps:
            end = mp.log(mp.mpf(float(gap)))
            rows.append([mp.nstr(mp.quad(lambda u:rates(u,j),[anchor,end]),dps)
                         for j in (0,1)])
        return rows


def main():
    pilot_path = Path('data/derived/direct-wave-tail-support-pilot-v1/report.json')
    pilot = json.loads(pilot_path.read_text())
    for name,digest in pilot['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    gaps = np.array([r['gap'] for r in pilot['rows']])
    assert gaps[0]==1e-5 and pilot['rows'][0]['coordinate_gate_pass']
    anchor = np.array([pilot['rows'][0][k] for k in ('time','phi')])
    low,high = solve(c,gaps,60),solve(c,gaps,90)
    with mp.workdps(90):
        refinement = max(abs(mp.mpf(a)-mp.mpf(b)) for x,y in zip(low,high) for a,b in zip(x,y))
        refinement_text = mp.nstr(refinement,30)
        precision_pass = refinement<mp.mpf('1e-45')
    increments = np.array(high,dtype=float)
    y = np.sqrt(np.log(c['distance']/gaps))
    local = QuadratureTrack(c,float(max(y))+.01,.0025,48).sol(y)[:2].T
    independent = increments+anchor
    errors = abs(independent-local)
    increment_errors = abs(increments-(local-local[0]))
    rows = [dict(gap=float(gap),time_error=float(err[0]),phi_error=float(err[1]),
                 time_increment_error=float(inc[0]),phi_increment_error=float(inc[1]),
                 gate_pass=bool(err[0]<1e-7 and err[1]<1e-8))
            for gap,err,inc in zip(gaps,errors,increment_errors)]
    out = Path('data/derived/direct-wave-tail-loggap-track-v1')
    out.mkdir(exist_ok=False)
    arrays = out/'track.npz'
    np.savez(arrays,gaps=gaps,independent=independent,local=local,increments=increments)
    paths = [Path(__file__),pilot_path,cpath,Path('scripts/direct_wave_quadrature_track.py'),arrays]
    report = dict(rows=rows,precision_levels=[60,90],precision_change=refinement_text,
                  precision_gate_pass=bool(precision_pass),
                  gate_pass=bool(precision_pass and all(r['gate_pass'] for r in rows)),
                  high_precision_increments=high,
                  anchor_gap=1e-5,anchor_time_phi=anchor.tolist(),
                  max_coordinate_errors=np.max(errors,axis=0).tolist(),
                  max_increment_errors=np.max(increment_errors,axis=0).tolist(),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Independent unfactored Kerr-potential quadrature in log gap, exact high-precision horizon for fixed binary64 physical inputs; local factored track uses rounded horizon. Anchor from independently checked KerrGeoPy, not fitted to local trajectory. Anchor errors inherited. Pilot nodes only; no independent tail radial/source integral yet.')
    (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('high_precision_increments','hashes')}),flush=True)


if __name__ == '__main__':
    main()
