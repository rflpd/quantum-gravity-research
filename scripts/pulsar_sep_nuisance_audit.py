"""Audit the frozen nuisance batch without tuning steps or dropping columns."""
import json
from pathlib import Path
from decimal import Decimal, localcontext
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_fixed_response import BASE
from pulsar_sep_phase_replay import hexdecimal

SOURCE = ROOT / 'data/derived/pulsar-sep-nuisance-v1'
PROTOCOL = ROOT / 'data/derived/pulsar-sep-nuisance-protocol-v1/protocol.json'
OUT = ROOT / 'data/derived/pulsar-sep-nuisance-audit-v1'


def screen(plus, minus, zero, errors, steps, protocol):
    derivatives, metrics = [], []
    for p, m, h in zip(plus, minus, steps):
        odd = (p-m)/2/errors
        even = ((p-zero)+(m-zero))/2/errors
        norm = float(np.linalg.norm(odd))
        derivatives.append(odd/h)
        metrics.append(dict(step=h, odd_whitened_norm=norm,
                            even_to_odd=float(np.linalg.norm(even))/norm if norm else None))
    denominator = float(np.linalg.norm(derivatives[1]))
    agreement = float(np.linalg.norm(derivatives[0]-derivatives[1]))/denominator if denominator else None
    passed = (agreement is not None and agreement <= protocol['derivative_agreement_max_relative_norm']
              and all(m['even_to_odd'] is not None and m['even_to_odd'] <= protocol['even_to_odd_max_norm_ratio'] for m in metrics)
              and metrics[1]['odd_whitened_norm'] >= protocol['small_step_odd_minimum_whitened_norm'])
    return dict(qualified=bool(passed), derivative_relative_disagreement=agreement, steps=metrics)


def native_rows(path):
    return [line.split('\t') for line in path.read_text().splitlines()]


def audit():
    protocol = json.loads(PROTOCOL.read_text())
    receipt = json.loads((SOURCE / 'checks.json').read_text())
    if receipt['status'] != 'EVALUATED_UNQUALIFIED' or receipt['protocol_sha256'] != digest(PROTOCOL):
        raise ValueError('Wrong batch/protocol')
    for name, sha in receipt['outputs'].items():
        if digest(SOURCE / name) != sha:
            raise ValueError('Changed output: '+name)
    for name, sha in receipt['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Changed input: '+name)
    expected = {('zero', '-', 0)} | {(f'{p["name"]}__{h:g}__{s:+d}', p['name'], h*s)
        for p in protocol['parameters'] for h in protocol['relative_steps'] for s in protocol['signs']}
    records = receipt['records']
    if len(records) != 109 or {(r['name'], r['parameter'], r['step']) for r in records} != expected or any(r['returncode'] != 0 for r in records):
        raise ValueError('Missing/duplicate/failed cases')
    if digest(SOURCE / 'zero/residuals.tsv') != digest(BASE):
        raise ValueError('Zero changed')
    native = native_rows(SOURCE / 'zero/native.tsv')
    if len(native) != 27 or {r[2] for r in native} != {p['name'] for p in protocol['parameters']} or any(r[3] != r[5] for r in native):
        raise ValueError('Native zero map')
    zero = np.genfromtxt(SOURCE / 'zero/residuals.tsv', names=True, dtype=np.longdouble)
    if zero.shape != (12474,) or np.any(zero['error_us'] <= 0):
        raise ValueError('Baseline size/errors')
    arrays, bats = {}, {}
    for record in records:
        name = record['name']
        rows = native_rows(SOURCE / name / 'native.tsv')
        if len(rows) != 27:
            raise ValueError('Native cardinality')
        with localcontext() as ctx:
            ctx.prec = 100
            for a, b in zip(rows, native):
                if a[:5] != b[:5]:
                    raise ValueError('Native map/baseline/scale changed')
                before, scale, after = map(hexdecimal, (a[3], a[4], a[5]))
                if a[2] != record['parameter']:
                    if before != after:
                        raise ValueError('Unselected native field changed')
                else:
                    target = before+scale*Decimal(str(record['step']))
                    # One long-double relative ulp is a conservative rounding guard.
                    if abs(after-target) > max(abs(target), abs(before))*Decimal(2)**-63:
                        raise ValueError('Incorrect native shift')
        a = np.genfromtxt(SOURCE / name / 'residuals.tsv', names=True, dtype=np.longdouble)
        if a.dtype.names != zero.dtype.names or a.shape != zero.shape or any(not np.all(np.isfinite(a[k])) for k in a.dtype.names):
            raise ValueError('Invalid table')
        for key in protocol['identity_guards']:
            if not np.array_equal(a[key], zero[key]):
                raise ValueError('Identity changed: '+key)
        arrays[name] = a['residual_us']
        bats[name] = float(np.max(np.abs(a['bat_minus_reference_days']-zero['bat_minus_reference_days']))*86400*1e9)
    columns = {}
    for p in protocol['parameters']:
        name = p['name']
        plus = [arrays[f'{name}__{h:g}__+1'] for h in protocol['relative_steps']]
        minus = [arrays[f'{name}__{h:g}__-1'] for h in protocol['relative_steps']]
        columns[name] = screen(plus, minus, zero['residual_us'], zero['error_us'], protocol['relative_steps'], protocol)
    failed = [n for n, c in columns.items() if not c['qualified']]
    return dict(status='UNQUALIFIED' if failed else 'SCREENING_PASSED', cases=109,
                columns=columns, failed_columns=failed, max_bat_change_ns_by_case=bats,
                projection_performed=False, historical_reproduction_still_failed=True,
                new_physical_constraint=False, protocol_sha256=digest(PROTOCOL),
                receipt_sha256=digest(SOURCE / 'checks.json'), audit_sha256=digest(Path(__file__)))


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Preserve audit')
    result = audit()
    OUT.mkdir()
    (OUT / 'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'cases', 'failed_columns')}, indent=2))
