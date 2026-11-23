"""Audit the shared trajectory without replacing the original qualification."""
import json
from decimal import localcontext
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT,digest
from pulsar_sep_shared_rotation_run import OUT as SOURCE
from pulsar_sep_nuisance_audit import SOURCE as ORIGINAL
from pulsar_sep_oman_rotation import predict,compare
from pulsar_sep_phase_replay import hexdecimal

OUT=ROOT/'data/derived/pulsar-sep-shared-rotation-audit-v1'


def analyze():
    receipt=json.loads((SOURCE/'checks.json').read_text())
    if receipt['status']!='EVALUATED_UNQUALIFIED':raise ValueError('Incomplete run')
    for name,sha in receipt['outputs'].items():
        if digest(SOURCE/name)!=sha:raise ValueError('Changed output')
    for name,sha in receipt['hashes'].items():
        if digest(ROOT/name)!=sha:raise ValueError('Changed input')
    protocol=json.loads((SOURCE/'protocol.json').read_text())
    log=(SOURCE/'3.log').read_text()
    controls=[line.split() for line in log.splitlines() if line.startswith('SHARED_CONTROL ')]
    complete=[line.split()[1] for line in log.splitlines() if line.startswith('CASE_COMPLETE ')]
    if len(controls)!=5 or [int(r[1]) for r in controls]!=list(range(1,6)) or complete!=[c['name'] for c in protocol['cases']]:
        raise ValueError('Wrong posterior/splice count')
    if any(int(r[2])>protocol['maximum_cache_bytes'] or not np.isfinite(float(r[3])) or float(r[3])>1e-12 for r in controls):
        raise ValueError('Cache/initial-state guard')
    zero=np.genfromtxt(ORIGINAL/'zero/residuals.tsv',names=True,dtype=np.longdouble)
    if digest(SOURCE/'zero/residuals.tsv')!=digest(ORIGINAL/'zero/residuals.tsv'):raise ValueError('Zero changed')
    arrays={}; differences={}
    for case in protocol['cases']:
        name=case['name']
        if digest(SOURCE/name/'native.tsv')!=digest(ORIGINAL/name/'native.tsv'):raise ValueError('Native mapping differs')
        a=np.genfromtxt(SOURCE/name/'residuals.tsv',names=True,dtype=np.longdouble)
        if a.shape!=(12474,) or a.dtype.names!=zero.dtype.names or any(not np.all(np.isfinite(a[k])) for k in a.dtype.names):raise ValueError('Invalid table')
        for field in protocol['identity_fields']:
            if not np.array_equal(a[field],zero[field]):raise ValueError('Identity changed: '+field)
        original=np.genfromtxt(ORIGINAL/name/'residuals.tsv',names=True,dtype=np.longdouble)
        difference=a['residual_us']-original['residual_us']
        differences[name]=dict(max_difference_ns=float(np.max(np.abs(difference))*1000),whitened_norm=float(np.linalg.norm(difference/zero['error_us'])))
        arrays[name]=a['residual_us']
    rows=[r.split('\t') for r in (SOURCE/'zero/native.tsv').read_text().splitlines()]
    with localcontext() as ctx:
        ctx.prec=100
        scale=np.longdouble(str(hexdecimal(next(r[4] for r in rows if r[2]=='oman'))))
    odd,even=predict(arrays['oman__1__+1'],arrays['oman__1__-1'],arrays['zero'],scale)
    observed_odd=(arrays['oman__0.5__+1']-arrays['oman__0.5__-1'])/2
    observed_even=((arrays['oman__0.5__+1']-arrays['zero'])+(arrays['oman__0.5__-1']-arrays['zero']))/2
    metrics={k:compare(p,o,zero['error_us']) for k,p,o in [('odd',odd,observed_odd),('even',even,observed_even)]}
    result=dict(status='LOCAL_ROTATION_SCREEN_PASSED' if all(m['passed'] for m in metrics.values()) else 'FAILED',
                metrics=metrics,independent_integration_differences=differences,
                control_records=controls,original_qualification_replaced=False,new_physical_constraint=False,
                hashes={str(p.relative_to(ROOT)):digest(p) for p in [SOURCE/'checks.json',Path(__file__),ROOT/'scripts/pulsar_sep_oman_rotation.py']})
    return result,dict(predicted_odd_us=odd,predicted_even_us=even,observed_odd_us=observed_odd,observed_even_us=observed_even)


if __name__=='__main__':
    if OUT.exists():raise FileExistsError('Preserve audit')
    result,vectors=analyze()
    OUT.mkdir()
    np.savez_compressed(OUT/'vectors.npz',**{k:np.asarray(v,dtype=np.float64) for k,v in vectors.items()})
    result['outputs']={p.name:digest(p) for p in OUT.iterdir()}
    (OUT/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))
