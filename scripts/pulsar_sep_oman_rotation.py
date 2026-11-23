"""Held-out half-step prediction from fixed full-step rotation responses."""
import json
from decimal import localcontext
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT,digest
from pulsar_sep_nuisance_audit import SOURCE
from pulsar_sep_phase_replay import hexdecimal

OUT=ROOT/'data/derived/pulsar-sep-oman-rotation-v1'
PROTOCOL=ROOT/'docs/pulsar_sep_oman_rotation_protocol_20260925.md'


def predict(plus,minus,zero,scale):
    odd=(plus-minus)/2
    even=((plus-zero)+(minus-zero))/2
    return odd*np.sin(scale/2)/np.sin(scale), even*(np.sin(scale/4)/np.sin(scale/2))**2


def compare(predicted,observed,errors):
    norm=float(np.linalg.norm(observed/errors))
    difference=predicted-observed
    relative=float(np.linalg.norm(difference/errors))/norm if norm else None
    return dict(relative_whitened_mismatch=relative,observed_whitened_norm=norm,
                max_difference_ns=float(np.max(np.abs(difference))*1000),
                passed=bool(relative is not None and relative<=.01))


def analyze():
    receipt=json.loads((SOURCE/'checks.json').read_text())
    cases=['zero']+[f'oman__{h:g}__{s:+d}' for h in (1.,.5) for s in (-1,1)]
    paths=[SOURCE/c/'residuals.tsv' for c in cases]+[SOURCE/'zero/native.tsv']
    for path in paths:
        if digest(path)!=receipt['outputs'][str(path.relative_to(SOURCE))]:
            raise ValueError('Frozen output changed')
    arrays={c:np.genfromtxt(SOURCE/c/'residuals.tsv',names=True,dtype=np.longdouble) for c in cases}
    zero=arrays['zero']
    if zero.shape!=(12474,) or np.any(zero['error_us']<=0):
        raise ValueError('Invalid baseline')
    for a in arrays.values():
        if a.shape!=zero.shape or a.dtype.names!=zero.dtype.names or any(not np.all(np.isfinite(a[k])) for k in a.dtype.names):
            raise ValueError('Invalid data')
        for key in zero.dtype.names:
            if key!='residual_us' and not np.array_equal(a[key],zero[key]):
                raise ValueError('Identity changed: '+key)
    native=[r.split('\t') for r in (SOURCE/'zero/native.tsv').read_text().splitlines()]
    with localcontext() as ctx:
        ctx.prec=100
        scale=np.longdouble(str(hexdecimal(next(r[4] for r in native if r[2]=='oman'))))
    r={c:a['residual_us'] for c,a in arrays.items()}
    odd,even=predict(r['oman__1__+1'],r['oman__1__-1'],r['zero'],scale)
    observed_odd=(r['oman__0.5__+1']-r['oman__0.5__-1'])/2
    observed_even=((r['oman__0.5__+1']-r['zero'])+(r['oman__0.5__-1']-r['zero']))/2
    metrics={'odd':compare(odd,observed_odd,zero['error_us']), 'even':compare(even,observed_even,zero['error_us'])}
    vectors=dict(predicted_odd_us=odd,predicted_even_us=even,observed_odd_us=observed_odd,observed_even_us=observed_even)
    for sign in (-1,1):
        predicted=r['zero']+sign*odd+even
        actual=r[f'oman__0.5__{sign:+d}']
        vectors[f'predicted_{sign:+d}_us']=predicted
        metrics[f'half_step_{sign:+d}']=compare(predicted-r['zero'],actual-r['zero'],zero['error_us'])
    result=dict(status='LOCAL_ROTATION_SCREEN_PASSED' if metrics['odd']['passed'] and metrics['even']['passed'] else 'FAILED',
                scale_radians=float(scale),metrics=metrics,full_nuisance_qualification=False,
                historical_reproduction_still_failed=True,
                hashes={str(p.relative_to(ROOT)):digest(p) for p in paths+[SOURCE/'checks.json',Path(__file__),PROTOCOL]})
    return result,vectors


if __name__=='__main__':
    if OUT.exists():
        raise FileExistsError('Preserve diagnostic')
    result,vectors=analyze()
    OUT.mkdir()
    (OUT/'protocol.md').write_bytes(PROTOCOL.read_bytes())
    np.savez_compressed(OUT/'vectors.npz',**{k:np.asarray(v,dtype=np.float64) for k,v in vectors.items()})
    result['outputs']={p.name:digest(p) for p in OUT.iterdir()}
    (OUT/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result['metrics'],indent=2))
    print(result['status'])
