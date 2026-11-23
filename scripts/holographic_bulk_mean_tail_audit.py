#!/usr/bin/env python3
"""Read-only evidence audit for the October 24 tail/L-L batch; exclusive output."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    # Refuse overwriting a previous audit even if a subsequent check fails.
    with output.open('x') as writer:
        cache = {}
        records = []

        def digest(path):
            path = path.resolve()
            if path not in cache:
                h = hashlib.sha256()
                with path.open('rb') as reader:
                    for block in iter(lambda: reader.read(1024 * 1024), b''):
                        h.update(block)
                cache[path] = h.hexdigest()
            return cache[path]

        def verify(path, expected, origin):
            actual = digest(path)
            records.append(dict(path=str(path.relative_to(root)), origin=origin,
                                expected=expected, actual=actual, matches=actual == expected))

        base = root / 'data/derived'
        numerical = [
            'holographic-bulk-mean-tail-feasibility-v1/report.json',
            'holographic-bulk-mean-tail-feasibility-v2/report.json',
            'holographic-bulk-mean-tail-sharpened-v1/report.json',
            'holographic-bulk-nonperiodic-exterior-v1/report.json',
        ]
        dispositions = []
        for name in numerical:
            path = base / name
            report = json.loads(path.read_text())
            failed = [k for k, v in report['gates'].items() if not v]
            expected = ['Fourier_norm_replay'] if 'feasibility-v1/' in name else []
            dispositions.append(dict(report=name, gates=report['gates'], all_pass=report['all_pass'],
                                     expected_failed=expected, matches_expected=failed == expected))
            for p, sha in report['inputs'].items():
                verify(root / p, sha, name + ':inputs')
            for p, sha in report.get('artifacts', {}).items():
                verify(path.parent / p, sha, name + ':artifacts')

        ll = base / 'holographic-bulk-LL-branch-separated-20261024-f21c'
        ll_reports = []
        for name in ['report-v1.json', 'replay-v1.json', 'replay-parent-01.json']:
            report = json.loads((ll / name).read_text())
            ll_reports.append(report)
            dispositions.append(dict(report=str((ll / name).relative_to(base)),
                                     gates=report['checks'], expected_failed=[],
                                     matches_expected=all(report['checks'].values())))
            verify(root / 'scripts/holographic_bulk_LL_branch_check.py', report['script_sha256'], name)
            verify(ll / report['preservation']['snapshot'], report['script_sha256'], name)
            for p, sha in report['input_sha256'].items():
                verify(root / p, sha, name + ':current_input')
                verify(ll / report['preservation']['inputs'] / p, sha, name + ':archived_input')
        preservation = json.loads((ll / 'preservation-verification.json').read_text())
        for p, sha in preservation['sha256'].items():
            verify(root / p, sha, 'LL preservation receipt')
        verify(root / 'docs/holographic_bulk_LL_branch_result_20261024.md',
               'a7e54e1ed9be2f1d33264b57d2e3d1bfee43087de19d18eca497f19938bdc581',
               'wording correction frozen original')
        strip = lambda report: {k: v for k, v in report.items() if k != 'preservation'}
        replay_equal = all(strip(r) == strip(ll_reports[0]) for r in ll_reports[1:])

        folders = [base / n.split('/')[0] for n in numerical] + [ll]
        artifacts = []
        for folder in folders:
            for path in sorted(folder.rglob('*')):
                if path.is_file():
                    artifacts.append(dict(path=str(path.relative_to(root)), size_bytes=path.stat().st_size,
                                          sha256=digest(path)))
        docs = [root / 'docs' / n for n in [
            'holographic_bulk_mean_tail_review_20261024.md',
            'holographic_bulk_mean_monopole_next_20261024.md',
            'holographic_bulk_LL_branch_result_20261024.md']]
        frozen_docs = {str(p.relative_to(root)): digest(p) for p in docs}
        checks = dict(recorded_hashes_match=all(r['matches'] for r in records),
                      dispositions_match=all(r['matches_expected'] for r in dispositions),
                      LL_replays_match_except_preservation_names=replay_equal,
                      LL_wording_correction_present=(ll / 'derivation-wording-correction-v2.md').is_file())
        result = dict(timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      scope='Artifact integrity and expected gate dispositions only; no new physics validation.',
                      checks=checks, all_audit_checks_pass=all(checks.values()),
                      intentionally_failed_run_preserved=numerical[0],
                      dispositions=dispositions, hash_records=records,
                      hash_record_count=len(records), unique_files_hashed=len(cache),
                      artifacts=artifacts, artifact_count=len(artifacts),
                      artifact_bytes=sum(a['size_bytes'] for a in artifacts),
                      frozen_docs_sha256=frozen_docs,
                      audit_script_sha256=digest(Path(__file__)))
        json.dump(result, writer, indent=2)
        writer.write('\n')
    print(json.dumps({k: result[k] for k in ['all_audit_checks_pass', 'hash_record_count',
                                            'unique_files_hashed', 'artifact_count', 'artifact_bytes']}))
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == '__main__':
    main()
