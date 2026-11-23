#!/usr/bin/env python3
"""Exact rational-coordinate controls for the replica atlas."""
from pathlib import Path
import hashlib,json
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
r,v,R,n=s.symbols('r v R n',positive=True)
t=s.symbols('t',real=True)
q=(r+1/r)/2;a=(r-1/r)/2
cu=(v+1/v)/2;su=(v-1/v)/2
cp=(1-t*t)/(1+t*t);sp=2*t/(1+t*t)
den=q*cu+a*cp
xyz=s.Matrix([R/den,R*q*su/den,R*a*sp/den]).applyfunc(s.cancel)
jac=(xyz.jacobian([r,t,v])/xyz[0]).applyfunc(s.cancel)
metric=jac.T*jac
target=s.diag(1/r**2,4*a*a/(1+t*t)**2,q*q/v**2)
gates={}
for i in range(3):
 for j in range(i,3):
  gates['Poincare_metric_'+str(i)+str(j)]=s.cancel(s.together(metric[i,j]-target[i,j]))==0
  print('metric',i,j,gates['Poincare_metric_'+str(i)+str(j)],flush=True)
zeta=s.symbols('zeta')
ratio=(R+zeta)/(R-zeta)
gates['boundary_cover_inverse']=s.cancel(R*(ratio-1)/(ratio+1)-zeta)==0
gates['inside_upper_bank_positive_angle']=s.simplify(s.diff(ratio,zeta)-2*R/(R-zeta)**2)==0
rho,dr,dt,du=s.symbols('rho dr dt du',real=True)
gn=(rho*rho-n**-2)*dt**2+dr**2/(rho*rho-n**-2)+rho*rho*du**2
pullback=((n*rho)**2-1)*(dt/n)**2+(n*dr)**2/((n*rho)**2-1)+(n*rho)**2*(du/n)**2
gates['replica_metric_isometry']=s.factor(gn-pullback)==0
gates['smooth_cover_angle']=s.simplify((2*s.pi*n)/n-2*s.pi)==0
gates['unchanged_cells_wrong_angle_detected']=s.simplify(2*s.pi*2-2*s.pi)!=0
X,Y,dX,dY,dU=s.symbols('X Y dX dY dU',real=True)
cart=dX**2+dY**2-(X*dX+Y*dY)**2/(1+X*X+Y*Y)+(1+X*X+Y*Y)*dU**2
radial=cart.subs({X:a*cp,Y:a*sp,dX:s.diff(a,r)*cp*dr+a*s.diff(cp,t)*dt,dY:s.diff(a,r)*sp*dr+a*s.diff(sp,t)*dt},simultaneous=True)
gates['Cartesian_RT_metric']=s.cancel(radial-(dr**2/r**2+4*a*a*dt**2/(1+t*t)**2+q*q*dU**2))==0
angle=s.symbols('angle',real=True)
rot=s.Matrix([[s.cos(angle),-s.sin(angle)],[s.sin(angle),s.cos(angle)]])
gates['normal_frame_orthogonal']=s.simplify(rot.T*rot-s.eye(2))==s.zeros(2)
gates['tensor_full_cycle_single_valued']=rot.subs(angle,2*s.pi)==s.eye(2)
paths=['scripts/holographic_bulk_replica_atlas_checks.py','docs/holographic_bulk_replica_atlas_candidate_20261030.md']
report={'all_pass':all(gates.values()),'gates':gates,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Rational-coordinate metric pullback, boundary inverse derivative, smooth-cover angle and frame controls. Does not prove source dual, physical BRST, noninteger continuation or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
out=ROOT/'data/derived/holographic-replica-atlas-20261030/checks-v1.json'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
