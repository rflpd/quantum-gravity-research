# Physical-control warning from loop power counting

This is a small arithmetic/source audit, not a new physics result or a bound
on our coupled observable. It changes the next decision priority: after the
current u32 batch, assess physical truncation and distinguishability before
automatically extending numerical grids toward absorption production.

## Source check

For weak, constant magnetic fields, the leading spinor-QED B^4 terms have
coefficients (alpha/pi)/90 and (alpha/pi)^2*4/81 when B^2*(eB/m^2)^2 is
factored out. Thus their ratio is (40/9)*(alpha/pi).
[Dunne et al.2006, Eqs1.5 and4.1](https://arxiv.org/pdf/hep-th/0609065)

The normalization agrees with the independently displayed conventions in
[Dunne/Harris2021v1, Eqs9,10,32 and AppendixVI](https://arxiv.org/pdf/2101.10409):
they extract (alpha/pi)^loop, giving one-loop1/90 and two-loop4/81.
This is a cross-check of published normalizations, not an independent
derivation of the two-loop action. Both sources share an author.

## Local arithmetic

Frozen runner/contract: scripts/allfield_loop_hierarchy.py and
docs/allfield_loop_hierarchy_contract_20260924.md. Read the existing
mode-inventory fixture rather than altering its e=.3,mu1000 benchmark.
Receipt: data/derived/allfield-loop-hierarchy-v1/checks.json (2,251bytes).

| Quantity | Value |
| --- | ---: |
| alpha=e^2/(4*pi) | 0.00716197243914 |
| nominal loop factor epsilon=e^2/(16*pi^2) | 0.000569931657988 |
| nominal gradient parameter delta=mu^-2 | 0.000001 |
| epsilon/delta | 569.931657988 |
| leading weak B^4 two-loop/one-loop ratio | 0.0101321183642 |

The first ratio compares two bookkeeping parameters, not two contributions
to the same computed observable. Delta is tied to reference length L, NOT
the actual curvature invariant at r2. The final ratio concerns only the
leading weak-field constant-field coefficient. It is NOT the full two-loop
correction at chi_h1, an uncertainty on absorption, or a comparison with our
normalized curvature Hessian. No full two-loop numerical action was computed.

Inference: taking mu very large suppresses gradients but does not by itself
suppress higher loops relative to the retained gradient term. Tiny quadrature
differences cannot establish a total-response error budget. Field-dependent
coefficients, background shifts, constraints and observable projection can
alter comparisons; actual dominance has NOT been demonstrated here.

## Provenance correction

The frozen contract/runner/receipt incorrectly label the second source v2.
The inspected PDF header explicitly states v1,25 Jan2021. Preserve those
original files and use the accompanying source-version-erratum.json as the
authoritative metadata correction; it pins the original receipt SHA256.
This correction changes no numerical value. The attempted v2 HTML fetch and
one PDF screenshot failed; equation checks used PDF text and the explicit
normalizations from both papers. No new raw source files were retained.
Tests check rational factors, a missing-factor16 negative control, scaling,
receipt hashes and the explicit erratum. They do not prove physical control.

## Next bounded decision

Reconcile the proposed observable with both expansion parameters. A strict
one-loop coefficient can be a legitimate theoretical target while still
being insufficient to approximate the total measurable response. Determine
whether omitted derivative-free higher loops can be bounded, included, or
separated through a defensible observable at the fixed model parameters.
Account for independent UV coefficients and the hypothetical magnetic source.
Do not silently change species/charge/mass to manufacture a favorable regime.

If there is no controlled, distinguishable target, keep the numerical kernel
benchmark as a verified result and reopen the documented candidate-selection
gate. Do not call it a discovery or claim that a different fundamental theory
has been found. Tail and panel-change checks remain unfinished; this warning
does not close them or overturn the existing physical production NO-GO.
