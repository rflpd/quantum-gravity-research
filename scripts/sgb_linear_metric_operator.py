"""Interior stationary linear Ricci operator via analytic metric jets."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/sgb-linear-metric-operator-v1/report.json'
STATIC = ROOT / 'data/derived/sgb-static-metric-solution-v1/report.json'
SOURCE = ROOT / 'data/derived/sgb-static-metric-source-v1/report.json'
IDX = range(4)


def mixed_ricci(values):
    values = np.asarray(values)
    g = values[:16].reshape(4,4)
    gi = np.linalg.inv(g)
    dg = np.zeros((4,4,4),dtype=values.dtype)
    ddg = np.zeros((4,4,4,4),dtype=values.dtype)
    dg[1:3] = values[16:48].reshape(2,4,4)
    ddg[1:3,1:3] = values[48:].reshape(2,2,4,4)
    dgi = -np.einsum('ab,ebc,cd->ead',gi,dg,gi)
    gamma = np.zeros((4,4,4),dtype=values.dtype)
    dgamma = np.zeros((4,4,4,4),dtype=values.dtype)
    for a,b,c in itertools.product(IDX,repeat=3):
        for d in IDX:
            h = dg[b,d,c]+dg[c,d,b]-dg[d,b,c]
            gamma[a,b,c] += .5*gi[a,d]*h
            for e in IDX:
                dh = ddg[e,b,d,c]+ddg[e,c,d,b]-ddg[e,d,b,c]
                dgamma[e,a,b,c] += .5*(dgi[e,a,d]*h+gi[a,d]*dh)
    ricci = np.zeros((4,4),dtype=values.dtype)
    for b,d in itertools.product(IDX,repeat=2):
        ricci[b,d] = sum(dgamma[a,a,d,b]-dgamma[d,a,a,b]
            +sum(gamma[a,a,e]*gamma[e,d,b]-gamma[a,d,e]*gamma[e,a,b] for e in IDX)
                        for a in IDX)
    return ricci@gi


def linear_action(background,perturbation,step=1e-25):
    return mixed_ricci(background+1j*step*perturbation).imag/step


def compile_jets(metric,a,r,u):
    entries = list(metric)
    for q in (r,u):
        entries.extend(s.diff(v,q) for v in metric)
    for q in (r,u):
        for w in (r,u):
            entries.extend(s.diff(v,q,w) for v in metric)
    return s.lambdify((a,r,u),entries,'numpy',cse=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    a,r,u = s.symbols('a r u',real=True)
    sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
    g = s.zeros(4)
    g[0,0] = -(1-2*r/sigma)
    g[0,3] = g[3,0] = -2*a*r*(1-u*u)/sigma
    g[1,1],g[2,2] = sigma/delta,sigma/(1-u*u)
    g[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
    spin = g.diff(a)
    xi = (1-u*u)/r
    gauge = s.Matrix(4,4,lambda b,c: xi*s.diff(g[b,c],r)
        +(g[1,c]*s.diff(xi,r) if b==1 else g[1,c]*s.diff(xi,u) if b==2 else 0)
        +(g[b,1]*s.diff(xi,r) if c==1 else g[b,1]*s.diff(xi,u) if c==2 else 0))
    arbitrary = s.zeros(4)
    arbitrary[0,0] = (1+u*u)/r**3
    arbitrary[1,1] = 1/r**4
    arbitrary[0,3] = arbitrary[3,0] = a*(1-u*u)/r**2
    static_data = json.loads(STATIC.read_text())
    static = s.zeros(4)
    static[0,0] = s.sympify(static_data['gtt1'],locals={'r':r})
    static[1,1] = s.sympify(static_data['grr1'],locals={'r':r})
    funcs = {name:compile_jets(m,a,r,u) for name,m in
             [('background',g),('spin',spin),('gauge',gauge),('arbitrary',arbitrary),('static',static)]}
    source_data = json.loads(SOURCE.read_text())
    source_fn = s.lambdify(r,s.Matrix([[s.sympify(v,locals={'r':r}) for v in row]
                             for row in source_data['ricci_source']]),'numpy')
    rows = []
    for av in (0.,.85,.99):
        for factor,uv in ((1.4,.2),(4.,-.6)):
            rv = factor*(1+np.sqrt(1-av*av))
            jets = {name:np.array(fn(av,rv,uv),dtype=float) for name,fn in funcs.items()}
            b = jets['background']
            spin_error = float(np.max(abs(linear_action(b,jets['spin']))))
            gauge_error = float(np.max(abs(linear_action(b,jets['gauge']))))
            assert max(spin_error,gauge_error)<1e-9
            action = linear_action(b,jets['arbitrary'])
            step_error = float(np.max(abs(action-linear_action(b,jets['arbitrary'],1e-20))))
            assert step_error<1e-10
            fd = []
            for eps in (1e-3,5e-4,2.5e-4,2.5e-5,2.5e-6):
                central = (mixed_ricci(b+eps*jets['arbitrary'])-mixed_ricci(b-eps*jets['arbitrary']))/(2*eps)
                fd.append(float(np.max(abs(central-action))))
            assert fd[-1]<1e-7,(av,rv,uv,fd)
            static_error = None
            if av==0:
                static_error = float(np.max(abs(linear_action(b,jets['static'])-source_fn(rv))))
                assert static_error<1e-10
            combo = linear_action(b,2*jets['arbitrary']-3*jets['gauge'])
            linearity = float(np.max(abs(combo-(2*action-3*linear_action(b,jets['gauge'])))))
            assert linearity<1e-10
            rows.append(dict(a=av,r=rv,u=uv,spin_null_error=spin_error,gauge_null_error=gauge_error,
                             complex_step_difference=step_error,central_differences=fd,
                             static_source_error=static_error,linearity_error=linearity))
    report = dict(rows=rows,central_steps=[1e-3,5e-4,2.5e-4,2.5e-5,2.5e-6],
                  initial_failure='spin .99, r=1.5974943037153224, u=.2: coarse step2.5e-4 error0.0001285889776347915 exceeded1e-7; refined steps without changing tolerance',
                  static_sha256=hashlib.sha256(STATIC.read_bytes()).hexdigest(),
                  source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                  scope='Interior stationary mixed Ricci directional derivative; no boundary conditions or global metric solve')
    if args.verify:
        assert json.loads(OUT.read_text())==report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
