"""Execute frozen nuisance derivatives with process-isolated native state."""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time
from pulsar_sep_stage import ROOT, WORK, digest
from pulsar_sep_nuisance_protocol import OUT as PROTOCOL
from pulsar_sep_fixed_response import BUILD, BASE
from pulsar_sep_nutimo_build import CORE, TEMPO
from pulsar_sep_boost155_source import HEADERS

OUT = ROOT / 'data/derived/pulsar-sep-nuisance-v1'


def memory_available():
    rows = dict(line.split(':', 1) for line in Path('/proc/meminfo').read_text().splitlines())
    return int(rows['MemAvailable'].split()[0])*1024


def main():
    if OUT.exists():
        raise FileExistsError('Preserve batch')
    protocol = json.loads((PROTOCOL / 'protocol.json').read_text())
    for name, sha in protocol['source_hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Protocol source changed')
    for name, sha in json.loads((ROOT / 'data/derived/pulsar-sep-stage-v1/checks.json').read_text())['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Stage changed')
    OUT.mkdir()
    turns = ROOT / 'data/derived/pulsar-sep-fixed-response-v1/turns.txt'
    source = ROOT / 'scripts/pulsar_sep_nuisance.cpp'
    objects = [BUILD / (n+'.o') for n in CORE]
    result = dict(status='STARTED', records=[], protocol_sha256=digest(PROTOCOL / 'protocol.json'),
                  hashes={str(p): digest(p) for p in objects+[source, turns]}, max_concurrent=0)
    env = dict(os.environ, TEMPO2=str(WORK / 'runtime'), OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
    start = time.monotonic()
    active = []

    def budget():
        if memory_available() < protocol['minimum_available_memory_gib']*1024**3:
            raise RuntimeError('Memory reserve')
        if shutil.disk_usage(ROOT).free < protocol['minimum_free_disk_gib']*1024**3:
            raise RuntimeError('Disk reserve')
        if time.monotonic()-start > protocol['total_wall_budget_seconds']:
            raise RuntimeError('Batch timeout')
        if sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file()) > protocol['output_budget_gib']*1024**3:
            raise RuntimeError('Output budget')

    def launch(name, parameter, step):
        directory = OUT / name
        directory.mkdir()
        command = [str(OUT / 'evaluator'), 'model.par', 'selected.tim', str(directory / 'residuals.tsv'), str(turns), parameter, str(step), str(directory / 'native.tsv')]
        stream = (directory / 'run.log').open('xb')
        proc = subprocess.Popen(command, cwd=WORK, env=env, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
        record = dict(name=name, parameter=parameter, step=step, command=command, pid=proc.pid)
        result['records'].append(record)
        active.append((proc, stream, record, time.monotonic()))
        result['max_concurrent'] = max(result['max_concurrent'], len(active))

    def poll():
        budget()
        for entry in list(active):
            proc, stream, record, launched = entry
            code = proc.poll()
            if code is None:
                if time.monotonic()-launched > protocol['per_case_timeout_seconds']:
                    raise RuntimeError('Case timeout: '+record['name'])
                continue
            stream.close()
            record.update(returncode=code, elapsed_seconds=time.monotonic()-launched)
            active.remove(entry)
            with (OUT / 'events.jsonl').open('a') as events:
                events.write(json.dumps(record)+'\n')
            if code:
                raise RuntimeError('Case failed: '+record['name'])

    try:
        budget()
        commands = [(['g++', '-std=gnu++11', '-O2', '-I'+str(HEADERS), '-I'+str(TEMPO), '-I'+str(BUILD), '-c', str(source), '-o', str(OUT / 'driver.o')], 'compile.log'),
                    (['g++', str(OUT / 'driver.o')]+list(map(str, objects))+[str(TEMPO / '.libs/libtempo2.a'), str(TEMPO / 'sofa/.libs/libsofa.a'), '-llapack', '-lblas', '-lgfortran', '-lm', '-ldl', '-o', str(OUT / 'evaluator')], 'link.log')]
        for command, name in commands:
            with (OUT / name).open('xb') as log:
                subprocess.run(command, cwd=WORK, env=env, stdout=log, stderr=subprocess.STDOUT, check=True, timeout=60)
        launch('zero', '-', 0)
        while active:
            poll()
            time.sleep(.5)
        if digest(OUT / 'zero/residuals.tsv') != digest(BASE):
            raise ValueError('Zero control differs')
        rows = [line.split('\t') for line in (OUT / 'zero/native.tsv').read_text().splitlines()]
        if len(rows) != 27 or {r[2] for r in rows} != {r['name'] for r in protocol['parameters']}:
            raise ValueError('Native fitted map differs')
        if any(r[3] != r[5] for r in rows):
            raise ValueError('Zero shift changed parameters')
        print('Zero control and native map verified; launching 108 cases', flush=True)
        pending = [(f'{r[2]}__{h:g}__{sign:+d}', r[2], sign*h) for r in rows for h in protocol['relative_steps'] for sign in protocol['signs']]
        last_report = time.monotonic()
        while pending or active:
            budget()
            while pending and len(active) < protocol['maximum_workers']:
                launch(*pending.pop(0))
            poll()
            if time.monotonic()-last_report > 15:
                print('Completed', len(result['records'])-len(active), 'of 109; active', len(active), flush=True)
                last_report = time.monotonic()
            time.sleep(.5)
        result['status'] = 'EVALUATED_UNQUALIFIED'
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        for proc, stream, record, launched in active:
            if proc.poll() is None:
                os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
            stream.close()
            record.update(returncode=proc.returncode, elapsed_seconds=time.monotonic()-launched)
        result.update(elapsed_seconds=time.monotonic()-start,
                      outputs={str(p.relative_to(OUT)): digest(p) for p in OUT.rglob('*') if p.is_file()})
        with (OUT / 'checks.json').open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(result['status'], 'cases', len(result['records']), flush=True)


if __name__ == '__main__':
    main()
