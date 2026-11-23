# ADM reproduction and fixed-mixture constraint

Date: 2026-10-01. Goal ACTIVE, unchanged. Previous turn: progress through
the frequency benchmark, targeted comparisons and order-G ledger.
This batch derives the mass coefficient independently, identifies a
necessary mixture check, and completes two further selected-section reviews.
It does not establish new physics, novelty or full finite-G entropy.

## Independent static result

The [Einstein-constraint argument](holographic_static_adm_argument_20261001.md)
uses the normal-ordered scalar stress and KG normalization to eliminate
the unknown first-order mode correction from the integrated ADM mass.
The resulting radial mass integral does not use the prior frequency
coefficient. At h=3/4 in the unchanged bare-mass convention it gives

```text
M_ADM - M_AdS = 1.5 - 2.25 G + O(G^2),
b2(infinity) = 18.
```

This reproduces a published coefficient in the specified semiclassical
model. Only the asymptotic second-order metric constant is obtained:
b2(r), finite-radius area corrections and full order-G entropy remain
uncomputed. The scalar-frequency shift -4.5G is a separate quantity.
An independently integrated redshift term explains their difference in
this model; halving the frequency was not the method used to obtain M1.

The [current report-v2](../data/derived/holographic-static-adm-v1/report-v2.json)
contains five h values, normalization, leading mass, redshift integrals
and frequency/energy consistency residuals. SHA256:
`b478ce0963bc204b396569fbc326e1d6680ef4a321664e2c4edc461504971d1e`.

## Mixture consistency changes the next action

The [fixed-mixture note](holographic_mixture_energy_constraint_20261001.md)
states the exact affinity requirement for a common boundary Hamiltonian
and two fixed endpoint states. Its numerical illustration inherits the
semiclassical endpoint approximation; it is not a full quantum-gravity
prediction. A naive occupation-dependent mean geometry gives eps^2 M1,
while the specified mixture requires eps M1. At eps=1/2 and h=3/4,
these coefficients are -0.5625 and -1.125 respectively.

Therefore a self-consistent scalar mode solved afresh on each mean
geometry is not by itself the full answer for the original affine
quantum mixture. The mismatch could involve state identification or
missing quantum/gravitational terms. We have not derived any particular
missing correlation term. Entropy is not affine, so averaging endpoint
entropies is not a repair.

This is a necessary consistency condition, not a new physical law.
It gives a concrete rejection test before spending time on a mixed-state
order-G implementation. The earlier G^0 calculation is not invalidated.

## Literature comparison

The [separate agent comparison](holographic_expansion_comparison_20261001.md)
inspects 1812.01135v1 and 1904.01584v2. It distinguishes coefficient
formulas from finite-remainder guarantees and examines nonanalytic
examples. The commuting thermal example's L4 tail condition does not
automatically transfer to the CFT examples. No novelty or exclusion
claim follows from these two inspections.

The two PDF receipts verify, total 2033136 bytes, empty extraction stderr.
Files and texts are in the raw/derived `holographic-expansion-audit-v1`
directories. They were archived by `scripts/holographic_expansion_sources.py`.

## Independent challenge and corrections

Another agent independently checked the curvature components, stress
normalization, KG cancellation, boundary mass identification and
redshift relation. It also checked normalized trial families with
different frequency and mode-shape tangents. It found no analytic error
within the stated model, and confirmed the mixture-affinity warning.
This is another-agent scrutiny, not external human review or formal proof.

It found a genuine quadrature defect near h=1/2: h=0.500001 produced
leading mass 0.0011337492 instead of 1.000002 because the tail escaped
the adaptive radial integral. Parent reproduced this. The fix uses the
scaled logarithmic radius u=(2h-1)log(1+r^2), making the integrand
2h exp(-u). Integration warnings now fail, including warnings from the
frequency comparator. The reviewer rechecked the current guards and
all 10 focused tests; no outstanding findings remained in that recheck.

The initial [report](../data/derived/holographic-static-adm-v1/report.json)
is preserved, with unchanged valid five benchmark coefficients. It is
superseded by v2 because of the quadrature policy and leading-mass method.
The numerical failure and correction are documented in the argument.
The new diagnostics are still not rigorous numerical error enclosures.

## Verification and status

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_static_adm.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_static_frequency.py --verify
python3 scripts/holographic_expansion_sources.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
```

92 holographic + 67 entropy + 10 citation tests pass: 169 total.
Both static reports replay numerically. Source receipts verify and all
21 local links in the three new arguments/comparison resolve. Both
agents were closed and all command sessions ended. No background run.

## Next bounded batch

1. Specify the finite-G endpoint state and common boundary operator
   family before extending the mixture. Preserve epsilon's original
   affine meaning and distinguish state changes from operator changes.
2. Derive the corresponding order-G entropy/relative-entropy bookkeeping,
   with affine modular energy as a hard constraint. Identify the precise
   correlators, state derivatives and counterterms still missing.
3. Compare the remaining closest prior-art claims against that fixed
   target; original community-open qualification remains incomplete.
4. Only then select a static entropy component that advances the full
   matched-order calculation. Do not treat another mass coefficient,
   a mean-field substitution or an endpoint average as the missing entropy.

Full order-G and time-dependent entropy remain gated by the open ledger.
The narrow mathematical and reproduction results are suitable for a
clearly qualified technical review, not a discovery announcement.
