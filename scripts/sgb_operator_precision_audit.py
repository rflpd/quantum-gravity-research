"""Localize residuals and isolate tensor-arithmetic precision at fixed field jets."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_rotating_pilot import basis_jets,local_maps
from sgb_kerr_source import metric_function
from sgb_linear_metric_operator import linear_action
from sgb_rotating_fit_diagnostics import COMPONENTS,NAMES
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-angular-refinement-v1'
OUT = ROOT/'data/derived/sgb-operator-precision-audit-v1/report.json'
IDX = range(4)


def mp_ricci(values):
    g = mp.matrix([[values[4*i+j] for j in IDX] for i in IDX])
    gi = g**-1
    zero = mp.mpf(0)
    dg = {(k,i,j):zero for k,i,j in itertools.product(IDX,repeat=3)}
    ddg = {(k,l,i,j):zero for k,l,i,j in itertools.product(IDX,repeat=4)}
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
    ricci = mp.matrix(4)
    for i,j in itertools.product(IDX,repeat=2):
        ricci[i,j] = sum(dgamma[k,k,j,i]-dgamma[j,k,k,i]
            +sum(gamma[k,k,l]*gamma[l,j,i]-gamma[k,j,l]*gamma[l,k,i] for l in IDX) for k in IDX)
    return ricci*gi


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    prior = json.loads((INPUT/'report.json').read_text())
    cache_path = INPUT/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest()==prior['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    points = cache['points']
    a = .85
    rp = 1+np.sqrt(1-a*a)
    scales = frame_scale(points,4,rp)
    nt,ne = len(prior['train']),len(prior['test'])
    mapping,_ = local_maps()
    bgfn = metric_function()
    rows = []
    for fit in prior['rows']:
        if fit['scheme']!='frame_r4' or fit['lmax'] not in (22,26):
            continue
        coeff = np.array(fit['coefficients'])
        actions,jets = [],[]
        for i,(x,u) in enumerate(points):
            jet = basis_jets(x,u,fit['n'],fit['lmax'],rp)@coeff
            jets.append(jet)
            actions.append(cache['operators'][i]@jet)
        actions = np.array(actions)
        residual = actions-cache['targets']
        selected = np.array([[m[b,c] for b,c in COMPONENTS] for m in residual])
        for region,start,stop in (('test',nt,nt+ne),('corner',nt+ne,len(points))):
            scaled = abs(selected[start:stop]*scales[start:stop])
            local,component = np.unravel_index(np.argmax(scaled),scaled.shape)
            i = start+local
            x,u = points[i]
            r = rp/x
            jet = jets[i]
            double_direct = linear_action(np.asarray(bgfn(a,r,u),dtype=float),
                                          np.asarray(mapping(a,r,u),dtype=float)@jet)
            precise = []
            vacuum = []
            for digits in (70,90):
                with mp.workdps(digits):
                    av,rv,uv = map(mp.mpf,(float(a),float(r),float(u)))
                    bg = list(map(mp.mpf,bgfn(av,rv,uv)))
                    matrix = np.asarray(mapping(av,rv,uv),dtype=object)
                    # Freeze the double-precision spectral field jets to isolate the operator.
                    perturbation = [sum(mp.mpf(matrix[k,j])*mp.mpf(float(jet[j])) for j in range(24))
                                    for k in range(112)]
                    eps = mp.mpf('1e-35')
                    curved = mp_ricci([v+mp.j*eps*h for v,h in zip(bg,perturbation)])
                    precise.append(np.array([[float(mp.im(curved[b,c])/eps) for c in IDX] for b in IDX]))
                    vacuum.append(float(max(abs(v) for v in mp_ricci(bg))))
            action_error = precise[-1]-actions[i]
            precise_residual = precise[-1]-cache['targets'][i]
            correction = np.array([action_error[b,c] for b,c in COMPONENTS])*scales[i]
            residual_scaled = np.array([precise_residual[b,c] for b,c in COMPONENTS])*scales[i]
            rows.append(dict(n=fit['n'],lmax=fit['lmax'],region=region,index=int(i),x=float(x),u=float(u),
                worst_component=NAMES[component],original_scaled_max=float(np.max(scaled)),
                high_precision_scaled_residual_at_point=float(np.max(abs(residual_scaled))),
                operator_scaled_correction_max=float(np.max(abs(correction))),
                operator_raw_correction_max=float(np.max(abs(action_error))),
                direct_double_vs_cached_max=float(np.max(abs(double_direct-actions[i]))),
                precision70_vs90_max=float(np.max(abs(precise[0]-precise[1]))),
                kerr_vacuum_residuals=vacuum))
    paths = (Path(__file__),INPUT/'report.json',cache_path,ROOT/'scripts/sgb_rotating_pilot.py',
             ROOT/'scripts/sgb_kerr_source.py',ROOT/'scripts/sgb_linear_metric_operator.py',
             ROOT/'scripts/sgb_rotating_decay_weights.py',ROOT/'scripts/sgb_rotating_clustered.py')
    report = dict(rows=rows,mpmath_version=mp.__version__,
        scope='High-precision tensor arithmetic at frozen double field jets and coordinates. Source remains cached double precision. 70/90 comparison rounded to binary64. Does not audit spectral evaluation/source accuracy.',
        hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
