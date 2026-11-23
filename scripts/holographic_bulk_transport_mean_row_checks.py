#!/usr/bin/env python3
"""Exact optical-frame and weighted tensor-density transport controls."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-transport-mean-row-20261028/checks-v1.json'
Cv,Cu,ct,Sv,Su,st=s.symbols('Cv Cu ct Sv Su st',real=True)
D=Cv*Cu+ct
M=s.Matrix([[Sv*st,Cu+Cv*ct,-Sv*Su],
 [Cv*Su*st,Sv*Su*ct,Cv+Cu*ct],
 [1+Cv*Cu*ct,-Sv*Cu*st,-Su*st]])
gb=s.groebner([Cv**2-Sv**2-1,Cu**2-Su**2-1,ct**2+st**2-1],Cv,Cu,ct,Sv,Su,st)
poly0=lambda x:gb.reduce(s.expand(x))[1]==0
gates={
 'base_optical_frame_all_components':all(poly0(x) for x in (M.T*M-D**2*s.eye(3))),
 'base_optical_frame_orientation':poly0(M.det()-D**3),
}
v,th,u,e=s.symbols('v theta u epsilon',real=True,positive=True)
N=s.csch(v);S=s.diag(1,1,s.cosh(v));E=N*S;g=E.T*E
DV=s.Matrix(3,3,s.symbols('d0:9'));Vv=s.symbols('Vv',real=True)
Om=-s.coth(v)*Vv*s.eye(3)+s.diag(0,0,s.tanh(v)*Vv)+S*DV*S.inv()
lie=Vv*g.diff(v)+DV.T*g+g*DV
zero=lambda x:s.simplify(s.trigsimp(x))==0
gates['frame_rate_symmetric_metric_variation']=all(zero(x) for x in (Om+Om.T-E.inv().T*lie*E.inv()))
div=s.trace(DV)+s.tanh(v)*Vv
gates['frame_rate_trace']=zero(s.trace(Om)-div+3*s.coth(v)*Vv)
# A genuine finite coordinate map, mixing angular/transverse labels and
# rescaling v. Differentiate its inverse-composed tensor pushforward.
Q=s.Matrix([th+e*u,(1+e)*v,u+e*th]);JQ=Q.jacobian((th,v,u))
qn=(1+e)*v
Et=s.csch(qn)*s.diag(1,1,s.cosh(qn))
B=Et*JQ*E.inv();Jmu=s.cosh(qn)*JQ.det()/s.cosh(v)
K=s.Matrix([[1+th**2,v,0],[v,2+u,th*u],[0,th*u,3+v**2]])
Kdot=s.diag(u,v,th)
V=s.Matrix([u,v,th]);ell=1
Omtoy=Om.subs(dict(zip(list(DV),list(V.jacobian((th,v,u)))))).subs(Vv,v)
divtoy=1+v*s.tanh(v)
pred=Kdot-s.zeros(3)
pred=Kdot-sum((V[i]*K.diff(q) for i,q in enumerate((th,v,u))),s.zeros(3))+(ell-divtoy)*K+Omtoy*K+K*Omtoy.T
# First derivative of exact forward expression, followed by inverse
# evaluation: chain term -V.grad K is retained independently.
finite=(1+e)/Jmu*B*(K+e*Kdot)*B.T
actual=finite.diff(e).subs(e,0)-sum((V[i]*K.diff(q) for i,q in enumerate((th,v,u))),s.zeros(3))
gates['finite_weighted_tensor_pushforward']=all(zero(x) for x in actual-pred)
gates['frame_symmetric_part_cannot_be_dropped']=not zero(Omtoy[0,0])
gates['weighted_normal_ratio_measure_factor']=zero(s.diff(s.cosh(v/(1+e))/s.cosh(v),e).subs(e,0)+v*s.tanh(v))
# An off-diagonal pairing detects the physical orientation, not only norms.
R=s.Matrix([[s.Rational(3,5),-s.Rational(4,5),0],[s.Rational(4,5),s.Rational(3,5),0],[0,0,1]])
P=s.Matrix([[1,2,3],[2,4,5],[3,5,7]]);H=s.Matrix([[3,1,0],[1,2,4],[0,4,5]])
pair=lambda a,b:sum(a[i,j]*b[i,j] for i in range(3) for j in range(3))
gates['frame_transpose_pairing']=pair(P,R*H*R.T)==pair(R.T*P*R,H)
gates['reversed_frame_orientation_rejected']=pair(R*P*R.T,H)!=pair(P,R*H*R.T)
# Base radial tails, with explicit horizontal dependence and both Ai slots.
z,r,rr,Rmax,x,y=s.symbols('z r rr Rmax x y',positive=True)
Ar=1+r*x+r*r*y;Ai=[r*(1+x*x),r*r*(1+x*y)]
Ti=[s.integrate(f,(r,z,Rmax)) for f in Ai]
B0=s.integrate(r*Ar,(r,z,Rmax))/2+sum(s.diff(s.integrate(rr*T.subs(z,rr),(rr,z,Rmax)),q) for T,q in zip(Ti,(x,y)))/2
gates['base_radial_tail_derivatives']=zero(s.diff(B0,z)+z*(Ar.subs(r,z)+sum(s.diff(T,q) for T,q in zip(Ti,(x,y))))/2) and all(zero(s.diff(T,z)+f.subs(r,z)) for T,f in zip(Ti,Ai))
gates['mixed_bottom_tensor_derivative_retained']=zero(s.diff(-z*Ti[0],z).subs(z,0)+Ti[0].subs(z,0)) and Ti[0].subs(z,0)!=0
paths=['scripts/holographic_bulk_transport_mean_row_checks.py','docs/holographic_bulk_transport_mean_row_argument_20261028.md','docs/holographic_bulk_modular_density_regularity_candidate_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'scope':'Exact optical-frame orthogonality/orientation, nonorthogonal finite transport and both metric indices, normal-ratio measure factor, adverse orientation/symmetric-part controls, radial tails and nonzero bottom mixed derivative. Does not prove Gaussian-cusp regularity or a physical gravitational cut.','full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
