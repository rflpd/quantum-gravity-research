#!/usr/bin/env python3
"""Scale audit of recorded pulse counts; not a numerical error certificate."""
import json
from pathlib import Path
import shlex
import numpy as np
from pulsar_sep_stage import ROOT,digest

OUT=ROOT/'data/derived/pulsar-sep-precision-v1'


def audit():
    path=ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv'
    rows=np.genfromtxt(path,names=True,dtype=None,encoding='ascii')
    par=ROOT/'.tools/pulsar-baseline-v1/model.par'
    params={p[0]:p[1:] for line in par.read_text().splitlines() if (p:=shlex.split(line,comments=True))}
    frequency=np.longdouble(params['spinfreq'][0])
    turns=rows['turn'].astype(np.longdouble)
    spacing=np.nextafter(turns,np.longdouble(np.inf))-turns
    time_ns=spacing/frequency*np.longdouble(1e9)
    half_time_us=time_ns/2000
    envelope=float(np.linalg.norm((half_time_us/rows['error_us']).astype(float)))
    fi=np.finfo(np.longdouble)
    weights=np.sum(1/rows['error_us']**2)
    budget=8.029112705927762e-5
    source=ROOT/'.tools/pulsar-nutimo-v1'
    pins=[path,par,source/'Constants.h',source/'Fittriple-compute.cpp',source/'Parameters.cpp',source/'Fittriple-init.cpp',Path(__file__)]
    return dict(longdouble_mantissa_bits=fi.nmant+1,longdouble_epsilon=str(fi.eps),
                max_recorded_turn=int(np.max(rows['turn'])),
                scale_conversion_frequency_hz=str(frequency),
                max_pulse_count_spacing_cycles=str(np.max(spacing)),
                max_one_ulp_time_scale_ns=float(np.max(time_ns)),
                half_ulp_weighted_envelope=envelope,
                envelope_to_frozen_budget_ratio=envelope/budget,
                uniform_per_row_error_matching_budget_ps=float(budget/np.sqrt(weights)*1e6),
                certified_error_bound=False,irreducible_error_floor_established=False,
                interpretation='Pulse-count scale approximation; spin/Doppler evolution and actual phase intermediates not captured. Half-ulp envelope assumes separate rounding at this scale; it is neither actual error nor a lower bound.',
                hashes={str(p.relative_to(ROOT)):digest(p) for p in pins})


if __name__=='__main__':
    result=audit()
    OUT.mkdir()
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
