# Cutoff entropy norm results

October1,2026 London; September30 UTC. Previous goal turn classified as
progress: it supplied the common algebra and normal-state limit. This turn
adds a finite-cutoff L4 argument and a uniform mixed spectral-moment bound.
The unchanged quantum extension goal remains ACTIVE and incomplete.

## What advanced

The [written argument](holographic_cutoff_lp_argument_20260930.md) applies
Jencova's state-preserving transpose-map contraction to the abelian spectral
algebra of a cutoff observable. It constructs its state-relative L4 element
by a norm limit of spectral truncations. A standard-form Tomita relation
identifies that element with the actual centered physical cutoff functional
delta_T=psi_T-N_T phi. Thus finite-cutoff L4 membership is supplied, not
merely conjectured from the existence of a formal trace expression.

That ordinary fourth-moment bound is not uniform: one positive Wick term
already diverges as the frequency cutoff is removed. This rejects a
shortcut, NOT the actual thermally weighted norm. Dropping imaginary
modular weights would invalidate the intended continuum argument.

For the useful weighted expression, split the exact spectral modes into
retained and added bands. Their covariance blocks decouple because these
spectral projections commute with thermal occupation. In the mixed fourth
moment every quadratic block must touch an added contraction. Exact edge
coloring gives

```text
144 epsilon^2 + 240 epsilon^3 + 60 epsilon^4.
```

There are444surviving terms, each with at least two added contractions.
An independent graph classification reproduces the coefficients. The
physical gamma-spectrum tail estimate then makes this mixed Wick expression
vanish exponentially, uniformly in the upper cutoff.

**Still conditional:** the expression must be identified with the actual
L4 norm in the continuum operator algebra. The positive result above and
finite matrix agreement do NOT supply that missing identity. No full
continuum entropy certificate is claimed.

## Numerical challenges

All10report checks pass under the pre-run
[protocol](holographic_cutoff_lp_protocol_20260930.md).

- The noncommuting3x3 transpose-map embedding agrees to3.93e-16. Its
  sandwiched fourth norm is2.330816071, below the classical spectral bound
  2.477092170. The modular-vector identity agrees to2.22e-16; an incorrect
  modular sign changes the norm by1.868%, so this is not a commuting test.
- The nested-band two-oscillator matrix fourth moment is2.540219017e-7.
  The colored Wick expansion agrees to4.35e-12 relative at occupation8
  and1.45e-15 at occupation12. The arbitrary oscillator weights are only
  algebra controls, NOT a discretization of the physical continuum.
- The analytic physical tail estimate holds across all nine modular
  pair types and the three established settings, with no new quadrature
  grids. For (t,c,R)=(.5,.7,.08), the CONDITIONAL L4 difference bound
  decreases from2.434981e-3 at T10 to1.848922e-7 at T40. At (1.5,.7,.08)
  it decreases from2.029867e-4 to6.683052e-9. These are not entropy errors.

40entropy tests, including8new tests, and the separate65holographic tests
pass:105tests total. The new report replays numerically with canonical JSON
and the existing absolute/relative2e-10 policy. The prior continuum-domain
numerical replay and modular-moment receipt/numerical replay also pass.
No claim of bitwise floating replay or external replication is made.
All batch processes terminated successfully.

## Provenance

No new telescope data, packages, or primary-source downloads were needed.
The already archived [Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4)
was reread at Theorem2.3, Proposition3.12 and the transpose construction
after Eq16. Its PDF SHA256 is
`c8cb80d8613f517a04b53fb67caa137a56d494d8bd747b9146b7928ef85b1dbd`.
Its PDF, text, receipt, and relevant old code/reports are hash-pinned by
the new report. Search hits on fermionic or free-probability variants were
not used to justify the bosonic domain argument.

Report: `data/derived/holographic-cutoff-lp-v1/report.json`.
SHA256: `c5067d3a0ae138961f810a911a9d6e191200209b7371aea382f6e95085ce5e19`.
Code SHA256: `7366425a6b6afc63f7c292fb06871184003391d975c7ac0366aeedf3f5c16fb3`.
Argument SHA256: `61644e4e05418fc56e0161ebe77549477b9cb4f48bf719f54f52d31db87af203`.
All earlier pinned artifacts and failures remain unchanged.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_cutoff_lp.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_continuum_domain.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_modular_moment_replay.py --verify
```

## Next action

Prove the closed-product identity equating the square of the constructed
Haagerup L4 element to
Delta^(1/8) A_T Delta^(1/4) A_T Omega in L2, including mixed cutoff
differences. The right-hand finite-cutoff vector is already well defined,
but that alone does not identify the closed product. A justified
approximation or measurable-operator argument is required. With that
identity, the new uniform mixed-tail estimate supplies L4 Cauchy convergence
and the previous L1 limit identifies the actual physical state difference.

Then identify the continuum quadratic coefficient with the existing BKM
spectral D2. Only afterward apply the full entropy remainder bound and
finish the same-order gravitational and novelty/review assessment. Do not
replace these mathematical obligations with more oscillator precision tests.
There is no new-physics or many-worlds claim from this batch.
