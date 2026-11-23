"""Fixed low/high coordinate maps using the original refinement and gates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path
import numpy as np
import sgb_refined_coordinate_map as prior
from sgb_split_radial_design import digest

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-native-resolution-maps-v1'
PROTOCOL = ROOT/'docs/sgb_native_resolution_protocol.json'


def configure(n,lmax,a):
    prior.WORKERS = 32
    prior.M,prior.B = prior.constraints(a,n,lmax)
    prior.Z = prior.null_space(prior.B,rcond=1e-11)
    prior.Q,prior.R = prior.qr(prior.M@prior.Z,mode='economic')
    prior.Zw,prior.Rw,prior.Bw,prior.Qw = [np.asarray(v,dtype=np.longdouble)
                                        for v in (prior.Z,prior.R,prior.B,prior.Q)]
    prior.Mw = prior.csr_matrix(prior.M.astype(np.longdouble))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--level',choices=('low','high'),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    level = protocol['levels'][args.level]
    baseline = json.loads((prior.OUT/'report.json').read_text())
    assert baseline['extended']['passed'] and baseline['rounded']['passed']
    for name,value in baseline['hashes'].items():
        assert digest(ROOT/name)==value
    assert digest(prior.OUT/'transform.npz')==baseline['array_sha256']
    assert protocol['map_gate']==1e-8
    configure(level['n'],level['lmax'],protocol['spin_binary64'])
    directory = OUT/args.level
    if not args.verify:
        directory.mkdir(parents=True,exist_ok=False)
    groups = [list(range(i,min(i+32,prior.Z.shape[1]))) for i in range(0,prior.Z.shape[1],32)]
    built = []
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        for i,block in enumerate(pool.map(prior.build_block,groups),1):
            built.append(block)
            if i%8==0 or i==len(groups):
                print(f'{args.level}: reconstructed {i}/{len(groups)} map blocks',flush=True)
    transform = np.concatenate(built,axis=1)
    arrays = dict(extended=transform,rounded=transform.astype(float))
    path = directory/'transform.npz'
    if not args.verify:
        with path.open('xb') as stream:
            np.savez_compressed(stream,**arrays)
    print(f'{args.level}: auditing all extended/rounded columns',flush=True)
    extended,rounded = prior.full_audit(arrays['extended']),prior.full_audit(arrays['rounded'])
    paths = [Path(__file__),Path(prior.__file__),PROTOCOL,prior.OUT/'report.json',prior.OUT/'transform.npz']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_map','sgb_factored_infinity',
        'sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_rotating_clustered')]
    report = dict(level=args.level,**level,shape=list(transform.shape),workers=32,
                  gate=1e-8,extended=extended,rounded=rounded,
                  passed=extended['passed'] and rounded['passed'],
                  longdouble_significand_bits=int(np.finfo(np.longdouble).nmant+1),
                  array_sha256=digest(path),hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='New-resolution map with same legacy constraints, QR and three refinement steps. All four map gates applied to all columns in both precision variants. Not native action/design/fit certification or convergence.')
    if args.verify:
        saved_report = json.loads((directory/'report.json').read_text())
        assert digest(path)==saved_report['array_sha256']
        with np.load(path) as saved:
            comparisons = {key:dict(equal=bool(np.array_equal(saved[key],value)),
                                    max_difference=float(np.max(abs(saved[key]-value)))) for key,value in arrays.items()}
        replay = dict(passed=report==saved_report and all(v['equal'] for v in comparisons.values()) and report['passed'],
                      comparisons=comparisons,report_equal=report==saved_report,observed=report)
        with (directory/'replay.json').open('x') as stream:
            stream.write(json.dumps(replay,indent=2)+'\n')
        print(json.dumps({k:v for k,v in replay.items() if k!='observed'},indent=2),flush=True)
        assert replay['passed']
    else:
        (directory/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
