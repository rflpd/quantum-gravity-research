"""Explicit-gap radial and source pilot, with independent unreduced assembly."""
import hashlib
import json
from pathlib import Path
import tomllib

import mpmath as mp
import numpy as np

from direct_wave_horizon_series import series
from direct_wave_regular_source import regular_source
from direct_wave_source_distribution_audit import literal_coefficients
from direct_wave_isem_grid_compare_v2 import verify


def full_source(gap,v,dv,c,omega,angular,dps):
    with mp.workdps(dps):
        a,e,l,w,lam,s0,s1 = [mp.mpf(x) for x in
            (c['spin'],c['energy'],c['angular'],omega,angular['lam'],angular['s0'],angular['s1'])]
        root = mp.sqrt(1-a*a)
        g = mp.mpf(float(gap))
        r = 1+root+g
        delta = g*(2*root+g)
        v,dv = mp.mpc(complex(v)),mp.mpc(complex(dv))
        k = (r*r+a*a)*w-2*a
        potential = (k*k+4j*(r-1)*k)/delta-8j*w*r-lam
        ddv = (2*(r-1)*dv-potential*v)/delta
        a0,a1,a2 = literal_coefficients(r,a,e,l,w,lam,s0,s1)
        return complex(a0*v-a1*dv+a2*ddv)


def main():
    root = Path('data/derived/direct-wave-tail-isem-v1')
    assert verify(root/'report.json')['status']=='complete'
    trackpath = Path('data/derived/direct-wave-tail-loggap-track-v1/report.json')
    assert verify(trackpath)['gate_pass']
    localpath = Path('data/derived/direct-wave-nearhorizon-local-v1/report.json')
    assert verify(localpath)['status']=='complete'
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    positive = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    negative = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    paths = [Path(__file__),root/'report.json',trackpath,localpath,cpath,positive,negative]
    paths.extend(Path('scripts')/p for p in ('direct_wave_horizon_series.py',
        'direct_wave_regular_source.py','direct_wave_source_distribution_audit.py','direct_wave_isem_grid_compare_v2.py'))
    out = Path('data/derived/direct-wave-tail-isem-comparison-v1')
    out.mkdir(exist_ok=False)
    rows,refinements = [],[]
    for omega in (.5,-.5):
        angular = (next(r['runs'][-1] for r in json.loads(positive.read_text())['rows'] if r['c']==.35)
                   if omega==.5 else next(r['high'] for r in json.loads(negative.read_text()) if r['omega']==omega))
        local_arrays = localpath.parent/f'{omega}.npz'
        paths.append(local_arrays)
        wronskian = complex(np.load(local_arrays)['wronskian'])
        cases = []
        for n in (32,48):
            path = root/f'{omega}_{n}'/'radial.toml'
            paths.append(path)
            data = tomllib.loads(path.read_text())
            assert data['status']=='complete' and data['coordinate']=='explicit-gap-x'
            assert data['N']==n and data['omega']==omega
            assert data['direct_P_present'] and data['GSN_solution_missing'] and not data['selector_used']
            assert not data['warnings'].strip()
            assert data['normalization']=='UNIT_TEUKOLSKY_TRANS'
            assert data['matching_metadata']['N_candidates']==[n]
            assert data['matching_metadata']['split_mismatch']<1e-8
            assert abs(complex(*data['lambda'])-angular['lam'])<1e-10
            assert abs(complex(*data['transmission'])-1)<1e-12
            gap = np.array(data['gaps'])
            assert np.array_equal(gap,np.loadtxt(root/'gaps.txt'))
            r = c['rp']+gap
            kroot = np.sqrt(1-c['spin']**2)
            delta = gap*(2*kroot+gap)
            star = r+c['rp']/kroot*np.log(gap/2)-(2-c['rp'])/kroot*np.log((2*kroot+gap)/2)
            kh = omega-2*c['omega_h']
            h = series(.7,omega,2,angular['lam'],12)
            phase = np.exp(-1j*kh*star)
            vref = delta**2*phase*h(gap)
            dref = phase*delta*((4*(r-1)-1j*kh*(r*r+.49))*h(gap)+delta*h.deriv()(gap))
            v = np.array([complex(*z) for z in data['values']])
            dv = np.array([complex(*z) for z in data['derivatives']])
            sources = [np.array([full_source(g,x,dx,c,omega,angular,dps) for g,x,dx in zip(gap,v,dv)])
                       for dps in (60,90)]
            args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
            local = np.array([regular_source(g,*args,h(g),h.deriv()(g)) for g in gap])
            def relative(a,b):
                return float(np.max(abs(a-b)/np.maximum(abs(b),1e-100)))
            metrics = dict(radial=relative(v,vref),derivative=relative(dv,dref),
                           source=relative(sources[1],local),source_precision_change=relative(*sources),
                           normalization=float(abs((2j*omega*complex(*data['incidence']))/wronskian-1)))
            rows.append(dict(omega=omega,N=n,metrics=metrics,
                             gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics.values())))
            arrpath = out/f'{omega}_{n}.npz'
            np.savez(arrpath,gaps=gap,radial=v,derivative=dv,local_radial=vref,local_derivative=dref,
                     source=sources[1],local_source=local)
            paths.append(arrpath)
            cases.append((v,dv,sources[1]))
        changes = [relative(a,b) for a,b in zip(*cases)]
        refinements.append(dict(omega=omega,changes=changes,
                               gate_pass=all(np.isfinite(x) and x<1e-6 for x in changes)))
    report = dict(rows=rows,refinements=refinements,relative_threshold=1e-6,
                  gate_pass=all(r['gate_pass'] for r in rows+refinements),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Eleven explicit-gap radial/source points, two frequencies and N levels; source precision60/90digits. No integrated tail, phase-weighted dense grid or full-source validation.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'}),flush=True)


if __name__ == '__main__':
    main()
