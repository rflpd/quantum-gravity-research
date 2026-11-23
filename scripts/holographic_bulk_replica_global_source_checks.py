#!/usr/bin/env python3
"""Exact transport/stress checks and high-precision geometric moment controls."""
import hashlib,json
from pathlib import Path
import sympy as s
import mpmath as mp
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-replica-global-source-20261028/checks-v1.json'
z,x,y,a=s.symbols('z x y a',positive=True)
coords=(z,x,y);g=s.eye(3)/z**2
zero=lambda e:s.simplify(s.expand(e))==0
K=s.Matrix([-z+s.pi*z*y/a,-x+s.pi*x*y/a,-y+s.pi*(a*a+y*y-x*x-z*z)/(2*a)])
DK=K.jacobian(coords);kappa=K[0]/z
B=DK-kappa*s.eye(3)
expected=s.pi/a*s.Matrix([[0,0,z],[0,0,x],[-z,-x,0]])
def lie(P):
    return sum((K[i]*P.diff(q) for i,q in enumerate(coords)),s.zeros(3))+DK.T*P+P*DK
def grad(f):return s.Matrix([s.diff(f,q) for q in coords])
def S(f,h):
    df,dh=grad(f),grad(h)
    return (df*dh.T+dh*df.T-g*(z**2*df.dot(dh)-s.Rational(3,4)*f*h))/2
f=s.Function('f')(*coords)
H=s.Matrix([[z+x*x,x*y,z*y],[x*y,2+x+z*z,x+z],[z*y,x+z,3+y*y]])
gates={
 'isometry_frame_generator_no_inverse_radial_loss':all(zero(v) for v in B-expected) and all(zero(v) for v in B+B.T),
 'full_two_index_frame_Lie_identity':all(zero(v) for v in z**2*lie(H/z**2)-sum((K[i]*H.diff(q) for i,q in enumerate(coords)),s.zeros(3))-B.T*H-H*B),
 'minimal_stress_Killing_product_identity':all(zero(v) for v in lie(S(f,f))-2*S(f,K.dot(grad(f)))),
}
dm,dp,u,v=s.symbols('dm dp u v',positive=True)
gates['Dirichlet_image_boundary_factor']=zero(((1/dm-1/dp)*(dm*dp*(dm+dp))).expand()-(dp**2-dm**2)) and zero((dp**2-dm**2).subs(dp**2,dm**2+4*u*v)-4*u*v)
co=(1+z*z+x*x+y*y)/(2*z)
gates['distance_weight_log_gradient']=zero(z*z*grad(s.log(co)).dot(grad(s.log(co)))-1+co**-2)
gates['radial_to_distance_weight_identity']=zero(1/(z*co)-2/(1+z*z+x*x+y*y))
ell=s.Function('ell')(x,y);L=z**s.Rational(3,2)*ell
leading=s.limit(s.sqrt(2)*S(L,L)[2,2]/z,z,0)
gates['actual_interface_stress_leading_component']=zero(leading+3*s.sqrt(2)*ell**2/4)
gates['bank_normal_velocity_and_delta_sign']=zero((-K[2]/z).subs(y,0)+s.pi*(a*a-x*x-z*z)/(2*a*z))
beta=s.symbols('beta',real=True)
gates['stress_and_generator_radial_powers']=zero((3-2*beta)+(4*beta-12)+2-(2*beta-7)) and zero((3-2*beta)+(4*beta-10)+2-(2*beta-5))

# Independent quadrature of the one-dimensional plane-integrated positive
# majorants, compared with their beta-integral evaluations. These check
# integrability and constants; they do not prove the actual field envelopes.
mp.mp.dps=55
comparisons=[]
for beta_value in [mp.mpf('0'),mp.mpf('0.5'),mp.mpf('0.875')]:
    for power in [5,6]:
        k=mp.mpf(power)-2*beta_value
        measured=mp.pi/(k-1)*mp.quad(lambda zz:zz**(3-2*beta_value)*(1+zz*zz)**(1-k),[0,1,mp.inf])
        predicted=mp.pi/(2*(k-1))*mp.beta(2-beta_value,k-3+beta_value)
        relative=abs(measured-predicted)/abs(predicted)
        comparisons.append({'beta':str(beta_value),'power':power,'relative_error':str(relative)})
gates['six_independent_moment_quadratures']=all(mp.mpf(r['relative_error'])<mp.mpf('1e-40') for r in comparisons)

paths=['scripts/holographic_bulk_replica_global_source_checks.py','docs/holographic_bulk_replica_global_source_candidate_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'precision_digits':mp.mp.dps,'quadratures':comparisons,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact tensor-index/Killing identities, original minimal-stress interface coefficient, image boundary factor and weight exponents, plus independent geometric-moment quadrature. Actual source regularity and strong secants require analytic review; no Lorentzian or physical entropy conclusion.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
