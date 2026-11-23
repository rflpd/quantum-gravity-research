"""Execute the frozen single-integration timing control with resource guards."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import time
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_fixed_response import BUILD,BASE
from pulsar_sep_nutimo_build import CORE,TEMPO
from pulsar_sep_boost155_source import HEADERS
from pulsar_sep_shared_rotation_protocol import OUT as FROZEN
from pulsar_sep_nuisance_run import memory_available

OUT=ROOT/'data/derived/pulsar-sep-shared-rotation-v1'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    protocol=json.loads((FROZEN/'protocol.json').read_text())
    for name,sha in protocol['source_hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Protocol input changed')
    for name,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Stage changed')
    original=BUILD/'Fittriple-compute.cpp';snippet=ROOT/'scripts/pulsar_sep_shared_rotation.inc'
    driver=ROOT/'scripts/pulsar_sep_shared_driver.cpp'
    text=original.read_text();anchor='        Integrate_Allways() ;'
    if text.count(anchor)!=1:
        raise ValueError('Ambiguous splice')
    OUT.mkdir()
    (OUT/'Fittriple-compute.cpp').write_text(text.replace(anchor,snippet.read_text()))
    (OUT/'protocol.json').write_bytes((FROZEN/'protocol.json').read_bytes())
    for case in protocol['cases']:
        (OUT/case['name']).mkdir()
    objects=[BUILD/(n+'.o') for n in CORE if n!='Fittriple-compute']
    turns=ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    inputs=objects+[original,snippet,driver,Path(__file__),FROZEN/'protocol.json',turns]
    result=dict(status='STARTED',records=[],hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs})
    env=dict(os.environ,TEMPO2=str(WORK/'runtime'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')

    def guard():
        if shutil.disk_usage(ROOT).free<100*1024**3 or memory_available()<8*1024**3:
            raise RuntimeError('Resource reserve')
        if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())>128*1024**2:
            raise RuntimeError('Output budget')

    commands=[]
    for source,name in [(OUT/'Fittriple-compute.cpp','compute'),(driver,'driver')]:
        commands.append((['g++','-std=gnu++11','-O2','-I'+str(HEADERS),'-I'+str(TEMPO),'-I'+str(BUILD),'-c',str(source),'-o',str(OUT/(name+'.o'))],60))
    commands.append((['g++',str(OUT/'compute.o'),str(OUT/'driver.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],60))
    commands.append(([str(OUT/'evaluator'),'model.par','selected.tim',str(OUT),str(turns),str(BASE)],300))
    try:
        for i,(command,timeout) in enumerate(commands):
            guard();start=time.monotonic()
            with (OUT/f'{i}.log').open('xb') as log:
                p=subprocess.Popen(command,cwd=WORK,env=env,stdout=log,stderr=subprocess.STDOUT)
                try:
                    while p.poll() is None:
                        guard()
                        if time.monotonic()-start>timeout:
                            raise TimeoutError('Command timeout')
                        time.sleep(.5)
                finally:
                    if p.poll() is None:p.kill()
                    p.wait()
                    result['records'].append(dict(command=command,returncode=p.returncode))
            if p.returncode:raise RuntimeError('Command failed')
        result['status']='EVALUATED_UNQUALIFIED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        result['outputs']={str(p.relative_to(OUT)):digest(p) for p in OUT.rglob('*') if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'])


if __name__=='__main__':main()
