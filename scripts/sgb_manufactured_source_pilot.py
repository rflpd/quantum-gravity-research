"""Direct metric derivatives and exact tangent source for a manufactured field."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s
import sgb_pilot_exact_zeros as geometry
from sgb_factored_infinity import jets
from sgb_operator_precision_audit import mp_ricci
from sgb_split_radial_design import digest

ROOT = geometry.ROOT
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'
GRID = ROOT/'data/derived/sgb-multiscale-coverage-pilot-v1/points.npz'
PROTOCOL = ROOT/'docs/sgb_multiscale_coverage_protocol.json'
OUT = ROOT/'data/derived/sgb-manufactured-source-pilot-v1'


def initialize():
    global EXPRESSIONS,PARAMETERS
    geometry.initialize()
    a,r,u = geometry.SYMBOLS
    p = s.Rational(float(1+np.sqrt(1-.85**2)))
    x = p/r
    q = (1-x)**3
    h1,h2,h3 = x*x*q*s.legendre(2,u),2*x*q*s.legendre(4,u),-x*x*q*s.legendre(2,u)
    h4 = h3+x*x*(1-u*u)*q*s.legendre(4,u)
    sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
    h = s.zeros(4)
    h[0,0] = h1
    h[0,3] = h[3,0] = -2*a*r*(1-u*u)/sigma*h2
    h[1,1],h[2,2] = sigma/delta*h3,sigma/(1-u*u)*h3
    h[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*h4
    EXPRESSIONS = list(h)+[s.diff(v,z) for z in (r,u) for v in h]+[s.diff(v,z,w) for z in (r,u) for w in (r,u) for v in h]
    PARAMETERS = json.loads(FIELD.read_text())['parameters']


def evaluate(task):
    index,point = task
    p0 = float(1+np.sqrt(1-.85**2))
    values = [s.Rational(float(v)) for v in (.85,p0/point[0],point[1])]
    substitution = dict(zip(geometry.SYMBOLS,values))
    bg = [v.subs(substitution) for v in geometry.EXPRESSIONS]
    h = [v.subs(substitution) for v in EXPRESSIONS]
    assert all(v.is_Rational for v in bg+h)
    source = geometry.linear_ricci(bg,h)
    selected = [source[b][c] for b,c in geometry.COMPONENTS]
    pairs = {}
    for digits in (100,120):
        with mp.workdps(digits):
            f = lambda v:mp.mpf(int(v.p))/int(v.q)
            a,r,u = map(f,values)
            p = mp.mpf(p0)
            native = jets(PARAMETERS,26,30,p/r,u,p)
            mapping = np.asarray(geometry.MAPPING(a,r,u),dtype=object)
            mapped = [mp.fsum(mp.mpf(mapping[k,j])*native[j] for j in range(24)) for k in range(112)]
            direct = list(map(f,h))
            step = mp.power(10,-digits//2)
            result = mp_ricci([f(v)+mp.j*step*w for v,w in zip(bg,mapped)])
            actual = [mp.im(result[b,c])/step for b,c in geometry.COMPONENTS]
            exact = [mp.mpf(v.numerator)/v.denominator for v in selected]
            jet_error = max(abs(v-w)/(1+abs(w)) for v,w in zip(mapped,direct))
            source_error = max(abs(v-w)/(1+abs(w)) for v,w in zip(actual,exact))
            pairs[str(digits)] = dict(source=[mp.nstr(v,60) for v in actual],exact=[mp.nstr(v,60) for v in exact],
                                      relative_jet_error=mp.nstr(jet_error,30),relative_source_error=mp.nstr(source_error,30),
                                      passed=bool(jet_error<mp.mpf('1e-70') and source_error<mp.mpf('1e-70')))
    exact_strings = [str(v) for v in selected]
    agreement = pairs['100']['source']==pairs['120']['source']==pairs['120']['exact']==pairs['100']['exact']
    return dict(index=index,point=list(point),coordinates_rational=[str(v) for v in values],
                exact_source=exact_strings,pairs=pairs,passed=agreement and all(v['passed'] for v in pairs.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    field = json.loads(FIELD.read_text())
    assert field['passed']
    for name,value in field['hashes'].items():
        assert digest(ROOT/name)==value
    points = np.load(GRID)['points']
    indices = json.loads(PROTOCOL.read_text())['pilot_indices']
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=6,initializer=initialize) as pool:
        for row in pool.map(evaluate,[(i,points[i]) for i in indices]):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text())==row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row,indent=2)+'\n')
            rows.append(row)
    paths = [Path(__file__),Path(geometry.__file__),FIELD,GRID,PROTOCOL]
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_exact_tangent_ricci','sgb_factored_infinity','sgb_operator_precision_audit','sgb_rotating_pilot','sgb_rotating_fit_diagnostics','sgb_spectral_precision_audit')]
    report = dict(rows=rows,passed=all(r['passed'] for r in rows),
                  max_relative_jet_error=max(float(v['relative_jet_error']) for r in rows for v in r['pairs'].values()),
                  max_relative_source_error=max(float(v['relative_source_error']) for r in rows for v in r['pairs'].values()),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='6rounded training coordinates; direct differentiated metric perturbation plus exact rational tangent source vs production map/native jets/complex step.60digit source agreement,1e-70error gates. Not A*z source, full-grid cache or fit. Shared geometry/tensor conventions remain.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured direct-source pilot replay matches',flush=True)
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
