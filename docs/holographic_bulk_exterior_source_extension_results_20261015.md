# Higher exterior source resolution and crossed-control decision

## Progress and scope

Previous goal turn made concrete progress: source16/24 failed on the fixed
coarse geometry while Fourier-order checks passed. This turn extends the
actual integrated response to source32/48 and adds cancellation-aware and
pointwise diagnostics, an independent review, and stricter geometry audits.
It also continues to source64 without changing prior frozen reports.

The full objective remains ACTIVE. Fixed distance3, radial4, polar4, azimuth8
at two observers is not the whole exterior. Passing a source pair here would
not finish the metric, state mapping, modular volume/surface, matter, shape,
counterterm or entropy requirements. Replica coefficients remain unfitted.

## Source32/48 results

Runner/protocol/tests share `holographic_bulk_exterior_source_extension`.
Session98404 terminal exit1, parentPID2040564;128 jobs,32 workers, Fourier24
and32 for every ring. All84 input hashes,129 artifact hashes and128 payload
digests/manifest identities verified. Full report reaggregation exact.
Report `data/derived/holographic-bulk-exterior-source-extension-v1/report.json`.
SHA256 `af81b8d2acb9d572dbd96e66cc4e01f1245e44206c9826dfc4f112266879a90c`.

| Pair | Observer | Integrated relative / absolute change | Sum of absolute node changes / fine total norm |
| --- | --- | --- | ---: |
| 24->32 | (.8,.3,.4) | .02269008051 / .000259378674 | .06047540793 |
| 24->32 | (1,0,0) | .01708095391 / .000152528287 | .06741606540 |
| 32->48 | (.8,.3,.4) | .004620312889 / .000052921934 | .01006913995 |
| 32->48 | (1,0,0) | .003111454359 / .000027815016 | .01055462339 |

Both source gates fail threshold1e-3. The cancellation-aware numerator is
sum_i ||term_lo_i-term_hi_i||, NOT a sum of separately normalized errors.
Its final absolute values are .0001153338244 and .0000943536324. It prevents
inter-node cancellation from hiding sampled differences, but is not a
rigorous continuum error bound or a check of unsampled spatial regions.

Pointwise source32->48 maximum relative differences:
stress .4370586685/.2946581741, scalar-square .01486289551/.006780603508,
contracted terms .8169875198/.3352850660. Large relative values can occur at
weak nodes; all absolute values are retained in the report. Largest absolute
contracted change is node226 in each observer's own grid. Pointwise values
are diagnostics, not silently added or waived acceptance gates.

Fourier24->32 maxima: integrated2.5390319231e-10; absolute-node ratio
5.4822025736e-10. Both pass. Masses: source32=.06356570350243979,
source48=.06356570836879079. Original weights and Q36 are unchanged.

## Source48/64 continuation: sampled integrated gates pass

Runner/protocol/tests share `holographic_bulk_exterior_source_continue`.
Session83636 terminal exit0, parentPID2042935 absent;64 jobs,32workers,
Fourier24/32 at each ring. New runner accepts higher source/reference/output
arguments for future immutable continuations. No source normalization changed.
Report `data/derived/holographic-bulk-exterior-source64-v1/report.json`, SHA256
`35c252d0001818606f3412e7547dae2b76a93e2b1a9d32d3c69a94ff8204ebd4`.
88 input hashes,65 artifact hashes,64 payload digests/manifest identities
verified. Full aggregate exactly reproduced from saved checkpoints; strict
geometry audit passed again after completion. All owned sessions terminal.

| Observer | Integrated relative / absolute change | Sum of absolute node changes | Absolute-node sum / fine total norm |
| --- | --- | ---: | ---: |
| (.8,.3,.4) | .000268737523 / .000003078023 | .000004772985 | .000416722135 |
| (1,0,0) | .000092204562 / .000000824226 | .000003969628 | .000444074714 |

Both source gates pass1e-3 on these nodes. Fourier24->32 maxima are
2.5363501317e-10 integrated and5.4764508296e-10 absolute-node ratio, also pass.
Source64 mass=.06356570838083163; source48=.06356570836879079.

Do not convert this into uniform pointwise source convergence. Maximum
pointwise relative source48->64 stress changes are .02633061453/.01423025062;
contracted terms .04207941079/.01546888130; square .0004608184202/
.0003114524435. Absolute pointwise values and node identities are retained.
Largest absolute contracted source change remains node226 in each grid.
The integrated gates concern weighted sampled contributions, not a uniform
field error, an independently bounded continuum error or unresolved spatial
quadrature. They support proceeding to the crossed spatial test below.

