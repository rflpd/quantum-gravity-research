# Nonlinear entropy and novelty gate

September 30, 2026. Next bounded batch under the unchanged
[quantum extension goal](holographic_quantum_extension_goal_20260930.md).
The [time-dependent benchmark](holographic_quench_results_20260930.md) is
complete. Do not rerun larger linear grids as a substitute for this step.

## Prior-art comparison

All five sources below have versioned PDFs and receipts in
`data/raw/holographic-quantum-quench-v1/`, and corresponding searchable text
in `data/derived/holographic-quantum-quench-v1/`. This is a scoped literature
check, not an exhaustive novelty certification.

- [1611.03163v1](https://arxiv.org/abs/1611.03163v1), printed Eq21:
  leading small-region excited-state mutual information is already given
  by the square of a connected correlator with its gamma-function factor.
  REJECT leading two-region response as a claimed new result.
- [2004.15010v3](https://arxiv.org/abs/2004.15010v3), Eqs3.6-3.12,
  4.8, 4.17-4.20 and 4.56-4.70: the state, metric and linear modular
  identity reproduced here are known. Eqs2.64 and 4.79 give the LEADING
  small-region nonlinear entropy correction. The text explicitly warns
  against treating that term as the full finite-radius answer.
- [2404.03252v2](https://arxiv.org/abs/2404.03252v2): scalar primary,
  selected descendants and superpositions with geometric and entropy
  contributions are already studied. Check detailed descendant terms
  before declaring a new finite-interval coefficient.
- [2409.01406v2](https://arxiv.org/abs/2409.01406v2): resummation of the
  vacuum two-copy mutual-information sector is not automatically the full
  answer for this excited density matrix or for all replica sectors.
- [2604.19860v1](https://arxiv.org/abs/2604.19860v1): vacuum two-copy
  modular-flow work with spin and boosted regions. Do not import it as
  an arbitrary excited-state formula without deriving the state dependence.

Additional mandatory primary reference for the next batch:
[1805.08782v3](https://arxiv.org/abs/1805.08782v3), the one-particle
bulk Hilbert-space and global/Rindler calculation. Its HTML was consulted;
its versioned PDF is NOT in the five-source batch. Archive separately before
using it in a pinned new numerical protocol. Preserve all existing hashes.

## Exact question and sequence

For the SAME real scalar, standard quantization, state, vacuum subtraction
and interval as the quench protocol, compute bulk relative entropy beyond
the linear entropy first law. At order G^0 the target relation is

```text
Delta S_bulk = Delta<K_bulk> - D(rho_bulk || rho_bulk,vac).
```

For Delta=3/2 the known leading D is

```text
D_leading = (16/35) * (2 alpha R / sqrt(P))^6,
P = (alpha^2+xc^2-t^2)^2 + 4 alpha^2 t^2.
```

This coefficient follows from 2004.15010v3 Eq4.79 and must be independently
reproduced before progressing. A candidate extension is the first subleading
R^8 term for an off-center, time-dependent interval. Novelty is UNQUALIFIED;
an R^8 term derived by merely expanding the source's leading formula does
not account for omitted descendants and is not an adequate derivation.

1. Archive and read the global/Rindler source and locate all relevant
   descendant and finite-interval results, including subsequent primary
   work. Record equation-level overlap, not only paper titles.
2. Independently reproduce the known nonlinear leading coefficient using
   the bulk reduced-state or spectral integral, including all normalization
   factors. Compare with boundary replica arithmetic. Freeze tolerances
   and wrong-factor controls before evaluation.
3. Determine which replica sectors and reduced-state orders contribute
   through R^8. Derive a candidate coefficient symbolically, with general
   alpha,t,xc and explicit small-R validity conditions. No coefficient fits.
4. Make a written feasibility decision for an independent bulk challenge.
   A non-Gaussian one-particle reduced state cannot be replaced with a
   Gaussian state sharing its covariance. Matching two rewrites of the
   same boundary expression is not an independent bulk test.
5. Only if qualified, freeze a small comparison set and test the remainder
   order, positivity of relative entropy, normalization, reflection and
   rescaling controls. Combine the quantum term with geometry at the same
   perturbative order. Otherwise document the specific unresolved step.
6. Assess novelty and review readiness. If this is already known, label it
   a reproduction and close this candidate, rather than expanding grids
   or relabeling a checked coefficient as new physics.

No full density matrix, R^8 coefficient, discovery or external review is
claimed by this plan. No further downloads from telescopes, spending,
deletion, external submission or unrelated branch restart is authorized
by this bounded calculation. Use small reproducible jobs; 32 threads are
not useful for the present symbolic and low-dimensional checks.
