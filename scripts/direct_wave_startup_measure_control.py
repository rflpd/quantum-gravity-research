"""Local y versus Mino-time source integral; a coordinate-measure control only."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre

from direct_wave_generic_plunge import geometry, rhs
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_quadrature_track import QuadratureTrack
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced


def main():
    parent = Path('data/derived/direct-wave-startup-local-v1/report.json')
    reference = json.loads(parent.read_text())
    assert reference['status']=='complete'
    for name,digest in reference['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    end = np.sqrt(np.log(c['distance']/(3.5-c['rp'])))
    track = QuadratureTrack(c,end+.01,.005,32)
    out = Path('data/derived/direct-wave-startup-measure-control-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),parent,cpath]
    rows = []
    for omega in (.5,-.5):
        angular = angular_for(omega)
        radial = PiecewiseIn(omega,angular['lam'])
        original = Path(f'data/derived/direct-wave-startup-local-v1/{omega}.npz')
        w = complex(np.load(original)['wronskian'])
        paths.append(original)
        values = []
        for order in (32,64):
            nodes,weights = roots_legendre(order)
            y = end*(nodes+1)/2
            r,_,star = geometry(y,c)
            t,phi,_ = track.sol(y)
            rv,rd = radial.evaluate(r[::-1])[:,::-1]
            source = np.array([apply_reduced(coefficients(x,.7,c['energy'],c['angular'],omega,2,
                               angular['lam'],angular['s0'],angular['s1']),v,dv)
                               for x,v,dv in zip(r,rv,rd)])
            integrand = source*np.array([rhs(z,None,c)[0] for z in y])*window(t,star)*np.exp(1j*(omega*t-2*phi))/w
            values.append(np.sum(end/2*weights*integrand))
        mino = complex(*next(row for row in reference['rows'] if row['omega']==omega)['integrals'][-1])
        change = float(abs(values[1]-values[0])/abs(values[1]))
        difference = float(abs(values[1]-mino)/abs(mino))
        row = dict(omega=omega,integrals=[[z.real,z.imag] for z in values],
                   quadrature_relative_change=change,mino_relative_difference=difference,
                   gate_pass=bool(np.isfinite(change) and np.isfinite(difference) and
                                  change<1e-10 and difference<1e-10))
        rows.append(row)
        print(json.dumps(row),flush=True)
    paths.extend(Path('scripts')/name for name in ('direct_wave_generic_plunge.py',
        'direct_wave_piecewise_integral.py','direct_wave_quadrature_track.py',
        'direct_wave_source_integral_gate.py','direct_wave_source_operator.py'))
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-10,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same local source and trajectory in y and Mino time; measure consistency only, not independent physical validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
