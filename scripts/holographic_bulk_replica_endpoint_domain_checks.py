#!/usr/bin/env python3
"""Coordinate and stable replica-secant identities; no domain-proof automation."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-replica-endpoint-domain-20261028/checks-v1.json'
a,z=s.symbols('a z',positive=True)
x,y=s.symbols('x y',real=True)
base=a*a-x*x-y*y-z*z
P=base**2+4*a*a*y*y
S=a*a+x*x+y*y+z*z
D=P+4*a*a*z*z
u=s.atanh(2*a*x/S)
theta=s.atan2(2*a*y,base)
v=s.asinh(2*a*z/s.sqrt(P))
iszero=lambda expr:s.simplify(expr)==0
gates={
 'u_denominator_identity':iszero(S*S-4*a*a*x*x-D),
 'u_denominator_positive_factorization':iszero(D-((a-x)**2+y*y+z*z)*((a+x)**2+y*y+z*z)),
 'u_x_derivative':iszero(s.diff(u,x)-2*a*(a*a-x*x+y*y+z*z)/D),
 'u_z_derivative':iszero(s.diff(u,z)+4*a*x*z/D),
 'theta_y_derivative':iszero(s.diff(theta,y)-2*a*(a*a-x*x+y*y-z*z)/P),
 'theta_z_derivative':iszero(s.diff(theta,z)-4*a*y*z/P),
 'v_y_derivative':iszero(s.diff(v,y)+a*z*s.diff(P,y)/(P*s.sqrt(D))),
}
pp=s.symbols('Ppositive',positive=True)
gates['physical_odd_boundary_factor']=iszero(
    (2*a*z/s.sqrt(pp))**s.Rational(3,2)/s.sqrt(z)-z*(2*a)**s.Rational(3,2)*pp**(-s.Rational(3,4)))
N=s.sqrt(pp)/(2*a*z)
gates['source_density_frame_power']=iszero(N**3*z*z-N*pp/(4*a*a))

# q=exp(-beta*p), R=exp(-beta*p*abs(n-1)), eps=abs(n-1).
# These exact rational tests independently check both directions of a
# stable thermal difference quotient without subtracting close covariances.
q,R,eps,p=s.symbols('q R eps p',positive=True)
b=lambda qq:qq/(1-qq)
plus=(b(q*R)-b(q))/(p*eps)
plus_stable=-q*(1-R)/(p*eps*(1-q*R)*(1-q))
minus=(b(q/R)-b(q))/(-p*eps)
minus_stable=-(q/R)*(1-R)/(p*eps*(1-q/R)*(1-q))
gates['replica_secant_above_one']=iszero(plus-plus_stable)
gates['replica_secant_below_one']=iszero(minus-minus_stable)
gates['missing_below_one_anchor_detected']=not iszero(
    minus+q*(1-R)/(p*eps*(1-q/R)*(1-q)))

paths=['scripts/holographic_bulk_replica_endpoint_domain_checks.py',
       'docs/holographic_bulk_replica_endpoint_domain_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'stable_secant':'-beta*cosh(p*delta)*exp(-beta*min(n,1)*p)*exprel(-beta*p*abs(n-1))/((1-exp(-beta*n*p))*(1-exp(-beta*p)))',
 'stable_secant_conventions':'exprel(t)=expm1(t)/t, exprel(0)=1; p>0; fixed source angles, background and normalized covariance. Combine cosh with the decaying exponential to avoid overflow.',
 'scope':'Coordinate derivatives, physical radial/frame powers and stable thermal secants on both sides of n=1. Does not prove spectral smoothing, source uniformity, rough metric pairing or full entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
