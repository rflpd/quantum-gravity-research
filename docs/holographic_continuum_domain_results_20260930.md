# Continuum algebra and state results

September30,2026. The unchanged quantum extension goal remains ACTIVE.
This batch supplies a written common-algebra and normal-state construction,
plus a quantitative spectral cutoff bound. It does not yet establish the
full continuum entropy estimate, novelty, or external review readiness.

## Main result

The [argument](holographic_continuum_domain_argument_20260930.md) defines
the same scalar thermal wedge in one bosonic Araki-Woods representation.
Graph-norm-dense wave packets, the finite-mode CCR theorem, and unital
matrix-plus-scalar-tail subalgebras give an increasing finite-dimensional
sequence whose union generates the continuum algebra. Every reference and
excited state in that sequence is a restriction of the SAME pair of states.
This resolves hypothesis1 in our conditional transfer argument for the
specified mode algebra, subject to mathematical review of the written proof.

The physical excitation is defined as a normalized vector in doubled Fock
space. No unproved global excitation-operator domain is assumed. Spectral
cutoffs converge to that vector, and their centered signed functionals
converge in normal-functional norm. A chiral factorization of the exact
normalization gives an analytic Chernoff bound on the omitted norm.
This is a derivation within the existing free-field approximation, not an
empirical discovery or a proposed new theory of gravity.

## Concrete numbers

The fixed pre-run [protocol](holographic_continuum_domain_protocol_20260930.md)
has8controls; all pass. The5complete chiral normalizations agree with1 to
1.11e-15; quadrature error estimates are retained separately. Nine physical
cutoff rows obey the analytic tail bound. For R=.08 and the largest cutoff:

| Time | Center | Chiral cutoff T | Numerical omitted squared norm | Analytic upper bound |
| --- | --- | --- | --- | --- |
| .5 | .7 | 152.3189020 | 1.064360706e-8 | 1.283068359e-4 |
| 1.5 | .7 | 364.6914061 | 1.065308648e-8 | 1.283922905e-4 |
| .5 | -.7 | 152.3189020 | 1.064360706e-8 | 1.283068359e-4 |

The analytic bound is deliberately loose and is not fitted to those
numerical tails. It implies centered normal-functional error at most
.02279046 for these rows. This number is NOT an entropy error. The general
formula tends to0 with increasing T at each fixed positive radius. It is
not uniform down to radius0 at fixed frequency bandwidth.

The finite block tests check inclusion, multiplication, adjoints, and the
shared unit. They do not certify an infinite-dimensional theorem. The
written source-backed argument does that work and still merits review.

## Verification and provenance

32entropy tests pass, including9new focused tests. The separate existing
65holographic tests pass, for97tests across the two scopes. The new report
passes fresh numerical replay with canonical JSON types and the frozen
atol/rtol2e-10 policy. This is NOT a bitwise equality claim. The previous
modular-moment audit still has exact receipt replay and passing canonical
numerical replay. Its original NumPy-versus-JSON CLI failure is untouched.

The first focused test invocation used `.venv/bin/python` and failed at
import with `ModuleNotFoundError: No module named 'sympy'`. No numerical
test ran in that invocation. The established `python3` research environment
passes all tests. No packages or old environments were modified. Source
acquisition via the old environment succeeded because it needs only the
standard library and the existing PDF extractor.

Two versioned primary PDFs were archived, totaling917469bytes, with clean
text extraction and SHA256 receipts. The browser failed to reopen the
unversioned author PDF, so the confirmed versioned arXiv copies were used:

- [Derezinski math-ph/0511030v2](https://arxiv.org/abs/math-ph/0511030v2):
  Theorems4 and40,555898bytes. PDF SHA256
  `696a733e17adf0abd4cf1824b8e9cb7def801e657f84143ea2487ad217d3e275`.
- [Hiai1805.02050v1](https://arxiv.org/abs/1805.02050v1):
  Theorem4.1(iv)-(v),361571bytes. PDF SHA256
  `61b4de5a32969e3d1c85528609f36f34b7a833cf89bd3e52da917aada076e17e`.

The report is `data/derived/holographic-continuum-domain-v1/report.json`.
SHA256 `1b1aed574e44270ca235cb109454d758071291c25a17f9e3d1025203675322d0`.
It pins the new code, source downloader, protocol, argument, imported physical
coefficient code, prior modular report, and conditional transfer note.
All earlier pinned artifacts remain unchanged. All batch processes exited.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_continuum_domain.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_modular_moment_replay.py --verify
```

## Next proof obligations

1. Prove the cutoff signed functionals belong to state-relative L4 and
   identify their norm with the appropriate modular Wick moments. Justify
   the imaginary modular products and unbounded-field closure. Then prove
   the cutoff family is L4 Cauchy using mixed moments and the physical
   spectral strip. The L1 limit is now available to identify its limit.
2. Identify the conditional transfer lemma's limiting quadratic coefficient
   Q with our existing BKM spectral D2. A bounded modular quadratic kernel
   and L2 convergence may provide the bridge, but that identification is
   not established by a finite oscillator check.
3. Only after these steps apply the continuum entropy bound, combine with
   the previously checked same-order gravitational response, and complete
   the novelty and external-review assessment under the original goal.

Do not replace these proof tasks with more precision grids. No new black
hole, quantum gravity theory, string-theory confirmation, or many-worlds
evidence has been found in this batch.
