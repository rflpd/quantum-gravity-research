#!/usr/bin/env python3
"""Independent high-precision state reconstruction for tiny entropy remainders."""

import argparse
import json
from pathlib import Path

import mpmath as mp

import entropy_remainder_bounds as provenance

ROOT = provenance.ROOT
PARENT = ROOT/'data/derived/quantum-cubic-remainder-v1/report.json'
OUT = PARENT.with_name('precision-audit.json')


def reconstruct(occupancy, digits):
    with mp.workdps(digits):
        r,t,c = mp.mpf('.02'),mp.mpf('.5'),mp.mpf('.7')
        plus = mp.atan(2*r/((c+t)**2+1-r*r))
        minus = mp.atan(2*r/((c-t)**2+1-r*r))
        average,tilt = (plus+minus)/2,(minus-plus)/2
        amplitude = (mp.sin(plus)*mp.sin(minus))**mp.mpf('.75')
        w,k,F = [mp.mpf(x) for x in ('.7','1.1')],[mp.mpf(x) for x in ('.3','-.4')],[mp.mpf(x) for x in ('.3','.2')]
        q = [mp.exp(-2*mp.pi*x) for x in w]
        L = [average*w[i]+tilt*k[i] for i in range(2)]
        u = [(1-q[i])*amplitude*F[i]*mp.exp(L[i]) for i in range(2)]
        v = [(1-q[i])/q[i]*amplitude*F[i]*mp.exp(-L[i]) for i in range(2)]
        basis = [(i,j) for i in range(occupancy) for j in range(occupancy)]
        probabilities = [q[0]**i*q[1]**j for i,j in basis]
        norm = mp.fsum(probabilities)
        probabilities = [x/norm for x in probabilities]
        size = occupancy**2
        X = mp.matrix(size)
        for column,(i,j) in enumerate(basis):
            if i+1<occupancy:
                X[(i+1)*occupancy+j,column] = u[0]*mp.sqrt(i+1)
            if i>0:
                X[(i-1)*occupancy+j,column] = v[0]*mp.sqrt(i)
            if j+1<occupancy:
                X[i*occupancy+j+1,column] = u[1]*mp.sqrt(j+1)
            if j>0:
                X[i*occupancy+j-1,column] = v[1]*mp.sqrt(j)
        excited = X*mp.diag(probabilities)*X.T
        N = mp.fsum(excited[i,i] for i in range(size))
        delta = excited-N*mp.diag(probabilities)
        rho = mp.diag(probabilities)+delta
        eigen = mp.eigsy(rho,eigvals_only=True)
        if min(eigen)<=0:
            raise AssertionError('High precision positive state expected')
        D = mp.fsum(x*mp.log(x) for x in eigen)-mp.fsum(rho[i,i]*mp.log(probabilities[i]) for i in range(size))
        D2 = mp.mpf(0)
        for i in range(size):
            for j in range(size):
                x,y = probabilities[i],probabilities[j]
                factor = 1/y if x==y else (mp.log(x)-mp.log(y))/(x-y)
                D2 += delta[i,j]**2*factor/2
        return dict(occupancy=occupancy,digits=digits,D=mp.nstr(D,45),D2=mp.nstr(D2,45),
                    remainder=mp.nstr(abs(D-D2),45),smallest_eigenvalue=mp.nstr(min(eigen),30))


def calculate():
    parent = json.loads(PARENT.read_text())
    rows = []
    for occupancy in (4,8):
        lower,higher = reconstruct(occupancy,60),reconstruct(occupancy,80)
        original = next(r for r in parent['scalar_algebra_controls'] if r['occupancy']==occupancy and r['radius']==.02)
        with mp.workdps(60):
            exact = mp.mpf(higher['remainder'])
            difference = abs(mp.mpf(lower['remainder'])/exact-1)
            row = dict(lower=lower,higher=higher,relative_precision_change=float(difference),
                       double_relative_error=float(abs(mp.mpf(str(original['remainder']))/exact-1)),
                       bound=original['bound'],enclosed=bool(exact<mp.mpf(str(original['bound']))))
        rows.append(row)
    checks = dict(precision_stable=all(r['relative_precision_change']<1e-30 for r in rows),
                  tiny_remainders_enclosed=all(r['enclosed'] for r in rows),
                  double_accuracy_measured=all(r['double_relative_error']<.01 for r in rows))
    return dict(script_sha256=provenance.sha(Path(__file__)),parent_sha256=provenance.sha(PARENT),
                rows=rows,checks=checks,all_checks_pass=all(checks.values()),
                limitations=['Independent arithmetic and phase-free reconstruction, not external replication.',
                             'Does not certify continuum or turn parent quadrature into rigorous interval bounds.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen precision receipt exists')
    report = calculate()
    serialized = json.dumps(report,indent=2,allow_nan=False)+'\n'
    if args.verify:
        if OUT.read_text()!=serialized:
            raise AssertionError('Precision audit replay differs')
        print('Exact cubic precision audit replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(json.dumps(report['checks'],indent=2))
    if not report['all_checks_pass']:
        raise SystemExit(1)
