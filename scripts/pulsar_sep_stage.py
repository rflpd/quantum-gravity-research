#!/usr/bin/env python3
"""Stage isolated verified inputs without running the timing evaluator."""
import hashlib
import json
from pathlib import Path
import shutil
import tarfile

from pulsar_sep_rows import parse, ROOT

WORK = ROOT/'.tools/pulsar-baseline-v1'
OUT = ROOT/'data/derived/pulsar-sep-stage-v1'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if WORK.exists() or OUT.exists():
        raise FileExistsError('Preserve staged inputs')
    if shutil.disk_usage(ROOT).free < 101*1024**3:
        raise RuntimeError('Disk floor')
    WORK.mkdir(parents=True)
    OUT.mkdir(parents=True)
    runtime = WORK/'runtime'
    runtime.mkdir()
    source = ROOT/'.tools/pulsar-reconstruction-serial-v1/tempo2/T2runtime'
    metadata = json.loads((ROOT/'data/derived/pulsar-sep-tempo-source-v1/checks-ident-v1.json').read_text())
    for name, record in metadata['members'].items():
        if not name.startswith('T2runtime/'):
            continue
        relative = Path(name).relative_to('T2runtime')
        if relative.parts[0] == 'clock' or str(relative) == 'earth/eopc04_IAU2000.62-now':
            continue
        original = source/relative
        if original.is_symlink() or digest(original) != record['archive_sha256']:
            raise ValueError('Runtime source mismatch')
        target = runtime/relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(original, target)
    (runtime/'clock').mkdir()
    clock_receipt = json.loads((ROOT/'data/derived/pulsar-sep-clock-history-v1/checks.json').read_text())
    for record in clock_receipt['files']:
        original = ROOT/record['path']
        if digest(original) != record['sha256']:
            raise ValueError('Clock changed')
        shutil.copyfile(original, runtime/'clock'/record['name'])
    eop_receipt = json.loads((ROOT/'data/derived/pulsar-sep-eop-v1/checks.json').read_text())
    for name, sha in eop_receipt['hashes'].items():
        if digest(ROOT/name) != sha:
            raise ValueError('EOP qualification changed')
    shutil.copyfile(ROOT/'data/raw/pulsar-sep-eop-v1/eopc04_IAU2000.62-now', runtime/'earth/eopc04_IAU2000.62-now')
    archives = [('data/raw/pulsar-sep-v1/Data.tar.bz2',
                 '7d223daff5b1f8c1a36007ab97f02354dddf48b5838306818370d116119ce161',
                 'Data/0337_20211005-sorted-sun5deg-res25microsec-58631_58780_clipped.tim', 'selected.tim'),
                ('data/raw/pulsar-sep-analysis-v1/Analysis.tar.bz2',
                 '4739767d646d2e8f6d424241a467e35769b949ab1ae44a267b91ed857f24edb7',
                 'Analysis/Synthesis/0337+1715.par-nofit-DE430', '0337+1715.par-nofit-DE430'),
                ('data/raw/pulsar-sep-analysis-v1/Analysis.tar.bz2',
                 '4739767d646d2e8f6d424241a467e35769b949ab1ae44a267b91ed857f24edb7',
                 'Analysis/Synthesis/parfile-PL3GR-max-bestfit', 'model.par')]
    for archive_name, sha, member_name, target in archives:
        archive_path = ROOT/archive_name
        if digest(archive_path) != sha:
            raise ValueError('Data archive changed')
        with tarfile.open(archive_path, 'r|bz2') as archive:
            for member in archive:
                if member.name == member_name:
                    if not member.isfile():
                        raise ValueError('Not a regular input')
                    with (WORK/target).open('xb') as stream:
                        stream.write(archive.extractfile(member).read())
                    break
            else:
                raise ValueError('Missing member: '+member_name)
    rows, _ = parse((WORK/'selected.tim').read_text())
    if len(rows) != 12474 or any(a['mjd']>b['mjd'] for a,b in zip(rows,rows[1:])):
        raise ValueError('Row count/order mismatch')
    result = dict(no_evaluation=True, row_count=len(rows), physical_parameters_changed=False,
                  clock_files=sorted(p.name for p in (runtime/'clock').iterdir()),
                  ordered_identity_sha256=hashlib.sha256(json.dumps([r['identity'] for r in rows]).encode()).hexdigest(),
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in WORK.rglob('*') if p.is_file()},
                  script_sha256=digest(Path(__file__)))
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print('Staged',len(result['hashes']),'files;',len(rows),'ordered rows; no evaluation')


if __name__ == '__main__':
    main()
