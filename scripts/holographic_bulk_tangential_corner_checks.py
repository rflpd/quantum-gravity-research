#!/usr/bin/env python3
"""Exact hierarchy/front algebra; not a convergence or physical-domain test."""
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-tangential-corner-20261026/checks-v1.json'
Bt=s.Matrix([[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],[0,2,0,0,0],[0,0,4,0,0]])
Bx=s.Matrix([[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],[-2,0,0,0,3],[0,0,0,-4,0]])
C=s.diag(0,0,3,3,4)
z,T=s.symbols('z T',positive=True)
p=s.symbols('s',real=True)
F=s.Function('F')
q=z**p*F(T/z)
radial=s.diff(q,T,2)-s.diff(q,z,2)+s.diff(q,z)/z
fr=F(T/z)
fp=s.Subs(s.Derivative(F(s.Symbol('r')),s.Symbol('r')),s.Symbol('r'),T/z)
fpp=s.Subs(s.Derivative(F(s.Symbol('r')),s.Symbol('r'),2),s.Symbol('r'),T/z)
expected=z**(p-2)*((1-T**2/z**2)*fpp+(2*p-3)*T/z*fp-p*(p-2)*fr)
radial_ok=s.simplify(radial-expected)==0

# Check telescoping without selecting arbitrary data for the profiles.
telescopes=[]
for N in range(7):
    f=[s.Matrix(s.symbols('f%d_0:5'%n)) for n in range(N+1)]
    coeff={}
    def add(index,value): coeff[index]=coeff.get(index,s.zeros(5,1))+value
    for n in range(N+1):
        add(n,-Bx*f[n-1] if n>=1 else s.zeros(5,1))
        if n>=2:add(n,f[n-2])
        add(n+1,Bx*f[n]);add(n+2,-f[n])
    wanted={N+1:Bx*f[N]-(f[N-1] if N else s.zeros(5,1)),N+2:-f[N]}
    telescopes.append(all(s.simplify(v-wanted.get(k,s.zeros(5,1)))==s.zeros(5,1) for k,v in coeff.items()))

ee=s.Matrix([s.Rational(1,2),0,-1,0,1]);eo=s.Matrix([0,1,0,-1,0])
B2=s.Matrix([[0,2],[2,0]])
d2=s.Matrix([0,-3])-s.diag(-8,-5)*s.Matrix([0,s.Rational(1,2)])
d3=-B2*d2
ind=s.Rational(3,2)*(3*s.eye(5)-7*s.eye(5)-Bt)
m=s.symbols('m',integer=True,positive=True)
E=lambda j:(-1)**j*2**j/s.factorial(2*j+1)
O=lambda j:-2*E(j)/(2*j+3)
gates={
 'general_radial_differentiation':radial_ok,
 'finite_residual_telescopes_N0_to_6':all(telescopes),
 'first_descendant_actual_initial_derivatives':d2==s.Matrix([0,-s.Rational(1,2)]) and d3==s.Matrix([1,0]),
 'front_polarizations':Bt*ee==-4*ee and Bt*eo==-2*eo and -Bx*ee==2*eo,
 'first_forced_fractional_coefficient':ind*(-s.Rational(2,3)*eo)==-Bx*ee,
 'even_coefficient_induction':s.simplify(-m*(2*m+1)*E(m)-E(m-1))==0,
 'odd_coefficient_induction':s.simplify(-(m+1)*(2*m+3)*O(m)-2*E(m)-O(m-1))==0 and O(0)==-s.Rational(2,3),
 'adverse_omit_tangential_connection_detected':Bx*ee!=s.zeros(5,1) and ind*(-s.Rational(2,3)*eo)!=s.zeros(5,1)
}
paths=['scripts/holographic_bulk_tangential_corner_checks.py','docs/holographic_bulk_tangential_corner_argument_20261026.md',
       'docs/holographic_bulk_corner_evolution_argument_20261026.md','docs/holographic_bulk_initial_radial_argument_20261026.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'scope':'Exact operator, residual, initial-jet and formal fractional-coefficient identities only.',
 'infinite_hierarchy_convergence_proved':False,'full_cap_propagation_proved':False,'new_physics_claim':False,
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths}}
OUT.parent.mkdir(parents=True,exist_ok=True)
if not report['all_pass']:
    print(json.dumps(report,indent=2));raise SystemExit(1)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
