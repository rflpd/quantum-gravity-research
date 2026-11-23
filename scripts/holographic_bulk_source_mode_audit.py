#!/usr/bin/env python3
"""Read-only artifact/review audit; does not rerun the scientific campaign."""
import hashlib
import json
from pathlib import Path
import platform
import numpy as np
import scipy

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-bulk-halfcap-initial-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    report = json.loads((OUT/'report.json').read_text())
    input_checks = {p:sha(ROOT/p)==v for p,v in report['inputs'].items()}
    artifact_checks = {p:sha(OUT/p)==v for p,v in report['artifacts'].items()}
    row_checks = []
    for row in report['rows']:
        with np.load(OUT/(row['tag']+'.npz'), allow_pickle=False) as saved:
            components = np.array(row['components_real'])+1j*np.array(row['components_imag'])
            total = np.array(row['total_real'])+1j*np.array(row['total_imag'])
            row_checks.append(dict(tag=row['tag'],
                finite=bool(all(np.all(np.isfinite(saved[k])) for k in saved.files)),
                components_exact=bool(np.array_equal(components,saved['components'])),
                totals_exact=bool(np.array_equal(total,saved['total'])),
                component_sum=bool(np.array_equal(total,components.sum(axis=1))),
                integrand_integral=bool(np.allclose(saved['integrands']@saved['wz'],components,
                                                    rtol=2e-14,atol=1e-15)),
                row_file_exact=json.loads((OUT/(row['tag']+'.json')).read_text())==row,
                row_array_hash=sha(OUT/(row['tag']+'.npz'))==row['arrays_sha256']))
    docs = ['docs/holographic_bulk_source_mode_results_20261025.md',
            'docs/holographic_bulk_halfcap_source_review_20261024.md',
            'docs/holographic_bulk_boundary_mode_modular_review_20261024.md',
            'docs/holographic_bulk_occupied_bank_reduction_20261025.md',
            'docs/holographic_bulk_research_continuity_20261025.md',
            'scripts/holographic_bulk_source_mode_audit.py']
    gates = dict(inputs=all(input_checks.values()), artifacts=all(artifact_checks.values()),
                 rows=len(row_checks)==8 and all(all(v for k,v in r.items() if k!='tag') for r in row_checks),
                 original_all_nine_gates=len(report['gates'])==9 and all(report['gates'].values()) and report['all_pass'],
                 script_snapshot=sha(OUT/'script.py')==sha(ROOT/'scripts/holographic_bulk_halfcap_initial.py'),
                 protocol_snapshot=sha(OUT/'protocol.md')==sha(ROOT/'docs/holographic_bulk_halfcap_initial_protocol_20261025.md'),
                 limitations=all(report[k] is False for k in ('numerical_error_certified',
                     'occupied_bank_boundary_term_computed','selected_modular_residual_computed','full_entropy_computed')),
                 budget=report['seconds']<600 and sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())<1000000000)
    result = dict(gates=gates, all_pass=all(gates.values()), inputs=input_checks,
                  artifacts=artifact_checks, rows=row_checks, report_sha256=sha(OUT/'report.json'),
                  documentary_hashes={p:sha(ROOT/p) for p in docs},
                  environment=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                  scope='Frozen-input, output-array and review-snapshot integrity; no scientific rerun or external review.')
    destination = ROOT/'data/derived/holographic-bulk-source-mode-audit-20261025'
    destination.mkdir(exist_ok=True)
    with (destination/'report-v1.json').open('x') as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    print(json.dumps(dict(all_pass=result['all_pass'],gates=gates,
                         input_hashes=len(input_checks),artifact_hashes=len(artifact_checks))))
    raise SystemExit(0 if result['all_pass'] else 1)


if __name__ == '__main__':
    main()
