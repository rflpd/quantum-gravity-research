"""Capture exact current-baseline noise inputs with paired byte controls."""
import difflib
import json
import os
from pathlib import Path
import shutil
import subprocess
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_fixed_response import BUILD
from pulsar_sep_nuisance_audit import SOURCE
from pulsar_sep_nutimo_build import CORE, TEMPO
from pulsar_sep_boost155_source import HEADERS

OUT = ROOT / 'data/derived/pulsar-sep-noise-capture-v1'
PROTOCOL = ROOT / 'docs/pulsar_sep_noise_capture_protocol_20260925.md'


def main():
    if OUT.exists():
        raise FileExistsError('Preserve capture')
    for name, sha in json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT/name) != sha:
            raise ValueError('Stage changed')
    receipt = json.loads((SOURCE/'checks.json').read_text())
    for name, sha in receipt['outputs'].items():
        if digest(SOURCE/name) != sha:
            raise ValueError('Frozen batch changed')
    original = BUILD/'Fittriple-compute.cpp'
    snippet = ROOT/'scripts/pulsar_sep_noise_capture.inc'
    text = original.read_text()
    before = '        if (strcmp(parameters.specialcase,"RN_PL")==0)'
    after = '        value_type mean = zero;'
    if text.count(before) != 1 or text.count(after) != 1:
        raise ValueError('Ambiguous instrumentation')
    patched = text.replace(before, snippet.read_text()+'\n'+before)
    patched = patched.replace(after, '''        for (long ci = 0; ci < ntoas; ++ci)
            fprintf(capture, "A\\t%ld\\t%La\\t%lld\\t%La\\t%La\\n", ci, toes[ci],
                    static_cast<long long>(turns[ci]), static_cast<long double>(weights[ci]),
                    static_cast<long double>(errors[ci]));
        if (fclose(capture)) exit(75);
'''+after)
    OUT.mkdir()
    source = OUT/'Fittriple-compute.cpp'
    source.write_text(patched)
    (OUT/'capture.patch').write_text(''.join(difflib.unified_diff(text.splitlines(True), patched.splitlines(True))))
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    objects = [BUILD/(n+'.o') for n in CORE if n != 'Fittriple-compute']+[SOURCE/'driver.o']
    inputs = objects+[original, snippet, Path(__file__), PROTOCOL]
    result = dict(status='STARTED', records=[], hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs})
    env = dict(os.environ, TEMPO2=str(WORK/'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')

    def run(command, log, timeout, environment=env):
        if shutil.disk_usage(ROOT).free < 100*1024**3:
            raise RuntimeError('Disk reserve')
        with log.open('xb') as stream:
            p = subprocess.run(command, cwd=WORK, env=environment, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout)
        result['records'].append(dict(command=command, returncode=p.returncode))
        if p.returncode:
            raise RuntimeError('Capture command failed')
        if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file()) > 128*1024**2:
            raise RuntimeError('Output budget')

    try:
        run(['g++','-std=gnu++11','-O2','-I'+str(HEADERS),'-I'+str(TEMPO),'-I'+str(BUILD),'-c',str(source),'-o',str(OUT/'compute.o')], OUT/'compile.log',60)
        run(['g++',str(OUT/'compute.o')]+list(map(str,objects))+[str(TEMPO/'.libs/libtempo2.a'),str(TEMPO/'sofa/.libs/libsofa.a'),'-llapack','-lblas','-lgfortran','-lm','-ldl','-o',str(OUT/'evaluator')],OUT/'link.log',60)
        reference_pre = None
        for name, parameter, shift in [('zero','-',0)]+[(f'quadrupole7__{h:g}__{s:+d}','quadrupole7',h*s) for h in (1.,.5) for s in (-1,1)]:
            directory = OUT/name
            directory.mkdir()
            run([str(OUT/'evaluator'),'model.par','selected.tim',str(directory/'residuals.tsv'),str(ROOT/'data/derived/pulsar-sep-fixed-response-v1/turns.txt'),parameter,str(shift),str(directory/'native.tsv')], directory/'run.log',180,dict(env,PULSAR_NOISE_DIR=str(directory)))
            if digest(directory/'residuals.tsv') != digest(SOURCE/name/'residuals.tsv'):
                raise ValueError('Instrumentation changed residuals: '+name)
            rows = (directory/'noise.tsv').read_text().splitlines()
            pre = [r for r in rows if r.startswith('B\t')]
            if len(pre) != 12474 or len(rows) != 24957:
                raise ValueError('Capture cardinality')
            if reference_pre is None:
                reference_pre = pre
            elif pre != reference_pre:
                raise ValueError('Pre-noise state changed')
            print(name, 'byte-identical; pre-noise verified', flush=True)
        result['status'] = 'CAPTURED_IDENTICAL'
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['outputs'] = {str(p.relative_to(OUT)):digest(p) for p in OUT.rglob('*') if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    main()
