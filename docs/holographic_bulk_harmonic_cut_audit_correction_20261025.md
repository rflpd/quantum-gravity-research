# Integrity-check correction: fenced mathematics is not a file link

2026-10-25. This is a provenance supplement to the unchanged
[interval-5 results](holographic_bulk_harmonic_constraint_results_20261025.md).
It changes no scientific formula, source, review disposition or numerical
result. The two completed internal reviews remain the evidence for their
stated mathematical scopes, not external peer review.

The first [integrity report](../data/derived/holographic-bulk-harmonic-cut-audit-20261025/report-v1.json)
failed its local-link gate. Its simple regular expression misread the
fenced equation `G0[rho_12](X;s)` as a Markdown file link to `docs/X;s`.
There was no such intended link or missing research file. The original
script, report, six document snapshots and failure are retained. The
other provenance gates passed, including all16 prior closeout hashes
and all11 review-input receipts.

The separately versioned [v2 audit](../scripts/holographic_bulk_harmonic_cut_audit_v2.py)
excludes fenced and inline code before recognizing Markdown links. It
reads the SAME six scientific documents unchanged and this correction
note, preserves a separate snapshot set and records both audit-script
hashes. It does not rerun any scientific calculation. Its
[v2 report](../data/derived/holographic-bulk-harmonic-cut-audit-20261025/report-v2.json)
is the operative integrity receipt. Read-only verification is

```
python3 scripts/holographic_bulk_harmonic_cut_audit_v2.py --verify
```

The earlier results note's v1 reproduction command reproduces the
preserved parser failure; use the v2 command for the corrected check.
This audit correction establishes no physical cut, selected-source
remainder, continuum limit, entropy coefficient or novelty claim.
