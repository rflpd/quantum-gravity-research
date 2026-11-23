"""Read-only midpoint32 acceptance audit, including prerequisite/envelope checks."""
import json

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, write_json
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_midpoint32 import prerequisites, aggregate, REFERENCE as UNION
from holographic_bulk_exterior_angular_cross import SOURCE48, SOURCE64
from holographic_bulk_exterior_angular_union import REFERENCE as CROSS

TARGET = 'data/derived/holographic-bulk-exterior-midpoint32-v1/report.json'
REQUIRED = ('source_integrated', 'source_absolute_node_sum', 'momentum_integrated', 'momentum_absolute_node_sum')


def check_envelope(report, manifest):
    if report.get('input_digest') != digest(manifest) or report.get('sha256') != manifest.get('sha256'):
        raise ValueError('Report/manifest envelope mismatch.')


def check_prerequisites(cross, union):
    if set(cross['gates']) != {'rotated8', 'midpoint16'}:
        raise ValueError('Unexpected component cases.')
    for gates in list(cross['gates'].values())+[union['gates']]:
        if any(gates.get(name) is not True for name in REQUIRED):
            raise ValueError('Component or union source/momentum prerequisite failed.')


def main():
    receipts, records = {}, {}
    for name in (SOURCE48, SOURCE64, CROSS, TARGET):
        r, m, rows = read_verified(name)
        check_envelope(r, m)
        receipts[name] = dict(report_sha256=sha256(ROOT/name), inputs=len(r['sha256']),
                              artifacts=len(r['checkpoint_sha256']), payloads=len(rows))
        records[name] = r, m, rows
    prior, aligned = prerequisites()
    check_prerequisites(records[CROSS][0], prior)
    report, manifest, rows = records[TARGET]
    result = aggregate(rows, manifest['jobs'], aligned)
    if json.loads(json.dumps(result)) != {k: report[k] for k in result}:
        raise ValueError('Computed midpoint32 aggregate fields fail exact replay.')
    hashes = {name: sha256(ROOT/name) for name in (TARGET, UNION,
        'scripts/holographic_bulk_midpoint32_acceptance.py',
        'tests/test_holographic_bulk_midpoint32_acceptance.py',
        'docs/holographic_bulk_exterior_midpoint32_review_20261015.md')}
    out = ROOT/'data/derived/holographic-bulk-midpoint32-acceptance-v1'
    out.mkdir(parents=True, exist_ok=False)
    result = dict(sha256=hashes, verified_receipts=receipts, component_prerequisites=True,
                  envelope_identities=True, aggregate_fields_exact=True, numerical_gates=report['gates'],
                  scope='Acceptance audit, not promotion of numerical failures or full physical completion. '
                        'Envelope checks cover the listed manifests; exact replay covers computed aggregate fields.')
    write_json(out/'report.json', result)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
