"""Consistent near-horizon/tail sources; independently assembled radial operators."""
import hashlib
import json
from pathlib import Path
import tomllib

import numpy as np
from scipy.special import betainc

from direct_wave_horizon_series import series
from direct_wave_regular_source import regular_source
from direct_wave_tail_isem_compare import full_source
from direct_wave_isem_grid_compare_v2 import verify, smoothstep


def main():
    grid = Path('data/derived/direct-wave-consistent-dense-track-v1')
    assert verify(grid/'report.json')['gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    positive = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    negative = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    c = json.loads(cpath.read_text())
    paths = [Path(__file__),grid/'report.json',cpath,positive,negative]
    paths.extend(Path('scripts')/p for p in ('direct_wave_horizon_series.py','direct_wave_regular_source.py',
        'direct_wave_tail_isem_compare.py','direct_wave_source_distribution_audit.py','direct_wave_isem_grid_compare_v2.py'))
    out = Path('data/derived/direct-wave-consistent-inner-comparison-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for segment,dirname in (('nearhorizon','direct-wave-consistent-near-radial-v1'),('tail','direct-wave-tail-grid-isem-v1')):
        radial = Path('data/derived')/dirname
        assert verify(radial/'report.json')['status']=='complete'
        nodepath = grid/f'{segment}.npz'
        nodes = np.load(nodepath)
        paths.extend([nodepath,radial/'report.json'])
        gap = nodes['gaps'].astype(float)
        assert len(gap)==(1008 if segment=='nearhorizon' else 960)
        root = np.sqrt(1-.7**2)
        rp,rm = 1+root,1-root
        star = rp+gap+rp/root*np.log(gap/2)-rm/root*np.log((gap+2*root)/2)
        complement = np.clip((75+star)/55,0,1)
        local_window = betainc(4,4,np.clip(nodes['states'][0]/60,0,1))*betainc(4,4,complement)
        independent_window = smoothstep(nodes['states'][0]/60)*smoothstep(complement)
        for omega in (.5,-.5):
            angular = (next(r['runs'][-1] for r in json.loads(positive.read_text())['rows'] if r['c']==.35)
                       if omega==.5 else next(r['high'] for r in json.loads(negative.read_text()) if r['omega']==omega))
            localpath = Path('data/derived/direct-wave-consistent-startup-local-v1')/f'{omega}.npz'
            assert verify(localpath.parent/'report.json')['status']=='complete'
            paths.extend([localpath,localpath.parent/'report.json'])
            local_w = complex(np.load(localpath)['wronskian'])
            args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
            localsources = []
            for order in (12,16):
                h = series(.7,omega,2,angular['lam'],order)
                localsources.append(np.array([regular_source(g,*args,h(g),h.deriv()(g)) for g in gap]))
            phase = np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))
            local_integrand = localsources[-1]*nodes['jacobian']*local_window*phase/local_w
            def rel(a,b):
                return float(np.max(abs(a-b)/np.maximum(abs(b),1e-100)))
            def integrate(a):
                return [complex(np.sum(nodes['weights'][nodes['orders']==o]*a[nodes['orders']==o])) for o in (16,32)]
            localvals = integrate(local_integrand)
            for n in (32,48):
                path = radial/f'{omega}_{n}'/'radial.toml'
                startup = Path('data/derived/direct-wave-consistent-startup-radial-v1')/f'{omega}_{n}'/'radial.toml'
                assert verify(startup.parent.parent/'report.json')['status']=='complete'
                paths.extend([path,startup,startup.parent.parent/'report.json'])
                data,normal = [tomllib.loads(p.read_text()) for p in (path,startup)]
                assert data['status']=='complete' and data['omega']==omega and data['N']==n
                assert data['coordinate']=='explicit-gap-x' and np.array_equal(data['gaps'],gap)
                assert data['incidence']==normal['incidence'] and data['lambda']==normal['lambda']
                assert data['direct_P_present'] and data['GSN_solution_missing'] and not data['selector_used']
                assert not data['warnings'].strip() and data['matching_metadata']['N_candidates']==[n]
                assert data['matching_metadata']['split_mismatch']<1e-8
                assert data['normalization']=='UNIT_TEUKOLSKY_TRANS' and abs(complex(*data['transmission'])-1)<1e-12
                assert abs(complex(*data['lambda'])-angular['lam'])<1e-10
                v,dv = [np.array([complex(*z) for z in data[key]]) for key in ('values','derivatives')]
                source = np.array([full_source(g,z,dz,c,omega,angular,60) for g,z,dz in zip(gap,v,dv)])
                w = 2j*omega*complex(*data['incidence'])
                integrand = source*nodes['jacobian']*independent_window*phase/w
                vals = integrate(integrand)
                metrics = dict(source=rel(source,localsources[-1]),series_refinement=rel(*localsources),
                               pointwise=rel(integrand,local_integrand),integral=abs(vals[-1]-localvals[-1])/abs(localvals[-1]),
                               quadrature=abs(vals[-1]-vals[0])/abs(vals[-1]),
                               local_quadrature=abs(localvals[-1]-localvals[0])/abs(localvals[-1]),
                               normalization=float(abs(w/local_w-1)))
                row = dict(segment=segment,omega=omega,N=n,metrics=metrics,
                           integrals=[[z.real,z.imag] for z in vals],local_integrals=[[z.real,z.imag] for z in localvals],
                           gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics.values()))
                rows.append(row)
                arr = out/f'{segment}_{omega}_{n}.npz'
                np.savez(arr,integrand=integrand,local_integrand=local_integrand,source=source,local_source=localsources[-1],wronskian=w)
                paths.append(arr)
                print(json.dumps(row),flush=True)
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-6,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Corrected shared-trajectory near-horizon and tail integrals. Fresh explicit-gap near radial; tail radial reused after exact coordinate and normalization checks. Independent unreduced source vs local series12/16 regular source; no aggregate validation yet.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
