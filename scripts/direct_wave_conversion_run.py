"""Bounded execution of the pinned radial conversion arithmetic diagnostic."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import tomllib


def main():
    inp = Path('data/derived/direct-wave-conversion-input-v1')
    previous = json.loads((inp/'report.json').read_text())
    for filename,digest in previous['hashes'].items():
        assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==digest
    receipts_path = Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json')
    receipts = json.loads(receipts_path.read_text())
    for row in receipts['rows']:
        assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256']
    setup_path = Path('data/derived/direct-wave-gsn-setup-v1/report.json')
    setup = json.loads(setup_path.read_text())
    manifest = Path('.local-tools/direct-wave-gsn-env-v1/Manifest.toml')
    assert hashlib.sha256(manifest.read_bytes()).hexdigest()=='d89e3c4945a0fb2f0c4911a827e9f8c468f0756ecbc48cd88b41326fd870562e'
    out = Path('data/derived/direct-wave-conversion-precision-v1')
    out.mkdir(exist_ok=False)
    script = Path('scripts/direct_wave_conversion_precision.jl')
    command = ['.local-tools/orca-julia-v1/julia-1.10.10/bin/julia','--startup-file=no',
               '--compile=min','--project=.local-tools/direct-wave-gsn-env-v1',str(script),
               str(inp/'reference.tsv'),str(out)]
    env = {**os.environ,'JULIA_DEPOT_PATH':setup['depot'],'JULIA_NUM_THREADS':'1',
           'JULIA_PKG_PRECOMPILE_AUTO':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    with (out/'runtime.log').open('w') as log:
        proc = subprocess.Popen(command,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code = proc.wait(timeout=120)
            status = 'complete' if code==0 else 'failed'
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid,signal.SIGKILL)
            code = proc.wait()
            status = 'timeout_group_killed_and_reaped'
    paths = [Path(__file__),script,receipts_path,setup_path,manifest,inp/'report.json',inp/'reference.tsv',out/'runtime.log']
    report = dict(status=status,exit_code=code,command=command,timeout_seconds=120)
    result = out/'conversion.toml'
    if result.exists():
        paths.append(result)
        data = tomllib.loads(result.read_text())
        assert Path(data['module_path']).resolve()==Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()
        report['diagnostic_integrity_pass'] = data['execution_complete'] and len(data['rows'])==8 and all(
            r['rounded_inputs_stable'] and all(l['roundtrip_gate_pass'] for l in r['levels']) for r in data['rows'])
    report['hashes'] = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    report['scope'] = 'Conversion conditioning only. A synthetic round trip is not a new physical solution or a repair of the failed near-horizon comparison.'
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    main()
