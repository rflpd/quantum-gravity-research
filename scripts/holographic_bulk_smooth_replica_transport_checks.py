#!/usr/bin/env python3
"""Exact smooth-replica source transport identities and a domain adverse control."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-smooth-replica-transport-20261028/checks-v1.json'
n,v,a,z=s.symbols('n v a z',positive=True)
rho=s.symbols('rho',positive=True)
x,y=s.symbols('x y',real=True)
th,u=s.symbols('theta u',real=True)
E2=n*n*s.cosh(v)**2-s.sinh(v)**2
E=s.sqrt(E2)
Vv=-s.sinh(v)*s.cosh(v)
zero=lambda e:s.simplify(s.trigsimp(e))==0
dv=s.diff(s.acoth(n*s.coth(v)),v)
jac=(n/E)*dv/n**2
gates={
 'optical_radial_derivative':zero(dv-n/E2),
 'optical_volume_jacobian':zero(jac-E**-3),
 'source_amplitude_derivative':zero(s.diff(E**s.Rational(5,2),n).subs(n,1)-s.Rational(5,2)*s.cosh(v)**2),
 'optical_divergence':zero(s.diff(s.cosh(v)*Vv,v)/s.cosh(v)-2+3*s.cosh(v)**2),
 'lapse_log_derivative':zero(Vv*s.diff(s.log(s.csch(v)),v)-s.cosh(v)**2),
 'source_L2_jacobian_weight':zero(E**5*jac-E**2),
 'replica_metric_radial_pullback':zero(n*n/((n*rho)**2-1)-1/(rho*rho-n**-2)),
 'replica_metric_angular_pullback':zero(((n*rho)**2-1)/n**2-(rho*rho-n**-2)),
 'replica_metric_transverse_pullback':zero((n*rho)**2/n**2-rho*rho),
}
P=(a*a-x*x-y*y-z*z)**2+4*a*a*y*y
K=s.Matrix([x*y/a,(a*a+y*y-x*x-z*z)/(2*a),z*y/a])
KP=sum(K[i]*s.diff(P,q) for i,q in enumerate((x,y,z)))
gates['angular_Killing_polynomial_identity']=zero(KP-2*y*P/a)
pp,F,KF=s.symbols('Ppositive F KF',positive=True)
QK=s.sqrt(2*s.pi)*(2*a)**(-s.Rational(5,2))*pp**s.Rational(5,4)*(KF+5*y*F/(2*a))
gates['angular_H1_coefficient']=zero((2*a)**3*pp**(-s.Rational(3,2))*QK**2-s.pi/(2*a*a)*pp*(KF+5*y*F/(2*a))**2)
# n=1/2, cosh(v)=2: source would lie outside rho>1/n. This rejects
# treating the coordinate map as global on a fixed old half-space for all n.
gates['unrestricted_n_domain_rejected']=s.Rational(1,4)*4-3 < 0
paths=['scripts/holographic_bulk_smooth_replica_transport_checks.py',
       'docs/holographic_bulk_smooth_replica_transport_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(b) for k,b in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact coordinate, volume, physical field/source weight, replica metric and angular Gaussian identities; adverse old-domain example. Does not prove H1 density/strong differentiation, actual geodesic-source variation or the physical gravity/entropy result.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
