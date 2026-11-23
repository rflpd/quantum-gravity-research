"""High-precision source geometry and contractions at residual audit points."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_kerr_source import metric_function,PERMS
from sgb_rotating_pilot import INPUT as SCALAR
from sgb_spectral_precision_audit import spectral_jets
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT/'data/derived/sgb-operator-precision-audit-v1/report.json'
FITS = ROOT/'data/derived/sgb-rotating-angular-refinement-v1'
OUT = ROOT/'data/derived/sgb-source-precision-audit-v1/report.json'
IDX = range(4)


def geometry(values):
    g = mp.matrix([[values[4*i+j] for j in IDX] for i in IDX])
    gi = g**-1
    dg = {(k,i,j):mp.mpf(0) for k,i,j in itertools.product(IDX,repeat=3)}
    ddg = {(k,l,i,j):mp.mpf(0) for k,l,i,j in itertools.product(IDX,repeat=4)}
    for k in (1,2):
        for i,j in itertools.product(IDX,repeat=2):
            dg[k,i,j] = values[16+(k-1)*16+4*i+j]
            for l in (1,2):
                ddg[k,l,i,j] = values[48+((k-1)*2+l-1)*16+4*i+j]
    dgi = {(k,i,j):-sum(gi[i,b]*dg[k,b,c]*gi[c,j] for b,c in itertools.product(IDX,repeat=2))
           for k,i,j in itertools.product(IDX,repeat=3)}
    gamma,dgamma = {},{}
    for i,j,k in itertools.product(IDX,repeat=3):
        gamma[i,j,k] = sum(gi[i,l]*(dg[j,l,k]+dg[k,l,j]-dg[l,j,k]) for l in IDX)/2
        for q in IDX:
            dgamma[q,i,j,k] = sum(dgi[q,i,l]*(dg[j,l,k]+dg[k,l,j]-dg[l,j,k])
                +gi[i,l]*(ddg[q,j,l,k]+ddg[q,k,l,j]-ddg[q,l,j,k]) for l in IDX)/2
    riemann = {(i,j,k,l):dgamma[k,i,l,j]-dgamma[l,i,k,j]
               +sum(gamma[i,k,b]*gamma[b,l,j]-gamma[i,l,b]*gamma[b,k,j] for b in IDX)
               for i,j,k,l in itertools.product(IDX,repeat=4)}
    return gi,gamma,riemann


def source_at(fn,a,r,u,jets):
    gi,gamma,riemann = geometry(list(map(mp.mpf,fn(a,r,u))))
    gradient = mp.matrix([0,jets[1],jets[2],0])
    partial = mp.matrix(4)
    partial[1,1],partial[1,2],partial[2,1],partial[2,2] = jets[3],jets[4],jets[4],jets[5]
    hessian = mp.matrix([[partial[i,j]-sum(gamma[k,i,j]*gradient[k] for k in IDX) for j in IDX] for i in IDX])
    mixed_h = gi*hessian
    raised = {(i,j,k,l):sum(gi[j,b]*riemann[i,b,k,l] for b in IDX)
              for i,j,k,l in itertools.product(IDX,repeat=4)}
    contraction = mp.matrix(4)
    for (mu,lam,gam,delta),left in PERMS:
        for (nu,sigma,alpha,beta),right in PERMS:
            contraction[mu,nu] += int(left*right)*raised[gam,delta,alpha,beta]*mixed_h[lam,sigma]
    trace = sum(contraction[i,i] for i in IDX)
    source = gradient*(gi*gradient).T/2-contraction+trace*mp.eye(4)/2
    vacuum = max(abs(sum(riemann[k,i,k,j] for k in IDX)) for i,j in itertools.product(IDX,repeat=2))
    box = sum(mixed_h[i,i] for i in IDX)
    gb = 48*(r**6-15*a*a*r**4*u*u+15*a**4*r*r*u**4-a**6*u**6)/(r*r+a*a*u*u)**6
    return source,vacuum,abs(box+gb)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    audit = json.loads(AUDIT.read_text())
    cache_path = FITS/'operators.npz'
    cache = np.load(cache_path)
    assert str(cache['scalar_sha256'])==hashlib.sha256(SCALAR.read_bytes()).hexdigest()
    scalar = json.loads(SCALAR.read_text())
    coefficients = {int(k):np.array(v) for row in scalar['results'] if row['a']==.85
                    for k,v in row['coefficients128'].items()}
    ells = sorted(coefficients)
    matrix = np.array([coefficients[ell] for ell in ells]).T
    fn = metric_function()
    rp = 1+np.sqrt(1-.85**2)
    rows = []
    for index in sorted(set(row['index'] for row in audit['rows'])):
        x,u = cache['points'][index]
        r = rp/x
        values,vacua,scalar_errors = [],[],[]
        for digits in (70,90):
            with mp.workdps(digits):
                a,rv,uv,pv = map(mp.mpf,(.85,float(r),float(u),float(rp)))
                jets = spectral_jets(matrix,ells,mp.mpf(float(rp/r)),uv,pv)
                src,vac,pde = source_at(fn,a,rv,uv,jets)
                values.append(np.array([[float(src[b,c]) for c in IDX] for b in IDX]))
                vacua.append(float(vac))
                scalar_errors.append(float(pde))
        delta = values[-1]-cache['targets'][index]
        scale = frame_scale(np.array([[x,u]]),4,rp)[0]
        rows.append(dict(index=int(index),x=float(x),u=float(u),
                         source_raw_correction=float(np.max(abs(delta))),
                         source_scaled_correction=float(max(abs(delta[b,c]*scale[j]) for j,(b,c) in enumerate(COMPONENTS))),
                         precision70_vs90_max=float(np.max(abs(values[0]-values[1]))),
                         kerr_ricci_max=vacua,scalar_pde_errors=scalar_errors))
    paths = (Path(__file__),AUDIT,cache_path,SCALAR,ROOT/'scripts/sgb_spectral_precision_audit.py',
             ROOT/'scripts/sgb_kerr_source.py',ROOT/'scripts/sgb_rotating_decay_weights.py',ROOT/'scripts/sgb_rotating_clustered.py')
    report = dict(rows=rows,scope='Same source formula, independent arbitrary-precision contractions with fixed saved scalar coefficients. No independent action derivation, fit precision recovery or coefficient truncation audit.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
