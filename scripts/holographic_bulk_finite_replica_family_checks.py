#!/usr/bin/env python3
"""Reproducible algebra controls for the finite replica scalar source family."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-finite-replica-family-20261028/checks-v1.json'
zero=lambda e:s.expand(s.fraction(s.together(e))[0])==0
a,z,A=s.symbols('a z A',positive=True)
x,y,b,c,d,e=s.symbols('x y b c d e',real=True)
q=s.symbols('q')
n,t,eta=s.symbols('n t eta',positive=True)
gates={}
q0=(a+q)/(a-q)
gates['normalized_identity_at_n1']=zero(a*(q0-1)/(q0+1)-q)
# coth(r)=1/r+r/3+O(r^3); retain the eta coefficient after its pole.
r=t*(a*eta+a**3*eta**3/3)
coefficient=s.series(a*t*(1/r+r/3)-1/eta,eta,0,2).removeO().expand().coeff(eta,1)
gates['infinity_normalization_coefficient']=zero(coefficient-a*a*(t*t-1)/3)
wp=2*a/(a*a-q*q)
Sw=s.diff(wp,q,2)/wp-s.Rational(3,2)*(s.diff(wp,q)/wp)**2
Sn=Sw-wp**2/(2*n*n)
gates['replica_schwarzian']=zero(Sn-2*a*a*(1-n**-2)/(a*a-q*q)**2)
# At a point set f'=A>0, f''=b+ic, f'''=d+ie. Target translation
# removes f itself, while its differential remains A and iA.
den=1+z*z*(b*b+c*c)/(4*A*A)
U=z*A/den
# Derivatives of |f'|, f''/f', and the complex correction are obtained
# directly from an independent local holomorphic polynomial jet.
xx,yy=s.symbols('xx yy',real=True)
zz=xx+s.I*yy
fp=A+(b+s.I*c)*zz+(d+s.I*e)*zz**2/2
fpp=b+s.I*c+(d+s.I*e)*zz
abs2=fp*s.conjugate(fp)
D=4*abs2+z*z*fpp*s.conjugate(fpp)
UJ=4*z*abs2**s.Rational(3,2)/D
ZJ=A*zz+(b+s.I*c)*zz**2/2+(d+s.I*e)*zz**3/6-2*z*z*fp**2*s.conjugate(fpp)/D
origin={xx:0,yy:0}
du=[s.together(s.diff(UJ,v).subs(origin)) for v in (z,xx,yy)]
dz=[s.together(s.diff(ZJ,v).subs(origin)) for v in (z,xx,yy)]
S=(d+s.I*e)/A-s.Rational(3,2)*(b+s.I*c)**2/A**2
Sr=s.re(S).expand(complex=True); Si=s.im(S).expand(complex=True)
expected=s.Matrix([[z**-2,0,0],[0,z**-2-Sr+z*z*(Sr*Sr+Si*Si)/4,Si],[0,Si,z**-2+Sr+z*z*(Sr*Sr+Si*Si)/4]])
for i,j,label in [(0,0,'zz'),(0,1,'zx'),(0,2,'zy'),(1,1,'xx'),(1,2,'xy'),(2,2,'yy')]:
    pullback=(du[i]*du[j]+(dz[i]*s.conjugate(dz[j])+s.conjugate(dz[i])*dz[j])/2)/U**2
    gates['exact_FG_metric_'+label]=zero(pullback-expected[i,j])
gates['sharp_bank_denominator_identity']=zero(((a*a-(x+s.I*y)**2)*(a*a-(x-s.I*y)**2))-((x*x+y*y-a*a)**2+4*a*a*y*y))
w=s.symbols('w')
hdot=s.diff(a/n*s.coth((w-s.I*s.pi)/(2*n)),n).subs(n,1)
hdot=hdot.subs(s.coth((w-s.I*s.pi)/2),q/a).subs(s.sinh((w-s.I*s.pi)/2)**-2,q*q/a**2-1)
gates['normalized_boundary_velocity']=zero(hdot-(-q+(q*q-a*a)*(w-s.I*s.pi)/(2*a)))
killing=-q-s.I*s.pi*(q*q-a*a)/(2*a)
gates['common_Mobius_generator_third_derivative']=zero(s.diff(killing,q,3))
sigma=-1+s.pi*y/a
K=s.Matrix([z*sigma,s.re(killing.subs(q,x+s.I*y)).expand(complex=True),s.im(killing.subs(q,x+s.I*y)).expand(complex=True)-z*z*s.pi/(2*a)])
coords=(z,x,y)
lie=s.Matrix(3,3,lambda i,j:(-2*K[0]/z**3 if i==j else 0)+(s.diff(K[j],coords[i])+s.diff(K[i],coords[j]))/z**2)
gates['common_bulk_Killing_all_components']=all(zero(v) for v in lie)
# Independent infinitesimal pushforward: inverse coordinate shift, volume
# Jacobian and physical field weight all contribute at first order.
F,Fz,Fx,Fy,sg,vx,vy,sgx,sgy,vxx,vyy,sgxx,sgyy=s.symbols('F Fz Fx Fy sigma vx vy sigmax sigmay vxx vyy sigmaxx sigmayy')
Wz=z*sg; Wx=vx-z*z*sgx/2; Wy=vy-z*z*sgy/2
divW=sg+vxx+vyy-z*z*(sgxx+sgyy)/2
transport=-(Wz*Fz+Wx*Fx+Wy*Fy)-F*divW+sg*F/2
GT=-(sg*(z*Fz+F/2)+vx*Fx+vy*Fy+F*(vxx+vyy)-z*z*(sgx*Fx+sgy*Fy+F*(sgxx+sgyy))/2)
gates['physical_source_pushforward_matches_GT']=zero(transport-GT)
paths=['scripts/holographic_bulk_finite_replica_family_checks.py','docs/holographic_bulk_finite_replica_family_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},'scope':'Exact boundary normalization, Schwarzian, six generic-jet FG pullback components, sharp source-bank bound, common Killing cancellation geometry and source first-variation signs. Global injectivity and weighted continuum differentiation require the separate analytic reviews.','full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
