"""Separate-process initial states and numeric-state-only RHS covariance."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import numpy as np
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_fixed_response import BUILD
from pulsar_sep_nutimo_build import CORE,TEMPO
from pulsar_sep_boost155_source import HEADERS
from pulsar_sep_nuisance_audit import SOURCE

OUT=ROOT/'data/derived/pulsar-sep-covariance-v3'
PROTOCOL=ROOT/'docs/pulsar_sep_covariance_v3_protocol_20260925.md'
CASES=[('zero','-',0)]+[(f'oman__{h:g}__{s:+d}','oman',h*s) for h in (1.,.5) for s in (-1,1)]


def blocks(actual,expected):
    values=[]
    if not np.all(np.isfinite(actual)) or not np.all(np.isfinite(expected)):
        raise ValueError('Nonfinite values')
    for offset in (0,9):
        x,y=actual[offset:offset+9],expected[offset:offset+9]
        norm=np.linalg.norm(y)
        if not norm:
            raise ValueError('Zero block')
        values.append(float(np.linalg.norm(x-y)/norm))
    return values


def analyze():
    initial,rhs=[],[]
    zero=None
    header=None
    for name,parameter,shift in CASES:
        for filename in ('residuals.tsv','native.tsv'):
            if digest(OUT/name/filename)!=digest(SOURCE/name/filename):
                raise ValueError('Paired output changed')
        rows=[line.split('\t') for line in (OUT/name/'covariance.tsv').read_text().splitlines()]
        if len(rows)!=19+4*17*18 or rows[0][0]!='H':
            raise ValueError('Capture cardinality')
        h=np.array(rows[0][1:],dtype=np.longdouble)
        for i,r in enumerate(rows[1:19]):
            if r[:2]!=['X',str(i)]:
                raise ValueError('State order')
        x=np.array([r[2] for r in rows[1:19]],dtype=np.longdouble)
        if zero is None:
            zero=x;header=h
        if not np.array_equal(h,header):
            raise ValueError('Header changed')
        ra,dec,scale=h
        axis=np.array([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)])
        v=zero.reshape(6,3)
        angle=np.longdouble(shift)*scale
        rotated=(np.cos(angle)*v+np.sin(angle)*np.cross(axis,v)+(1-np.cos(angle))*(v@axis)[:,None]*axis).reshape(18)
        initial.append(dict(case=name,relative_errors=blocks(x,rotated)))
        epochs=set()
        for start in range(19,len(rows),18):
            group=rows[start:start+18]
            key=group[0][:3]
            if key[0]!='R' or any(r[:3]!=key or int(r[3])!=i for i,r in enumerate(group)):
                raise ValueError('RHS group order')
            epochs.add((int(key[1]),float(key[2])))
            actual=np.array([r[4] for r in group],dtype=np.longdouble)
            expected=np.array([r[5] for r in group],dtype=np.longdouble)
            rhs.append(dict(case=name,epoch=int(key[1]),shift=float(key[2]),relative_errors=blocks(actual,expected)))
        if len(epochs)!=68 or {s for e,s in epochs}!={-1.,1.,-.5,.5} or any(len({e for e,s in epochs if s==step})!=17 for step in (-1.,1.,-.5,.5)):
            raise ValueError('RHS samples')
    maximum=max(v for r in initial+rhs for v in r['relative_errors'])
    return dict(initial=initial,rhs=rhs,max_relative_error=maximum,passed=maximum<=1e-12)


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    for name,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Stage changed')
    original=BUILD/'Fittriple-compute.cpp';snippet=ROOT/'scripts/pulsar_sep_covariance_v3.inc'
    text=original.read_text();anchor='        return double(lnposterior);'
    if text.count(anchor)!=1:
        raise ValueError('Ambiguous insertion')
    OUT.mkdir()
    (OUT/'Fittriple-compute.cpp').write_text(text.replace(anchor,snippet.read_text()+'\n'+anchor))
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    objects=[BUILD/(n+'.o') for n in CORE if n!='Fittriple-compute']+[SOURCE/'driver.o']
    turns=ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    inputs=objects+[original,snippet,Path(__file__),PROTOCOL,turns]
    result=dict(status='STARTED',records=[],hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs})
    env=dict(os.environ,TEMPO2=str(WORK/'runtime'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')

    def run(command,log,timeout,environment=env):
        if shutil.disk_usage(ROOT).free<100*1024**3:
            raise RuntimeError('Disk reserve')
        with log.open('xb') as stream:
            p=subprocess.run(command,cwd=WORK,env=environment,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
        result['records'].append(dict(command=command,returncode=p.returncode))
        if p.returncode:
            raise RuntimeError('Command failed')
        if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file())>128*1024**2:
            raise RuntimeError('Output budget')

    try:
        run(['g++','-std=gnu++11','-O2','-I'+str(HEADERS),'-I'+str(TEMPO),'-I'+str(BUILD),'-c',str(OUT/'Fittriple-compute.cpp'),'-o',str(OUT/'compute.o')],OUT/'compile.log',60)
        run(['g++',str(OUT/'compute.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],OUT/'link.log',60)
        for name,parameter,shift in CASES:
            d=OUT/name;d.mkdir()
            run([str(OUT/'evaluator'),'model.par','selected.tim',str(d/'residuals.tsv'),str(turns),parameter,str(shift),str(d/'native.tsv')],d/'run.log',180,dict(env,PULSAR_COVARIANCE_FILE=str(d/'covariance.tsv')))
            for filename in ('residuals.tsv','native.tsv'):
                if digest(d/filename)!=digest(SOURCE/name/filename):
                    raise ValueError('Paired output changed')
            print(name,'paired bytes verified',flush=True)
        result['diagnostic']=analyze()
        result['status']='LOCAL_COVARIANCE_PASSED' if result['diagnostic']['passed'] else 'FAILED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        result['outputs']={str(p.relative_to(OUT)):digest(p) for p in OUT.rglob('*') if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],result['diagnostic']['max_relative_error'])


if __name__=='__main__':
    main()
