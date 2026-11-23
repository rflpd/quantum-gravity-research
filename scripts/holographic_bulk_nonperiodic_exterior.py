#!/usr/bin/env python3
"""Scaled polar Fourier quadrature of original nonperiodic exterior legs."""
from concurrent.futures import ProcessPoolExecutor
import hashlib,json,math,multiprocessing,os,time
from pathlib import Path
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS'):
    os.environ.setdefault(name,'1')
import numpy as np
from scipy.special import roots_genlaguerre
from holographic_bulk_metric import source_grid
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_regulated_quantum_ward import cross_kernel
from holographic_bulk_regulated_coincidence_refined import RefinedPreparation
from holographic_json_records import write

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-bulk-nonperiodic-exterior-v1'
POINTS=[(z,x,y) for z in (4.,16.,64.,256.) for x,y in ((0.,0.),(.2,-.35),(4.,2.))]
RULES=((48,96),(80,160))

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(a,b):return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-300))
def spatial(q,z,j):
    f,u,v,w=q
    scalar=z*(u*u+v*v+w*w)+f*u-f*f/(2*z)
    c=-math.sqrt(2)
    return np.array([c*np.sum(j*(z*v*v-scalar/2)),c*np.sum(j*z*v*w),c*np.sum(j*(z*w*w-scalar/2))])
def frob(v):return np.asarray(v)*np.array([1.,math.sqrt(2),1.])

def polar(task):
    index,rule=task;z,x,y=POINTS[index];nr,nt=rule
    bx,by,j=source_grid(8,16);a=z-.4
    t,w=roots_genlaguerre(nr,1)
    p=t/a;theta=2*np.pi*np.arange(nt)/nt
    k=(p[:,None]*np.cos(theta)).ravel();q=(p[:,None]*np.sin(theta)).ravel()
    pr=np.repeat(p,nt)
    P=cross_kernel(.4,p,CollarWeight(.04,.4,36))[0]
    measure=np.repeat(w*P/(2*np.pi*nt*a*a),nt)
    fy=cap_transform(q,by,order=64)
    source=fy*np.exp(-.5*.16**2*k*k+1j*(x-bx[:,None])*k+1j*q*y)
    jets=np.array([source@(measure*m) for m in (np.ones_like(k),-pr,1j*k,1j*q)])
    leakage=float(np.linalg.norm(jets.imag)/max(np.linalg.norm(jets.real),1e-300))
    values=jets.real
    return {'index':index,'point':POINTS[index],'rule':rule,'jets':values,
            'spatial':spatial(values,z,j),'imaginary_jet_leakage':leakage,
            'minimum_q':float(values[0].min())}

def reference(index):
    z,x,y=POINTS[index];calc=RefinedPreparation(source=8,order=16,radial_order=36,transition=64)
    L,dL=calc.legs(z,x,y);n=len(source_grid(8,16)[2])
    jets=np.array([L[:n]/math.sqrt(z),(dL[0,:n]-L[:n]/(2*z))/math.sqrt(z),
                   dL[1,:n]/math.sqrt(z),dL[2,:n]/math.sqrt(z)])
    calc.weights[n:]=0
    T=calc.stress(z,x,y)[0]
    return {'index':index,'point':POINTS[index],'jets':jets,'spatial':np.array([T[1,1],T[1,2],T[2,2]])}

