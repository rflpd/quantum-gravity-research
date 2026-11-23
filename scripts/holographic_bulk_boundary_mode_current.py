#!/usr/bin/env python3
"""Derive the canonical EH current for cutoff boundary diffeomorphisms."""
import hashlib
import json
from pathlib import Path
import time
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-boundary-mode-current-v1'


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    started=time.monotonic()
    OUT.mkdir(exist_ok=False)
    names=['scripts/holographic_bulk_boundary_mode_current.py',
           'docs/holographic_bulk_boundary_mode_current_protocol_20261024.md',
           'docs/holographic_bulk_radial_contact_candidate_20261024.md',
           'data/derived/holographic-bulk-radial-contact-algebra-v1/report.json',
           'docs/holographic_bulk_physical_action_review_20261004.md']
    inputs={n:sha(ROOT/n) for n in names}
    (OUT/'script.py').write_bytes(Path(__file__).read_bytes())
    z,k,kap=s.symbols('z k kappa',positive=True)
    chi=s.Function('chi')(z)
    g=s.diag(-1,1,1)/z**2
    inv=s.diag(-1,1,1)*z**2
    sqrtg=z**-3

    def d(value,axis,sign=0):
        return s.diff(value,z) if axis==1 else s.I*sign*k*value

    gam={}
    for a in range(3):
        for b in range(3):
            for c in range(3):
                val=s.simplify(sum(inv[a,r]*(d(g[r,c],b)+d(g[r,b],c)-d(g[b,c],r))/2
                                   for r in range(3)))
                if val:gam[a,b,c]=val

    def metric(sign):
        vec=chi*s.Matrix([s.Rational(1,2)-z*z*k*k/4,
                          z*s.I*sign*k/2,s.Rational(1,2)+z*z*k*k/4])
        return s.Matrix(3,3,lambda a,b:s.simplify(sum(vec[c]*d(g[a,b],c)+
                     g[c,b]*d(vec[c],a,sign)+g[a,c]*d(vec[c],b,sign)
                     for c in range(3))))

    def covder(h,sign):
        return {(b,c,d0):s.simplify(d(h[c,d0],b,sign)-sum(
                gam.get((e,b,c),0)*h[e,d0]+gam.get((e,b,d0),0)*h[c,e]
                for e in range(3))) for b in range(3) for c in range(3) for d0 in range(3)}

    h1,h2=metric(1),metric(-1)
    dh1,dh2=covder(h1,1),covder(h2,-1)

    def variation(h,dh,hvar,dhvar):
        up=inv*hvar*inv
        trace=s.trace(inv*hvar)
        dgam={(e,b,c):s.simplify(sum(inv[e,r]*(dhvar[b,c,r]+dhvar[c,b,r]-dhvar[r,b,c])/2
                        for r in range(3))) for e in range(3) for b in range(3) for c in range(3)}
        ans=[]
        for a in range(3):
            value=0
            for b in range(3):
                for c in range(3):
                    for d0 in range(3):
                        coeff=inv[a,c]*inv[b,d0]-inv[a,b]*inv[c,d0]
                        dc=(-up[a,c]*inv[b,d0]-inv[a,c]*up[b,d0]+
                             up[a,b]*inv[c,d0]+inv[a,b]*up[c,d0])
                        dconn=-sum(dgam[e,b,c]*h[e,d0]+dgam[e,b,d0]*h[c,e] for e in range(3))
                        value+=(trace*coeff/2+dc)*dh[b,c,d0]+coeff*dconn
            ans.append(s.factor(sqrtg*value/(2*kap)))
        return s.Matrix(ans)

    current=s.simplify(variation(h1,dh1,h2,dh2)-variation(h2,dh2,h1,dh1))
    # Direct comparison to all five terms of the old P tensor, with its
    # explicitly recorded 1/kappa normalization; multiply by sqrt(-g).
    pcurrent=[]
    for a in range(3):
        value=0
        for b in range(3):
            for c in range(3):
                for dd in range(3):
                    for e in range(3):
                        for f in range(3):
                            pp=(inv[a,e]*inv[b,f]*inv[c,dd]-inv[a,dd]*inv[b,e]*inv[c,f]/2-
                                inv[a,b]*inv[c,dd]*inv[e,f]/2-inv[a,e]*inv[b,c]*inv[f,dd]/2+
                                inv[a,dd]*inv[b,c]*inv[e,f]/2)
                            if pp:
                                value+=pp*(h1[b,c]*dh2[dd,e,f]-h2[b,c]*dh1[dd,e,f])
        pcurrent.append(s.factor(sqrtg*value/kap))
    pcurrent=s.Matrix(pcurrent)
    relation={label:all(s.simplify(v)==0 for v in current-factor*pcurrent)
              for label,factor in [('same',1),('half',s.Rational(1,2)),
                                  ('minus_half',-s.Rational(1,2)),('minus_same',-1)]}

    # Integrating the exact radial derivative of chi^2 gives its endpoint
    # factor chi(infinity)^2-chi(0)^2=-1; find the coefficient without fitting.
    coeff=s.simplify(current[0]/s.diff(chi**2,z))
    coefficient_constant=not coeff.has(chi,s.diff(chi,z),s.diff(chi,z,2),z)
    integrated=-coeff if coefficient_constant else None
    by_charge=s.I*k**3/(2*kap)  # -f2 f1'''/(2kappa), mode product=1
    scalar_charge=s.I*k**3/(2*kap) # sigma=-f'/(2sqrt(kappa)), orientation dot1*2-dot2*1
    uncut=[s.simplify(v.subs(chi,1).doit()) for v in current]
    checks={
        'uncut_current_zero':all(v==0 for v in uncut),
        'canonical_to_P_relation_unique':sum(relation.values())==1,
        'radial_density_is_constant_times_chi_squared_derivative':coefficient_constant,
        'integral_matches_Brown_York':integrated is not None and s.simplify(integrated-by_charge)==0,
        'integral_matches_boundary_scalar':integrated is not None and s.simplify(integrated-scalar_charge)==0,
        'inputs_unchanged':all(sha(ROOT/n)==h for n,h in inputs.items()),
    }
    report={'inputs':inputs,'checks':checks,'all_pass':all(checks.values()),
        'coordinates':['t','z','x'],'density_current':[str(v) for v in current],
        'literal_P_density':[str(v) for v in pcurrent], 'canonical_P_relation':relation,
        'density_coefficient_of_d_chi_squared':str(coeff),
        'integrated_current_density':str(integrated),'Brown_York_charge_density':str(by_charge),
        'boundary_scalar_charge_density':str(scalar_charge),'uncut_current':[str(v) for v in uncut],
        'h_plus':[[str(h1[a,b]) for b in range(3)] for a in range(3)],
        'seconds':time.monotonic()-started,'workers':1,
        'full_physical_covariance_established':False,'wedge_charge_evaluated':False,
        'selected_source_residual_computed':False,
        'artifacts':{'script.py':sha(OUT/'script.py')}}
    with (OUT/'report.json').open('x') as f:json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps({'all_pass':report['all_pass'],'checks':checks,
        'current':report['density_current'],'canonical_P_relation':relation,
        'integrated':str(integrated),'seconds':report['seconds']}),flush=True)
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':main()
