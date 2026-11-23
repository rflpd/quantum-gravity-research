"""Separately assembled unreduced-source interval with independent trajectory/radial data."""
import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import tomllib

import mpmath as mp
import numpy as np

from direct_wave_source_distribution_audit import literal_coefficients


def verify(path):
    report = json.loads(path.read_text())
    for name,digest in report['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    return report


def smoothstep(x):
    x = np.clip(x,0,1)
    return x**4*(35+x*(-84+x*(70-20*x)))


def main(n):
    assert n in (32,48)
    mp.mp.dps = 60
    inp = Path('data/derived/direct-wave-nearhorizon-input-v1')
    julia = Path('data/derived/direct-wave-isem-grid-v1')
    local = Path('data/derived/direct-wave-nearhorizon-local-v1')
    solver_path = Path('scripts/direct_wave_isem_grid.jl')
    assert '-2,2,omega>0 ? 2 : -2,.7,abs(omega),IN;defaults...' in solver_path.read_text()
    input_report = verify(inp/'report.json')
    assert input_report['gate_pass']
    assert verify(julia/'report.json')['status']=='complete'
    assert verify(local/'report.json')['status']=='complete'
    distribution = Path('data/derived/direct-wave-source-distribution-refinement-v1/report.json')
    assert verify(distribution)['gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    positive = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    negative = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    c = json.loads(cpath.read_text())
    data = np.load(inp/'nodes.npz')
    radii, weights, orders, times, phases = (data[k] for k in ('radii','weights','orders','times','phases'))
    assert len(radii)==input_report['nodes'] and np.all(weights>0)
    assert set(orders.tolist())=={16,32}
    for order in (16,32):
        assert np.count_nonzero(orders==order)==input_report['panels']*order
        assert abs(np.sum(weights[orders==order])-input_report['log_span'])<1e-13
    out = Path(f'data/derived/direct-wave-nearhorizon-isem-n{n}-v2')
    out.mkdir(exist_ok=False)
    rows = []
    paths = [Path(__file__),solver_path,Path('scripts/direct_wave_source_distribution_audit.py'),distribution,
             inp/'report.json',julia/'report.json',local/'report.json',inp/'nodes.npz',cpath,positive,negative]
    for omega in (.5,-.5):
        path = julia/f'{omega}_{n}'/'radial.toml'
        paths.append(path)
        independent = tomllib.loads(path.read_text())
        assert independent['status']=='complete' and independent['omega']==omega
        assert independent['method']=='ISEM-explicit-controls' and independent['N']==n
        assert independent['direct_P_present'] and independent['GSN_solution_missing']
        assert not independent['selector_used'] and not independent['warnings'].strip()
        assert independent['matching_metadata']['N']==n
        assert independent['matching_metadata']['N_candidates']==[n]
        assert independent['matching_metadata']['split_mismatch']<1e-8
        assert independent['normalization']=='UNIT_TEUKOLSKY_TRANS'
        assert Path(independent['module_path']).resolve()==Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()
        assert np.array_equal(independent['radii'],radii)
        angular = (next(r['runs'][-1] for r in json.loads(positive.read_text())['rows'] if r['c']==.35)
                   if omega==.5 else next(r['high'] for r in json.loads(negative.read_text()) if r['omega']==omega))
        assert abs(complex(*independent['lambda'])-angular['lam'])<1e-10
        assert abs(complex(*independent['transmission'])-1)<1e-12
        wronskian = 2j*omega*complex(*independent['incidence'])
        radial = np.array([complex(*z) for z in independent['values']])
        derivative = np.array([complex(*z) for z in independent['derivatives']])
        args = [mp.mpf(x) for x in (.7,c['energy'],c['angular'],omega,
                                  angular['lam'],angular['s0'],angular['s1'])]
        a,e,l,w,lam,_,_ = args
        source,jacobian = [],[]
        for r,v,dv,gap in zip(radii,radial,derivative,data['gaps']):
            r,v,dv = mp.mpf(float(r)),mp.mpc(complex(v)),mp.mpc(complex(dv))
            delta = r*r-2*r+a*a
            k = (r*r+a*a)*w-2*a
            potential = (k*k+4j*(r-1)*k)/delta-8j*w*r-lam
            ddv = (2*(r-1)*dv-potential*v)/delta
            a0,a1,a2 = literal_coefficients(r,*args)
            source.append(complex(a0*v-a1*dv+a2*ddv))
            p = e*(r*r+a*a)-a*l
            cap = r*r+(l-a*e)**2
            tcap = a*(l-a*e)+(r*r+a*a)*p/delta
            assert p*p-delta*cap>0
            jacobian.append(float(mp.mpf(float(gap))*tcap/mp.sqrt(p*p-delta*cap)))
        source,jacobian = np.array(source),np.array(jacobian)
        root = np.sqrt(1-.7**2)
        rp,rm = 1+root,1-root
        star = radii+rp/root*np.log((radii-rp)/2)-rm/root*np.log((radii-rm)/2)
        win = smoothstep(times/60)*(1-smoothstep((-star-20)/55))
        integrand = source*jacobian*win*np.exp(1j*(omega*times-2*phases))/wronskian
        refpath = local/f'{omega}.npz'
        paths.append(refpath)
        ref = np.load(refpath)
        values = [np.sum(weights[orders==order]*integrand[orders==order]) for order in (16,32)]
        local_values = [np.sum(weights[orders==order]*ref['integrand'][orders==order]) for order in (16,32)]
        differences = [float(abs(a-b)/abs(b)) for a,b in zip(values,local_values)]
        refinement = float(abs(values[1]-values[0])/abs(values[1]))
        local_refinement = float(abs(local_values[1]-local_values[0])/abs(local_values[1]))
        pointwise = float(np.max(abs(integrand-ref['integrand'])/np.maximum(abs(ref['integrand']),1e-100)))
        werror = float(abs(wronskian/complex(ref['wronskian'])-1))
        result = dict(omega=omega,integrals=[[z.real,z.imag] for z in values],
                      local_integrals=[[z.real,z.imag] for z in local_values],
                      relative_integral_differences=differences,
                      quadrature_relative_change=refinement,local_quadrature_relative_change=local_refinement,
                      maximum_pointwise_difference=pointwise,wronskian_relative_difference=werror,
                      max_jacobian_relative_difference=float(np.max(abs(jacobian/ref['jacobian']-1))),
                      maximum_window_absolute_difference=float(np.max(abs(win-ref['window']))))
        metrics = differences+[refinement,local_refinement,pointwise,werror]
        result['gate_pass'] = bool(all(np.isfinite(x) and x<1e-6 for x in metrics))
        rows.append(result)
        arrays = out/f'{omega}.npz'
        np.savez(arrays,integrand=integrand,source=source,jacobian=jacobian,window=win,wronskian=wronskian)
        paths.append(arrays)
        print(json.dumps(result),flush=True)
    report = dict(N=n,method='ISEM-explicit-controls',rows=rows,gate_pass=all(r['gate_pass'] for r in rows),relative_threshold=1e-6,
                  packages={name:version(name) for name in ('numpy','scipy','mpmath')},
                  gap_interval=[1e-5,1.8-c['rp']],measure='log gap',quadrature_orders=[16,32],panels=input_report['panels'],mp_dps=60,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Two-frequency near-horizon direct source versus production regularized source with independent trajectory/radial implementations and separately transcribed unreduced source. Shared angular inputs and GR equations; not the full plunge or waveform.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(gate_pass=report['gate_pass'])),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--N',type=int,choices=(32,48),required=True)
    main(parser.parse_args().N)

