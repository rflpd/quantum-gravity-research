"""Prespecified QR pair on the frozen matrix; all outcomes retained."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path

import numpy as np
import scipy
import scipy.linalg
from sgb_multiscale_design import OUT as DESIGN, ROOT
from sgb_multiscale_fit import OUT as FIT
from sgb_split_radial_design import digest

OUT = ROOT/'data/derived/sgb-coverage-qr-control-v1'


def measure(item):
    label,path = item
    with np.load(DESIGN/'design.npz') as data:
        a,y = data['design'].astype(np.longdouble),data['rhs'].astype(np.longdouble)
    z = np.load(path)['solution'].astype(np.longdouble)
    residual = a@z-y
    gradient = a.T@residual
    return label,dict(residual=residual,gradient=gradient),dict(
        normalized_max=float(np.max(abs(residual))),
        normalized_old_max=float(np.max(abs(residual[:1989*8]))),
        normalized_added_max=float(np.max(abs(residual[1989*8:]))),
        residual_l2=float(np.sqrt(np.sum(residual**2))),
        stationarity_max=float(np.max(abs(gradient))),
        stationarity_l2=float(np.sqrt(np.sum(gradient**2))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run',type=int,choices=(0,1))
    parser.add_argument('--audit',action='store_true')
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    assert (args.run is not None)!=args.audit
    assert not args.verify or args.audit
    metadata = json.loads((DESIGN/'report.json').read_text())
    for name,value in metadata['hashes'].items():
        assert digest(ROOT/name)==value, name
    assert digest(DESIGN/'design.npz')==metadata['array_sha256']
    if args.run is not None:
        OUT.mkdir(parents=True,exist_ok=True)
        directory = OUT/f'run-{args.run}'
        directory.mkdir(exist_ok=False)
        with np.load(DESIGN/'design.npz') as data:
            a,y = data['design'],data['rhs']
        print(f'QR run{args.run}: {a.shape}',flush=True)
        solution,_,rank,singular = scipy.linalg.lstsq(a,y,cond=1e-11,lapack_driver='gelsy',check_finite=True)
        assert singular is None
        with (directory/'solve.npz').open('xb') as stream:
            np.savez_compressed(stream,solution=solution)
        libraries = sorted({line.split()[-1] for line in Path('/proc/self/maps').read_text().splitlines()
                            if any(s in line.lower() for s in ('blas','lapack','atlas','gomp','omp.so')) and line.split()[-1].startswith('/')})
        report = dict(run=args.run,driver='gelsy',cond=1e-11,rank=int(rank),numpy=np.__version__,scipy=scipy.__version__,
                      environment={k:os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS')},
                      mapped_library_hashes={p:digest(Path(p)) for p in libraries},
                      array_sha256=digest(directory/'solve.npz'),
                      hashes={str(p.relative_to(ROOT)):digest(p) for p in (Path(__file__),DESIGN/'report.json',DESIGN/'design.npz')},
                      scope='Prespecified diagnostic QR run; same matrix and numeric cutoff, different rank decision algorithm. No acceptance, parameter recovery or physical evaluation.')
        (directory/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(dict(run=args.run,rank=int(rank)),indent=2),flush=True)
        return
    items = [('svd-original',FIT/'solve.npz'),('svd-replay',FIT/'replay-solve.npz')]
    items += [(f'qr-{i}',OUT/f'run-{i}/solve.npz') for i in (0,1)]
    paths = [Path(__file__),DESIGN/'report.json',DESIGN/'design.npz',FIT/'replay-audit.json']
    for i in (0,1):
        path = OUT/f'run-{i}/report.json'
        report = json.loads(path.read_text())
        for name,value in report['hashes'].items():
            assert digest(ROOT/name)==value
        assert digest(OUT/f'run-{i}/solve.npz')==report['array_sha256']
        paths.append(path)
    old = json.loads((FIT/'replay-audit.json').read_text())
    for name,value in old['hashes'].items():
        assert digest(ROOT/name)==value
    with ProcessPoolExecutor(max_workers=4) as pool:
        measured = list(pool.map(measure,items))
    arrays = {f'{label}-{key}':value for label,values,_ in measured for key,value in values.items()}
    path = OUT/'diagnostics.npz'
    if args.verify:
        with np.load(path) as saved:
            assert set(saved.files)==set(arrays)
            assert all(np.array_equal(saved[k],v) for k,v in arrays.items())
    else:
        with path.open('xb') as stream:
            np.savez_compressed(stream,**arrays)
    solutions = {label:np.load(p)['solution'] for label,p in items}
    comparisons = [dict(a=a,b=b,equal=bool(np.array_equal(solutions[a],solutions[b])),
                        max_solution_difference=float(np.max(abs(solutions[a]-solutions[b]))))
                   for a,b in (('qr-0','qr-1'),('svd-original','qr-0'),('svd-replay','qr-1'))]
    paths += [p for _,p in items]
    report = dict(measurements={label:values for label,_,values in measured},comparisons=comparisons,
                  longdouble_significand_bits=int(np.finfo(np.longdouble).nmant+1),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},array_sha256=digest(path),
                  scope='All four retained solutions measured on identical frozen matrix with extended accumulation. Stationarity not an exact optimality bound. QR repetition equality reported, not selected or substituted for failed SVD gate. No physical predictions.')
    if args.verify:
        assert json.loads((OUT/'comparison.json').read_text())==report
        print('QR control comparison replay matches',flush=True)
    else:
        with (OUT/'comparison.json').open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
