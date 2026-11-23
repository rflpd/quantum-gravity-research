"""Paired full-model checks for the other five analytic noise directions."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_noise_capture import OUT as CAPTURE, SOURCE
from pulsar_sep_nuisance_run import memory_available

OUT = ROOT/'data/derived/pulsar-sep-noise-integration-v1'
PROTOCOL = ROOT/'docs/pulsar_sep_noise_integration_protocol_20260925.md'
PARAMETERS = ('quadrupole1','quadrupole2','quadrupole3','quadrupole5','quadrupole8')


def verify(directory, parameter):
    for filename in ('residuals.tsv','native.tsv'):
        if digest(directory/filename)!=digest(SOURCE/directory.name/filename):
            raise ValueError('Paired byte mismatch: '+filename)
    baseline=(CAPTURE/'zero/noise.tsv').read_text().splitlines()
    rows=(directory/'noise.tsv').read_text().splitlines()
    if len(rows)!=24957 or rows[0]!=baseline[0]:
        raise ValueError('Capture header/length')
    selected=int(parameter.removeprefix('quadrupole'))-1
    native=[r.split('\t') for r in (directory/'native.tsv').read_text().splitlines()]
    expected=next(r[5] for r in native if r[2]==parameter)
    for i in range(8):
        q=rows[i+1].split('\t')
        if q[:2]!=['Q',str(i)] or (i!=selected and rows[i+1]!=baseline[i+1]) or (i==selected and q[2]!=expected):
            raise ValueError('Noise mapping changed')
    if rows[9:12483]!=baseline[9:12483]:
        raise ValueError('Pre-noise state changed')
    for i,(a,b) in enumerate(zip(rows[12483:],baseline[12483:])):
        a,b=a.split('\t'),b.split('\t')
        if len(a)!=6 or a[:2]!=['A',str(i)] or a[3:]!=b[3:]:
            raise ValueError('Pulse/weight/error changed')


def main():
    if OUT.exists():
        raise FileExistsError('Preserve batch')
    for folder in (CAPTURE,SOURCE):
        receipt=json.loads((folder/'checks.json').read_text())
        for name,sha in receipt['outputs'].items():
            if digest(folder/name)!=sha:
                raise ValueError('Prior output changed')
    for name,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Stage changed')
    turns=ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    OUT.mkdir()
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    result=dict(status='STARTED',records=[],maximum_workers=20,
        hashes={str(p.relative_to(ROOT)):digest(p) for p in (Path(__file__),PROTOCOL,CAPTURE/'evaluator',CAPTURE/'checks.json',SOURCE/'checks.json',turns)})
    started=time.monotonic()

    def worker(parameter,h,sign):
        name=f'{parameter}__{h:g}__{sign:+d}'
        record=dict(name=name,parameter=parameter,step=h*sign)
        start=time.monotonic()
        try:
            if shutil.disk_usage(ROOT).free<100*1024**3 or memory_available()<8*1024**3:
                raise RuntimeError('Resource reserve')
            directory=OUT/name
            directory.mkdir()
            command=[str(CAPTURE/'evaluator'),'model.par','selected.tim',str(directory/'residuals.tsv'),str(turns),parameter,str(h*sign),str(directory/'native.tsv')]
            env=dict(os.environ,TEMPO2=str(WORK/'runtime'),PULSAR_NOISE_DIR=str(directory),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
            record['command']=command
            with (directory/'run.log').open('xb') as log:
                p=subprocess.run(command,cwd=WORK,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=180)
            record['returncode']=p.returncode
            if p.returncode:
                raise RuntimeError('Evaluation failed')
            verify(directory,parameter)
            record['status']='VERIFIED_IDENTICAL_PRE_NOISE'
        except Exception as exc:
            record.update(status='FAILED',error=repr(exc))
        record['elapsed_seconds']=time.monotonic()-start
        return record

    try:
        with ThreadPoolExecutor(max_workers=20) as pool:
            futures=[pool.submit(worker,p,h,s) for p in PARAMETERS for h in (1.,.5) for s in (-1,1)]
            for future in as_completed(futures):
                record=future.result()
                result['records'].append(record)
                print(record['name'],record['status'],flush=True)
                with (OUT/'events.jsonl').open('a') as stream:
                    stream.write(json.dumps(record)+'\n')
        if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())>128*1024**2:
            raise RuntimeError('Output budget')
        result['status']='VERIFIED_ALL_20' if all(r['status']=='VERIFIED_IDENTICAL_PRE_NOISE' for r in result['records']) else 'FAILED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc))
        raise
    finally:
        result['elapsed_seconds']=time.monotonic()-started
        result['outputs']={str(p.relative_to(OUT)):digest(p) for p in OUT.rglob('*') if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],flush=True)
    if result['status']=='FAILED':
        raise RuntimeError('Batch failed; preserved')


if __name__=='__main__':
    main()
