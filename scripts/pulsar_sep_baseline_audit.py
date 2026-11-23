#!/usr/bin/env python3
"""Compare the fixed reconstruction to the released residual product."""
import csv
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import numpy as np

from pulsar_sep_rows import parse, ROOT

OUT = ROOT/'data/derived/pulsar-sep-baseline-v1'


def audit():
    path = OUT/'residuals.tsv'
    with path.open() as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    original, _ = parse((ROOT/'.tools/pulsar-baseline-v1/selected.tim').read_text())
    if len(rows) != len(original) or len(rows) != 12474:
        raise ValueError('Row count')
    max_sat = max(abs(Decimal(r['sat_mjd'])-o['mjd']) for r,o in zip(rows,original))
    if max_sat > Decimal('5e-15') or any(int(r['index'])!=i or float(r['frequency_MHz'])!=float(o['frequency']) for i,(r,o) in enumerate(zip(rows,original))):
        raise ValueError('Order/time/frequency mismatch')
    r = np.array([float(x['residual_us']) for x in rows])
    e = np.array([float(x['error_us']) for x in rows])
    t = np.array([float(x['bat_minus_reference_days']) for x in rows])
    reference = ROOT/'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz'
    with np.load(reference, allow_pickle=False) as saved:
        oldr, olde, oldt = saved['res'], saved['errs'], saved['toas']
    if not all(np.all(np.isfinite(x)) for x in (r,e,t,oldr,olde,oldt)) or np.any(e<=0):
        raise ValueError('Invalid numerical arrays')
    if not np.array_equal(e,olde):
        raise ValueError('Uncertainties changed')
    chi2, oldchi2 = float(np.dot(r/e,r/e)), float(np.dot(oldr/e,oldr/e))
    delta = r-oldr
    phase = float(np.sum(delta/e**2)/np.sum(1/e**2))
    norm = float(np.linalg.norm(delta/e))
    bound = 0.02/(np.sqrt(oldchi2+0.02)+np.sqrt(oldchi2))
    return dict(rows=len(rows), matched_order_time_frequency_errors=True,
                complete_external_identity_proven=False, max_sat_roundtrip_days=str(max_sat),
                chi2=chi2, reference_chi2=oldchi2, chi2_difference=chi2-oldchi2,
                whitened_difference_norm=norm, allowed_norm=float(bound),
                allowed_absolute_chi2_difference=0.02,
                reproduction_pass=abs(chi2-oldchi2)<=0.02 and norm<=bound,
                max_residual_difference_us=float(np.max(abs(delta))),
                weighted_phase_difference_us=phase,
                phase_aligned_difference_norm=float(np.linalg.norm((delta-phase)/e)),
                max_bat_difference_seconds=float(np.max(abs(t-oldt))*86400),
                hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in (path, reference, Path(__file__), OUT/'run.log')})


if __name__ == '__main__':
    result = audit()
    with (OUT/'comparison.json').open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print(json.dumps(result,indent=2))
