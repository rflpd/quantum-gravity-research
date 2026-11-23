"""Local nullness-defect subtraction experiment; not a global metric solution."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_operator_precision_audit import mp_ricci
from sgb_source_precision_audit import source_at
from sgb_spectral_precision_audit import spectral_jets
from sgb_kerr_source import metric_function
from sgb_rotating_pilot import local_maps,INPUT as SCALAR
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-axis-chebyshev-fit-v1/report.json'
OUTDIR = ROOT/'data/derived/sgb-ingoing-nullness-subtraction-v1'


def peak(matrix):
    i,j = max(((i,j) for i in range(4) for j in range(4)),key=lambda ij:abs(matrix[ij[0],ij[1]]))
    return dict(value=float(abs(matrix[i,j])),indices=[i,j])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    args = parser.parse_args()
    out = OUTDIR/f'report-{args.digits}.json'
    fits = json.loads(INPUT.read_text())
    selected = [row for row in fits['rows'] if row['n'] in (18,26) and row['scheme']=='frame_r4']
    scalar = json.loads(SCALAR.read_text())
    coefficients = {int(k):np.array(v) for row in scalar['results'] if row['a']==.85
                    for k,v in row['coefficients128'].items()}
    ells = sorted(coefficients)
    scalar_matrix = np.array([coefficients[ell] for ell in ells]).T
    fn = metric_function()
    mapping,_ = local_maps()
    rows = []
    checks = []
    with mp.workdps(args.digits):
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        root_shift = mp.nstr(rp-root,50)
        for uv in ('.3','.97','.998'):
            u = mp.mpf(uv)
            for offset in ('1e-7','1e-9','1e-10'):
                epsilon = mp.mpf(offset)
                r = root+epsilon
                x = rp/r
                bg = list(map(mp.mpf,fn(a,r,u)))
                g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
                sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
                sine2 = 1-u*u
                J = mp.eye(4)
                J[0,1] = -(r*r+a*a)/delta
                J[3,1] = -a/delta
                J[2,2] = -mp.sqrt(sine2)
                # Columns are new (v,r,theta,psi); rows old (t,r,u,phi).
                transformed = J.T*g*J
                exact = mp.matrix(4)
                exact[0,0] = -(1-2*r/sigma)
                exact[0,1] = exact[1,0] = 1
                exact[0,3] = exact[3,0] = -2*a*r*sine2/sigma
                exact[1,3] = exact[3,1] = -a*sine2
                exact[2,2] = sigma
                exact[3,3] = sine2*(r*r+a*a+2*a*a*r*sine2/sigma)
                metric_error = max(abs(v) for v in transformed-exact)
                assert metric_error<mp.mpf('1e-50')
                sjets = spectral_jets(scalar_matrix,ells,x,u,rp)
                source,_,_ = source_at(fn,a,r,u,sjets)
                m = np.asarray(mapping(a,r,u),dtype=object)
                for fit in selected:
                    coeff = np.array(fit['coefficients']).reshape(4,fit['n']+1,fit['lmax']//2+1)
                    jets = [value for field in coeff for value in
                            spectral_jets(field,range(0,fit['lmax']+1,2),x,u,rp)]
                    horizon_jets = [spectral_jets(field,range(0,fit['lmax']+1,2),rp/root,u,rp) for field in coeff]
                    kval = lambda v: a*a*(1-v*v)/(root*root+a*a*v*v)
                    k,ku,kuu = kval(u),mp.diff(kval,u),mp.diff(kval,u,2)
                    b = [2*horizon_jets[1][j]-horizon_jets[3][j] for j in (0,2,5)]
                    defect = [-horizon_jets[0][0]+k*b[0],
                              -horizon_jets[0][2]+ku*b[0]+k*b[1],
                              -horizon_jets[0][5]+kuu*b[0]+2*ku*b[1]+k*b[2]]
                    # H1 += D(u), radially constant: makes -H1+K(2H2-H4)=0 at root.
                    for j,d in zip((0,2,5),defect):
                        jets[j] += d
                    h = [mp.fsum(mp.mpf(m[k,j])*jets[j] for j in range(24)) for k in range(112)]
                    step = mp.mpf('1e-45' if args.digits==90 else '1e-55')
                    curved = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    action = mp.matrix([[mp.im(curved[i,j])/step for j in range(4)] for i in range(4)])
                    residual = action-source
                    covariant = residual*g
                    ingoing = J.T*covariant*J
                    metric_part = J.T*(action*g)*J
                    source_part = J.T*(source*g)*J
                    aa,bb = (r*r+a*a)/delta,a/delta
                    terms = [covariant[1,1],-aa*(covariant[0,1]+covariant[1,0]),
                             -bb*(covariant[3,1]+covariant[1,3]),aa*aa*covariant[0,0],
                             aa*bb*(covariant[0,3]+covariant[3,0]),bb*bb*covariant[3,3]]
                    assert abs(mp.fsum(terms)-ingoing[1,1])<mp.mpf('1e-45')
                    restored = (J.T**-1)*ingoing*(J**-1)
                    roundtrip = max(abs(v) for v in restored-covariant)
                    assert roundtrip<mp.mpf('1e-50')
                    trace_before = sum(residual[i,i] for i in range(4))
                    regular_mixed = ingoing*(exact**-1)
                    trace_error = abs(trace_before-sum(regular_mixed[i,i] for i in range(4)))
                    assert trace_error<mp.mpf('1e-50')
                    rows.append(dict(n=fit['n'],lmax=fit['lmax'],u=float(u),offset=float(epsilon),
                                     nullness_defect_value_du_duu=[mp.nstr(v,50) for v in defect],
                                     signed_rr=mp.nstr(ingoing[1,1],50),
                                     metric_rr=mp.nstr(metric_part[1,1],50),
                                     source_rr=mp.nstr(source_part[1,1],50),
                                     rr_terms=[mp.nstr(v,50) for v in terms],
                                     epsilon_cubed_rr=mp.nstr(epsilon**3*ingoing[1,1],50),
                                     epsilon_squared_rr=mp.nstr(epsilon**2*ingoing[1,1],50),
                                     bl_mixed=peak(residual),bl_covariant=peak(covariant),
                                     ingoing_covariant=peak(ingoing),
                                     ingoing_matrix=[[float(ingoing[i,j]) for j in range(4)] for i in range(4)]))
                    checks.append(float(max(metric_error,roundtrip,trace_error)))
    paths = (Path(__file__),INPUT,SCALAR,ROOT/'scripts/sgb_operator_precision_audit.py',
             ROOT/'scripts/sgb_source_precision_audit.py',ROOT/'scripts/sgb_spectral_precision_audit.py',
             ROOT/'scripts/sgb_kerr_source.py',ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_clustered.py')
    report = dict(saved_radius_minus_exact_root=root_shift,rows=rows,max_transform_check=max(checks),digits=args.digits,
                  complex_step='1e-45' if args.digits==90 else '1e-55',
                  scope='First-order residual transformed by background Kerr Jacobian because zeroth-order Ricci residual vanishes. Finite offsets; covariant component maxima are chart-dependent, not invariant error norms. 90/110 digit variants use different complex steps; fixed binary64 coefficients. Offsets measured from exact Kerr root. Local radially constant H1 correction cancels horizon nullness and its first two angular derivatives. Not a refit or an asymptotically admissible global solution. Signed rr and six transform terms saved as 50-digit strings.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(out.read_text()),report)
    else:
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(output=str(out),rows=len(rows),digits=args.digits,max_transform_check=max(checks),verified=args.verify),indent=2))


if __name__=='__main__':
    main()
