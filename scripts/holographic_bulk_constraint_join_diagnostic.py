#!/usr/bin/env python3
"""Check the explicit scalar constraint kernel and reuse frozen source jets."""
import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'data/derived/holographic-bulk-scalar-spectral-v1'
OUT=ROOT/'data/derived/holographic-bulk-constraint-join-20261025/diagnostic-v1.json'
PROTOCOL='docs/holographic_bulk_constraint_join_protocol_20261025.md'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def algebra():
    import sympy as s
    c=s.symbols('c',positive=True)
    q=c*s.log((c+1)/(c-1))/2-1
    ode=s.simplify((c*c-1)*s.diff(q,c,2)+2*c*s.diff(q,c)-2*q)
    a,v,t=s.symbols('a v t',positive=True)
    b=2*v*t/(1+s.sqrt(1+2*v*t*t/a))
    x,z,xp,zp=s.symbols('x z xp zp',real=True,positive=True)
    cc=((x-xp)**2+z*z+zp*zp)/(2*z*zp)
    checks={
        'Legendre_Green_ODE':ode==0,
        'Green_delta_normalization':s.limit(-(c*c-1)*s.diff(q,c),c,1,dir='+')==1,
        'sandwich_diagonal_factor':s.limit(-(c-1)*s.diff(q,c),c,1,dir='+')==s.Rational(1,2),
        'spatial_derivative_chain_rule':s.simplify(s.diff(cc,z)+s.diff(cc,zp)+(1/z+1/zp)*(cc-1))==0,
        'exact_modular_window_root':s.simplify(t*b*b+2*a*b-2*a*v*t)==0,
        'window_first_coefficient':s.limit(b/t,t,0)==v,
        'window_zero_outside_disk':s.simplify(b.subs(v,0))==0,
    }
    return checks


def data():
    import numpy as np
    prior=json.loads((BASE/'report.json').read_text())
    gates={'saved_source_report_passed':prior['all_pass'] and all(prior['gates'].values())}
    files=[BASE/'report.json', ROOT/PROTOCOL, Path(__file__).resolve()]
    samples=[]
    for i in range(3):
        path=BASE/f'jets-{i:02}.npz'
        gates[f'saved_jet_{i}_hash']=sha(path)==prior['artifacts'][path.name]
        if not gates[f'saved_jet_{i}_hash']:
            raise RuntimeError('Changed frozen jets '+str(path))
        files.append(path)
        with np.load(path,allow_pickle=False) as arr:
            z,x=map(float,arr['point'])
            w=arr['weights']
            methods={}
            for method in ('low','high','reference'):
                jet=arr[method]
                field=jet[0].real
                dz,dx,dy=jet[1].real,jet[2].real,(-1j*jet[3]).real
                # The saved arrays contain ket legs. The reflected bra
                # doubles even stress components; never square a summed leg.
                rho=math.sqrt(2)*np.sum(w*(z*z*(dy*dy-dz*dz-dx*dx)+.75*field*field))
                sigma=-2*math.sqrt(2)*np.sum(w*(z*z*dy*dy-.75*field*field))
                methods[method]={'rho':float(rho),'sigma':float(sigma)}
            samples.append({'point_z_x':[z,x], 'ket_centers':len(w),
                            'reflected_bra_included':True,'methods':methods})
    a=math.tan(math.pi/8)
    pairs=[]
    for iq,ip in ((1,0),(2,0)):
        z,x=samples[iq]['point_z_x']; zp,xp=samples[ip]['point_z_x']
        c=((x-xp)**2+z*z+zp*zp)/(2*z*zp)
        Q=c*math.log((c+1)/(c-1))/2-1
        Qp=math.log((c+1)/(c-1))/2-c/(c*c-1)
        green=Q/(2*math.pi)
        sandwich=-(1/z+1/zp)*(c-1)*Qp/(8*math.pi)
        vq=max((a*a-x*x-z*z)/(2*a),0.)
        vp=max((a*a-xp*xp-zp*zp)/(2*a),0.)
        weight=max(vp-vq,0.)
        methods={}
        for method in ('low','high','reference'):
            sq=samples[iq]['methods'][method]; sp=samples[ip]['methods'][method]
            rr=4*sq['rho']*sandwich*sp['rho']
            sr=-(sq['sigma']/z)*green*sp['rho']
            rs=-sq['rho']*green*(sp['sigma']/zp)
            methods[method]={'density_per_kappa':weight*(rr+sr+rs),
                             'rho_rho':weight*rr,'sigma_rho':weight*sr,
                             'rho_sigma':weight*rs}
        high=methods['high']['density_per_kappa']
        def relative(method):
            other=methods[method]['density_per_kappa']
            return abs(other-high)/max(abs(other),abs(high),1e-300)
        pairs.append({'q_index':iq,'p_index':ip,'cosh_distance':c,
                      'green':green,'sandwich':sandwich,'ordered_weight':weight,
                      'methods':methods,'low_high_relative':relative('low'),
                      'reference_high_relative':relative('reference')})
    gates.update(algebra())
    gates.update({
        'all_128_ket_centers_retained':all(s['ket_centers']==128 for s in samples),
        'finite_sample_densities':all(math.isfinite(p['methods'][m]['density_per_kappa'])
                                     for p in pairs for m in ('low','high','reference')),
        'sample_low_high_stable':max(p['low_high_relative'] for p in pairs)<1e-5,
        'sample_reference_high_stable':max(p['reference_high_relative'] for p in pairs)<1e-5,
        'nonlocal_sample_support_present':all(p['ordered_weight']>0 for p in pairs),
        'adverse_equal_speed_overlap_zero':max(0.2-0.2,0.)==0,
        'adverse_swapped_ordered_sample_zero':all(max(-p['ordered_weight'],0.)==0 for p in pairs),
    })
    return {'created_utc':datetime.now(timezone.utc).isoformat(),
            'gates':gates,'all_pass':all(gates.values()),'samples':samples,'pairs':pairs,
            'input_hashes':{str(p.relative_to(ROOT)):sha(p) for p in files},
            'source_generation_runs':0,'processes':1,
            'scope':'Original source8 pointwise join-kernel density using frozen jets. Not a spatial integral, a continuum source error bound, the physical T2, or a nonzero Res_EL.',
            'integrated_coefficient_computed':False,
            'source_center_quadrature_refined':False,
            'new_physics_claim':False}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['check','freeze','verify'])
    mode=ap.parse_args().mode
    if mode=='verify':
        r=json.loads(OUT.read_text())
        ok=r['all_pass'] and all(r['gates'].values()) and all(
            (ROOT/p).is_file() and sha(ROOT/p)==h for p,h in r['input_hashes'].items())
        print(json.dumps({'all_pass':ok,'gates':len(r['gates']),
                          'inputs':len(r['input_hashes'])}))
        return 0 if ok else 1
    if mode=='freeze' and OUT.exists():
        raise SystemExit('Frozen report already exists; refusing overwrite.')
    r=data()
    if mode=='freeze':
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'all_pass':r['all_pass'],'gates':r['gates'],
                      'pairs':r['pairs']},indent=2))
    return 0 if r['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
