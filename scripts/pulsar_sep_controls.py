#!/usr/bin/env python3
"""Three predeclared single-variable controls, no parameter fitting."""
import json
import os
from pathlib import Path
import shlex
import shutil
import signal
import subprocess
import time
import numpy as np
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_rows import parse

OUT = ROOT/'data/derived/pulsar-sep-controls-v1'
CASES = ('filenames', 'tolerance', 'interpolation')


def parameter_control(text, key, value):
    lines=text.splitlines(keepends=True)
    matches=[i for i,line in enumerate(lines) if shlex.split(line,comments=True)[:1]==[key]]
    if len(matches)!=1:
        raise ValueError('Parameter key ambiguous')
    lines[matches[0]]=key+' '+value+'\n'
    return ''.join(lines)


def compare(path):
    current=np.genfromtxt(path,names=True)
    baseline=np.genfromtxt(ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv',names=True)
    with np.load(ROOT/'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz',allow_pickle=False) as saved:
        reference=saved['res']; errors=saved['errs']
    if current.shape!=baseline.shape or len(current)!=12474:
        raise ValueError('Count mismatch')
    for field in ('index','sat_mjd','frequency_MHz','turn','error_us'):
        if not np.array_equal(current[field],baseline[field]):
            raise ValueError('Changed row/turn/error: '+field)
    if not np.array_equal(current['error_us'],errors) or not np.all(np.isfinite(current['residual_us'])):
        raise ValueError('Invalid residual/error')
    r=current['residual_us']; b=baseline['residual_us']
    return dict(chi2=float(np.dot(r/errors,r/errors)),
                chi2_difference_from_reference=float(np.dot(r/errors,r/errors)-np.dot(reference/errors,reference/errors)),
                whitened_difference_from_reference=float(np.linalg.norm((r-reference)/errors)),
                whitened_change_from_baseline=float(np.linalg.norm((r-b)/errors)),
                max_change_from_baseline_ns=float(np.max(abs(r-b))*1000),
                residual_bytes_identical_to_baseline=digest(path)==digest(ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv'),
                bat_coordinates_unchanged=np.array_equal(current['bat_minus_reference_days'],baseline['bat_minus_reference_days']))


def main():
    if OUT.exists():
        raise FileExistsError('Preserve controls')
    stage=json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path,sha in stage['hashes'].items():
        if digest(ROOT/path)!=sha:
            raise ValueError('Input changed')
    exe=ROOT/'.tools/pulsar-nutimo-v1/evaluator'
    build=json.loads((ROOT/'data/derived/pulsar-sep-nutimo-build-v1/checks.json').read_text())
    if digest(exe)!=build['executable_sha256']:
        raise ValueError('Executable changed')
    if shutil.disk_usage(ROOT).free<101*1024**3:
        raise RuntimeError('Disk reserve')
    OUT.mkdir()
    result=dict(status='STARTED',cases={},script_sha256=digest(Path(__file__)),executable_sha256=digest(exe))
    active=[]; start=time.monotonic()
    try:
        for name in CASES:
            case=OUT/name; case.mkdir()
            model=(WORK/'model.par').read_text()
            timing=(WORK/'selected.tim').read_text()
            if name=='tolerance':
                model=parameter_control(model,'integration_tolerance','1e-17')
            elif name=='interpolation':
                model=parameter_control(model,'interpsteps','500')
            else:
                lines=[]; names={}
                for line in timing.splitlines(keepends=True):
                    fields=shlex.split(line,comments=True)
                    if fields and fields!=['FORMAT','1']:
                        old=fields[0]
                        new=names.setdefault(old,'source_'+str(len(names)))
                        # Replace only the first token, preserving every remaining byte.
                        begin=len(line)-len(line.lstrip())
                        line=line[:begin]+new+line[begin+len(old):]
                    lines.append(line)
                timing=''.join(lines)
                oldrows,_=parse((WORK/'selected.tim').read_text()); newrows,_=parse(timing)
                if [r['identity'][1:] for r in oldrows]!=[r['identity'][1:] for r in newrows]:
                    raise ValueError('Filename control changed other fields')
            for file,text in (('model.par',model),('selected.tim',timing)):
                with (case/file).open('x') as stream:
                    stream.write(text)
            command=[str(exe),str(case/'model.par'),str(case/'selected.tim'),str(case/'residuals.tsv')]
            record=dict(command=command,input_hashes={p.name:digest(p) for p in case.iterdir()})
            result['cases'][name]=record
            stream=(case/'run.log').open('xb')
            env=dict(os.environ,TEMPO2=str(WORK/'runtime'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
            proc=subprocess.Popen(command,cwd=WORK,env=env,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
            active.append((proc,stream,record))
        while any(p.poll() is None for p,_,_ in active):
            time.sleep(1)
            size=sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())
            if time.monotonic()-start>600 or size>1024**3 or shutil.disk_usage(ROOT).free<100*1024**3:
                raise RuntimeError('Control budget')
        for proc,stream,record in active:
            stream.flush()
            if proc.returncode:
                raise RuntimeError('Control execution failed')
        for name in CASES:
            result['cases'][name]['comparison']=compare(OUT/name/'residuals.tsv')
        result['status']='CONTROLS_COMPLETED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc))
        raise
    finally:
        for proc,stream,record in active:
            if proc.poll() is None:
                os.killpg(proc.pid,signal.SIGKILL)
            proc.wait(); stream.close(); record['returncode']=proc.returncode
        result.update(elapsed_seconds=time.monotonic()-start,
                      outputs={str(p.relative_to(OUT)):digest(p) for p in OUT.rglob('*') if p.is_file()})
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result,stream,indent=2); stream.write('\n')
    print(json.dumps({name:r['comparison'] for name,r in result['cases'].items()},indent=2))


if __name__=='__main__':
    main()
