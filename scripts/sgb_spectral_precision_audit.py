"""High-precision spectral evaluation of fixed saved coefficients."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_operator_precision_audit import mp_ricci
from sgb_rotating_pilot import basis_jets,local_maps,INPUT as SCALAR
from sgb_kerr_source import metric_function,scalar_derivatives
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT/'data/derived/sgb-operator-precision-audit-v1/report.json'
FITS = ROOT/'data/derived/sgb-rotating-angular-refinement-v1'
OUT = ROOT/'data/derived/sgb-spectral-precision-audit-v1/report.json'


def polynomial_jets(y,degree,kind):
    out = [(mp.mpf(1),mp.mpf(0),mp.mpf(0))]
    if degree:
        out.append((y,mp.mpf(1),mp.mpf(0)))
    for k in range(2,degree+1):
        a = mp.mpf(2) if kind=='chebyshev' else mp.mpf(2*k-1)/k
        b = mp.mpf(1) if kind=='chebyshev' else mp.mpf(k-1)/k
        v,d,dd = out[-1]
        w,e,ee = out[-2]
        out.append((a*y*v-b*w,a*(v+y*d)-b*e,a*(2*d+y*dd)-b*ee))
    return out


def spectral_jets(coefficients,ells,x,u,rp):
    radial = polynomial_jets(2*x-1,len(coefficients)-1,'chebyshev')
    angular = polynomial_jets(u,max(ells),'legendre')
    partial = {}
    for dx,du in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        partial[dx,du] = mp.fsum(mp.mpf(float(c))*2**dx*radial[i][dx]*angular[ell][du]
                                  for i,row in enumerate(coefficients) for c,ell in zip(row,ells))
    return [partial[0,0],-x*x/rp*partial[1,0],partial[0,1],
            (x**4*partial[2,0]+2*x**3*partial[1,0])/rp**2,
            -x*x/rp*partial[1,1],partial[0,2]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    selected = json.loads(AUDIT.read_text())
    fits = json.loads((FITS/'report.json').read_text())
    cache = np.load(FITS/'operators.npz')
    scalar = json.loads(SCALAR.read_text())
    assert str(cache['scalar_sha256'])==hashlib.sha256(SCALAR.read_bytes()).hexdigest()
    coefficients = {int(k):np.array(v) for row in scalar['results'] if row['a']==.85
                    for k,v in row['coefficients128'].items()}
    scalar_ells = sorted(coefficients)
    scalar_matrix = np.array([coefficients[ell] for ell in scalar_ells]).T
    mapping,_ = local_maps()
    bgfn = metric_function()
    rp = 1+np.sqrt(1-.85**2)
    with mp.workdps(70):
        recurrence_errors = []
        for kind,fn,degree in (('chebyshev',mp.chebyt,128),('legendre',mp.legendre,64)):
            for y in (mp.mpf('.137'),mp.mpf('.997')):
                jets = polynomial_jets(y,degree,kind)[degree]
                recurrence_errors.extend(abs(jets[k]-mp.diff(lambda q:fn(degree,q),y,k)) for k in range(3))
        recurrence_max = float(max(recurrence_errors))
        assert max(recurrence_errors)<mp.mpf('1e-60')
    rows = []
    for point in selected['rows']:
        fit = next(row for row in fits['rows'] if row['n']==point['n'] and row['lmax']==point['lmax'] and row['scheme']=='frame_r4')
        x,u = point['x'],point['u']
        r = rp/x
        n,lmax = fit['n'],fit['lmax']
        coeff = np.array(fit['coefficients']).reshape(4,n+1,lmax//2+1)
        double_jets = basis_jets(x,u,n,lmax,rp)@np.array(fit['coefficients'])
        grad,hess = scalar_derivatives(.85,r,u,coefficients)
        double_scalar = np.array([grad[1],grad[2],hess[1,1],hess[1,2],hess[2,2]])
        actions,field_values,scalar_values = [],[],[]
        for digits in (70,90):
            with mp.workdps(digits):
                av,rv,uv,xv,pv = map(mp.mpf,(.85,float(r),float(u),float(x),float(rp)))
                jets = [value for field in coeff for value in spectral_jets(field,range(0,lmax+1,2),xv,uv,pv)]
                scalar_jets = spectral_jets(scalar_matrix,scalar_ells,mp.mpf(float(rp/r)),uv,pv)
                field_values.append(np.array(list(map(float,jets))))
                scalar_values.append(np.array(list(map(float,scalar_jets[1:]))))
                bg = list(map(mp.mpf,bgfn(av,rv,uv)))
                matrix = np.asarray(mapping(av,rv,uv),dtype=object)
                eps = mp.mpf('1e-35')
                for kind,values in (('frozen',list(map(lambda v:mp.mpf(float(v)),double_jets))),('spectral',jets)):
                    h = [mp.fsum(mp.mpf(matrix[k,j])*values[j] for j in range(24)) for k in range(112)]
                    ricci = mp_ricci([v+mp.j*eps*w for v,w in zip(bg,h)])
                    actions.append((digits,kind,np.array([[float(mp.im(ricci[b,c])/eps) for c in range(4)] for b in range(4)])))
        last = {kind:value for digits,kind,value in actions if digits==90}
        delta = last['spectral']-last['frozen']
        scale = frame_scale(np.array([[x,u]]),4,rp)[0]
        residual = last['spectral']-cache['targets'][point['index']]
        rows.append(dict(n=n,lmax=lmax,region=point['region'],x=x,u=u,
            field_jet_max_difference=float(np.max(abs(field_values[-1]-double_jets))),
            scalar_derivative_max_difference=float(np.max(abs(scalar_values[-1]-double_scalar))),
            field_70_vs90_max=float(np.max(abs(field_values[0]-field_values[1]))),
            scalar_70_vs90_max=float(np.max(abs(scalar_values[0]-scalar_values[1]))),
            spectral_action_scaled_correction=float(max(abs(delta[b,c]*scale[j]) for j,(b,c) in enumerate(COMPONENTS))),
            spectral_operator_scaled_residual=float(max(abs(residual[b,c]*scale[j]) for j,(b,c) in enumerate(COMPONENTS)))))
    paths = (Path(__file__),AUDIT,FITS/'report.json',FITS/'operators.npz',SCALAR,
             ROOT/'scripts/sgb_operator_precision_audit.py',ROOT/'scripts/sgb_rotating_pilot.py',
             ROOT/'scripts/sgb_kerr_source.py',ROOT/'scripts/sgb_rotating_decay_weights.py',ROOT/'scripts/sgb_rotating_clustered.py')
    report = dict(rows=rows,recurrence_check_max=recurrence_max,
        scope='Fixed binary64 coefficients/coordinates, high-precision recurrence and tensor arithmetic. Source contractions remain cached. Cannot recover fit/coefficient truncation errors; 70/90 comparisons rounded to binary64.',
        hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
