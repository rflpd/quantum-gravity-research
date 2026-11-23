"""Fresh tighter-tolerance full-domain source comparison with unchanged gates."""
import hashlib
import json
from pathlib import Path
import tomllib

import mpmath as mp
import numpy as np

from direct_wave_isem_grid_compare_v2 import verify, smoothstep
from direct_wave_tail_isem_compare import full_source
from direct_wave_source_distribution_audit import literal_coefficients


def outer_source(radius,v,dv,c,omega,angular):
    a,e,l,w,lam,s0,s1 = [mp.mpf(x) for x in (.7,c['energy'],c['angular'],omega,angular['lam'],angular['s0'],angular['s1'])]
    r,v,dv = mp.mpf(float(radius)),mp.mpc(complex(v)),mp.mpc(complex(dv))
    delta = r*r-2*r+a*a
    k = (r*r+a*a)*w-2*a
    ddv = (2*(r-1)*dv-((k*k+4j*(r-1)*k)/delta-8j*w*r-lam)*v)/delta
    a0,a1,a2 = literal_coefficients(r,a,e,l,w,lam,s0,s1)
    return complex(a0*v-a1*dv+a2*ddv)


def main():
    mp.mp.dps = 60
    base = Path('data/derived')
    root = base/'direct-wave-tight-full-radial-v1'
    grid = base/'direct-wave-consistent-dense-track-v1'
    assert verify(root/'report.json')['status']=='complete'
    assert verify(grid/'report.json')['gate_pass']
    segments = json.loads((root/'segments.json').read_text())
    assert [s['name'] for s in segments]==['startup','exterior','nearhorizon','tail']
    cpath = base/'direct-wave-input-precision-v1/rebuilt.json'
    positive = base/'direct-wave-angular-gate-v1/report.json'
    negative = base/'direct-wave-frequency-gate-v1/angular.json'
    c = json.loads(cpath.read_text())
    paths = [Path(__file__),root/'report.json',root/'segments.json',grid/'report.json',cpath,positive,negative]
    paths.extend(Path('scripts')/p for p in ('direct_wave_isem_grid_compare_v2.py','direct_wave_tail_isem_compare.py','direct_wave_source_distribution_audit.py'))
    out = base/'direct-wave-tight-full-comparison-v1'
    out.mkdir(exist_ok=False)
    rows,totals = [],[]
    for omega in (.5,-.5):
        angular = (next(r['runs'][-1] for r in json.loads(positive.read_text())['rows'] if r['c']==.35)
                   if omega==.5 else next(r['high'] for r in json.loads(negative.read_text()) if r['omega']==omega))
        for n in (64,80):
            path = root/f'{omega}_{n}'/'radial.toml'
            paths.append(path)
            data = tomllib.loads(path.read_text())
            assert data['status']=='complete' and data['omega']==omega and data['N']==n and data['tolerance']==1e-14
            assert data['direct_P_present'] and data['GSN_solution_missing'] and not data['selector_used'] and not data['warnings'].strip()
            assert data['matching_metadata']['N_candidates']==[n] and data['matching_metadata']['split_mismatch']<1e-8
            assert data['normalization']=='UNIT_TEUKOLSKY_TRANS' and abs(complex(*data['transmission'])-1)<1e-12
            assert abs(complex(*data['lambda'])-angular['lam'])<1e-10
            assert len(data['values'])==len(data['derivatives'])==len(data['coordinates'])==5424
            w = 2j*omega*complex(*data['incidence'])
            iv,lv,iq,lq = [],[],[],[]
            for segment in segments:
                name = segment['name']
                nodepath = grid/f'{name}.npz'
                nodes = np.load(nodepath)
                sl = slice(segment['start'],segment['stop'])
                mode = segment['mode']
                expected = nodes['radii' if mode=='radius' else 'gaps'].astype(float)
                assert np.array_equal(data['coordinates'][sl],expected)
                assert all(m==mode for m in data['coordinate_modes'][sl])
                if mode=='radius':
                    localroot = base/f'direct-wave-consistent-{name}-local-v1'
                    assert verify(localroot/'report.json')['status']=='complete'
                    lp = localroot/f'{omega}.npz'
                else:
                    localroot = base/'direct-wave-consistent-inner-comparison-v1'
                    assert verify(localroot/'report.json')['gate_pass']
                    lp = localroot/f'{name}_{omega}_48.npz'
                ref = np.load(lp)
                paths.extend([nodepath,lp,localroot/'report.json'])
                local_integrand = ref['integrand' if mode=='radius' else 'local_integrand']
                v,dv = [np.array([complex(*z) for z in data[key][sl]]) for key in ('values','derivatives')]
                source = np.array([outer_source(x,z,dz,c,omega,angular) if mode=='radius' else full_source(x,z,dz,c,omega,angular,60)
                                   for x,z,dz in zip(expected,v,dv)])
                window = smoothstep(nodes['states'][0]/60)
                if mode=='gap':
                    kroot = np.sqrt(1-.7**2)
                    rp,rm = 1+kroot,1-kroot
                    star = rp+expected+rp/kroot*np.log(expected/2)-rm/kroot*np.log((expected+2*kroot)/2)
                    window *= smoothstep((75+star)/55)
                integrand = source*nodes['jacobian']*window*np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))/w
                def integrate(values):
                    return [complex(np.sum(nodes['weights'][nodes['orders']==o]*values[nodes['orders']==o])) for o in sorted(set(nodes['orders']))]
                vals,refs = integrate(integrand),integrate(local_integrand)
                assert len(vals)==len(refs)==2
                metrics = dict(pointwise=float(np.max(abs(integrand-local_integrand)/np.maximum(abs(local_integrand),1e-100))),
                               integral=abs(vals[1]-refs[1])/abs(refs[1]),quadrature=abs(vals[1]-vals[0])/abs(vals[1]),
                               local_quadrature=abs(refs[1]-refs[0])/abs(refs[1]))
                row = dict(segment=name,omega=omega,N=n,metrics=metrics,integrals=[[z.real,z.imag] for z in vals],
                           local_integrals=[[z.real,z.imag] for z in refs],gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics.values()))
                rows.append(row)
                iv.append(vals[1]); lv.append(refs[1]); iq.append(abs(vals[1]-vals[0])); lq.append(abs(refs[1]-refs[0]))
                arr = out/f'{name}_{omega}_{n}.npz'
                np.savez(arr,source=source,integrand=integrand,wronskian=w)
                paths.append(arr)
            zi,zl = sum(iv),sum(lv)
            metrics = dict(total_difference=abs(zi-zl)/abs(zl),segment_difference_envelope=sum(abs(a-b) for a,b in zip(iv,lv))/abs(zl),
                           summed_quadrature_changes=sum(iq)/abs(zl),local_summed_quadrature_changes=sum(lq)/abs(zl))
            total = dict(omega=omega,N=n,independent_total=[zi.real,zi.imag],local_total=[zl.real,zl.imag],metrics=metrics,
                         gate_pass=all(np.isfinite(x) and x<1e-6 for x in metrics.values()))
            totals.append(total)
            print(json.dumps(total),flush=True)
    refinement = []
    for omega in (.5,-.5):
        a,b = [complex(*r['independent_total']) for r in totals if r['omega']==omega]
        error = abs(a-b)/abs(b)
        refinement.append(dict(omega=omega,relative_change=error,gate_pass=bool(np.isfinite(error) and error<1e-6)))
    report = dict(rows=rows,totals=totals,refinement=refinement,relative_threshold=1e-6,
                  gate_pass=all(r['gate_pass'] for r in rows+totals+refinement),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Fresh5424-node tol1e-14 ISEM at two frequencies/two resolutions, separately assembled source versus verified local arrays; shared crosschecked trajectory. All original aggregate disagreement/envelope checks retained. Observed numerical agreement, not rigorous bound/full waveform or new physics.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(gate_pass=report['gate_pass'],refinement=refinement)),flush=True)


if __name__ == '__main__':
    main()
