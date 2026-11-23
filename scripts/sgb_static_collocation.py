"""Constrained static pilot with angular equation withheld from fitting."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly, Chebyshev
from scipy.linalg import null_space
import sympy as s
from sgb_kerr_source import metric_function
from sgb_linear_metric_operator import compile_jets,linear_action

ROOT = Path(__file__).resolve().parents[1]
GAUGE = ROOT / 'data/derived/sgb-static-gauge-map-v1/report.json'
SOURCE = ROOT / 'data/derived/sgb-static-metric-source-v1/report.json'
OUT = ROOT / 'data/derived/sgb-static-collocation-v1/report.json'


def setup():
    a,r,u = s.symbols('a r u',real=True)
    f = 1-2/r
    h1,h3 = s.Function('H1')(r),s.Function('H3')(r)
    h = s.diag(h1,h3/f,r*r*h3/(1-u*u),r*r*(1-u*u)*h3)
    symbols = s.symbols('v:6')
    replacements = {fn.diff(r,k):symbols[3*i+k] for i,fn in enumerate((h1,h3)) for k in range(3)}
    entries = list(h)
    for q in (r,u):
        entries.extend(s.diff(v,q) for v in h)
    for q in (r,u):
        for w in (r,u):
            entries.extend(s.diff(v,q,w) for v in h)
    perturb = s.lambdify((r,u,*symbols),[e.xreplace(replacements) for e in entries],'numpy',cse=True)
    background = metric_function()
    data = json.loads(SOURCE.read_text())
    source = s.lambdify(r,s.Matrix([[s.sympify(v,locals={'r':r}) for v in row] for row in data['ricci_source']]),'numpy')
    exact = json.loads(GAUGE.read_text())
    reference = s.lambdify(r,[s.sympify(exact[k],locals={'r':r}) for k in ('H1','H3')],'numpy')
    def operator(x):
        rv = 2/x
        bg = np.asarray(background(0,rv,.3),dtype=float)
        return np.stack([linear_action(bg,np.asarray(perturb(rv,.3,*unit),dtype=float))
                         for unit in np.eye(6)],axis=-1)
    return operator,source,reference


def basis(n):
    p = [Chebyshev.basis(k).convert(kind=Poly)(Poly([-1,2])) for k in range(n+1)]
    h1 = [Poly([0,1,-1])*v for v in p]
    constraint = np.array([[v(0)+2*v.deriv()(0) for v in p]])
    null = null_space(constraint)
    h3 = [sum((null[k,j]*p[k] for k in range(n+1)),Poly([0])) for j in range(n)]
    return h1,h3


def jet_matrix(x,bases):
    result = np.zeros((6,sum(map(len,bases))))
    offset = 0
    for i,polynomials in enumerate(bases):
        for j,p in enumerate(polynomials):
            result[3*i,offset+j] = p(x)
            result[3*i+1,offset+j] = -x*x/2*p.deriv()(x)
            result[3*i+2,offset+j] = x**4/4*p.deriv(2)(x)+x**3/2*p.deriv()(x)
        offset += len(polynomials)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    operator,source,reference = setup()
    train = (1-np.cos(np.pi*(np.arange(40)+.5)/40))/2
    test = np.linspace(.013,.987,61)
    ops = {float(x):operator(x) for x in np.r_[train,test]}
    rows = []
    for n in (4,6,8):
        bases = basis(n)
        matrix,rhs = [],[]
        for x in train:
            action = ops[float(x)]@jet_matrix(x,bases)
            target = source(2/x)
            for i in (0,1):
                row = action[i,i]
                scale = np.linalg.norm(row)
                matrix.append(row/scale)
                rhs.append(target[i,i]/scale)
        matrix,rhs = np.array(matrix),np.array(rhs)
        coefficients,_,rank,singular = np.linalg.lstsq(matrix,rhs,rcond=1e-12)
        assert rank==matrix.shape[1],(n,rank,matrix.shape)
        fields=[]
        unused=[]
        all_residual=[]
        for x in test:
            jets = jet_matrix(x,bases)@coefficients
            delta = np.einsum('ijk,k->ij',ops[float(x)],jets)-source(2/x)
            fields.append(np.max(abs(jets[[0,3]]-reference(2/x))))
            unused.append(abs(delta[2,2]))
            all_residual.append(np.max(abs(delta)))
        h1 = sum((c*p for c,p in zip(coefficients[:n+1],bases[0])),Poly([0]))
        h3 = sum((c*p for c,p in zip(coefficients[n+1:],bases[1])),Poly([0]))
        kappa1 = h1.deriv()(1)/8-h3(1)/8
        row = dict(degree=n,unknowns=len(coefficients),rank=int(rank),
            scaled_condition=float(singular[0]/singular[-1]),
            max_field_error=float(max(fields)),max_withheld_angular_residual=float(max(unused)),
            max_all_component_residual=float(max(all_residual)),
            boundary_errors=[float(abs(h1(0))),float(abs(h1(1))),float(abs(h3(0)+2*h3.deriv()(0)))],
            horizon_areal_shift=float(h3(1)),surface_gravity_correction=float(kappa1),
            coefficients=coefficients.tolist())
        if n>=6:
            assert row['max_field_error']<1e-7,row
            assert row['max_all_component_residual']<1e-7,row
            assert abs(kappa1-73/480)<1e-7,row
            assert abs(h3(1)+49/40)<1e-7,row
        rows.append(row)
    report = dict(gauge_sha256=hashlib.sha256(GAUGE.read_bytes()).hexdigest(),
        source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),train=train.tolist(),test=test.tolist(),rows=rows,
        scope='Static spherical gauge-fixed regression only; H2 absent; angular equation withheld')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in row.items() if k!='coefficients'} for row in rows],indent=2))


if __name__=='__main__':
    main()
