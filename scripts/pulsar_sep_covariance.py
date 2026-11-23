"""Native initial-state and force-law rotational covariance controls."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import numpy as np
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_fixed_response import BUILD,BASE
from pulsar_sep_nutimo_build import CORE,TEMPO
from pulsar_sep_boost155_source import HEADERS

OUT=ROOT/'data/derived/pulsar-sep-covariance-v1'
PROTOCOL=ROOT/'docs/pulsar_sep_covariance_protocol_20260925.md'


def analyze():
    a=np.genfromtxt(OUT/'covariance.tsv',names=True,dtype=None,encoding='utf8')
    if len(a)!=4*18*18 or not np.all(np.isfinite(a['actual'])) or not np.all(np.isfinite(a['expected'])):
        raise ValueError('Invalid covariance capture')
    groups=[]
    for kind in ('initial','rhs'):
        epochs=np.unique(a['epoch'][a['kind']==kind])
        if len(epochs)!=(1 if kind=='initial' else 17):
            raise ValueError('Wrong epoch count')
        for epoch in epochs:
            for shift in (-1.,1.,-.5,.5):
                rows=a[(a['kind']==kind)&(a['epoch']==epoch)&(a['shift']==shift)]
                if not np.array_equal(rows['component'],np.arange(18)):
                    raise ValueError('Wrong component order')
                for offset in (0,9):
                    x,y=rows['actual'][offset:offset+9],rows['expected'][offset:offset+9]
                    norm=np.linalg.norm(y)
                    if not norm:
                        raise ValueError('Zero block')
                    groups.append(dict(kind=kind,epoch=int(epoch),shift=shift,block=offset,
                                       relative_error=float(np.linalg.norm(x-y)/norm)))
    maximum=max(g['relative_error'] for g in groups)
    return dict(groups=groups,max_relative_error=maximum,passed=maximum<=1e-12)


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    if shutil.disk_usage(ROOT).free<100*1024**3:
        raise RuntimeError('Disk reserve')
    for name,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Stage changed')
    driver=ROOT/'scripts/pulsar_sep_nuisance.cpp'
    snippet=ROOT/'scripts/pulsar_sep_covariance.inc'
    text=driver.read_text()
    anchor='    return std::fclose(out) == 0 ? 0 : 6;'
    if text.count(anchor)!=1:
        raise ValueError('Driver changed')
    OUT.mkdir()
    (OUT/'driver.cpp').write_text(text.replace(anchor,snippet.read_text()))
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    objects=[BUILD/(n+'.o') for n in CORE]
    turns=ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    inputs=objects+[driver,snippet,Path(__file__),PROTOCOL,turns]
    result=dict(status='STARTED',records=[],hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs})
    env=dict(os.environ,TEMPO2=str(WORK/'runtime'),PULSAR_COVARIANCE_FILE=str(OUT/'covariance.tsv'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    commands=[(['g++','-std=gnu++11','-O2','-I'+str(HEADERS),'-I'+str(TEMPO),'-I'+str(BUILD),'-c',str(OUT/'driver.cpp'),'-o',str(OUT/'driver.o')],60),
              (['g++',str(OUT/'driver.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],60),
              ([str(OUT/'evaluator'),'model.par','selected.tim',str(OUT/'residuals.tsv'),str(turns),'-','0',str(OUT/'native.tsv')],180)]
    try:
        for i,(command,timeout) in enumerate(commands):
            with (OUT/f'{i}.log').open('xb') as log:
                proc=subprocess.run(command,cwd=WORK,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=timeout)
            result['records'].append(dict(command=command,returncode=proc.returncode))
            if proc.returncode:
                raise RuntimeError('Command failed')
        if digest(OUT/'residuals.tsv')!=digest(BASE):
            raise ValueError('Baseline differs')
        if sum(p.stat().st_size for p in OUT.iterdir())>128*1024**2:
            raise RuntimeError('Output budget')
        result['diagnostic']=analyze()
        result['status']='LOCAL_COVARIANCE_PASSED' if result['diagnostic']['passed'] else 'FAILED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        result['outputs']={p.name:digest(p) for p in OUT.iterdir() if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],result['diagnostic']['max_relative_error'])


if __name__=='__main__':
    main()
