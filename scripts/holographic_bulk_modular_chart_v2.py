#!/usr/bin/env python3
"""Exact rational chart identities for the same-source angular kernel."""
import hashlib
import json
from pathlib import Path
import time
import sympy as s

ROOT=Path(__file__).resolve().parents[1]
DOC='docs/holographic_bulk_modular_source_kernel_20261025.md'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    out=ROOT/'data/derived/holographic-bulk-modular-chart-v2'
    out.mkdir(exist_ok=False)
    inputs={p:sha(ROOT/p) for p in (DOC,'scripts/holographic_bulk_modular_chart_v2.py')}
    (out/'script.py').write_bytes(Path(__file__).read_bytes())
    (out/'candidate.md').write_bytes((ROOT/DOC).read_bytes())
    start=time.monotonic()
    # r=exp(xi)>1, v=exp(u)>0, t=tan(theta/2); identities are rational.
    r,v,t,a=s.symbols('r v t a',positive=True)
    rho=(r+1/r)/2
    radial=(r-1/r)/2
    cu,su=(v+1/v)/2,(v-1/v)/2
    ct,st=(1-t*t)/(1+t*t),2*t/(1+t*t)
    denominator=rho*cu+radial*ct
    z=a/denominator
    x=a*rho*su/denominator
    y=a*radial*st/denominator
    points=s.Matrix([z,x,y])
    coords=s.Matrix([r,v,t])
    jac=points.jacobian(coords)
    metric=jac.T*jac/z**2
    expected=s.diag(1/r**2,rho**2/v**2,4*radial**2/(1+t*t)**2)
    residuals={}
    for i in range(3):
        for j in range(i,3):
            residuals[f'metric_{i}{j}']=s.factor(metric[i,j]-expected[i,j])
    expected_vector=s.Matrix([y*z/a,y*x/a,(a*a+y*y-x*x-z*z)/(2*a)])
    vector=points.diff(t)*(1+t*t)/2
    for i in range(3):
        residuals[f'modular_generator_{i}']=s.factor(vector[i]-expected_vector[i])
    residuals['angle_real']=s.factor(a*a-x*x-y*y-z*z-2*a*a*radial*ct/denominator)
    residuals['angle_imaginary']=s.factor(2*a*y-2*a*a*radial*st/denominator)
    # Positive volume density after r>1 and angular patch orientation are specified.
    density=2*rho*radial/(r*v*(1+t*t))
    # The already checked full pullback metric fixes its volume uniquely.
    # This avoids v1's redundant expensive expansion of the raw Jacobian.
    residuals['volume_from_verified_metric']=s.factor(s.prod(expected.diagonal())-density**2)
    gates={k:value==0 for k,value in residuals.items()}
    gates['inputs_unchanged']=all(sha(ROOT/p)==value for p,value in inputs.items())
    report=dict(inputs=inputs,gates=gates,all_pass=all(gates.values()),
                residuals={k:str(value) for k,value in residuals.items()},
                seconds=time.monotonic()-start,
                scope='Exact AdS-Rindler chart, Euclidean generator, angle and volume identities for finite-source pushforward.',
                scalar_transfer_domain_proved=False,gravitational_factorization_proved=False,
                selected_modular_residual_computed=False)
    with (out/'report.json').open('x') as f:
        json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps(dict(all_pass=report['all_pass'],gates=gates,seconds=report['seconds'])))
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':
    main()
