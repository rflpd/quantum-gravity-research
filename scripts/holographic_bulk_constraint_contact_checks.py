#!/usr/bin/env python3
"""Independent coordinate controls for the compact conserved-source diagnostic."""
import hashlib
import json
from pathlib import Path
import sympy as S

ROOT=Path(__file__).resolve().parents[1]
z,x,y=S.symbols('z x y', real=True)
coords=[z,x,y]
f=S.Function('f')(*coords)
u=S.Function('u')(*coords)
g=S.eye(3)/z**2
gi=S.eye(3)*z**2
G=[[[S.simplify(sum(gi[a,d]*(S.diff(g[d,b],coords[c])+S.diff(g[d,c],coords[b])-S.diff(g[b,c],coords[d]))/2 for d in range(3))) for c in range(3)] for b in range(3)] for a in range(3)]


def hess(v):
    return S.Matrix(3,3,lambda a,b:S.diff(v,coords[a],coords[b])-sum(G[c][a][b]*S.diff(v,coords[c]) for c in range(3)))


def trace(t):
    return S.simplify(sum(gi[a,b]*t[a,b] for a in range(3) for b in range(3)))


def div(t):
    return [S.simplify(sum(gi[a,a]*(S.diff(t[a,b],coords[a])-sum(G[c][a][a]*t[c,b]+G[c][a][b]*t[a,c] for c in range(3))) for a in range(3))) for b in range(3)]


def harmonic(t):
    return [S.simplify(d-S.diff(trace(t),coords[b])/2) for b,d in enumerate(div(t))]


hf=hess(f); boxf=trace(hf)
J=hf-g*boxf+2*g*f
# Compute curvature variation from connection variation, not a substituted
# conformal Einstein formula. DeltaGamma is a (1,2) tensor.
dg=[[[S.simplify((int(a==b)*S.diff(f,coords[c])+int(a==c)*S.diff(f,coords[b])-g[b,c]*sum(gi[a,d]*S.diff(f,coords[d]) for d in range(3)))/2) for c in range(3)] for b in range(3)] for a in range(3)]


def nabla_dg(k,a,b,c):
    return S.diff(dg[a][b][c],coords[k])+sum(G[a][k][e]*dg[e][b][c]-G[e][k][b]*dg[a][e][c]-G[e][k][c]*dg[a][b][e] for e in range(3))


dr=S.Matrix(3,3,lambda a,b:S.simplify(sum(nabla_dg(c,c,a,b)-nabla_dg(b,c,a,c) for c in range(3))))
dscalar=trace(dr)+6*f
de=S.simplify(dr+2*f*g-g*dscalar/2)
hu=hess(u); boxu=trace(hu)
gates={
    'three_conservation_components':all(v==0 for v in div(J)),
    'trace_operator_identity':S.simplify(trace(J)-2*(-boxf+3*f))==0,
    'connection_derived_ricci_variation':all(S.simplify(dr[a,b]+(hf[a,b]+g[a,b]*boxf)/2)==0 for a in range(3) for b in range(3)),
    'all_Einstein_response_components':all(S.simplify(de[a,b]+J[a,b]/2)==0 for a in range(3) for b in range(3)),
    'conformal_harmonic_defect':all(S.simplify(harmonic(g*f)[b]+S.diff(f,coords[b])/2)==0 for b in range(3)),
    'Hessian_harmonic_correction':all(S.simplify(harmonic(hu)[b]-S.diff(boxu-4*u,coords[b])/2)==0 for b in range(3)),
    'omitting_curvature_term_fails':any(v!=0 for v in div(hf-g*boxf)),
}
inputs=['scripts/holographic_bulk_constraint_contact_checks.py',
        'docs/holographic_bulk_physical_cut_gap_review_20261028.md',
        'docs/holographic_bulk_harmonic_resolvent_review_20261025.md']
report={'all_pass':all(gates.values()),'gates':gates,
        'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs},
        'scope':'Local AdS3 coordinate identities for generic smooth scalar f,u. No support, inverse-domain, reflection-positivity or physical-kernel theorem is established by these checks.',
        'full_goal_complete':False,'new_physics_claim':False}
dest=ROOT/'data/derived/holographic-constraint-contact-20261028/checks-v1.json'
if dest.exists():raise SystemExit('Refusing frozen overwrite')
dest.parent.mkdir(parents=True,exist_ok=True)
dest.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
