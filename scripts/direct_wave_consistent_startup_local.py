"""Fresh local radial/source evaluations on the consistent startup y grid."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import betainc

from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_source_operator import coefficients, apply_reduced


def checked(path):
    report = json.loads(path.read_text())
    for name,digest in report['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    return report


def main():
    root = Path('data/derived/direct-wave-consistent-dense-track-v1')
    assert checked(root/'report.json')['gate_pass']
    prior = Path('data/derived/direct-wave-nearhorizon-local-v1')
    assert checked(prior/'report.json')['status']=='complete'
    nodes = np.load(root/'startup.npz')
    r = nodes['radii'].astype(float)
    sorting = np.argsort(r)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    out = Path('data/derived/direct-wave-consistent-startup-local-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),root/'report.json',root/'startup.npz',prior/'report.json',cpath,
             Path('scripts/direct_wave_piecewise_integral.py'),Path('scripts/direct_wave_source_operator.py'),
             Path('data/derived/direct-wave-angular-gate-v1/report.json'),
             Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    rows = []
    for omega in (.5,-.5):
        angular = angular_for(omega)
        v,dv = PiecewiseIn(omega,angular['lam']).evaluate(r[sorting])[:,np.argsort(sorting)]
        args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
        source = np.array([apply_reduced(coefficients(x,*args),z,dz) for x,z,dz in zip(r,v,dv)])
        normpath = prior/f'{omega}.npz'
        paths.append(normpath)
        w = complex(np.load(normpath)['wronskian'])
        win = betainc(4,4,np.clip(nodes['states'][0]/60,0,1))
        integrand = source*nodes['jacobian']*win*np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))/w
        integrals = [complex(np.sum(nodes['weights'][nodes['orders']==order]*integrand[nodes['orders']==order])) for order in (32,64)]
        arr = out/f'{omega}.npz'
        np.savez(arr,radial=v,derivative=dv,source=source,wronskian=w,integrand=integrand,window=win)
        paths.append(arr)
        rows.append(dict(omega=omega,integrals=[[z.real,z.imag] for z in integrals]))
    report = dict(status='complete',rows=rows,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='New startup y nodes, fresh local radial and reduced source; consistent trajectory/Jacobian. Reused verified same-parameter Wronskian. Not independently validated startup source yet.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
