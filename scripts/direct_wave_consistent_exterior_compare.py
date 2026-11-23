"""Independent radial/unreduced-source startup with shared checked trajectory."""
import hashlib
import json
from pathlib import Path
import tomllib

import mpmath as mp
import numpy as np

from direct_wave_isem_grid_compare_v2 import verify, smoothstep
from direct_wave_source_distribution_audit import literal_coefficients


def main():
    grid = Path('data/derived/direct-wave-consistent-dense-track-v1')
    radial = Path('data/derived/direct-wave-consistent-exterior-radial-v1')
    local = Path('data/derived/direct-wave-consistent-exterior-local-v1')
    assert verify(grid/'report.json')['gate_pass']
    assert verify(radial/'report.json')['status']=='complete'
    assert verify(local/'report.json')['status']=='complete'
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    positive = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    negative = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    c = json.loads(cpath.read_text())
    nodes = np.load(grid/'exterior.npz')
    r = nodes['radii'].astype(float)
    paths = [Path(__file__),grid/'report.json',radial/'report.json',local/'report.json',
             grid/'exterior.npz',cpath,positive,negative,Path('scripts/direct_wave_source_distribution_audit.py'),
             Path('scripts/direct_wave_isem_grid_compare_v2.py')]
    out = Path('data/derived/direct-wave-consistent-exterior-comparison-v1')
    out.mkdir(exist_ok=False)
    rows = []
    mp.mp.dps = 60
    for omega in (.5,-.5):
        angular = (next(x['runs'][-1] for x in json.loads(positive.read_text())['rows'] if x['c']==.35)
                   if omega==.5 else next(x['high'] for x in json.loads(negative.read_text()) if x['omega']==omega))
        lp = local/f'{omega}.npz'
        paths.append(lp)
        ref = np.load(lp)
        for n in (32,48):
            rp = radial/f'{omega}_{n}'/'radial.toml'
            paths.append(rp)
            data = tomllib.loads(rp.read_text())
            assert data['status']=='complete' and data['omega']==omega and data['N']==n
            assert np.array_equal(data['radii'],r)
            startup_path = Path(f'data/derived/direct-wave-consistent-startup-radial-v1/{omega}_{n}/radial.toml')
            startup_report = startup_path.parent.parent/'report.json'
            assert verify(startup_report)['status']=='complete'
            startup = tomllib.loads(startup_path.read_text())
            assert data['incidence']==startup['incidence']
            assert data['lambda']==startup['lambda']
            paths.extend([startup_path,startup_report])
            assert data['direct_P_present'] and data['GSN_solution_missing'] and not data['selector_used']
            assert not data['warnings'].strip() and data['matching_metadata']['N_candidates']==[n]
            assert data['matching_metadata']['split_mismatch']<1e-8
            assert data['normalization']=='UNIT_TEUKOLSKY_TRANS'
            assert abs(complex(*data['transmission'])-1)<1e-12
            assert abs(complex(*data['lambda'])-angular['lam'])<1e-10
            v,dv = [np.array([complex(*z) for z in data[key]]) for key in ('values','derivatives')]
            args = [mp.mpf(z) for z in (.7,c['energy'],c['angular'],omega,angular['lam'],angular['s0'],angular['s1'])]
            a,e,l,w,lam,_,_ = args
            source = []
            for x,z,dz in zip(r,v,dv):
                x,z,dz = mp.mpf(float(x)),mp.mpc(complex(z)),mp.mpc(complex(dz))
                delta = x*x-2*x+a*a
                k = (x*x+a*a)*w-2*a
                ddz = (2*(x-1)*dz-((k*k+4j*(x-1)*k)/delta-8j*w*x-lam)*z)/delta
                a0,a1,a2 = literal_coefficients(x,*args)
                source.append(complex(a0*z-a1*dz+a2*ddz))
            source = np.array(source)
            wronskian = 2j*omega*complex(*data['incidence'])
            win = smoothstep(nodes['states'][0]/60)
            integrand = source*nodes['jacobian']*win*np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))/wronskian
            def integrate(values):
                return [complex(np.sum(nodes['weights'][nodes['orders']==o]*values[nodes['orders']==o])) for o in (32,64)]
            vals,refs = integrate(integrand),integrate(ref['integrand'])
            def rel(x,y):
                return float(np.max(abs(x-y)/np.maximum(abs(y),1e-100)))
            metrics = dict(radial=rel(v,ref['radial']),derivative=rel(dv,ref['derivative']),
                           source=rel(source,ref['source']),pointwise=rel(integrand,ref['integrand']),
                           integral=abs(vals[1]-refs[1])/abs(refs[1]),
                           quadrature=abs(vals[1]-vals[0])/abs(vals[1]),
                           local_quadrature=abs(refs[1]-refs[0])/abs(refs[1]),
                           normalization=float(abs(wronskian/complex(ref['wronskian'])-1)))
            rows.append(dict(omega=omega,N=n,metrics=metrics,integrals=[[z.real,z.imag] for z in vals],
                             local_integrals=[[z.real,z.imag] for z in refs],
                             gate_pass=all(np.isfinite(z) and z<1e-6 for z in metrics.values())))
            arr = out/f'{omega}_{n}.npz'
            np.savez(arr,source=source,integrand=integrand,radial=v,derivative=dv,wronskian=wronskian)
            paths.append(arr)
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-6,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Corrected3360-node exterior radial quadrature; separate radial and source implementations but shared independently checked consistent trajectory/Jacobian. Source and radial arguments use same binary64 radius; no complete-source repair claim.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()

