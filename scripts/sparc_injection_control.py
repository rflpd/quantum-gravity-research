"""Fixed paired shape/amplitude injections on the saved synthetic design."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scripts.sparc_predictive_control import evaluate
from scripts.sparc_predictive_statistic import shape_discrepancy


def smooth_shape_injection(radius, noiseless, error):
    direction=np.log(radius)-np.mean(np.log(radius))
    amplitude=noiseless/error
    direction-=amplitude*np.dot(direction,amplitude)/np.dot(amplitude,amplitude)
    rms=np.sqrt(np.mean(direction**2))
    if rms<=0:
        raise ValueError('Degenerate shape direction')
    return 2*error*direction/rms


def main():
    root=Path(__file__).resolve().parents[1]
    for variable in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        assert os.environ.get(variable)=='1'
    source=root/'data/derived/sparc-predictive-control-v1'
    design_path=source/'design.json'
    design=json.loads(design_path.read_text())
    assert len(design['generated'])==32
    jobs,records,baseline,hashes=[],[],{},{}
    for case in design['generated']:
        baseline_path=source/(case['name']+'.json')
        old=json.loads(baseline_path.read_text())
        assert old['passed']
        baseline[case['name']]=old['runs'][-1]['probability']
        hashes[case['name']]=hashlib.sha256(baseline_path.read_bytes()).hexdigest()
        data=np.array(case['data'])
        noiseless=np.array(case['noiseless'])
        before=float(shape_discrepancy(data[:,1],noiseless,data[:,2]))
        injections={'amplitude':.2*noiseless,
                    'shape':smooth_shape_injection(data[:,0],noiseless,data[:,2])}
        for mode,injection in injections.items():
            injected=data.copy()
            injected[:,1]+=injection
            name=case['name']+'-'+mode
            after=float(shape_discrepancy(injected[:,1],noiseless,data[:,2]))
            records.append(dict(name=name,baseline=case['name'],mode=mode,injection=injection.tolist(),
                                data=injected.tolist(),known_shape_before=before,known_shape_after=after))
            jobs.append((name,injected,case['metadata']))
    out=root/'data/derived/sparc-injection-control-v1'
    out.mkdir(exist_ok=False)
    workers=min(32,len(os.sched_getaffinity(0)),len(jobs))
    protocol=root/'docs/sparc_injection_protocol_20260925.md'
    (out/'design.json').write_text(json.dumps(dict(source_hash=hashlib.sha256(design_path.read_bytes()).hexdigest(),
        baseline_hashes=hashes,protocol_hash=hashlib.sha256(protocol.read_bytes()).hexdigest(),
        script_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),workers=workers,records=records),indent=2)+'\n')
    results={}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(evaluate,job):job[0] for job in jobs}
        for future in as_completed(futures):
            result=future.result()
            assert result['name']==futures[future]
            results[result['name']]=result
            (out/(result['name']+'.json')).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
            print(json.dumps(dict(completed=len(results),name=result['name'],passed=result['passed'])),flush=True)
    summary={}
    for mode in ('amplitude','shape'):
        branch=[r for r in records if r['mode']==mode]
        qualified=[results[r['name']]['passed'] for r in branch]
        info=dict(total=len(branch),numerical_passed=sum(qualified),summary_available=all(qualified),
                  max_known_shape_change=max(abs(r['known_shape_after']-r['known_shape_before']) for r in branch))
        if all(qualified):
            values=np.array([results[r['name']]['runs'][-1]['probability'] for r in branch])
            old=np.array([baseline[r['baseline']] for r in branch])
            diff=values-old
            info.update(mean_probability=float(values.mean()),below_005=int(np.sum(values<.05)),
                        below_001=int(np.sum(values<.01)),paired_mean_change=float(diff.mean()),
                        paired_standard_error=float(diff.std(ddof=1)/np.sqrt(len(diff))),
                        paired_decreases=int(np.sum(diff<0)))
        summary[mode]=info
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
