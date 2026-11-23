#!/usr/bin/env python3
"""Version a read-only phase capture patch, rebuild one object, evaluate once."""
import difflib
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_nutimo_build import CORE,TEMPO

OUT=ROOT/'data/derived/pulsar-sep-phase-v2'
SRC=ROOT/'.tools/pulsar-nutimo-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve capture')
    if shutil.disk_usage(ROOT).free<101*1024**3:
        raise RuntimeError('Disk reserve')
    for path,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/path)!=sha:
            raise ValueError('Staged input changed')
    original=SRC/'Fittriple-compute.cpp'
    pinned=json.loads((ROOT/'data/derived/pulsar-sep-precision-v1/checks.json').read_text())['hashes']
    if digest(original)!=pinned[str(original.relative_to(ROOT))]:
        raise ValueError('Source changed')
    text=original.read_text()
    anchor='        value_type mean = zero;'
    final='        return double(lnposterior);'
    if text.count(anchor)!=1 or text.count(final)!=1:
        raise ValueError('Ambiguous insertion')
    snippet=ROOT/'scripts/pulsar_sep_phase_capture_v2.inc'
    patched=text.replace(anchor,snippet.read_text()+'\n'+anchor)
    patched=patched.replace(final,'''        for (long ci = 0; ci < ntoas; ++ci)
            fprintf(capture, "R\\t%ld\\t%La\\n", ci, residuals[ci]);
        if (fclose(capture)) exit(75);
'''+final)
    OUT.mkdir()
    source=OUT/'Fittriple-compute.cpp'
    source.write_text(patched)
    (OUT/'capture.patch').write_text(''.join(difflib.unified_diff(text.splitlines(True),patched.splitlines(True),fromfile='original/Fittriple-compute.cpp',tofile='instrumented/Fittriple-compute.cpp')))
    objects=[SRC/(n+'.o') for n in CORE+['evaluator'] if n!='Fittriple-compute']
    result=dict(status='STARTED',records=[],hashes={str(p.relative_to(ROOT)):digest(p) for p in objects+[original,snippet,Path(__file__),source]})
    env=dict(os.environ,TEMPO2=str(WORK/'runtime'),PULSAR_PHASE_DIR=str(OUT),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    commands=[(['g++','-std=gnu++11','-O2','-I'+str(TEMPO),'-I'+str(SRC),'-c',str(source),'-o',str(OUT/'compute.o')],60),
              (['g++',str(OUT/'compute.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],60),
              ([str(OUT/'evaluator'),'model.par','selected.tim',str(OUT/'residuals.tsv')],600)]
    start=time.monotonic()
    try:
        for command,timeout in commands:
            log=OUT/f'{len(result["records"]):02d}.log'
            with log.open('xb') as stream:
                proc=subprocess.run(command,cwd=WORK,env=env,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
            result['records'].append(dict(command=command,returncode=proc.returncode,log_sha256=digest(log)))
            if proc.returncode:
                raise RuntimeError('Capture command failed')
            if sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())>128*1024**2:
                raise RuntimeError('Output budget')
        result['residual_bytes_identical']=digest(OUT/'residuals.tsv')==digest(ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv')
        if not result['residual_bytes_identical']:
            raise ValueError('Instrumentation changed baseline')
        result['status']='CAPTURED_IDENTICAL'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        result.update(elapsed_seconds=time.monotonic()-start,outputs={p.name:digest(p) for p in OUT.iterdir() if p.is_file()})
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result,stream,indent=2);stream.write('\n')
    print(result['status'])


if __name__=='__main__':
    main()