This turn completed192 new ring jobs in total. The failed source32/48 report
remains immutable and is not retroactively relabelled. No full metric, modular
observable, entropy, novelty, empirical or unification conclusion follows.

Read-only full replay of this continuation:

```python
import json
from holographic_bulk_exterior_fourier_response_replay import read_verified
from holographic_bulk_exterior_source_continue import aggregate, REFERENCE
from holographic_bulk_exterior_geometry_audit import validate_transition
r, m, rows = read_verified('data/derived/holographic-bulk-exterior-source64-v1/report.json')
old, om, old_rows = read_verified(REFERENCE)
old_rows = [x for x in old_rows if x['job']['source'] == 48]
old_jobs = [x['job'] for x in old_rows]
validate_transition(old_jobs, m['jobs'])
a = aggregate(rows, m['jobs'], old_rows, old_jobs)
assert json.loads(json.dumps(a)) == {k: r[k] for k in a}
```

Use `PYTHONPATH=scripts`; receipt readers do not launch numerical jobs.

## Independent review and audit response

Sartre the 2nd completed the static review and is closed. Review:
`docs/holographic_bulk_exterior_source_extension_review_20261015.md`, SHA256
`f8f8255aebe6009345252d7fa289d8128940410b619a5bf13b6378f7c732afc1`.
It independently checked input closure, receipts, geometry identity and
ordinary-arithmetic subsets, not every full aggregate. Parent supplies full
replay. Agent review is not external peer review.

No blocking defect was found in current same-node assembly. The review
identified semantic validation gaps for future generic reuse: malformed node
or volume shapes accepted by broadcasting, unverified ring depth, unexpected
observer groups, and silently overlapping old/new source groups. Current
manifests satisfy those conditions; none of the frozen scripts was edited.

Added a separate audit:
`scripts/holographic_bulk_exterior_geometry_audit.py`, SHA256
`2f128b213b26c457d7e042c572f48695d696d794be66b0d9785cf960a15e3e8b`.
Tests `tests/test_holographic_bulk_exterior_geometry_audit.py`, SHA256
`b71fed8a2ac469ccf65670a08b17d3c8fc16f27be0d2068b76dbaa0d9e8b4ef9`.
Strict geometry checks passed all320 jobs across source16/24,32/48,64
manifests: exact shapes, ring depth/exterior support, source/observer sets,
complete unique coverage, and disjoint source transitions. This supplementary
audit does not retroactively make the frozen runners reject malformed jobs;
future runners must call it explicitly before production.

Supplement tests exercise source and momentum acceptance wiring with cancelling
node changes, zero total norms, multi-chunk coverage, wrong geometry/depth and
overlapping source groups. Grouped suite:57 focused tests pass in31.49s.
This is not the full historical suite and not scientific convergence evidence.

Startup environment metadata is in both new production manifests. It records
versions, NumPy build metadata and declared single-thread settings, not loaded
worker thread counts or a complete binary environment lock. Prior report
receipts/totals were replayed; the separate earlier Fourier replay remains
part of the dependency evidence.

## Next physical control

Source refinement on a fixed spatial rule measures H(n_high,g0)-H(n_low,g0).
It does not measure how spatial quadrature error changes with source order.
Even tiny source differences can coexist with a shared spatial bias.

Next use source48/64 on identical spatial rules at both observers, reusing the
completed coarse entries. First compare an azimuthal offset pi/8 at azimuth8
and an increased azimuth count, retaining radial/polar settings. A rotation
alone can share aliases, so do both. Then independently refine radial and
polar orders, followed by a combined grid. Use explicit fixed radial panels
and disjoint shells for domain extensions; do not remap interior quadrature
and interpret the difference as a measured tail.

For every crossed pair, report the mixed difference

    [H(n_high,g_fine)-H(n_low,g_fine)]
      - [H(n_high,g_coarse)-H(n_low,g_coarse)].

Keep cancellation-aware same-node source tests on each grid. Do not subtract
unrelated node indices across nonnested spatial rules. Localize spatial
changes by common disjoint shell/sector integrals. Independently vary source
s/phi resolution if needed, rather than assuming the linked(n,2n) source
sequence reveals which coordinate limits accuracy.

New near-collar and large-separation nodes require evaluator qualification:
k/q cutoff changes, panel subdivision, cap/radial controls at fixed Q36 and
selected refined direct-image comparisons. Then domain extension and a tail
bound for the same target, with finite-evaluator/source errors accounted for.
No full-space inference from distance3 agreement. Preserve the complete
acceptance sequence in `holographic_bulk_completion_acceptance_20261015.md`.
