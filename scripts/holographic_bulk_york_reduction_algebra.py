#!/usr/bin/env python3
"""Exact initial York/ADM and source-traction checks; no source campaign."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'data/derived/holographic-bulk-labelled-reduction-20261025/york-algebra-v1.json'
INPUTS=['docs/holographic_bulk_'+n+'_20261025.md' for n in (
    'initial_york_source_pairing','labelled_harmonic_reduction_review',
    'labelled_contour_reduction_review','canonical_constraint_reduction_review')]
INPUTS+=['scripts/holographic_bulk_york_reduction_algebra.py']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    checks={}
    def eq(name,lhs,rhs):
        residual=lhs-rhs
        vv=list(residual) if isinstance(residual,s.MatrixBase) else [residual]
        checks[name]=all(s.simplify(v)==0 for v in vv)
    E,z,t,x,kappa,a=s.symbols('E z t x kappa a',real=True,positive=True)
    coord=(t,x,z); spatial=(x,z); r=E*z
    f=s.exp(s.I*E*(t+x)); g=s.diag(-1,1,1)/z**2
    zy=f*s.exp(-r)*s.Matrix([1+r,1+r+r*r,s.I*r*(1+r)])/2
    zpb=f*s.Matrix([s.Rational(1,2)-r*r/4,s.Rational(1,2)+r*r/4,s.I*r/2])
    chi=s.exp(-r)*(1+r+r*r/2)
    h=s.Matrix(3,3,lambda i,j:sum(zy[k]*s.diff(g[i,j],coord[k])
      +g[k,j]*s.diff(zy[k],coord[i])+g[i,k]*s.diff(zy[k],coord[j]) for k in range(3))).applyfunc(s.simplify)
    amp=s.I*E**3*f*s.exp(-r)
    expected=amp*s.Matrix([[0,s.Rational(1,2),s.I/2],[s.Rational(1,2),1,s.I],[s.I/2,s.I,-1]])
    for i in range(3):
        for j in range(i,3):
            eq(f'full_York_Lie_component_{i}{j}',h[i,j],expected[i,j])
    difference=f*s.exp(-r)*s.Matrix([-r**3/4-r**4/8,r**3/4+r**4/8,s.I*r**3/4])
    eq('proper_vector_difference_all_components',chi*zpb-zy,difference)

    metric=s.eye(2)/z**2; inverse=s.eye(2)*z**2
    connection=[[[s.simplify(sum(inverse[i,d]*(s.diff(metric[d,k],spatial[j])
       +s.diff(metric[d,j],spatial[k])-s.diff(metric[j,k],spatial[d]))/2 for d in range(2)))
       for k in range(2)] for j in range(2)] for i in range(2)]
    def nabla_cov(v):
        return s.Matrix(2,2,lambda i,j:s.diff(v[j],spatial[i])
                        -sum(connection[k][i][j]*v[k] for k in range(2)))
    def div_tensor(q):
        return s.Matrix([s.simplify(sum(inverse[i,j]*(s.diff(q[i,k],spatial[j])
             -sum(connection[b][j][i]*q[b,k]+connection[b][j][k]*q[i,b] for b in range(2)))
             for i in range(2) for j in range(2))) for k in range(2)])
    def div_vector(vup):
        return s.simplify(z*z*sum(s.diff(vup[i]/z**2,spatial[i]) for i in range(2)))
    def contraction(q,p):
        return sum(q[i,j]*(inverse*p*inverse)[i,j] for i in range(2) for j in range(2))
    q=h[1:,1:]; shift=s.Matrix([h[0,1],h[0,2]])
    grad_shift=nabla_cov(shift)
    kval=(z*(q.diff(t)-grad_shift-grad_shift.T)/2).applyfunc(s.simplify)
    eq('future_ADM_momentum_with_shift',kval,s.I*q/2)
    eq('spatial_TT_trace',s.trace(inverse*q),0)
    eq('spatial_TT_divergence',div_tensor(q),s.zeros(2,1))
    ff=f*s.exp(-r)*(1+r)/(2*z)
    hess=nabla_cov(s.Matrix([s.diff(ff,c) for c in spatial]))
    eq('normal_deformation_generates_k',hess-metric*ff,kval)
    eq('charged_normal_extension_A0_zero',-s.trace(inverse*hess)+2*ff,0)
    norm=s.integrate(z*z*4*E**6*s.exp(-2*E*z),(z,0,s.oo))
    eq('unit_mode_H2_norm',norm,E**3)
    eq('normalized_mode_H2_norm',norm*2*kappa/E**3,2*kappa)
    norm_k=norm/4
    eq('canonical_pair_matches_original_normalization',-s.I*norm/(2*kappa),-s.I*E**3/(2*kappa))

    mdown=s.Matrix([x/(a*z),1/a])
    traction=(mdown.T*inverse*q*inverse)
    wanted=z**3*amp*(x+s.I*z)/a
    eq('RT_charged_traction_x',traction[0],wanted)
    eq('RT_charged_traction_z',traction[1],s.I*wanted)

    # Generic TT divergence equations used for initial-space completeness.
    uu=s.Function('u')(x,z); vv=s.Function('v')(x,z)
    qt=s.Matrix([[uu,vv],[vv,-uu]])
    eq('TT_Cauchy_Riemann_equations',div_tensor(qt),z*z*s.Matrix([
        s.diff(uu,x)+s.diff(vv,z),s.diff(vv,x)-s.diff(uu,z)]))

    # Explicit new on-shell effective-source/traction identity with arbitrary w.
    ww=s.Matrix([s.Function('w_x')(x,z),s.Function('w_z')(x,z)])
    dw=nabla_cov(ww)
    lw=dw+dw.T-metric*s.trace(inverse*dw)
    j=-div_tensor(lw)
    qdot=q.diff(t)
    qdotup=inverse*qdot*inverse
    lwup=inverse*lw*inverse
    n=1/z
    lhs=n*contraction(kval,lw)-div_vector(qdotup*ww)
    rhs=-(shift.T*inverse*j)[0]-div_vector(lwup*shift)
    eq('on_shell_shift_source_plus_fixed_traction',lhs,rhs)
    checks['adverse_dropping_lapse_gradient_volume']=s.simplify(
        -2*(s.Matrix([s.diff(n,c) for c in spatial]).T*inverse*kval*inverse*ww)[0]) != 0

    psi=s.symbols('psi',real=True)
    dp=s.symbols('Delta_psi',real=True)
    conformal=(-2-2*dp+2*s.exp(2*psi)).series(psi,0,3).removeO()
    eq('two_dimensional_conformal_potential_to_second_order',conformal,-2*dp+4*psi+4*psi**2)
    eq('constraint_constraint_ADM_pairing_zero',contraction(2*kappa*psi*metric,lw),0)
    nmod=(a*a-x*x-z*z)/(2*a*z)
    nmod_hess=nabla_cov(s.Matrix([s.diff(nmod,c) for c in spatial]))
    eq('original_unit_rapidity_lapse_static_identity',nmod_hess,nmod*metric)
    eq('original_modular_lapse_RT_zero',nmod.subs(x*x,a*a-z*z),0)

    # Exact ordered-word test: a finite Hermitian operator realization,
    # not an actual source discretization or a continuum KMS-domain proof.
    def evol(angle):
        return s.diag(s.Integer(2)**angle,s.Integer(3)**angle)
    def at(operator,angle):
        return evol(angle)*operator*evol(-angle)
    opa=s.Matrix([[1,2],[2,0]])
    opb=s.Matrix([[0,1],[1,3]])
    opo=s.Matrix([[2,-1],[-1,1]])
    density=evol(-6)
    aw,bw=at(opa,1),at(opb,3)
    for eta,label in [(0,'before'),(2,'between'),(4,'after')]:
        oo=at(opo,eta)
        ordered=s.trace(density*at(opa,7)*bw*oo)
        cyclic=s.trace(density*bw*oo*aw)
        if eta<1:
            geometric=s.trace(density*bw*aw*oo)
            correction=s.trace(density*bw*(oo*aw-aw*oo))
        elif eta<3:
            geometric=cyclic
            correction=s.Integer(0)
        else:
            geometric=s.trace(density*oo*bw*aw)
            correction=s.trace(density*(bw*oo-oo*bw)*aw)
        eq('ordered_replica_word_'+label,ordered,geometric+correction)
        if label!='between':
            checks['adverse_individual_wrapping_'+label]=s.simplify(ordered-geometric)!=0
    mass,aa0,dt=s.symbols('mass A0 dt',real=True)
    causal=dt-(aa0+mass)*dt**3/6+(aa0+mass)**2*dt**5/120
    q34=causal.subs(mass,3)-causal.subs(mass,4)
    q344=q34+s.diff(causal,mass).subs(mass,4)
    eq('scalar_Q34_initial_jets_through_two',s.series(q34,dt,0,3).removeO(),0)
    eq('scalar_Q344_initial_jets_through_four',s.series(q344,dt,0,5).removeO(),0)

    checks={name:bool(value) for name,value in checks.items()}
    return {'created_utc':datetime.now(timezone.utc).isoformat(),'sympy_version':s.__version__,
            'scope':'Exact new York Lie/ADM profile, H2 norm/TT equations, RT traction, on-shell source conversion, finite ordered-word corrections and scalar mass-jet cancellation; not source integration or full selected contour matching.',
            'checks':checks,'all_pass':all(checks.values()),
            'input_hashes':{p:sha(ROOT/p) for p in INPUTS},'numerical_source_campaign':False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    args=parser.parse_args()
    if args.mode=='verify':
        data=json.loads(REPORT.read_text())
        checks={'recorded_checks':data['all_pass'] and all(data['checks'].values()),
                'input_hashes':all(sha(ROOT/p)==h for p,h in data['input_hashes'].items())}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks},indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode=='freeze' and REPORT.exists():
        raise SystemExit('Frozen report exists; do not overwrite.')
    data=calculate()
    if args.mode=='freeze':
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'mode':args.mode,'all_pass':data['all_pass'],'checks':data['checks']},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
