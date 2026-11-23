#!/usr/bin/env python3
"""Audit a single paired optimization control, not compiler flag selection."""
import json
from pathlib import Path
from pulsar_sep_stage import ROOT,digest
from pulsar_sep_controls import compare

OUT=ROOT/'data/derived/pulsar-sep-o1-control-v1'


def audit():
    old=ROOT/'.tools/pulsar-nutimo-v1'
    new=ROOT/'.tools/pulsar-nutimo-o1-v1'
    oldbuild=json.loads((ROOT/'data/derived/pulsar-sep-nutimo-build-v1/checks.json').read_text())
    newbuild=json.loads((ROOT/'data/derived/pulsar-sep-nutimo-o1-build-v1/checks.json').read_text())
    if newbuild['status']!='BUILT' or oldbuild['source_sha256']!=newbuild['source_sha256'] or oldbuild['driver_sha256']!=newbuild['driver_sha256']:
        raise ValueError('Build/source mismatch')
    files=sorted(p.name for p in old.iterdir() if p.suffix in ('.cpp','.h'))
    if any(digest(old/name)!=digest(new/name) for name in files):
        raise ValueError('Source content differs')
    if len(oldbuild['records'])!=len(newbuild['records']):
        raise ValueError('Build command count')
    for a,b in zip(oldbuild['records'],newbuild['records']):
        expected=['-O1' if arg=='-O2' else arg for arg in a['command']]
        if b['command']!=expected or b['returncode']!=0:
            raise ValueError('Unexpected build change/failure')
    result=compare(OUT/'residuals.tsv')
    result.update(identical_source_files=len(files),only_build_command_change='-O2 to -O1',
                  selected_by_chi2=False,hashes={str(p.relative_to(ROOT)):digest(p) for p in (
                      old/'evaluator',new/'evaluator',OUT/'residuals.tsv',Path(__file__))})
    return result


if __name__=='__main__':
    result=audit()
    with (OUT/'comparison.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
