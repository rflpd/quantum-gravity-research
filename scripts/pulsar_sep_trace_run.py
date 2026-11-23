#!/usr/bin/env python3
"""Relink read-only timing wrappers; require unchanged residual output."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_nutimo_build import CORE, TEMPO

OUT = ROOT/'data/derived/pulsar-sep-trace-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve trace')
    if shutil.disk_usage(ROOT).free < 101*1024**3:
        raise RuntimeError('Disk floor')
    stage = json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path, sha in stage['hashes'].items():
        if digest(ROOT/path)!=sha:
            raise ValueError('Input changed')
    OUT.mkdir()
    objects = [ROOT/'.tools/pulsar-nutimo-v1'/(name+'.o') for name in CORE+['evaluator']]
    source = ROOT/'scripts/pulsar_sep_trace.cpp'
    result = dict(status='STARTED', hashes={str(p.relative_to(ROOT)):digest(p) for p in objects+[source,Path(__file__)]}, records=[])
    start = time.monotonic()
    env = dict(os.environ, TEMPO2=str(WORK/'runtime'), PULSAR_TRACE_PATH=str(OUT/'trace.tsv'),
               OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    commands = [(['g++','-O2','-I'+str(TEMPO),str(source)]+list(map(str,objects))+[
        str(TEMPO/'.libs/libtempo2.a'), str(TEMPO/'sofa/.libs/libsofa.a'),
        '-Wl,--wrap=formBatsAll','-Wl,--wrap=updateBatsAll','-llapack','-lblas','-lgfortran','-lm','-ldl',
        '-o',str(OUT/'evaluator')],60),
        ([str(OUT/'evaluator'),'model.par','selected.tim',str(OUT/'residuals.tsv')],600)]
    try:
        for command, timeout in commands:
            log = OUT/f'{len(result["records"]):02d}.log'
            with log.open('xb') as stream:
                completed = subprocess.run(command,cwd=WORK,env=env,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
            result['records'].append(dict(command=command,returncode=completed.returncode,log_sha256=digest(log)))
            if completed.returncode:
                raise RuntimeError('Trace command failed')
        result['residual_bytes_identical'] = digest(OUT/'residuals.tsv') == digest(ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv')
        result['status'] = 'TRACE_COMPLETED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc))
        raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-start,
                      outputs={p.name:digest(p) for p in OUT.iterdir() if p.is_file()})
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result,stream,indent=2)
            stream.write('\n')
    print(result['status'], 'residual bytes identical:',result['residual_bytes_identical'])


if __name__ == '__main__':
    main()
