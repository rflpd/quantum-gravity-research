"""Member-local covariance instrumentation; preserves failed external driver."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import pulsar_sep_covariance as audit
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_fixed_response import BUILD,BASE
from pulsar_sep_nutimo_build import CORE,TEMPO
from pulsar_sep_boost155_source import HEADERS

OUT=ROOT/'data/derived/pulsar-sep-covariance-v2'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    if shutil.disk_usage(ROOT).free<100*1024**3:
        raise RuntimeError('Disk reserve')
    for name,sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name)!=sha:
            raise ValueError('Stage changed')
    original=BUILD/'Fittriple-compute.cpp'
    snippet=ROOT/'scripts/pulsar_sep_covariance.inc'
    code=snippet.read_text().replace('    if (std::fclose(out)) return 6;','    auto &model = *this;\n    const auto &map = model.parameters.fitted_parameters;')
    for n in (20,21,22):
        code=code.replace(f'return {n};',f'exit({n});')
    code=code.replace('    return std::fclose(cov) ? 23 : 0;','    if (std::fclose(cov)) exit(23);')
    text=original.read_text()
    anchor='        return double(lnposterior);'
    if text.count(anchor)!=1:
        raise ValueError('Ambiguous insertion')
    OUT.mkdir()
    (OUT/'Fittriple-compute.cpp').write_text(text.replace(anchor,code+'\n'+anchor))
    (OUT/'protocol.md').write_bytes(audit.PROTOCOL.read_bytes())
    objects=[BUILD/(n+'.o') for n in CORE if n!='Fittriple-compute']+[ROOT/'data/derived/pulsar-sep-nuisance-v1/driver.o']
    turns=ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    inputs=objects+[original,snippet,Path(__file__),audit.PROTOCOL,turns,ROOT/'scripts/pulsar_sep_covariance.py']
    result=dict(status='STARTED',records=[],hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs},
                correction='Member-local instrumentation, unchanged scientific protocol; v1 compile failure retained')
    env=dict(os.environ,TEMPO2=str(WORK/'runtime'),PULSAR_COVARIANCE_FILE=str(OUT/'covariance.tsv'),OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
    commands=[(['g++','-std=gnu++11','-O2','-I'+str(HEADERS),'-I'+str(TEMPO),'-I'+str(BUILD),'-c',str(OUT/'Fittriple-compute.cpp'),'-o',str(OUT/'compute.o')],60),
              (['g++',str(OUT/'compute.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],60),
              ([str(OUT/'evaluator'),'model.par','selected.tim',str(OUT/'residuals.tsv'),str(turns),'-','0',str(OUT/'native.tsv')],180)]
    try:
        for i,(command,timeout) in enumerate(commands):
            with (OUT/f'{i}.log').open('xb') as log:
                p=subprocess.run(command,cwd=WORK,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=timeout)
            result['records'].append(dict(command=command,returncode=p.returncode))
            if p.returncode:
                raise RuntimeError('Command failed')
        if digest(OUT/'residuals.tsv')!=digest(BASE):
            raise ValueError('Baseline changed')
        if sum(p.stat().st_size for p in OUT.iterdir())>128*1024**2:
            raise RuntimeError('Output budget')
        previous=audit.OUT
        try:
            audit.OUT=OUT
            result['diagnostic']=audit.analyze()
        finally:
            audit.OUT=previous
        result['status']='LOCAL_COVARIANCE_PASSED' if result['diagnostic']['passed'] else 'FAILED'
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        result['outputs']={p.name:digest(p) for p in OUT.iterdir() if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],result['diagnostic']['max_relative_error'])


if __name__=='__main__':
    main()
