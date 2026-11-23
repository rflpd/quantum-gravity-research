#!/usr/bin/env python3
"""Partial historical EOP sensitivity; never label hybrid data an author runtime."""
from decimal import Decimal
import json
from pathlib import Path
import shutil
from pulsar_sep_stage import ROOT,WORK,digest
from pulsar_sep_eop import audit as eop_audit
from pulsar_sep_controls import compare
import pulsar_sep_baseline_run as runner

OUT=ROOT/'data/derived/pulsar-sep-eop-control-v1'


def hybrid(current,old):
    oldrows={}
    for line in old.splitlines():
        p=line.split()
        if len(p)==16 and p[0].isdigit() and int(p[0])>1966:
            oldrows[Decimal(p[3])]=p
    result=[];changed=[]
    for line in current.splitlines(keepends=True):
        p=line.split()
        if len(p)==16 and p[0].isdigit() and Decimal(p[3]) in oldrows:
            previous=oldrows[Decimal(p[3])]
            if p[:4]!=previous[:4]:
                raise ValueError('Calendar mismatch')
            if list(map(Decimal,p[4:7]))!=list(map(Decimal,previous[4:7])):
                changed.append(p[3]);p[4:7]=previous[4:7]
                line=' '.join(p)+'\n'
        result.append(line)
    return ''.join(result),changed


def main():
    if OUT.exists():
        raise FileExistsError('Preserve control')
    if shutil.disk_usage(ROOT).free<101*1024**3:
        raise RuntimeError('Disk reserve')
    stage=json.loads((ROOT/'data/derived/pulsar-sep-stage-v1/checks.json').read_text())
    for path,sha in stage['hashes'].items():
        if digest(ROOT/path)!=sha:
            raise ValueError('Input changed')
    old=ROOT/'.tools/pulsar-reconstruction-v1/tempo2/T2runtime/earth/eopc04_IAU2000.62-now'
    eop_receipt=json.loads((ROOT/'data/derived/pulsar-sep-eop-v1/checks.json').read_text())
    if digest(old)!=eop_receipt['hashes'][str(old.relative_to(ROOT))]:
        raise ValueError('Old table changed')
    OUT.mkdir()
    target=OUT/'workspace'
    shutil.copytree(WORK,target)
    table=target/'runtime/earth/eopc04_IAU2000.62-now'
    text,changed=hybrid(table.read_text(),old.read_text())
    table.write_text(text)
    coverage=eop_audit(text.encode('ascii'),old.read_bytes())
    differences=[]
    for path,sha in stage['hashes'].items():
        relative=(ROOT/path).relative_to(WORK)
        if digest(target/relative)!=sha:
            differences.append(str(relative))
    if differences!=['runtime/earth/eopc04_IAU2000.62-now']:
        raise ValueError('Unexpected input changes')
    record=dict(purpose='Partial historical EOP sensitivity, synthetic hybrid, NOT authenticated author input',
                changed_nodes=len(changed),changed_node_mjds=changed,input_differences=differences,
                all_rows_bracketed=coverage['all_observations_bracketed'],
                hybrid_sha256=digest(table),old_sha256=digest(old),script_sha256=digest(Path(__file__)))
    with (OUT/'scope.json').open('x') as stream:
        json.dump(record,stream,indent=2);stream.write('\n')
    runner.WORK=target;runner.OUT=OUT/'execution'
    runner.main()
    result=compare(OUT/'execution/residuals.tsv')
    with (OUT/'comparison.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