def main():
    start=time.monotonic()
    names=['scripts/holographic_bulk_nonperiodic_exterior.py',
           'docs/holographic_bulk_nonperiodic_exterior_protocol_20261024.md',
           'scripts/holographic_bulk_continuum_collar.py','scripts/holographic_bulk_metric.py',
           'scripts/holographic_bulk_collar_smear_transport.py','scripts/holographic_bulk_regulated_quantum_ward.py',
           'scripts/holographic_bulk_regulated_coincidence_refined.py',
           'docs/holographic_bulk_mean_tail_review_20261024.md']
    before={p:sha(ROOT/p) for p in names}
    OUT.mkdir(exist_ok=False)
    tasks=[(i,r) for i in range(len(POINTS)) for r in RULES]
    with ProcessPoolExecutor(max_workers=24,mp_context=multiprocessing.get_context('spawn')) as pool:
        computed=list(pool.map(polar,tasks))
    # Reuse the established Cartesian method on only two specified points.
    with ProcessPoolExecutor(max_workers=2,mp_context=multiprocessing.get_context('spawn')) as pool:
        refs=list(pool.map(reference,(1,2)))
    bx,by,j=source_grid(8,16);mass=cap_transform(np.array([0.]),by,order=96)[:,0].real
    coefficient=3*math.sqrt(2)/(8*math.pi)*float(np.dot(j,mass*mass))
    rows=[]
    for i,point in enumerate(POINTS):
        low,high=[r for r in computed if r['index']==i]
        with (OUT/f'jets-{i:02}.npz').open('xb') as f:
            np.savez(f,point=point,low=low['jets'],high=high['jets'],source_mass=mass,source_weights=j)
        row={'point':point,'low_rule':low['rule'],'high_rule':high['rule'],
             'low_spatial':low['spatial'].tolist(),'high_spatial':high['spatial'].tolist(),
             'jet_refinement':rel(low['jets'],high['jets']),
             'stress_refinement':rel(frob(low['spatial']),frob(high['spatial'])),
             'imaginary_leakage':max(low['imaginary_jet_leakage'],high['imaginary_jet_leakage']),
             'minimum_q':min(low['minimum_q'],high['minimum_q'])}
        if point[0]==256:
            z=point[0]
            row['monopole_q_difference']=rel(high['jets'][0],mass/(math.sqrt(2*math.pi)*z*z))
            row['monopole_stress_difference']=rel(frob(high['spatial']),frob(coefficient/z**5*np.array([1.,0.,1.])))
        rows.append(row);write(OUT/f'case-{i:02}.json',row)
    comparisons=[]
    for ref in refs:
        high=next(r for r in computed if r['index']==ref['index'] and tuple(r['rule'])==RULES[1])
        with (OUT/f'cartesian-{ref["index"]:02}.npz').open('xb') as f:np.savez(f,point=ref['point'],jets=ref['jets'],spatial=ref['spatial'])
        comparisons.append({'point':ref['point'],'jet_error':rel(ref['jets'],high['jets']),
                            'stress_error':rel(frob(ref['spatial']),frob(high['spatial']))})
    gates={'finite':all(np.isfinite(r['jets']).all() and np.isfinite(r['spatial']).all() for r in computed),
           'reality':max(r['imaginary_leakage'] for r in rows)<1e-10,
           'positive_q':min(r['minimum_q'] for r in rows)>0,
           'rule_refinement':max(max(r['jet_refinement'],r['stress_refinement']) for r in rows)<5e-6,
           'Cartesian_reference':max(max(r['jet_error'],r['stress_error']) for r in comparisons)<5e-6,
           'large_z_normalization':max(max(r['monopole_q_difference'],r['monopole_stress_difference']) for r in rows if 'monopole_q_difference' in r)<.01,
           'inputs_unchanged':all(sha(ROOT/p)==h for p,h in before.items())}
    report={'inputs':before,'rows':rows,'Cartesian_comparisons':comparisons,'gates':gates,
            'all_pass':all(gates.values()),'seconds':time.monotonic()-start,'workers':24,'threads_per_worker':1,
            'monopole_stress_coefficient':coefficient,'all_source_centers_retained':True,'source_order':8,
            'artifacts':{p.name:sha(p) for p in sorted(OUT.iterdir()) if p.is_file()},
            'scope':'Sampled nonperiodic exterior representation; no integrated tail or global error certificate',
            'exterior_integrated':False,'global_error_certified':False,'entropy_complete':False}
    write(OUT/'report.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','artifacts')},indent=2),flush=True)
    if not report['all_pass']:raise SystemExit(1)

if __name__=='__main__':main()
