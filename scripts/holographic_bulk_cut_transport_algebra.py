#!/usr/bin/env python3
"""Exact cut-generator and quantum canonical-contact checks."""
import argparse
import hashlib
import itertools
import json
import math
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'data/derived/holographic-bulk-cut-transport-20261025/algebra-v1.json'
INPUTS=['docs/holographic_bulk_'+name+'_20261025.md' for name in (
    'scalar_cut_generator','covariant_cut_domain_review',
    'transported_positive_cut_review','cut_transport_resource_review')]
INPUTS+=['scripts/holographic_bulk_cut_transport_algebra.py']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    checks={}
    def eq(name,left,right):
        checks[name]=bool(s.simplify(s.expand(left-right))==0)
    q1,q2,x=s.symbols('q1 q2 x',real=True)
    d1,d2,dx=s.symbols('d1 d2 dx',real=True)
    qs=(q1,q2,x); ds=(d1,d2,dx)
    def star(a,b):
        if a==0 or b==0:
            return s.Integer(0)
        degree=int(s.Poly(a,*ds).total_degree())
        result=s.Integer(0)
        for orders in itertools.product(range(degree+1),repeat=3):
            if sum(orders)>degree:
                continue
            da,db=a,b
            for i,n in enumerate(orders):
                if n:
                    da=s.diff(da,ds[i],n)
                    db=s.diff(db,qs[i],n)
            if da!=0 and db!=0:
                result+=da*db/s.Integer(math.prod(math.factorial(n) for n in orders))
        return s.expand(result)
    def comm(a,b):
        return star(a,b)-star(b,a)
    p1=-s.I*d1; p2=-s.I*d2; px=-s.I*dx
    # Noncommuting quadratic matter generators, solely a canonical
    # coefficient control. No finite oscillator matrix or source value.
    C=(star(x,px)+star(px,x))/2
    D=(px**2+x*x)/2
    K=star(q1,C)+star(p1,D)
    eq('full_transport_coordinate_first_jet',s.I*comm(K,q1),D)
    eq('full_transport_momentum_first_jet',s.I*comm(K,p1),-C)
    Q2=s.I*comm(K,D)/2
    P2=-s.I*comm(K,C)/2
    eq('full_transport_coordinate_second_jet',-comm(K,comm(K,q1))/2,Q2)
    eq('full_transport_momentum_second_jet',-comm(K,comm(K,p1))/2,P2)
    eq('canonical_bracket_at_first_order',comm(D,p1)-comm(q1,C),0)
    eq('canonical_bracket_at_second_order',comm(Q2,p1)+comm(q1,P2)-comm(D,C),0)
    checks['adverse_drop_second_order_contacts']=bool(s.expand(comm(D,C))!=0)

    c1=x*x/2; c2=px**2/2
    KK=q1*c1+q2*c2
    A12=s.I*comm(KK,c1)/2
    A22=s.I*comm(KK,c2)/2
    eq('restricted_connection_first_momentum',s.I*comm(KK,p1),-c1)
    eq('restricted_connection_second_momentum',-comm(KK,comm(KK,p1))/2,-A12)
    eq('restricted_connection_curvature',s.diff(A22,q1)-s.diff(A12,q2)-s.I*comm(c1,c2),0)
    checks['adverse_discard_connection_commutator']=bool(s.expand(comm(c1,c2))!=0)

    zz,xx,E,a,ff=s.symbols('z X E a f',positive=True)
    rr=E*zz
    vx=ff*s.exp(-rr)*(1+rr+rr**2)/2
    vz=s.I*ff*s.exp(-rr)*rr*(1+rr)/2
    normal=xx*vx/(a*zz)+vz/a
    expected=ff*s.exp(-rr)*((xx/zz)*(1+rr+rr**2)+s.I*rr*(1+rr))/(2*a)
    eq('actual_York_RT_normal_component',normal,expected)
    eq('actual_York_RT_midpoint',normal.subs({xx:0,zz:a}),s.I*ff*s.exp(-E*a)*(E*a)*(1+E*a)/(2*a))
    F=ff*s.exp(-rr)*(1+rr)/(2*zz)
    eq('actual_York_normal_displacement_midpoint',F.subs(zz,a),ff*s.exp(-E*a)*(1+E*a)/(2*a))

    # Independently integrate the actual geodesic row. The Lorentzian
    # boundary t index is raised before inserting h_zi or partial_i.
    rad=s.symbols('rad',positive=True)
    amp=s.I*E**3*ff*s.exp(-E*rad)
    hzz=-amp
    raised_hzt=-s.I*amp/2
    hzx=s.I*amp
    raised_dt_hzz=-s.I*E*hzz
    dx_hzz=s.I*E*hzz
    xi_z=s.integrate(rad*hzz,(rad,0,zz))*zz/2
    xi_t=s.integrate(rad**2*raised_hzt-rad*(zz**2-rad**2)*raised_dt_hzz/4,(rad,0,zz))
    xi_x=s.integrate(rad**2*hzx-rad*(zz**2-rad**2)*dx_hzz/4,(rad,0,zz))
    yt=ff*s.exp(-rr)*(1+rr)/2
    yx=vx; yz=vz
    pbht=ff*(s.Rational(1,2)-rr**2/4)
    pbhx=ff*(s.Rational(1,2)+rr**2/4)
    pbhz=s.I*rr*ff/2
    eq('actual_geodesic_row_residual_time',-xi_t+yt,pbht)
    eq('actual_geodesic_row_residual_space',-xi_x+yx,pbhx)
    eq('actual_geodesic_row_residual_radial',-xi_z+yz,pbhz)

    pp,ph,phx,phz,FF,vvx,vvz,mm=s.symbols('pi phi ph_x ph_z F vx vz m2',real=True)
    density=FF*(zz**2*pp**2+phx**2+phz**2+mm*ph**2/zz**2)/2+pp*(vvx*phx+vvz*phz)
    eq('scalar_generator_coordinate_density_factor',s.diff(density,pp),FF*zz**2*pp+vvx*phx+vvz*phz)
    eq('scalar_generator_x_boundary_flux_density',s.diff(density,phx),FF*phx+vvx*pp)
    eq('scalar_generator_z_boundary_flux_density',s.diff(density,phz),FF*phz+vvz*pp)
    return {'created_utc':datetime.now(timezone.utc).isoformat(),'sympy_version':s.__version__,
            'all_pass':all(checks.values()),'checks':checks,
            'input_hashes':{p:sha(ROOT/p) for p in INPUTS if (ROOT/p).exists()},
            'all_inputs_present':all((ROOT/p).is_file() for p in INPUTS),
            'scope':'Exact scalar-density, York RT-component and canonical quantum-contact checks. No source-integrated physical residual, continuum gravitational algebra or renormalized coefficient is certified.',
            'numerical_source_campaign':False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    args=parser.parse_args()
    if args.mode=='verify':
        data=json.loads(REPORT.read_text())
        checks={'recorded_checks':data['all_pass'] and all(data['checks'].values()),
                'inputs_complete':data['all_inputs_present'] and len(data['input_hashes'])==len(INPUTS),
                'input_hashes':all((ROOT/p).is_file() and sha(ROOT/p)==h for p,h in data['input_hashes'].items())}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks},indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode=='freeze' and REPORT.exists():
        raise SystemExit('Frozen report exists; do not overwrite.')
    data=calculate()
    if args.mode=='freeze':
        if not data['all_pass'] or not data['all_inputs_present']:
            print(json.dumps({'all_pass':False,'checks':data['checks'],'complete_inputs':data['all_inputs_present']},indent=2))
            return 1
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'all_pass':data['all_pass'],'checks':data['checks']},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
