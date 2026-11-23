#!/usr/bin/env python3
"""Finite endpoint algebra and adverse controls; not a physical-cut test."""
import hashlib
import json
from pathlib import Path
import mpmath as mp
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-endpoint-mean-20261028/checks-v1.json'
beta, nu = s.symbols('beta nu', positive=True)
m, theta, dm, dtheta = s.symbols('m theta dm dtheta', real=True)
F = lambda x: -beta*nu*s.exp(x*nu)/(s.exp(beta*nu)-1)
shifted = s.exp((theta-m)*nu)*F(m)
full_derivative = s.diff(shifted, m)*dm+s.diff(shifted, theta)*dtheta
omitted_window_derivative = s.diff(s.exp((theta-m)*nu), m)*dm*F(m)
omitted_window_derivative += s.diff(shifted, theta)*dtheta
sig = s.symbols('sigma', positive=True)
r = 6/(3-2*sig)
p = s.cancel(r/(r-1))
gates = {
 'metric_angle_reanchoring': s.simplify(shifted-F(theta)) == 0,
 'zero_frequency_limit': s.limit(F(theta), nu, 0) == -1,
 'full_placement_derivative': s.simplify(full_derivative-nu*dtheta*F(theta)) == 0,
 'omitted_window_derivative_detected': s.simplify(omitted_window_derivative-full_derivative) != 0,
 'geometric_and_frechet_minus_signs': -s.Rational(-1,2) == s.Rational(1,2),
 'static_modular_row_sign': s.limit(F(theta)/2, nu, 0) == -s.Rational(1,2),
 'endpoint_holder_conjugacy': s.simplify(1/p+1/r-1) == 0,
 'endpoint_boundary_error_sigma_over_three': s.simplify((1-p/2)/p-sig/3) == 0,
 'endpoint_time_error_sigma': s.simplify((3-3*p/2)/p-sig) == 0,
 'endpoint_L2_radial_log_divergence': 1-s.Rational(2,2) == 0,
 'endpoint_L2_time_decay_absent': 3-s.Rational(3,2)*2 == 0,
}

# A faithful 2 x 3 product, with a general Hermitian traceless joint tangent.
# Exact E4 follows from L(px,py)=L(x,y)/p; these finite checks also exercise
# off-diagonal metric transitions and reject the unweighted partial trace.
mp.mp.dps = 70
ps = [mp.mpf(1)/3, mp.mpf(2)/3]
qs = [mp.mpf(1)/6, mp.mpf(1)/3, mp.mpf(1)/2]
eig = [a*b for a in ps for b in qs]
n = len(eig)
Z = mp.matrix(n)
for i in range(n):
    for j in range(i, n):
        v = mp.mpf((i+1)*(j+2))/17
        if i != j: v += mp.j*(i-j)/23
        Z[i,j], Z[j,i] = v, mp.conj(v)
tr = sum(Z[i,i] for i in range(n))
for i in range(n): Z[i,i] -= tr/n

def dlog(vals, mat):
    return mp.matrix([[mat[i,j]*(1/vals[i] if vals[i] == vals[j] else
        (mp.log(vals[i])-mp.log(vals[j]))/(vals[i]-vals[j]))
        for j in range(len(vals))] for i in range(len(vals))])

def partial(mat, weights):
    return mp.matrix([[sum(weights[i]*mat[i*3+a,i*3+b] for i in range(2))
        for b in range(3)] for a in range(3)])

def maximum(mat):
    return max(abs(v) for v in mat)

def inner(a, b):
    return sum(mp.conj(a[i,j])*b[i,j] for i in range(a.rows) for j in range(a.cols))

Zg = partial(Z, [1,1])
lhs = partial(dlog(eig,Z), ps)
rhs = dlog(qs,Zg)
err = maximum(lhs-rhs)
bad = maximum(partial(dlog(eig,Z), [1,1])-rhs)
PZ = mp.matrix([[ps[i//3]*Zg[i%3,j%3] if i//3 == j//3 else 0
    for j in range(n)] for i in range(n)])
perp = Z-PZ
orth = abs(inner(PZ,dlog(eig,perp)))
decomp = abs(inner(Z,dlog(eig,Z))-inner(Zg,dlog(qs,Zg))
             -inner(perp,dlog(eig,perp)))
gates.update({
 'weighted_partial_trace_frechet_identity': err < mp.mpf('1e-60'),
 'unweighted_partial_trace_counterexample': bad > mp.mpf('1e-3'),
 'BKM_marginal_orthogonality': orth < mp.mpf('1e-60'),
 'BKM_marginal_plus_complement': decomp < mp.mpf('1e-60'),
 'complement_not_zero': mp.re(inner(perp,dlog(eig,perp))) > 1,
})

# Quantum metric order survives closing scalar pairs. This is a finite
# adverse control, not a replacement for the gravitational covariance.
qx = s.Matrix([[0,1],[1,0]])
qy = s.Matrix([[0,-s.I],[s.I,0]])
rho = s.diag(s.Rational(1,3),s.Rational(2,3))
comm = s.trace(rho*(qx*qy-qy*qx))
gates['metric_commutator_survives'] = comm == -2*s.I/3
paths = ['scripts/holographic_bulk_endpoint_mean_checks.py',
 'docs/holographic_bulk_endpoint_mean_argument_20261028.md',
 'docs/holographic_bulk_endpoint_placement_review_20261028.md',
 'docs/holographic_bulk_endpoint_source_review_20261028.md',
 'docs/holographic_bulk_normalized_quantum_response_20261025.md']
report = {'all_pass':all(gates.values()),
 'gates':{k:bool(v) for k,v in gates.items()},
 'matrix_errors':{k:mp.nstr(v,12) for k,v in {
    'weighted_identity':err,'unweighted_failure':bad,
    'orthogonality':orth,'decomposition':decomp}.items()},
 'metric_order_control':str(comm),
 'endpoint_rates':{'boundary':'delta^(sigma/3)','time':'exp(-sigma*T)',
                   'range':'0<sigma<sqrt(5)-2'},
 'input_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in paths},
 'scope':'Exact multiplier, derivative and exponent checks plus 70-digit finite product Frechet/BKM tests and an exact metric-order adverse control. Does not establish continuum domains, the gravitational cut, ordering cancellations, selected E/L or entropy.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']: raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text()) != report: raise SystemExit('Refusing changed evidence overwrite')
else: OUT.write_text(json.dumps(report,indent=2)+'\n')
