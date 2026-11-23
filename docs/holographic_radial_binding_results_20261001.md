# Connected binding results and entropy implications

Date: 2026-10-01. Previous goal turn was progress: a conditional scalar
logarithm and chiral source audit. This batch independently evaluates
the connected radial tree interaction, identifies a discrepancy with
the assumed VMFT input, and completes a selected entropy overlap review.
The full goal remains ACTIVE. No new physics or novelty is established.

## What changed

The [new argument](holographic_radial_binding_argument_20261001.md)
derives the canonical Hamiltonian by solving the circular Einstein
constraints, preserving the scalar symplectic form and boundary-time
normalization. It includes the real scalar's oscillating pair channel
and uses the connected combination E2-2E1+E0, not a product of mean
stress tensors. At h=3/4:

```text
Direct tree connected binding:       -4.5 G + O(G^2)
Previous formal VMFT binding input:  -9.0 G + O(G^2)
```

The radial calculation and a separate agent's derivation agree. Direct
integrals, Fock-space contractions, classical phase averaging, symbolic
constraints and fixed-data nonlinear mass derivatives pass. The agent
also checked the exchange-action factor of 1/2 and the retained scalar
bracket. These checks support the specified four-scalar tree matrix
element; they do not establish a complete microscopic CFT or bulk entropy.

This result changes the next action. Do not promote the old conditional
entropy coefficient into a physical prediction. With the previous
semiclassical one-body shift retained as input, adopting the direct tree
binding changes that illustrative log coefficient from 27/140 to 9/70.
Both multiply G epsilon^2 theta^6 log(theta). The bare-mass and physical-mass
conditions are distinguished explicitly in the argument.

The source itself distinguishes formal vacuum-block data from complete
gravitational exchange; this is a known reason they need not agree.
The explicit comparison and sources are in the argument. No contact
term was fitted to restore the old value. Prior report SHA remains
`03a8fa96697568a8bab31ecdc45563480cde06818eb0a97ff8a02279032b1926`.

## Prior art and review readiness

The [selected precision-test review](holographic_precision_overlap_20261001.md)
separates the earlier FLM-order comparison from the requested next-order
interacting entropy. It does not identify a completed solution to our
target in the inspected sections. This is not an exhaustive novelty audit.
The frozen machine screening register was not silently changed.

The connected-binding discrepancy is now a concrete external-review
question: does the fully specified minimally coupled spin-zero tree
calculation agree with a complete covariant exchange/crossing calculation,
and which assumptions distinguish it from the formal vacuum-block input?
A concise derivation and reproducible checks exist for that question.
No external review, contact or submission has occurred.

## Reproducibility

- [Binding implementation](../scripts/holographic_radial_binding.py) and
  [11 focused tests](../tests/test_holographic_radial_binding.py).
- [Frozen report](../data/derived/holographic-radial-binding-v1/report.json),
  SHA256 `de93699a02874885de9f0a5350bf7999e780abdf1d3450656d21ed09d639f3c4`.
- [Source archiver](../scripts/holographic_binding_sources.py):
  1104.5013v2 and 2404.03252v2, total 3036893 PDF bytes;
  both receipt/hash checks pass and extraction stderr is empty.

```bash
python3 scripts/holographic_binding_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_radial_binding.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

118 holographic + 67 entropy + 10 citation tests pass: 195 total.
Numerical replay is not bitwise verification or certified quadrature.
The exact fixed-data mass diagnostic uses algebraic endpoint quadrature
and checks the slow-tail case h=0.500001. Neither finite diagnostic G
nor trial canonical data represents a selected physical finite-G state.

Both agents closed, all command sessions terminal; no background process
continues. Prior proofs, source receipts and conditional reports remain.

## Next bounded research batch

1. Reproduce the same connected matrix element through a complete
   covariant graviton exchange or boundary four-point calculation. Keep
   double-trace contributions and the specified contact scheme explicit.
2. Audit the closest prior expressions for this spin-zero coefficient.
   A disagreement with a formal truncation is not automatically novel.
3. Fix the one-body renormalization condition for a single matched entropy
   target. Do not mix a semiclassical mass estimate with a different
   interacting endpoint unnoticed.
4. Identify the combined bulk ledger terms contributing to its logarithm
   and compute them without fitting to the boundary value. Continue the
   current-community-open qualification before a novelty claim.

The model/state specification, independent static reproductions and
feasibility decisions are documented. The conditional matching constraints
have agent scrutiny. Complete controlled order-G entropy, its independent
bulk logarithm and the original precise novelty qualification remain
unfinished. Time-dependent extension is still NO-GO until those missing
inputs are handled; the overall research goal is not complete.
