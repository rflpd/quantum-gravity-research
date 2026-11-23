"""Exact x-mode reduction and separate cutoff tests of scalar metric response."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import diags,eye
from scipy.sparse.linalg import splu
from scipy.special import ndtr

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_cap_join_variation import operator_grid,bump,trace_pair
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-join-refinement-v1/report.json'
ANCHOR = ROOT/'data/derived/holographic-bulk-cap-join-variation-v1/report.json'


def projected_legs(nx,y,hy,source):
    ell = .16
    bx,eta,sw = source_grid(source,2*source)
    by = -np.abs(eta)
    hx = 6/(nx+1)
    x = np.linspace(-3.,3.,nx+2)[1:-1]
    fx = ndtr((x[:,None]+hx/2-bx)/ell)-ndtr((x[:,None]-hx/2-bx)/ell)
    fy = np.zeros((len(y),len(by)))
    nodes,weights = leggauss(24)
    for i,center in enumerate(y):
        lo,hi = center-hy/2,center+hy/2
        end = min(hi,-GAP)
        if end>lo:
            fy[i] = ndtr((end-by)/ell)-ndtr((lo-by)/ell)
        a,b = max(lo,-GAP),min(hi,-GAP/2)
        if b>a:
            t = (a+b)/2+(b-a)*nodes/2
            weight = weights*(b-a)/2*cap_filter(t)
            fy[i] += weight@(np.exp(-(t[:,None]-by)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell))
    j = np.arange(1,nx+1)
    U = np.sqrt(2/(nx+1))*np.sin(np.pi*j[:,None]*j[None,:]/(nx+1))
    return U.T@fx,fy,sw,hx


def calculate(config):
    nz,nx,ny,source = config
    H,V,axes,spacing,_ = operator_grid((nz,1,ny))
    hz,old_hx,hy = spacing
    z,y = np.meshgrid(axes[0],axes[2],indexing='ij')
    v = (z*z*np.exp(-z*z)*bump(y)).ravel()
    old_eigenvalue = 2/old_hx**2
    unit = eye(H.shape[0],format='csc')
    Hbase = H-old_eigenvalue*unit
    Vbase = V+diags(old_eigenvalue*v/2,format='csc')
    fx,fy,sw,hx = projected_legs(nx,axes[2],hy,source)
    normal_factor2 = 2*np.pi/(hz**3*hx*hy)
    rhs = np.zeros((H.shape[0],ny)); rhs[:ny]=np.eye(ny)
    value,response = 0.,0.
    for mode in range(nx):
        eigenvalue = 4*np.sin(np.pi*(mode+1)/(2*(nx+1)))**2/hx**2
        operator = Hbase+eigenvalue*unit
        delta = Vbase-diags(eigenvalue*v/2,format='csc')
        weights = sw*fx[mode]**2
        block = normal_factor2*((fy*weights)@fy.T+(fy[::-1]*weights)@fy[::-1].T)
        extension = splu(operator).solve(rhs)
        value += trace_pair(block,extension[:ny])
        response -= trace_pair(block,extension.T@(delta@extension))
    return dict(config=list(config),TrSG=value,response=response)


def make_report():
    anchor = json.loads(ANCHOR.read_text())
    for path,digest in anchor['provenance'].items():
        if sha(ROOT/path)!=digest:
            raise ValueError('Frozen anchor input changed: '+path)
    configs = [(3,5,79,24),(7,5,79,24),(15,5,79,24),(31,5,79,24),
               (31,11,79,24),(31,23,79,24),(31,23,159,24),(63,23,159,24),(31,23,159,48)]
    completed = {}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(calculate,c):c for c in configs}
        for future in as_completed(futures):
            config = futures[future]
            completed[config] = future.result()
            print(json.dumps(completed[config]),flush=True)
    runs = [completed[c] for c in configs]
    response = [r['response'] for r in runs]
    def change(a,b):
        return abs(response[a]-response[b])/max(abs(response[b]),1e-30)
    changes = dict(radial=change(6,7),x=change(4,5),y=change(5,6),source=change(6,8))
    anchor_error = abs(response[0]/anchor['result']['direct_derivative']-1)
    gates = dict(anchor=anchor_error<1e-10,radial=changes['radial']<.01,
                 x=changes['x']<.01,y=changes['y']<.01,source=changes['source']<1e-3)
    paths = ['scripts/holographic_bulk_cap_join_refinement.py',
             'tests/test_holographic_bulk_cap_join_refinement.py',
             'docs/holographic_bulk_cap_join_refinement_protocol_20261014.md',
             'scripts/holographic_bulk_cap_join_variation.py',str(ANCHOR.relative_to(ROOT)),
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    return dict(runs=runs,changes=changes,anchor_relative_error=anchor_error,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full join-refinement replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
