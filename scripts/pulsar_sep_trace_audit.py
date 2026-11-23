#!/usr/bin/env python3
"""Audit emitted timing rows and routes; preserve unexpected parsed flags."""
from collections import Counter, defaultdict
from decimal import Decimal
import json
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_rows import parse

OUT = ROOT/'data/derived/pulsar-sep-trace-v1'


def audit():
    original,_ = parse((ROOT/'.tools/pulsar-baseline-v1/selected.tim').read_text())
    groups = defaultdict(list)
    for line in (OUT/'trace.tsv').read_text().splitlines():
        p = line.split('\t')
        groups[(int(p[0]),p[1])].append(p)
    results=[]
    for (invocation,call),rows in sorted(groups.items()):
        if len(rows)!=len(original):
            raise ValueError('Count mismatch')
        extra=Counter(); routes=Counter()
        for i,(p,obs) in enumerate(zip(rows,original)):
            ident=obs['identity']
            if int(p[2])!=0 or int(p[3])!=i or p[4]!=ident[0] or p[5]!=ident[4] or abs(Decimal(p[6])-obs['mjd'])>Decimal('5e-15') or float(p[8])!=float(obs['frequency']) or float(p[9])!=float(obs['error_us']):
                raise ValueError('Source identity/order mismatch')
            if p[10:12]!=['1','0']:
                raise ValueError('Clock disabled or observation deleted')
            n=int(p[12]); flags=list(zip(p[13:13+2*n:2],p[14:13+2*n:2]))
            expected=list(zip(ident[5::2],ident[6::2]))
            remaining=flags.copy()
            for flag in expected:
                remaining.remove(flag)
            extra.update(key for key,value in remaining)
            offset=13+2*n; nc=int(p[offset]); tail=p[offset+1:]
            if len(tail)!=2*nc:
                raise ValueError('Malformed corrections')
            if not all(Decimal(v).is_finite() for v in tail[1::2]):
                raise ValueError('Nonfinite correction')
            routes[' -> '.join(tail[::2])]+=1
        results.append(dict(invocation=invocation,call=call,rows=len(rows),
                            original_fields_and_declared_flags_match=True,
                            additional_parsed_flag_counts=dict(extra),routes=dict(routes)))
    with np.load(ROOT/'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz',allow_pickle=False) as saved:
        maximum_spacing=float(np.max(np.spacing(saved['toas']))*86400*1e9)
    return dict(calls=results,residual_bytes_identical=digest(OUT/'residuals.tsv')==digest(ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv'),
                max_saved_time_spacing_ns=maximum_spacing,
                published_original_identity_available=False,
                hashes={str(p.relative_to(ROOT)):digest(p) for p in (OUT/'trace.tsv',OUT/'residuals.tsv')})


if __name__=='__main__':
    result=audit()
    with (OUT/'audit.json').open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print(json.dumps(result,indent=2))
