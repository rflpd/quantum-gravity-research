"""Independent high-precision differential phase replay, with no model fit."""
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_noise_capture import OUT as CAPTURE
from pulsar_sep_nuisance_audit import screen, PROTOCOL

OUT = ROOT/'data/derived/pulsar-sep-noise-replay-v1'
CASES = [f'quadrupole7__{h:g}__{s:+d}' for h in (1., .5) for s in (-1, 1)]


def hexmp(text):
    sign = -1 if text.startswith('-') else 1
    mantissa, exponent = text.lstrip('+-').split('p')
    whole, _, fraction = mantissa.removeprefix('0x').partition('.')
    return mp.mpf(sign*int(whole+fraction,16))*mp.power(2,int(exponent)-4*len(fraction))


def read_capture(name):
    rows = [r.split('\t') for r in (CAPTURE/name/'noise.tsv').read_text().splitlines()]
    if len(rows) != 24957 or rows[0][:2] != ['H','12474'] or rows[0][-1] != '1':
        raise ValueError('Capture format')
    header = list(map(hexmp, rows[0][2:8]))
    q = [hexmp(r[2]) for r in rows[1:9]]
    before = [(hexmp(r[2]), hexmp(r[3])) for r in rows[9:12483]]
    after = [(hexmp(r[2]), int(r[3]), hexmp(r[4]), hexmp(r[5])) for r in rows[12483:]]
    return header, q, before, after


def delta_phase(t, dt, f, f1, dop):
    return (f/dop+f1*t/dop**2)*dt+mp.mpf('0.5')*f1*dt**2/dop**2


def centered_response(times, deltas, weights, header):
    tref, f, f1, dop, dphase, period = header
    # The native phase-zero expression has f1/dop*dop, not f1/dop**2.
    t0, dt0 = times[0]-tref, deltas[0]
    phase0_delta = (f/dop+f1*t0)*dt0+mp.mpf('0.5')*f1*dt0**2
    raw = [(delta_phase(t-tref, dt, f, f1, dop)-phase0_delta)*period for t,dt in zip(times,deltas)]
    mean = mp.fsum(r*w for r,w in zip(raw,weights))
    return [r-mean for r in raw]


def replay(digits):
    with mp.workdps(digits):
        header, q, before, after = read_capture('zero')
        times = [r[0] for r in after]
        weights = [r[2] for r in after]
        amplitude_days = q[1]/mp.power(3,q[7])/(86400*10**6)
        vectors = {}
        for case in CASES:
            h, cq, cb, ca = read_capture(case)
            if h != header or cb != before or any(a[1:] != b[1:] for a,b in zip(ca,after)):
                raise ValueError('Changed state/identity')
            if any(a != b for i,(a,b) in enumerate(zip(q,cq)) if i != 6):
                raise ValueError('Other noise parameter changed')
            shift = cq[6]-q[6]
            actual = [a[0]-b[0] for a,b in zip(ca,after)]
            ideal = [-2*amplitude_days*mp.sin(shift/2)*mp.cos(3*bat*q[0]+q[6]+shift/2) for _,bat in before]
            vectors[case+'__captured'] = centered_response(times,actual,weights,header)
            vectors[case+'__ideal'] = centered_response(times,ideal,weights,header)
        return vectors, str(mp.fsum(weights))


def main():
    if OUT.exists():
        raise FileExistsError('Preserve replay')
    receipt = json.loads((CAPTURE/'checks.json').read_text())
    if receipt['status'] != 'CAPTURED_IDENTICAL':
        raise ValueError('Unqualified capture')
    for name, sha in receipt['outputs'].items():
        if digest(CAPTURE/name) != sha:
            raise ValueError('Capture changed')
    OUT.mkdir()
    result = dict(status='STARTED', fitting=False, full_nuisance_projection=False,
                  previous_qualification_replaced=False, mpmath_version=mp.__version__,
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in (Path(__file__), CAPTURE/'checks.json', PROTOCOL)})
    try:
        low, weight60 = replay(60)
        print('60-digit replay complete', flush=True)
        high, weight90 = replay(90)
        print('90-digit replay complete', flush=True)
        with mp.workdps(90):
            result['max_precision_difference_us'] = str(max(abs(a-b) for k in low for a,b in zip(low[k],high[k])))
        result['weight_sums'] = [weight60, weight90]
        vectors = {k: np.array([float(x) for x in v]) for k,v in high.items()}
        np.savez_compressed(OUT/'responses_us.npz', **vectors)
        zero = np.genfromtxt(CAPTURE/'zero/residuals.tsv', names=True, dtype=np.longdouble)
        errors = zero['error_us']
        comparisons = {}
        for case in CASES:
            native = np.genfromtxt(CAPTURE/case/'residuals.tsv', names=True, dtype=np.longdouble)['residual_us']-zero['residual_us']
            entries = {}
            for branch in ('captured','ideal'):
                difference = vectors[case+'__'+branch]-native
                entries[branch] = dict(max_difference_ns=float(np.max(np.abs(difference))*1000),
                                       whitened_difference_norm=float(np.linalg.norm(difference/errors)))
            difference = vectors[case+'__ideal']-vectors[case+'__captured']
            entries['ideal_minus_captured'] = dict(max_difference_ns=float(np.max(np.abs(difference))*1000),
                                                  whitened_difference_norm=float(np.linalg.norm(difference/errors)))
            comparisons[case] = entries
        protocol = json.loads(PROTOCOL.read_text())
        result['screens'] = {branch:screen(
            [vectors[f'quadrupole7__{h:g}__+1__{branch}'] for h in (1.,.5)],
            [vectors[f'quadrupole7__{h:g}__-1__{branch}'] for h in (1.,.5)],
            np.zeros(len(errors)), errors, [1.,.5], protocol) for branch in ('captured','ideal')}
        result.update(status='REPLAYED_DIAGNOSTIC_ONLY', comparisons=comparisons)
    except Exception as exc:
        result.update(status='FAILED', error=repr(exc))
        raise
    finally:
        result['outputs'] = {p.name:digest(p) for p in OUT.iterdir() if p.is_file()}
        (OUT/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
