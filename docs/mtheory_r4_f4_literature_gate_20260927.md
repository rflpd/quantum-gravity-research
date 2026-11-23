# F4-Dependent Higher-Derivative Literature Gate

Before adding `F4`-dependent eight-derivative terms, the local project needs a
specified coefficient basis and its metric variation. The primary literature
currently supports a narrower conclusion:

- Peeters, Vanhove and Westerberg give a supersymmetric completion of the
  eleven-dimensional `R4` sector to second order in fermions:
  <https://arxiv.org/abs/hep-th/0010167>.
- Hyakutake and Ogushi reduce a 132-parameter local-supersymmetry ansatz to two
  pure-curvature `R4` superinvariants and match their bosonic parts to type IIA
  string results. Their stated ansatz is independent of the three-form for
  this calculation, so this supports the pure `R4` sector rather than a
  form-dependent completion:
  <https://arxiv.org/abs/hep-th/0601092>.
- Peeters, Plefka and Stern determine four-point `(DF)^2 R^2` and `(DF)^4`
  sectors, but describe amplitude-invisible combinations and state that terms
  without derivatives on the gauge field, such as `R^3 F^2`, require
  higher-point amplitudes:
  <https://arxiv.org/abs/hep-th/0507178>.
- The named on-shell `R4` representative used by the current shape control is
  documented separately at <https://arxiv.org/abs/1711.11313>.
- Deser and Seminara display ten linearized `R^2 F^2` combinations, but state
  that the curvature and four-form are on their linearized mass shells and
  that the form-graviton covariantization is unresolved:
  <https://arxiv.org/abs/hep-th/0506073>.
- Hyakutake constructs a partial Noether analysis with 30 independent bosonic
  `R^3 F^2` basis terms, but reports that the remaining structure requires
  cancellation involving `DF` and `F^2` sectors:
  <https://arxiv.org/abs/hep-th/0703154>.

## Decision

The project is **not** authorized to fill the incomplete `R^3 F^2` sector with
guessed coefficients or to fit it directly to the Kerr residual. A partial
30-term basis now exists as a concrete extraction target, but its `DF`/`F^2`
completion and metric variation are still required. The current `R4` shape
result remains reproducible and is not a complete 11D bosonic action.

This is a provenance boundary, not a claim that the sector is impossible or
that M-theory is ruled out.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_f4_literature_gate.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_f4_literature_gate.py --verify
```

Build, replay, and an independent JSON check passed.

SHA256:

```text
script 5389b325a52668a6cec663be106e91add2b40d19670daf60a5bbad65633990b5
protocol e3362752452f07a7405138f6d6690e54cd2f8d84891344507ab5197928a0bc3b
report 7d9e9fd727baa4b51dfb527efb11fef314386da325ba8ebf79f0aa799b9a31ad
```
