#!/usr/bin/env python3
"""Qualify known entropy bounds and a commuting occupation-tail diagnostic."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

import mpmath as mp
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/entropy-remainder-bounds-v1'
DERIVED = ROOT/'data/derived/entropy-remainder-bounds-v1'
OUT = DERIVED/'report.json'
PROTOCOL = ROOT/'docs/entropy_remainder_bounds_protocol_20260930.md'
URL = 'https://link.springer.com/content/pdf/10.1007/s00205-022-01785-1.pdf'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source(fetch=False):
    pdf, receipt = RAW/'gao-rouze-2022.pdf', RAW/'source.json'
    extracted = DERIVED/'gao-rouze-2022.txt'
    if fetch and not receipt.exists():
        if pdf.exists() or extracted.exists():
            raise FileExistsError('Inspect unreceipted source before retrying')
        with urllib.request.urlopen(URL, timeout=60) as response:
            payload, resolved = response.read(8*1024**2+1), response.url
        if not payload.startswith(b'%PDF') or len(payload)>8*1024**2:
            raise ValueError('Expected PDF no larger than 8 MiB')
        RAW.mkdir(parents=True, exist_ok=True)
        DERIVED.mkdir(parents=True, exist_ok=True)
        with pdf.open('xb') as stream:
            stream.write(payload)
        result = subprocess.run(['pdftotext','-layout',str(pdf),str(extracted)],
                                check=True, capture_output=True, text=True)
        record = dict(url=URL,resolved_url=resolved,
                      retrieved_utc=datetime.now(timezone.utc).isoformat(),
                      bytes=len(payload),sha256=sha(pdf),text_sha256=sha(extracted),
                      extraction_stderr=result.stderr)
        with receipt.open('x') as stream:
            stream.write(json.dumps(record,indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if (record['url']!=URL or record['sha256']!=sha(pdf)
            or record['text_sha256']!=sha(extracted) or record['bytes']!=pdf.stat().st_size):
        raise AssertionError('Source receipt mismatch')
    return record


def matrix_log(matrix):
    p, vectors = np.linalg.eigh(matrix)
    if np.min(p)<=0:
        raise ValueError('Positive definite matrix required')
    return (vectors*np.log(p))@vectors.conj().T


def hessian(sigma, delta):
    p, vectors = np.linalg.eigh(sigma)
    if np.min(p)<=0:
        raise ValueError('Positive definite reference required')
    perturbation = vectors.conj().T@delta@vectors
    total = 0.
    for i, x in enumerate(p):
        for j, y in enumerate(p):
            difference = (x-y)/y
            weight = 1/y if abs(difference)<1e-12 else np.log1p(difference)/(x-y)
            total += abs(perturbation[i,j])**2*weight
    return float(total)


def factors(epsilon):
    if not 0<=epsilon<1:
        raise ValueError('Require 0<=epsilon<1')
    def k(c):
        with mp.workdps(60):
            c = mp.mpf(str(c))
            return float(mp.mpf('.5') if c==1 else (c*mp.log(c)-c+1)/(c-1)**2)
    return 2*k(1+epsilon), 2*k(1-epsilon)


def matrix_case(dimension, epsilon):
    rng = np.random.default_rng(20260930+dimension)
    raw = rng.normal(size=(dimension,dimension))+1j*rng.normal(size=(dimension,dimension))
    sigma = raw@raw.conj().T+np.eye(dimension)
    sigma /= np.trace(sigma)
    p, vectors = np.linalg.eigh(sigma)
    root = (vectors*np.sqrt(p))@vectors.conj().T
    raw = rng.normal(size=(dimension,dimension))+1j*rng.normal(size=(dimension,dimension))
    perturbation = (raw+raw.conj().T)/2
    perturbation -= np.trace(sigma@perturbation).real*np.eye(dimension)
    perturbation /= np.max(np.abs(np.linalg.eigvalsh(perturbation)))
    delta = epsilon*root@perturbation@root
    rho = sigma+delta
    relative_entropy = np.trace(rho@(matrix_log(rho)-matrix_log(sigma))).real
    d2 = hessian(sigma,delta)/2
    integral, error = quad(lambda t:(1-t)*hessian(sigma+t*delta,delta),0,1,
                           epsabs=1e-13,epsrel=1e-12)
    diagonal_only = float(np.sum(np.abs(np.diag(vectors.conj().T@delta@vectors))**2/p)/2)
    lower, upper = factors(epsilon)
    return dict(dimension=dimension,epsilon=epsilon,D=float(relative_entropy),D2=d2,
                lower=lower*d2,upper=upper*d2,hessian_integral=integral,
                integral_error_estimate=error,diagonal_only_D2=diagonal_only,
                commutator_norm=float(np.linalg.norm(sigma@delta-delta@sigma)),
                trace_error=float(abs(np.trace(rho)-1)))


def oscillator_case(mixture):
    with mp.workdps(80):
        q, lam = mp.mpf('.4'), mp.mpf(str(mixture))
        a, cutoff = (1-q)/q, 80
        g = lambda x:(1+x)*mp.log1p(x)-x
        partial = mp.fsum((1-q)*q**n*g(lam*(a*n-1)) for n in range(cutoff+1))
        mean, second = q/(1-q), q*(1+q)/(1-q)**2
        start = cutoff+1
        tail = lam**2*q**start*(a*a*(start*start+2*start*mean+second)
                                -2*a*(start+mean)+1)
        d2 = lam**2/(2*q)
        third = (1+q)/q**2+2*(1-q)
        bound = lam**3*third/(6*(1-lam)**2)
        return dict(mixture=str(lam),D_partial=mp.nstr(partial,60),D2=mp.nstr(d2,60),
                    tail_upper=mp.nstr(tail,60),remainder=mp.nstr(abs(partial-d2),60),
                    cubic_bound=mp.nstr(bound,60),absolute_third_moment=mp.nstr(third,30),
                    occupation_ratios={str(n):mp.nstr(1+lam*(a*n-1),30) for n in (10,100,1000)},
                    bound_pass=bool(abs(partial-d2)+tail<bound))


def calculate():
    rows = [matrix_case(d,e) for d in (2,3,5) for e in (.05,.2,.5,.9)]
    oscillators = [oscillator_case(x) for x in (.1,.05,.025)]
    checks = dict(
        faithful_trace_controls=all(r['trace_error']<1e-12 for r in rows),
        hessian_integral=all(abs(r['D']-r['hessian_integral'])<2e-10 for r in rows),
        known_broad_bound=all(-2e-11<=r['D']<=2*r['D2']+2e-11 for r in rows),
        conditional_bounds=all(r['lower']-2e-11<=r['D']<=r['upper']+2e-11 for r in rows),
        noncommuting_shortcut_rejected=all(r['commutator_norm']>1e-5 and
                                         abs(r['diagonal_only_D2']/r['D2']-1)>.01 for r in rows),
        zero_limit=factors(0)==(1.,1.),
        oscillator_cubic_bound=all(r['bound_pass'] for r in oscillators),
        divergent_ratio_visible=all(float(r['occupation_ratios']['1000'])>10 for r in oscillators),
    )
    return dict(script_sha256=sha(Path(__file__)),protocol_sha256=sha(PROTOCOL),source=source(),
                rows=rows,oscillators=oscillators,checks={k:bool(v) for k,v in checks.items()},
                all_checks_pass=bool(all(checks.values())),
                continuum_wedge_bound_proved=False,new_physics=False,novelty_established=False,
                decision='Reject uniform relative-operator smallness shortcut; qualify weighted quantum remainder next.',
                limitations=['Known inequalities and a direct corollary, not novel theorems.',
                             'Commuting oscillator family is not the holographic wedge state.',
                             'Analytic tail bound evaluated with mpmath, not interval arithmetic.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source',action='store_true')
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if args.fetch_source:
        print(json.dumps(source(True),indent=2))
    else:
        if not args.verify and OUT.exists():
            raise FileExistsError('Frozen report exists')
        report = calculate()
        serialized = json.dumps(report,indent=2,allow_nan=False)+'\n'
        if args.verify:
            if OUT.read_text()!=serialized:
                raise AssertionError('Entropy bounds replay differs')
            print('Exact entropy bounds replay passed')
        else:
            DERIVED.mkdir(parents=True,exist_ok=True)
            with OUT.open('x') as stream:
                stream.write(serialized)
            print(json.dumps(report['checks'],indent=2))
        if not report['all_checks_pass']:
            raise SystemExit(1)
