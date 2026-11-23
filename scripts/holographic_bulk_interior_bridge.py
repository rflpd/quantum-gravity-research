"""Independent interior metric bridge and its nonzero boundary datum."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

import holographic_bulk_heat_realspace as realspace
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-interior-bridge-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_interior_bridge_protocol_20261013.md'
POINTS = ((.8,.2,0.),(1.2,-.15,.1))
REGULATORS = ((.04,.04),(.02,.02),(.01,.01),(.02,.04),(.02,.01),(.02,0.),(.04,0.),(.01,0.),(0.,0.))
C = 3/np.sqrt(2)


def source(z,x,y,wall,ell,ns=96,nphi=192,heat_order=6):
    if ell:
        return realspace.actual_source(z,x,y,wall,ell,ns,nphi,heat_order)
    bx,by,w = realspace.source_nodes(ns,nphi)
    field,gradient = realspace.unsmoothed_jet(z,x-bx,y-by,wall)
    tensor = np.einsum('ijn,n->ij',realspace.stress_from_jet(z,field,gradient),w)[1:,1:]
    return 16*np.pi*(np.eye(2)*np.trace(tensor)-tensor)


def stress_jets(point,wall=0.,ell=0.,ns=96,nphi=192,order=32,heat_order=6):
    z,x,y = point
    nodes,weights = np.polynomial.legendre.leggauss(order)
    nodes,weights = (nodes+1)/2,weights/2
    result = np.zeros((2,2,2))
    for v,w in zip(nodes,weights):
        tensor = source(z/v,x,y,wall,ell,ns,nphi,heat_order)
        result[0] += w*z*z*(v**-3-v**-1)*tensor/2
        result[1] -= w*z*tensor/v
    return result


def scalar_jets(z,x,y,ns=96,nphi=192):
    bx,by,w = realspace.source_nodes(ns,nphi)
    r = np.array([x-bx,y-by])
    den = z*z+np.sum(r*r,axis=0)
    f = np.dot(w,z**3/den**3)
    first = np.dot(w,3*z*z/den**3-6*z**4/den**4)
    hessian = -6*z**3*np.eye(2)*np.dot(w,den**-4)+48*z**3*np.einsum('in,jn,n->ij',r,r,w/den**5)
    return f,first,hessian


def gauge_jets(point,order=96,ns=96,nphi=192):
    z,x,y = point
    f,first,_ = scalar_jets(z,x,y,ns,nphi)
    nodes,weights = np.polynomial.legendre.leggauss(order)
    nodes,weights = (nodes+1)/2,weights/2
    a,ha,hb = 0.,np.zeros((2,2)),np.zeros((2,2))
    for u,w in zip(nodes,weights):
        t = z+u/(1-u)
        value,_,hessian = scalar_jets(t,x,y,ns,nphi)
        measure = w/((1-u)**2*t)
        a += measure*value
        ha += measure*hessian
        hb += measure*(t*t-z*z)*hessian
    return np.array([C*(f-a)*np.eye(2)+C*hb/2,
                     C*(first+f/z)*np.eye(2)-C*z*ha])


def boundary_metric(x,y,ns=96,nphi=192):
    bx,by,w = realspace.source_nodes(ns,nphi)
    r = np.array([x-bx,y-by])
    rho2 = np.sum(r*r,axis=0)
    return C*np.pi/32*(9*np.einsum('in,jn,n->ij',r,r,w/rho2**2.5)
                       -5*np.eye(2)*np.dot(w,rho2**-1.5))


def task(item):
    point,wall,ell = item
    return stress_jets(point,wall,ell).tolist()


def make_report():
    jobs = [(point,wall,ell) for point in POINTS for wall,ell in REGULATORS]
    with ProcessPoolExecutor(max_workers=12) as pool:
        values = list(pool.map(task,jobs))
    rows = []
    for index,point in enumerate(POINTS):
        jets = np.array(values[index*len(REGULATORS):(index+1)*len(REGULATORS)])
        reference = jets[-1]
        norm = np.linalg.norm(reference)
        gauge = gauge_jets(point)
        f,fp,_ = scalar_jets(*point)
        no_map = C*np.array([f*np.eye(2),fp*np.eye(2)])
        fine = jets[1]
        refinements = dict(source=float(np.linalg.norm(fine-stress_jets(point,.02,.02,ns=64,nphi=128))/np.linalg.norm(fine)),
            stress_radial=float(np.linalg.norm(fine-stress_jets(point,.02,.02,order=24))/np.linalg.norm(fine)),
            heat=float(np.linalg.norm(fine-stress_jets(point,.02,.02,heat_order=4))/np.linalg.norm(fine)),
            gauge_radial=float(np.linalg.norm(gauge-gauge_jets(point,order=64))/np.linalg.norm(gauge)))
        derivative = []
        for step in (.001,.0005):
            plus = stress_jets((point[0]+step,*point[1:]),.02,.02)[0]
            minus = stress_jets((point[0]-step,*point[1:]),.02,.02)[0]
            derivative.append(float(np.linalg.norm((plus-minus)/(2*step)-fine[1])/np.linalg.norm(fine[1])))
        heat_reference = jets[5]
        rows.append(dict(point=list(point),jets=jets.tolist(),gauge_jets=gauge.tolist(),
            gauge_error=float(np.linalg.norm(gauge-reference)/norm),
            omit_gauge_error=float(np.linalg.norm(no_map-reference)/norm),refinements=refinements,
            derivative_errors=derivative,
            heat_errors=[float(np.linalg.norm(jets[i]-heat_reference)/np.linalg.norm(heat_reference)) for i in (3,1,4)],
            wall_errors=[float(np.linalg.norm(jets[i]-reference)/norm) for i in (6,5,7)],
            joint_errors=[float(np.linalg.norm(jets[i]-reference)/norm) for i in (0,1,2)]))
    target = boundary_metric(.2,0.)
    boundary = [dict(z=z,value=gauge_jets((z,.2,0.))[0].tolist(),
                     relative_error=float(np.linalg.norm(gauge_jets((z,.2,0.))[0]-target)/np.linalg.norm(target)))
                for z in (.02,.01,.005)]
    gates = dict(interior_gauge=max(r['gauge_error'] for r in rows)<1e-7,
        quadrature=max(max(r['refinements'].values()) for r in rows)<1e-7,
        derivative=max(r['derivative_errors'][-1] for r in rows)<1e-6,
        decreasing_limits=all(r[key][2]<r[key][1]<r[key][0] for r in rows
                              for key in ('heat_errors','wall_errors','joint_errors')),
        regulator_limits=all(r['heat_errors'][-1]<.01 and max(r['wall_errors'][-1],r['joint_errors'][-1])<.05 for r in rows),
        gauge_required=min(r['omit_gauge_error'] for r in rows)>1e-3,
        nonzero_boundary=np.linalg.norm(target)>1e-5 and boundary[2]['relative_error']<boundary[1]['relative_error']
            <boundary[0]['relative_error'] and boundary[2]['relative_error']<.01)
    gates = {key:bool(value) for key,value in gates.items()}
    paths = [PROTOCOL,'scripts/holographic_bulk_interior_bridge.py',
             'tests/test_holographic_bulk_interior_bridge.py','scripts/holographic_bulk_heat_realspace.py',
             'scripts/holographic_bulk_metric.py','scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py']
    return dict(rows=rows,regulators=[list(v) for v in REGULATORS],boundary_target=target.tolist(),boundary=boundary,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Compact-interior gauge equivalence with nonzero boundary datum; not boundary-preserving state identification or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full compact-interior metric bridge replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
