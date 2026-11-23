#!/usr/bin/env python3
"""Exact finite checks for interval9 sewing; not a continuum/gravity test."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'data/derived/holographic-bulk-state-sewing-20261025/algebra-v1.json'
INPUTS = [
    'docs/holographic_bulk_edge_trace_convention_20261025.md',
    'docs/holographic_bulk_actual_gaussian_sewing_family_20261025.md',
    'docs/holographic_bulk_conditional_sewing_response_review_20261025.md',
    'docs/holographic_bulk_replica_right_sewing_review_20261025.md',
    'docs/holographic_bulk_edge_phase_space_sewing_review_20261025.md',
    'scripts/holographic_bulk_sewing_algebra.py',
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    import sympy as s
    checks = {}

    def equal(name, lhs, rhs):
        residual = lhs-rhs
        entries = list(residual) if isinstance(residual, s.MatrixBase) else [residual]
        checks[name] = all(s.simplify(v) == 0 for v in entries)

    # Two central blocks; the first tangent is NONCOMMUTING inside its block.
    p, q, r, z, w = s.symbols('p q r z w', positive=True)
    a, b, c, d, e = s.symbols('a b c d e', real=True)
    rho = s.diag(p, q, r)
    tangent = s.Matrix([[a, c, 0], [c, b, 0], [0, 0, -a-b]])
    weight = s.diag(z, z, w)

    def dlog_diag(vals, x):
        return s.Matrix(3, 3, lambda i, j: x[i, j]/vals[i] if i == j
                        else x[i, j]*(s.log(vals[i])-s.log(vals[j]))/(vals[i]-vals[j]))

    lr = dlog_diag([p, q, r], tangent)
    lz = dlog_diag([p/z, q/z, r/w], weight.inv()*tangent)
    equal('central_rescaling_noncommuting_log_derivative', lz, lr)
    equal('central_rescaling_BKM', s.trace(weight*(weight.inv()*tangent)*lz), s.trace(tangent*lr))
    yy = s.diag(d, e, -d-e)
    equal('entropy_curvature_trace_shift',
          s.trace(yy*s.diag(-s.log(p/z), -s.log(q/z), -s.log(r/w)))-s.trace(yy*s.diag(-s.log(p), -s.log(q), -s.log(r))),
          (d+e)*(s.log(z)-s.log(w)))
    equal('factor_trace_curvature_shift_zero', ((d+e)*(s.log(z)-s.log(w))).subs(w, z), 0)
    equal('off_diagonal_tangent_BKM', s.trace(tangent.subs({a:0,b:0})*lr.subs({a:0,b:0})),
          2*c*c*(s.log(p)-s.log(q))/(p-q))
    noncentral = s.Matrix([[2, 1, 0], [1, 2, 0], [0, 0, 1]])
    nr = noncentral.inv()*s.diag(1, 2, 3)
    checks['adverse_noncentral_inverse_density_not_Hermitian'] = nr != nr.T

    # Full four-coordinate Gaussian, two interior and two retained coordinates.
    # Fixed rational data are an algebraic witness, NOT a discretized AdS source.
    k = s.Matrix([[5,1,1,0],[1,4,0,1],[1,0,4,1],[0,1,1,3]])
    dk = s.Matrix([[1,2,0,1],[2,-1,1,0],[0,1,2,-1],[1,0,-1,1]])
    row = s.Matrix([[1,2,-1,3]])
    dr = s.Matrix([[2,-1,1,1]])
    aa, bb, cc = k[:2,:2], k[:2,2:], k[2:,2:]
    da, db, dc = dk[:2,:2], dk[:2,2:], dk[2:,2:]
    di = aa.inv()
    pp = -di*bb
    ss = cc-bb.T*di*bb
    vv = ss.inv()
    hh = pp.col_join(s.eye(2))
    gg = k.inv()
    equal('full_covariance_from_sewing', s.diag(di,s.zeros(2))+hh*vv*hh.T, gg)
    dpp = -di*(db+da*pp)
    dss = dc+db.T*pp+pp.T*db+pp.T*da*pp
    rr = row[:,2:]+row[:,:2]*pp
    drr = dr[:,2:]+dr[:,:2]*pp+row[:,:2]*dpp
    dcond = dr[:,:2]*di*row[:,:2].T+row[:,:2]*di*dr[:,:2].T-row[:,:2]*di*da*di*row[:,:2].T
    sewn_derivative = dcond+drr*vv*rr.T+rr*vv*drr.T-rr*vv*dss*vv*rr.T
    full_derivative = dr*gg*row.T+row*gg*dr.T-row*gg*dk*gg*row.T
    equal('conditional_response_reconstructs_unsplit_derivative', sewn_derivative, full_derivative)
    checks['adverse_omitting_retained_score_changes_response'] = s.simplify((rr*vv*dss*vv*rr.T)[0]) != 0

    ll = s.Matrix([[1,2,0,1],[0,1,2,-1],[1,-1,1,0]])
    li, lg = ll[:,:2], ll[:,2:]
    cd = li*di*li.T
    rrbank = lg+li*pp
    cov = ll*gg*ll.T
    equal('source_covariance_conditional_decomposition', cd+rrbank*vv*rrbank.T, cov)
    # A nonzero rational source parameter tests the complete finite formula,
    # not just its tangent or a single rank-one center.
    tt = s.Rational(1,7)
    kl = k+tt*ll.T*ll
    direct_s = kl[2:,2:]-kl[2:,:2]*kl[:2,:2].inv()*kl[:2,2:]
    expected_s = ss+tt*rrbank.T*(s.eye(3)+tt*cd).inv()*rrbank
    equal('all_center_finite_source_Schur_update', direct_s, expected_s)
    equal('all_center_covariance_Woodbury', kl.inv(), gg-tt*gg*ll.T*(s.eye(3)+tt*cov).inv()*ll*gg)
    equal('conditional_determinants_reconstruct_full_normalization',
          (s.eye(3)+tt*cd).det()*expected_s.det()/ss.det(), (s.eye(3)+tt*cov).det())
    bret = rrbank*vv*rrbank.T
    equal('second_source_derivative_total_variance',
          s.trace(bret*bret)+s.trace(cd*cd)+2*s.trace(cd*bret), s.trace(cov*cov))

    # Original vertex labels survive block elimination, including the omitted sector.
    je = s.Matrix([1,2,-1,1])
    jl = s.Matrix([2,-1,1,3])
    nn = cc
    aeff = aa-bb*nn.inv()*bb.T
    ee = je[:2,:]-bb*nn.inv()*je[2:,:]
    el = jl[:2,:]-bb*nn.inv()*jl[2:,:]
    remainder = (je[2:,:].T*nn.inv()*jl[2:,:])[0]
    equal('vertex_labelled_projected_plus_eliminated_sector',
          (je.T*gg*jl)[0], (ee.T*aeff.inv()*el)[0]+remainder)
    checks['adverse_dropping_eliminated_sector_is_nonzero'] = remainder != 0

    # Replica isometry differentiated in the open patch, including tensor slots.
    radial, theta, u = s.symbols('radial theta u', real=True)
    alpha = s.symbols('alpha', positive=True)
    coords = [radial,theta,u]
    metric = s.diag(1/(radial*radial-1),radial*radial-1,radial*radial)
    metric_a = s.diag(1/(radial*radial-alpha**-2),radial*radial-alpha**-2,radial*radial)
    vector = [radial,-theta,-u]
    lie = s.Matrix(3,3,lambda i,j: sum(vector[k]*s.diff(metric[i,j],coords[k])
               +metric[k,j]*s.diff(vector[k],coords[i])+metric[i,k]*s.diff(vector[k],coords[j]) for k in range(3)))
    equal('replica_metric_derivative_is_Lie_in_open_patch', metric_a.diff(alpha).subs(alpha,1), lie)

    # Covariance witness changes an algebra assignment, not a trace convention.
    va,vb,vc,vd,vf,vg,shift = s.symbols('va vb vc vd vf vg shift',real=True)
    vvshift = s.Matrix([[va,vc+shift*vf],[vc+shift*vf,vb+2*shift*vd+shift**2*vg]])
    equal('algebra_assignment_covariance_determinant', vvshift.det(),
          va*vb-vc**2+2*shift*(va*vd-vc*vf)+shift**2*(va*vg-vf**2))
    checks['adverse_area_only_translation_flux_nonzero'] = s.integrate((1-u*u)**2,(u,-1,1)) > 0
    checks = {name:bool(value) for name,value in checks.items()}
    return {'created_utc':datetime.now(timezone.utc).isoformat(),
            'scope':'Exact finite trace, Gaussian sewing, vertex-label and replica-coordinate algebra; not actual-source integration, continuum estimates or physical-gravity completion.',
            'sympy_version':s.__version__, 'all_pass':all(checks.values()), 'checks':checks,
            'input_hashes':{p:sha(ROOT/p) for p in INPUTS}, 'numerical_source_campaign':False,
            'development_failure':'First check invocation reached JSON output but a SymPy BooleanTrue was not serializable. Converted check flags to built-in bool; no equation was changed.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    args=parser.parse_args()
    if args.mode=='verify':
        data=json.loads(REPORT.read_text())
        checks={'recorded_checks':data['all_pass'] and all(data['checks'].values()),
                'input_hashes':all(sha(ROOT/p)==h for p,h in data['input_hashes'].items())}
        print(json.dumps({'all_pass':all(checks.values()),'checks':checks},indent=2))
        return 0 if all(checks.values()) else 1
    if args.mode=='freeze' and REPORT.exists():
        raise SystemExit('Frozen report exists; do not overwrite.')
    data=calculate()
    if args.mode=='freeze':
        REPORT.parent.mkdir(parents=True,exist_ok=True)
        REPORT.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'mode':args.mode,'all_pass':data['all_pass'],'checks':data['checks']},indent=2))
    return 0 if data['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
