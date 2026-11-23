"""Inspect weak singular directions and an inadmissible radial gauge control."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import null_space
import sympy as s

from sgb_rotating_clustered import compare
from sgb_rotating_pilot import basis_jets, local_maps
from sgb_rotating_boundaries import boundary_matrix
from sgb_rotating_fit_diagnostics import COMPONENTS, kappa_row

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-clustered-v1'
OUT = ROOT/'data/derived/sgb-rotating-weak-modes-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads((INPUT/'report.json').read_text())
    cache_path = INPUT/'operators.npz'
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest()==report['hashes'][str(cache_path.relative_to(ROOT))]
    cache = np.load(cache_path)
    a,r,u = s.symbols('a r u',real=True)
    sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
    xi = s.sqrt(delta)
    gtt = -1+2*r/sigma
    gtp = -2*a*r*(1-u*u)/sigma
    gpp = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
    assert s.simplify(2*s.diff(xi,r)-xi*s.diff(delta,r)/delta)==0
    gauge = s.lambdify((a,r,u),(xi*s.diff(gtt,r),xi*s.diff(gtp,r)/gtp,
                                    2*r*xi/sigma,xi*s.diff(gpp,r)/gpp),'numpy',cse=True)
    av = .85
    rp = 1+np.sqrt(1-av*av)
    points = cache['points']
    nt = len(report['train'])
    field_points = np.array(report['field_points'])
    _,kfun = local_maps()
    rows = []
    for n,lmax in ((14,14),(18,18)):
        base = boundary_matrix(av,n,lmax)
        ref = kappa_row(av,0,n,lmax,kfun)
        extra = np.array([kappa_row(av,v,n,lmax,kfun)-ref
                          for v in np.linspace(.03,.99,2*lmax+7)])
        extra /= np.linalg.norm(extra,axis=1)[:,None]
        null = null_space(np.vstack((base,extra)),rcond=1e-11)
        op = np.array([[m[b,c] for b,c in COMPONENTS] for m in cache['operators']])
        op = np.array([m@basis_jets(x,v,n,lmax,rp) for m,(x,v) in zip(op,points)])
        reduced = op@null
        selected = {row['weighting']:np.array(row['coefficients']) for row in report['rows']
                    if row['n']==n and row['lmax']==lmax}
        difference = selected['component_rms']-selected['row_norm']
        coordinate = null.T@difference
        fields = np.array([(basis_jets(x,v,n,lmax,rp)@difference).reshape(4,6)[:,0]
                           for x,v in field_points])
        amplitude = np.max(abs(fields))
        location = np.unravel_index(np.argmax(abs(fields)),fields.shape)
        normalized = difference/amplitude
        gauge_fields = np.array([gauge(av,rp/x,v) for x,v in points])
        diff_fields = np.array([(basis_jets(x,v,n,lmax,rp)@difference).reshape(4,6)[:,0]
                               for x,v in points])
        gauge_scale = float(np.sum(gauge_fields*diff_fields)/np.sum(gauge_fields**2))
        gauge_mismatch = float(np.linalg.norm(diff_fields-gauge_scale*gauge_fields)/np.linalg.norm(diff_fields))
        row = dict(n=n,lmax=lmax,field_amplitude=float(amplitude),
                   field_max_location=dict(x=float(field_points[location[0],0]),
                                           u=float(field_points[location[0],1]),field=int(location[1])+1),
                   normalized_train_residual=float(np.max(abs(op[:nt]@normalized))),
                   normalized_offgrid_residual=float(np.max(abs(op[nt:]@normalized))),
                   normalized_boundary_residual=float(np.max(abs(base@normalized))),
                   gauge_projection_scale=gauge_scale,gauge_relative_l2_mismatch=gauge_mismatch,
                   infinity_fields=[(basis_jets(0,v,n,lmax,rp)@normalized).reshape(4,6)[:,0].tolist()
                                    for v in (0.,.5,1.)],
                   spectra=[])
        for weighting in ('row_norm','component_rms'):
            mat = reduced[:nt]
            norms = np.linalg.norm(mat,axis=2)
            if weighting=='component_rms':
                norms = np.broadcast_to(np.sqrt(np.mean(norms**2,axis=0)),norms.shape)
            fit = (mat/norms[:,:,None]).reshape(-1,null.shape[1])
            _,sv,vh = np.linalg.svd(fit,full_matrices=False)
            projection = vh@coordinate
            norm2 = np.sum(projection**2)
            weakest = null@vh[-1]
            weak_fields = np.array([(basis_jets(x,v,n,lmax,rp)@weakest).reshape(4,6)[:,0]
                                    for x,v in field_points])
            weak_amplitude = np.max(abs(weak_fields))
            row['spectra'].append(dict(weighting=weighting,smallest_singular_values=sv[-10:].tolist(),
                condition=float(sv[0]/sv[-1]),
                difference_energy_weakest={str(k):float(np.sum(projection[-k:]**2)/norm2) for k in (1,5,10)},
                weakest_unit_field_offgrid_residual=float(np.max(abs(op[nt:]@(weakest/weak_amplitude))))))
        rows.append(row)
    paths = [Path(__file__),INPUT/'report.json',cache_path]+[ROOT/'scripts'/p for p in
             ('sgb_rotating_clustered.py','sgb_rotating_pilot.py','sgb_rotating_fit_diagnostics.py',
              'sgb_rotating_boundaries.py')]
    output = dict(rows=rows,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Linear-algebra diagnostic. Gauge control is not horizon-smooth and is not an admissible solution. No physical identification of weak modes established.')
    if args.verify:
        compare(json.loads(OUT.read_text()),output)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
