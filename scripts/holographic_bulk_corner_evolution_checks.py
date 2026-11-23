#!/usr/bin/env python3
"""Exact corner recurrence/Frobenius checks and explicitly uncertified tail estimates."""
import hashlib
import json
from pathlib import Path
import numpy as np
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-corner-evolution-20261026/checks-v1.json'
B=s.Matrix([[0,2,0],[2,0,3],[0,4,0]]);C=s.diag(0,3,4)
f=[s.Matrix([0,0,1]),s.zeros(3,1)]
for n in range(80):
    f.append((((n*n-4*n+3)*s.eye(3)-C)*f[n])/((n+2)*(n+1))-B*f[n+1]/(n+2))
expected={2:[0,0,-s.Rational(1,2)],3:[0,s.Rational(1,2),0],
          4:[-s.Rational(1,4),0,-s.Rational(7,24)],5:[0,s.Rational(1,5),0],
          6:[-s.Rational(11,120),0,-s.Rational(89,720)]}
N,p=s.symbols('N p')
positive_polys=[s.Poly(s.expand((N+5)**2-4*(N+5)+3-c),N) for c in [0,3,4]]
vectors=[s.Matrix([s.Rational(1,2),-1,1]),s.Matrix([-s.Rational(3,2),0,1]),s.Matrix([s.Rational(1,2),1,1])]
residue=s.zeros(6);residue[:3,3:]=s.eye(3);residue[3:,3:]=(5*s.eye(3)+B)/2
characteristic=s.factor((p*(2*p*s.eye(3)-5*s.eye(3)-B)).det())
float_B=np.array(B).astype(float);float_C=np.array([0.,3.,4.])
ff=np.zeros((30002,3));ff[0,2]=1
for n in range(30000):
    ff[n+2]=(n*n-4*n+3-float_C)*ff[n]/((n+2)*(n+1))-(float_B@ff[n+1])/(n+2)
rows=[]
for n in [500,2000,10000,30000]:
    estimates=[-ff[n,0]*np.sqrt(np.pi)*n**1.5/.5,
               -ff[n,2]*np.sqrt(np.pi)*n**1.5,
               ff[n+1,1]*np.sqrt(np.pi)*(n+1)**1.5]
    rows.append({'even_order':n,'c_from_a':estimates[0],'c_from_u':estimates[1],
                 'c_from_v':estimates[2],'spread':max(estimates)-min(estimates)})
gates={
 'exact_low_coefficients':all(f[n]==s.Matrix(v) for n,v in expected.items()),
 'parity_and_sign_diagnostic':all(f[n][1]==0 and f[n][2]<0 and (n==2 or f[n][0]<0)
      for n in range(2,82,2)) and all(f[n][0]==f[n][2]==0 and f[n][1]>0 for n in range(3,82,2)),
 'sign_induction_positive_polynomials':all(all(v>=0 for v in poly.all_coeffs()) and poly.eval(0)>0 for poly in positive_polys),
 'front_eigenvectors_and_polynomial':all(B*v==lam*v for lam,v in zip([-4,0,4],vectors)) and
      s.expand(characteristic-p**3*(2*p-1)*(2*p-5)*(2*p-9))==0,
 'zero_indicial_eigenspace_semisimple':len(residue.nullspace())==3 and residue.eigenvals().get(s.Integer(0))==3,
 'infinity_growth_below_five_and_nonpolynomial':bool(2+s.sqrt(5)<5 and f[5][1]!=0),
 'adverse_omit_connection_detected':(p*(2*p*s.eye(3)-5*s.eye(3))).det()!=characteristic,
 'finite_coefficient_estimates_consistent':rows[-1]['spread']<.0003 and rows[-1]['spread']<rows[-2]['spread']
}
gates={key:bool(value) for key,value in gates.items()}
paths=['scripts/holographic_bulk_corner_evolution_checks.py',
       'docs/holographic_bulk_corner_evolution_argument_20261026.md',
       'docs/holographic_bulk_initial_radial_argument_20261026.md']
report={'all_pass':all(gates.values()),'gates':gates,
        'indicial_polynomial':str(characteristic),'tail_diagnostic':rows,
        'tail_estimate_certified':False,
        'scope':'Exact recurrence and Frobenius algebra; finite coefficient diagnostics do not certify a connection constant or transfer to the full cap.',
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing different evidence overwrite.')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
