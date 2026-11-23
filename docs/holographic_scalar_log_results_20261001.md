# Scalar logarithm results and next gate

Date: 2026-10-01. Previous goal turn: progress, with a fixed-theory
entropy protocol, tested theta^4 target and source-normalization warning.
This batch adds an independently challenged conditional logarithmic
coefficient and resolves the algebra behind a further source mismatch.
Goal ACTIVE; no claim of new physics or full quantum entropy.

## Concrete result

The [derivation and assumptions](holographic_scalar_log_argument_20261001.md)
give the scalar contribution

```text
DeltaS | G theta^6 log(theta)
  = -(gamma - 27/4)/105 * G epsilon^2 theta^6 log(theta).
```

With the formal vacuum-sector binding input gamma=-27/2, this coefficient
is 27/140. Epsilon's square follows from replica one-point products,
not from averaging pure-state entropies. The disputed additive OPE
amplitude does not enter this log. Leading normalization, spectral gap,
physical replica continuation and the endpoint scheme still matter.

The distinction between a chiral residue r and its two-chirality product
has been checked analytically and with 80-digit evaluation. It accounts
for incompatible expansions of the displayed source expressions. We
have not silently selected a complete physical OPE amplitude. In
particular, large-spin universality does not establish the spin-zero
binding input used in the numerical illustration.

This is a conditional boundary consistency target, not independent bulk
entropy reproduction. It sharpens what the bulk calculation must test.

## Independent challenge

Two separate agents checked disjoint issues. One derived the mixture
factor, logarithm, integer replica sum, spectral exclusions and degenerate
scalar alternative. The other derived the chiral residue expansion,
checked the PDF and separately evaluated the gamma expression at other
weights. Both agreed under the explicit assumptions. Their caveats about
spin-zero completion and scalar degeneracy were incorporated. Neither
review constitutes external expert review or formal verification.

## Files and verification

- [Source archiver](../scripts/holographic_ope_sources.py) uses existing
  bounded download and receipt validation, with no dependency changes.
- [Primary PDF](../data/raw/holographic-ope-audit-v1/1811.05710v4.pdf),
  1004496 bytes, SHA256
  `7182d31e753148d6c2de712a027bcead5d5ec88a7c89f8d49a2de27e01814e4c`;
  extraction stderr empty, receipt revalidated.
- [Implementation](../scripts/holographic_scalar_log.py) and
  [nine focused tests](../tests/test_holographic_scalar_log.py) check
  chiral normalization, pole expansion, replica sum, derivatives at two
  steps, amplitude independence, mixture powers and scope flags.
- [Report](../data/derived/holographic-scalar-log-v1/report.json) has
  twelve residue rows and nine single-exchange derivative checks.
  SHA256 `03a8fa96697568a8bab31ecdc45563480cde06818eb0a97ff8a02279032b1926`.

```bash
python3 scripts/holographic_ope_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_scalar_log.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

107 holographic + 67 entropy + 10 citation tests pass: 184 total.
New report replay is numerical, not bitwise; source receipts verify.
These checks test the implementation and conditional algebra, not the
existence of a microscopic dual or the physical completion. Historical
reports are retained. Both agents closed and all command jobs terminal.
No background computation remains.

## Next substantive action

Use a connected two-particle binding observable, E2-2E1 relative to
vacuum, to test gamma in the specified AdS3 Einstein-scalar model.
Fix the contact and boundary prescription before evaluation. Do not use
an occupation-dependent mean geometry as an exact quantum mixture,
and do not equate a formal pole with a physical spin-zero state.

[1104.5013v2](https://arxiv.org/abs/1104.5013v2) is reference 64 of the
area paper. Its abstract presents a Hamiltonian bound-state method and
applications in AdS5. Only the abstract was checked this batch; the
method must be read and adapted, not imported unchanged into AdS3.

[2404.03252v2](https://arxiv.org/abs/2404.03252v2) is already an escalated
record in the local citation screen. Its abstract describes scalar
superposition entropy and FLM comparisons. Full-text overlap review
remains pending. The web search and two abstract checks do not establish
exhaustiveness or novelty; the frozen screening register was not changed.

After testing the binding input, identify which combined bulk ledger
terms can carry the logarithm and reproduce their sum without fitting.
Avoid computing unrelated easy coefficients as a substitute. Full
finite-G entropy and its time-dependent extension remain NO-GO until
the interacting state, geometry, dressing and renormalization are treated
consistently.

## Goal audit

| Requirement | Current evidence |
| --- | --- |
| Specify model, state, boundaries and order | Existing ledger and fixed-theory protocol; physical CFT completion remains an assumption |
| Independently reproduce known static correction | Earlier frequency and ADM derivations, numerical integrals and tests |
| Decide feasibility before time dependence | Explicit restricted GO and full-order/time-extension NO-GO in argument |
| Unfitted same-order constraint | Conditional theta^4 and scalar logarithmic boundary targets; full bulk reproduction missing |
| Independent challenge | Separate agent checks completed; no external review |
| Precise current open question and novelty qualification | Incomplete; selected primary comparisons and screened citations do not establish novelty |
| Reproducible local records | Versioned reports, source receipts, arguments and tests |

Completion is not proved. The goal remains active with the full objective
intact, including the original prior-art and controlled-entropy obligations.
