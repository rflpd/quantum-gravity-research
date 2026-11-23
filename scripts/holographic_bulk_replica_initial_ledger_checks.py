#!/usr/bin/env python3
"""Exact unrestricted Wick/Cauchy ledger and scalar-velocity controls."""
import hashlib,json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-replica-initial-ledger-20261028/checks-v1.json'
x,y,z,T=s.symbols('x y z T',real=True);zp=s.symbols('zp',positive=True)
zero=lambda e:s.simplify(s.expand(e))==0
u=s.Function('u')(x,y);cx=s.Function('cx')(x,y);cy=s.Function('cy')(x,y)
d=s.diff(cx,x)+s.diff(cy,y)
ae=z**4*(s.diff(cy,y)-s.diff(cx,x))/4
be=z**4*(s.diff(cx,y)+s.diff(cy,x))/4
vy=z**3*cy+z**4*s.diff(u,y)/2
vx=z**3*cx+z**4*s.diff(u,x)/2
ue=z**3*u-z**4*d;te=-ue
derived=s.Matrix([-ae,s.I*be,s.I*vy,vx,(2*ue-te)/3])
q0=z**3*s.Matrix([0,0,s.I*cy,cx,u])+z**4*s.Matrix([(s.diff(cx,x)-s.diff(cy,y))/4,s.I*(s.diff(cx,y)+s.diff(cy,x))/4,s.I*s.diff(u,y)/2,s.diff(u,x)/2,-d])
q1=z**3*s.Matrix([0,0,-s.diff(cy,y),s.I*s.diff(cx,y),s.I*s.diff(u,y)])+z**4*s.Matrix([s.I*(s.diff(cx,x,y)-s.diff(cy,y,2))/4,-(s.diff(cx,y,2)+s.diff(cy,x,y))/4,-s.diff(u,y,2)/2,s.I*s.diff(u,x,y)/2,-s.I*s.diff(d,y)])
gates={'general_integer_value_Wick_ledger':all(zero(v) for v in derived-q0),
       'general_integer_velocity_Wick_ledger':all(zero(v) for v in s.I*derived.diff(y)-q1)}
uu,c,e,h,k=[s.Function(name)(x) for name in ['u0','c','e','h','k']]
parity={u:uu+y*y*k/2,cx:c+y*y*h/2,cy:y*e}
ref0=q0.subs(parity).doit().subs(y,0);ref1=q1.subs(parity).doit().subs(y,0)
want0=z**3*s.Matrix([0,0,0,c,uu])+z**4*s.Matrix([(s.diff(c,x)-e)/4,0,0,s.diff(uu,x)/2,-e-s.diff(c,x)])
want1=z**3*s.Matrix([0,0,-e,0,0])+z**4*s.Matrix([0,-(h+s.diff(e,x))/4,-k/2,0,0])
gates['reflected_ledger_recovered_with_nonzero_velocity']=all(zero(v) for v in ref0-want0) and all(zero(v) for v in ref1-want1)

a0=s.Function('a0');b0=s.Function('b0')
ac=(a0(x+T)+b0(x+T)+a0(x-T)-b0(x-T))/2
bc=(a0(x+T)+b0(x+T)-a0(x-T)+b0(x-T))/2
gates['two_datum_chiral_solution']=zero(s.diff(ac,T)-s.diff(bc,x)) and zero(s.diff(bc,T)-s.diff(ac,x)) and zero(ac.subs(T,0)-a0(x)) and zero(bc.subs(T,0)-b0(x))

coords=(T,x,z);eta=s.diag(-1,1,1);metric=eta/z**2
f=s.Function('f')(x,z);v=s.Function('v')(x,z)
D=lambda q:s.diff(q,x,2)+s.diff(q,z,2)-s.diff(q,z)/z-4*q/z**2
M=lambda q:(z*z*s.diff(q,z)+z*q)/4
A=lambda q:(z*z*s.diff(q,z,2)+z*s.diff(q,z))/4-q/3
tau=f+T*v+T*T*D(f)/2+T**3*D(v)/6
inv=metric.inv()
Gamma=[[[sum(inv[k,l]*(s.diff(metric[l,j],coords[i])+s.diff(metric[l,i],coords[j])-s.diff(metric[i,j],coords[l]))/2 for l in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
H=s.Matrix(3,3,lambda i,j:s.diff(tau,coords[i],coords[j])-sum(Gamma[k][i][j]*s.diff(tau,coords[k]) for k in range(3)))
q=z*z*H/4-eta*tau/3
slots=s.Matrix([(q[0,0]+q[1,1])/2,q[0,1],q[0,2],q[1,2],q[2,2]])
sv0=s.Matrix([z*z*(D(f)+s.diff(f,x,2))/8,z*z*s.diff(v,x)/4,M(v),M(s.diff(f,x)),A(f)])
sv1=s.Matrix([z*z*(D(v)+s.diff(v,x,2))/8,z*z*s.diff(D(f),x)/4,M(D(f)),M(s.diff(v,x)),A(v)])
gates['all_Hessian_initial_value_components']=all(zero(r) for r in slots.subs(T,0)-sv0)
gates['all_Hessian_initial_velocity_components']=all(zero(r) for r in slots.diff(T).subs(T,0)-sv1)
gates['velocity_changes_mixed_value']=not zero(sv0[2]) and zero(sv0[2]-M(v))
gates['zero_scalar_velocity_not_zero_tensor_velocity']=not zero(sv1[2].subs(v,0))
Delta=1+s.sqrt(5);G=Delta**2/4-s.Rational(1,3)
ga0=s.Function('gamma0')(x);ga1=s.Function('gamma1')(x)
ff=z**Delta*ga0;vv=z**Delta*ga1
gates['fast_root_two_leading_U_jets']=zero(A(ff)-G*ff) and zero(A(vv)-G*vv) and zero(M(vv)-(Delta+1)*z**(Delta+1)*ga1/4)

a=s.symbols('a',positive=True)
K=s.Matrix([-z+s.pi*z*y/a,-x+s.pi*x*y/a,-y+s.pi*(a*a+y*y-x*x-z*z)/(2*a)])
h0=s.Function('h0')(x,z);h2=s.Function('h2')(x,z)
even=h0+y*y*h2/2
material=s.diff(sum(K[i]*s.diff(even,q) for i,q in enumerate((z,x,y))),y).subs(y,0)
expect=s.pi/a*(z*s.diff(h0,z)+x*s.diff(h0,x))+s.pi*(a*a-x*x-z*z)*h2/(2*a)
gates['scalar_material_velocity_on_rotated_cut']=zero(material-expect)

# Exact hyperbolic/trigonometric algebra for the cut preimage circle.
sh,ch,st,ct=s.symbols('sh ch st ct',real=True)
xx=a*sh/(ch+ct);yy=a*st/(ch+ct)
circle=s.together((xx**2+yy**2-a*a)*st+2*a*ct*yy)
num=s.fraction(circle)[0]
gb=s.groebner([ch*ch-sh*sh-1,ct*ct+st*st-1],ch,ct,sh,st,domain=s.QQ.frac_field(a))
gates['exterior_cut_preimage_circle']=gb.reduce(s.expand(num))[1]==0

paths=['scripts/holographic_bulk_replica_initial_ledger_checks.py','docs/holographic_bulk_replica_general_initial_ledger_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact general Wick/tracefree integer ledger, reflected recovery, two chiral data, all Hessian initial components, material scalar velocity and cut circle identity. Does not establish actual replica coefficient secants, global strip membership, Lorentzian cap or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
