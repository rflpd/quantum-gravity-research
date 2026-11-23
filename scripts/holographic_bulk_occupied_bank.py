#!/usr/bin/env python3
"""Prospective preparation-boundary B and complete occupied-bank J+B diagnostic."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import argparse
import hashlib
import json
import math
import multiprocessing as mp
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.interpolate import CubicSpline
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_continuum_collar import cap_transform
from holographic_bulk_preparation_tail import tail_moments
from holographic_bulk_metric import source_grid
from holographic_bulk_halfcap_initial import grid

ROOT=Path(__file__).resolve().parents[1]
PROTOCOL='docs/holographic_bulk_occupied_bank_protocol_20261025.md'
J_REPORT='data/derived/holographic-bulk-halfcap-initial-v1/report.json'
ELL,EPS,R=.16,.04,.4
NORMAL=math.sqrt(2*math.pi)
RULES={'coarse':dict(l=16,omega=16,cutoff=256,radial=48,nodes=257,cap=96),
       'fine':dict(l=24,omega=24,cutoff=512,radial=72,nodes=513,cap=144)}
CONTROL_P=np.array([0.,.03,.1,.4,1.,3.,8.,17.,37.,73.,151.,307.,511.])
SOURCES=((47,'ket',1),(83,'reflected_bra',-1))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(path,data):
    with path.open('x') as f:
        json.dump(data,f,indent=2,allow_nan=False)
        f.write('\n')


def radial_symbols(momentum,order):
    """C,D,CU from the split triangle; no finite-difference derivative."""
    profile=CollarWeight(EPS,R,96)
    outer,wo=grid([0.,R/2,R],order)
    radii,inside,weights=[],[],[]
    for r,wr in zip(outer,wo):
        edges=[0.,r] if r<R/2 else [0.,R/2,r]
        ss,ws=grid(edges,order)
        radii.extend(np.full_like(ss,r))
        inside.extend(ss)
        weights.extend(2*np.pi*wr*ws*profile.base(r)[1]*profile.base(ss)[1])
    rr,ss,weight=map(np.asarray,(radii,inside,weights))
    distance=rr-ss
    delta=2*ss
    answer=np.empty((3,len(momentum)))
    for start in range(0,len(momentum),32):
        p=np.asarray(momentum[start:start+32])[:,None]
        safe=np.where(p==0,1.,p)
        leading=np.exp(-p*distance)
        decay=np.exp(-p*delta)
        difference=-np.expm1(-p*delta)
        divided=np.where(p==0,delta,difference/safe)
        green=leading*divided/2
        cu=leading*(divided-distance*difference+delta*decay)/2
        answer[0,start:start+32]=(2*green)@weight
        answer[1,start:start+32]=((rr*rr+ss*ss)*green)@weight
        answer[2,start:start+32]=cu@weight
    return answer


def prepare_symbols(out):
    profile=CollarWeight(EPS,R,96)
    u,v,w=tail_moments(0.,CONTROL_P,profile,order=96)
    reference=-NORMAL*np.stack([v,w,u])
    direct=radial_symbols(CONTROL_P,RULES['fine']['radial'])
    allowance=1e-10+1e-6*abs(reference)
    c0=2*np.pi*np.sum(profile.measure*profile.base(profile.z)[0]**2)
    reports=[]
    for name,rule in RULES.items():
        points=np.expm1(np.linspace(0.,np.log(601.),rule['nodes']))
        values=radial_symbols(points,rule['radial'])
        interpolator=CubicSpline(points,values,axis=1,extrapolate=False)
        compared=interpolator(CONTROL_P)
        bounds=(np.min(values)>=-1e-11 and
                np.max(values[2]-values[0])<=1e-11 and
                np.max(values[1]-R*R*values[0])<=1e-11)
        with (out/f'symbols-{name}.npz').open('xb') as f:
            np.savez_compressed(f,p=points,values=values,control_p=CONTROL_P,
                                reference=reference,direct_fine=direct,interpolated=compared,
                                c0_reference=c0)
        reports.append(dict(rule=name,radial_order=rule['radial'],nodes=len(points),
            reference_max_allowance_ratio=float(np.max(abs(compared-reference)/allowance)),
            direct_fine_max_allowance_ratio=float(np.max(abs(direct-reference)/allowance)),
            c0_relative_difference=float(abs(values[0,0]/c0-1)),bounds=bool(bounds),
            finite=bool(np.all(np.isfinite(values)) and np.all(np.isfinite(compared)))))
    record(out/'symbols.json',dict(points=CONTROL_P.tolist(),reference=reference.tolist(),rows=reports))
    return reports


def get_complex(row,key):
    return np.array(row[key+'_real'])+1j*np.array(row[key+'_imag'])


def evaluate(task):
    index,kind,reflection,energy,name,destination=task
    started=time.monotonic()
    out=Path(destination)
    rule=RULES[name]
    tag=f'{kind}-{index:03}-E{int(energy)}-{name}'
    bx_all,by_all,measure=source_grid(8,16)
    bx,by=float(bx_all[index]),float(by_all[index])
    beta=-reflection
    edges=[0.,.05,.2,.5,1.,2.,4.,8.,16.,32.,48.,energy/2]
    ls,wl=grid([s*v for v in edges for s in (-1,1)],rule['l'])
    omega_edges=[0.,.125,.5,1.]+list(np.arange(4.,rule['cutoff']+1,4.))
    omega,ww=grid([s*v for v in omega_edges for s in (-1,1)],rule['omega'])
    k=ls-energy/2
    p=np.hypot(k[:,None],omega[None,:])
    with np.load(out/f'symbols-{name}.npz',allow_pickle=False) as data:
        symbols=CubicSpline(data['p'],data['values'],axis=1,extrapolate=False)(p)
    c,d,cu=symbols
    by_weighted=by+energy*ELL*ELL
    first=cap_transform(reflection*omega,[by],order=rule['cap'])[0]
    second=math.exp(energy*by+.5*energy**2*ELL**2)*cap_transform(
        -reflection*omega,[by_weighted],order=rule['cap'])[0]
    time_product=first*second
    spatial=np.exp(-ELL*ELL*(ls*ls+energy*energy/4))
    phase=np.exp(1j*energy*bx)
    normalization=math.sqrt(2)/(energy*math.sqrt(2*energy))
    measure_l=wl*spatial/(2*np.pi)
    measure_w=ww*time_product/(2*np.pi)
    # Three independent contributions: rho CU, -grad(rho).grad(D)/2, epsilon.grad(C).
    omega_integrated=np.empty((3,len(ls)),dtype=complex)
    omega_integrated[0]=(-energy*cu)@measure_w
    omega_integrated[1]=((energy/2)*(-energy*k[:,None]-1j*beta*energy*omega[None,:])*d)@measure_w
    omega_integrated[2]=((-k[:,None]+1j*beta*omega[None,:])*c)@measure_w
    components=normalization*phase*(omega_integrated@measure_l)
    boundary=components.sum()
    old=json.loads((ROOT/J_REPORT).read_text())
    initial_row=next(row for row in old['rows'] if row['source_index']==index
                     and row['energy']==energy and row['rule']==name)
    bank_index=0 if beta==1 else 1
    initial=get_complex(initial_row,'total')[bank_index]
    complete=initial+boundary
    finite=bool(np.all(np.isfinite(components)) and np.isfinite(complete)
                and np.all(np.isfinite(symbols)))
    if not finite:
        raise FloatingPointError('Non-finite boundary calculation')
    with (out/f'{tag}.npz').open('xb') as f:
        np.savez_compressed(f,l=ls,wl=wl,omega=omega,womega=ww,
            first_temporal=first,second_temporal=second,spatial=spatial,
            omega_integrated_components=omega_integrated,components=components,
            boundary=boundary,initial=initial,complete=complete,phase=phase,
            original_ket_center=[bx,by],center_measure=measure[index],beta=beta,
            reflection=reflection,energy=energy)
    row=dict(tag=tag,source_index=index,source_type=kind,energy=energy,rule=name,
             beta=beta,reflection=reflection,original_ket_center=[bx,by],
             actual_source_center=[bx,reflection*by],weighted_ket_center_y=by_weighted,
             center_measure=float(measure[index]),node_counts=dict(l=len(ls),omega=len(omega)),
             components_real=components.real.tolist(),components_imag=components.imag.tolist(),
             boundary_real=float(boundary.real),boundary_imag=float(boundary.imag),
             initial_real=float(initial.real),initial_imag=float(initial.imag),
             complete_real=float(complete.real),complete_imag=float(complete.imag),
             boundary_phase_removed_imag=float((boundary/phase).imag),
             complete_phase_removed_imag=float((complete/phase).imag),finite=finite,
             seconds=time.monotonic()-started,arrays_sha256=sha(out/f'{tag}.npz'))
    record(out/f'{tag}.json',row)
    return row


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='data/derived/holographic-bulk-occupied-bank-v1')
    args=parser.parse_args()
    out=ROOT/args.output
    out.mkdir(exist_ok=False)
    paths=[PROTOCOL,J_REPORT,'scripts/holographic_bulk_occupied_bank.py',
           'docs/holographic_bulk_occupied_bank_reduction_20261025.md',
           'docs/holographic_bulk_halfcap_source_review_20261024.md',
           'scripts/holographic_bulk_halfcap_initial.py',
           'scripts/holographic_bulk_continuum_collar.py',
           'scripts/holographic_bulk_preparation_tail.py',
           'scripts/holographic_bulk_regulated_quantum_ward.py',
           'scripts/holographic_bulk_collar_smear_transport.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py']
    inputs={p:sha(ROOT/p) for p in paths}
    (out/'script.py').write_bytes(Path(__file__).read_bytes())
    (out/'protocol.md').write_bytes((ROOT/PROTOCOL).read_bytes())
    record(out/'manifest.json',dict(inputs=inputs,rules=RULES,workers=8,
        threads_per_worker=1,deadline_seconds=600,artifact_budget_bytes=1000000000,
        components=['rho_CU','gradient_D','epsilon_C'],kappa=1))
    start=time.monotonic()
    errors,rows,symbols=[],[],[]
    deadline=False
    try:
        symbols=prepare_symbols(out)
        valid_symbols=all(r['finite'] and r['bounds'] and r['c0_relative_difference']<1e-10
            and r['reference_max_allowance_ratio']<=1 and r['direct_fine_max_allowance_ratio']<=1 for r in symbols)
        print(json.dumps(dict(stage='radial_symbols',accepted=valid_symbols,rows=symbols)),flush=True)
        if not valid_symbols:
            raise ValueError('Prospective radial-symbol gate failed; no source workers launched')
        tasks=[(index,kind,reflection,energy,rule,str(out))
               for index,kind,reflection in SOURCES for energy in (1.,3.) for rule in RULES]
        pool=mp.get_context('spawn').Pool(8)
        jobs=[pool.apply_async(evaluate,(task,)) for task in tasks]
        pool.close()
        try:
            for job in jobs:
                left=590-(time.monotonic()-start)
                if left<=0:
                    raise mp.TimeoutError('Prospective numerical deadline reached')
                row=job.get(timeout=left)
                rows.append(row)
                print(json.dumps(dict(completed=row['tag'],B=row['boundary_real'],
                                      V=row['complete_real'],seconds=row['seconds'])),flush=True)
        except mp.TimeoutError:
            deadline=True
            pool.terminate()
            raise
        except Exception:
            pool.terminate()
            raise
        finally:
            pool.join()
    except Exception:
        errors.append(traceback.format_exc())
    comparisons=[]
    for index,kind,_ in SOURCES:
        for energy in (1.,3.):
            chosen={r['rule']:r for r in rows if r['source_index']==index and r['energy']==energy}
            if len(chosen)!=2:
                continue
            low,high=chosen['coarse'],chosen['fine']
            entry=dict(source_index=index,source_type=kind,energy=energy)
            for key in ('components','boundary','complete'):
                lo,hi=get_complex(low,key),get_complex(high,key)
                ratio=abs(hi-lo)/(2e-8+2e-5*np.maximum(abs(lo),abs(hi)))
                entry[key+'_refinement_ratio']=float(np.max(ratio))
                entry[key+'_absolute_difference']=float(np.max(abs(hi-lo)))
            b,v=get_complex(high,'boundary'),get_complex(high,'complete')
            entry['omitted_B_control_ratio']=float(abs(b)/(10*(2e-8+2e-5*abs(v)
                        +entry['complete_absolute_difference'])))
            comparisons.append(entry)
    seconds=time.monotonic()-start
    byte_count=sum(p.stat().st_size for p in out.iterdir() if p.is_file())
    gates=dict(eight_tasks=len(rows)==8 and not errors,
        finite=len(rows)==8 and all(r['finite'] for r in rows),
        symbol_reference=len(symbols)==2 and all(r['reference_max_allowance_ratio']<=1
                        and r['direct_fine_max_allowance_ratio']<=1 for r in symbols),
        symbol_bounds=len(symbols)==2 and all(r['bounds'] and r['c0_relative_difference']<1e-10 for r in symbols),
        refinement=len(comparisons)==4 and all(max(r[k+'_refinement_ratio'] for k in ('components','boundary','complete'))<=1 for r in comparisons),
        phase_reality=len(rows)==8 and all(all(abs(r[k+'_phase_removed_imag'])<=1e-12+1e-10*abs(get_complex(r,k))
                        for k in ('boundary','complete')) for r in rows),
        omitted_B_control=len(comparisons)==4 and all(r['omitted_B_control_ratio']>1 for r in comparisons),
        frozen_inputs=all(sha(ROOT/p)==v for p,v in inputs.items()),
        time_budget=seconds<600 and not deadline,artifact_budget=byte_count<999000000)
    report=dict(inputs=inputs,artifacts={p.name:sha(p) for p in out.iterdir() if p.is_file()},
        symbols=symbols,rows=rows,comparisons=comparisons,gates=gates,all_pass=all(gates.values()),
        errors=errors,seconds=seconds,artifact_bytes_before_report=byte_count,workers=8,threads_per_worker=1,
        global_numerical_error_certified=False,selected_modular_residual_computed=False,
        physical_interacting_inverse_identified=False,full_entropy_computed=False,
        scope='Occupied Poincare-bank preparation B and complete sampled J+B at the original four source/E cases.')
    record(out/'report.json',report)
    print(json.dumps(dict(all_pass=report['all_pass'],gates=gates,seconds=seconds,comparisons=comparisons,errors=errors)),flush=True)
    raise SystemExit(0 if report['all_pass'] else 1)


if __name__=='__main__':
    main()
