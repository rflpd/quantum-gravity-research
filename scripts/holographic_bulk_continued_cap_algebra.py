#!/usr/bin/env python3
"""Exact CB11--13 component checks; not a contour or entropy calculation.

Protocol: use arbitrary symmetric 3x3 tensors and Lorentz signature
(-++); compare the covariant current conversion with independent ADM
momentum trace subtraction; check the tensor Wick map and an omitted-
gauge-term adverse control. No source generation or fitted values.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-continued-cap-20261025/algebra-v1.json'
INPUTS=['docs/holographic_bulk_continued_cap_argument_20261025.md',
        'docs/holographic_bulk_continued_cap_action_review_20261025.md',
        'docs/holographic_bulk_continued_cap_domain_review_20261025.md',
        str(Path(__file__).resolve().relative_to(ROOT))]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def sym(prefix):
    a,b,c,d,e,f=s.symbols(prefix+'0:6')
    return s.Matrix([[a,b,c],[b,d,e],[c,e,f]])


def contract(h,k,g):
    return s.trace(g*h*g*k)


def spatial(h,k,rho):
    return sum(h[i,j]*(k[i,j]-(rho if i==j else 0))
               for i in (1,2) for j in (1,2))/2


def checks():
    h,k=sym('h'),sym('k')
    eta=s.diag(-1,1,1)
    n=s.Matrix([1,0,0])
    rho=k[0,0]
    barh=h-eta*s.trace(eta*h)/2
    gauge=(n.T*eta*(eta*barh*eta)*(k*n))[0]
    minimal=contract(h,k,eta)/2
    target=spatial(h,k,rho)
    f,kap=s.symbols('f kappa',nonzero=True)
    kinv=k-eta*s.trace(eta*k)
    dk=kap*f*kinv[1:3,1:3]
    pi=(dk-s.eye(2)*s.trace(dk))/(2*kap)
    pi_target=f*(k[1:3,1:3]-s.eye(2)*rho)/2
    wick=s.diag(s.I,1,1)
    hl,kl=wick*h*wick,wick*k*wick
    euclid_sp=sum(h[i,j]*(k[i,j]+(k[0,0] if i==j else 0))
                  for i in (1,2) for j in (1,2))/2
    return {
        'EH_current_conversion_equals_spatial_source':s.simplify(minimal+gauge-target)==0,
        'independent_ADM_momentum_trace_subtraction':all(s.simplify(x)==0 for x in pi-pi_target),
        'Wick_preserves_full_bilinear_contraction':s.simplify(contract(hl,kl,eta)-contract(h,k,s.eye(3)))==0,
        'Wick_flips_normal_density_in_spatial_formula':s.simplify(spatial(hl,kl,kl[0,0])-euclid_sp)==0,
        'adverse_omitted_gauge_volume_is_not_identity':s.expand(minimal-target)!=0,
    }


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['check','freeze','verify'])
    mode=ap.parse_args().mode
    if mode=='verify':
        d=json.loads(OUT.read_text())
        ok=d['all_pass'] and all(d['checks'].values()) and all(
            (ROOT/p).is_file() and sha(ROOT/p)==v for p,v in d['input_hashes'].items())
        print(json.dumps({'all_pass':ok,'checks':len(d['checks']),
                          'inputs':len(d['input_hashes'])}))
        return 0 if ok else 1
    if mode=='freeze' and OUT.exists():
        raise SystemExit('Frozen report exists; refusing overwrite.')
    c=checks()
    d={'created_utc':datetime.now(timezone.utc).isoformat(),
       'all_pass':all(c.values()),'checks':c,
       'scope':'Exact local tensor algebra only. Does not establish source limits, bank sewing, RT domains, a nonzero integral or physical entropy.',
       'input_hashes':{p:sha(ROOT/p) for p in INPUTS},
       'source_generation_runs':0,'physical_entropy_computed':False}
    if mode=='freeze':
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(d,indent=2)+'\n')
    print(json.dumps({'all_pass':d['all_pass'],'checks':c},indent=2))
    return 0 if d['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
