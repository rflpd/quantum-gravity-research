# Unsent Technical Review Note

Status: LOCAL DRAFT ONLY. Not sent to authors, submitted or externally reviewed.
Subject: two consistency questions in arxiv2502.03489v2, AppendixB, page9.
Source: https://arxiv.org/pdf/2502.03489v2, March23,2026 version.
Pinned PDF SHA256:
a710a9166e101149b8cc4244dd81eb5580cebe72c90ac6122d30c8a2cb4ff6e2.
The2025 journal version has not been compared for these equations.

## 1. Equation B11

With c=x+iy and dc/dt=a c+b conjugate(c), direct expansion requires the upper
right entry of the real matrix to be -Im(a-b), whereas B11 displays+Im(a-b).
Example a=-1+i,b=0,c=i gives-1-i from the complex equation and1-i from B11.
The printed PDF was inspected visually as well as through text extraction.

## 2. Nonzero Mu Under Exact Basis Fixing

For any linear positive trace-preserving qubit map that fixes both basis
populations, E=Phi^dagger(|L><L|) is an effect with diagonal(1,0). Positivity
forces its off-diagonal to zero, so every state's populations are preserved.
Thus an exact all-state evolution with nonzero coherence-to-population mu
terms cannot simultaneously retain those assumptions.

The explicit damped-coherence example produces negative density eigenvalues
for near-basis pure inputs, confirmed by closed solution, matrix exponential,
and80-digit arithmetic. A separate adjoint-effect eigenvector construction gives
negative output probabilities. Full inputs and executable checks are retained.

This objection depends on exact basis fixing and positivity on all states.
With basis leakage l0,l1, positivity only requires
|E01|^2<=min((1-l0)l1,l0(1-l1)); unitary rotations demonstrate permitted mixing.
An approximate/restricted-domain interpretation therefore needs a separate
error/domain statement rather than an unqualified exact-channel claim.

## Scope And Reproduction

These observations do not refute the original Tilloy-Diosi theory, the
Schrodinger phase prediction or the proposal's general experimental motivation.
They are not claimed as new physics or a novel mathematical theorem.

Run existing focused tests from project root:

    .venv/bin/python -m unittest tests.test_asymmetric_generator_check tests.test_generator_effect_check

Saved results (runners deliberately refuse to overwrite these directories):

- data/derived/asymmetric-generator-check-v1/: sign and state-positivity checks.
- data/derived/generator-effect-check-v1/: finite-map witnesses and leakage controls.
- docs/asymmetric_generator_results_20260925.md: first derivation and source audit.
- docs/generator_effect_results_20260925.md: independent proof and limitations.

Questions for eventual external review: is a different real-coordinate
convention intended in B11? Are the mu equations meant only on a restricted
set of preparations, or with omitted leakage terms, rather than as an exact
positive generator on all qubit states? No answers have been requested or received.
