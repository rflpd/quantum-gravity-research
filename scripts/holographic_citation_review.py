#!/usr/bin/env python3
"""Build a conservative review register without promoting pending screening."""

import argparse
import json
from pathlib import Path

import holographic_citation_audit as audit
import holographic_citation_sources as primary

REVIEWED = {
    '1811.05052': 'Appendix H domain hypotheses; machinery, not automatic remainder transfer',
    '1811.05619': 'Published JHEP11(2023)097 section 2.1; resummed variable and domains',
    '2606.17625': 'Sections 3.2-3.3 and 4; G0 overlap and explicit next-order limitation',
    '2107.07516': 'Sections 1.1 and 5.1-5.3; missing next-order bulk contributions',
}
OUT = audit.DERIVED/'review-register-v2.json'
DOCS = ('holographic_citation_comparison_20261001.md',
        'holographic_technical_review_dossier_20261001.md',
        'holographic_peak_map_diagnostic_20261001.md')
PROOFS = ('quantum_cubic_remainder_protocol_20260930.md',
          'holographic_entropy_continuum_transfer_20260930.md',
          'holographic_continuum_domain_argument_20260930.md',
          'holographic_cutoff_lp_argument_20260930.md',
          'holographic_modular_product_argument_20261001.md',
          'holographic_hessian_argument_20261001.md',
          'holographic_synthesis_argument_20261001.md',
          'holographic_synthesis_order_addendum_20261001.md')


def build():
    snapshot = audit.collect()
    frozen = audit.DERIVED/'citation-index.json'
    if snapshot != json.loads(frozen.read_text()):
        raise AssertionError('Citation index replay mismatch')
    records = {}
    for seed in snapshot['seeds']:
        for row in seed.get('records', []):
            metadata = row['metadata']
            identifier = row['id']
            if identifier not in records:
                arxiv = [entry['value'] for entry in metadata.get('arxiv_eprints', [])]
                checked = [REVIEWED[value] for value in arxiv if value in REVIEWED]
                records[identifier] = dict(
                    id=identifier, arxiv=arxiv,
                    titles=[entry['title'] for entry in metadata.get('titles', [])],
                    abstract_present=bool(metadata.get('abstracts')),
                    source_seeds=[],
                    review_status='selected_primary_sections_checked' if checked else 'screening_pending',
                    checked_sections=checked)
            records[identifier]['source_seeds'].append(seed['seed'])
    files = [frozen, Path(__file__), Path(audit.__file__), Path(primary.__file__)]
    files += [audit.ROOT/'docs'/name for name in DOCS+PROOFS]
    files += [audit.ROOT/'data/derived/holographic-quantum-synthesis-v1/report.json',
              audit.ROOT/'data/derived/holographic-hessian-identification-v1/report.json']
    sources = primary.sources()
    return dict(
        hashes={str(path.relative_to(audit.ROOT)): audit.sha(path) for path in files},
        supersedes='review-register.json',
        correction='Dossier cutoff-proof link used October 1 instead of September 30; corrected and proof files pinned.',
        sources=sources, archived_pdf_bytes=sum(row['bytes'] for row in sources),
        citation_edges=sum(len(row.get('records', [])) for row in snapshot['seeds']),
        unique_database_records=len(records),
        records=sorted(records.values(), key=lambda row: int(row['id'])),
        every_abstract_screened=False, full_text_review_of_every_record=False,
        novelty_established=False, original_open_question_qualified=False,
        recent_source_explicitly_describes_next_order_gap=True,
        later_work_excluded=False, full_finite_G_entropy_certified=False,
        external_review_performed=False,
        limitations=['Selected sections reviewed, not every paper or every formula.',
                     'Unrecorded earlier triage remains pending in this conservative register.',
                     'Database records are not deduplicated works; completeness is indexed-only.',
                     'Integrity checks and numerical replays do not verify continuum proofs.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Review register replay differs')
        print('Review register and source integrity replay EXACT')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({key: result[key] for key in
          ('citation_edges', 'unique_database_records', 'archived_pdf_bytes',
           'every_abstract_screened', 'novelty_established')}, indent=2))
