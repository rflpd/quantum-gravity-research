# Explicit source-operator feasibility

Date: 2026-09-26. Previous batch classified as progress: release-condition
audit and code review changed authoritative state. This batch adds a source
implementation, not a waveform or discovery. Ultimate goal remains incomplete.

## Primary evidence

New primary source: https://arxiv.org/html/2608.17943v1 (Su et al.).
Retained HTML/PDF and UTC/hash receipts:
`data/raw/direct-wave-independent-decomposition-v1/`.
HTML SHA256 `7084a827d0fa12293ffeeb76c334f371312840a4fe7505d5ba387d8effaa5c4c`.
PDF SHA256 `739a1eccd5c6cccffbfe8674e381dccc614b52168208ec7d92969cab0ed75e56`.
PDF pages 8-9 visually inspected; formulas compared with HTML.

The paper supplies equatorial plunge-source coefficients (39-54), the
trajectory integral (62), and curvature-to-metric conversion (61). Its
contour-defined direct component differs from the phenomenological direct-wave
signal. Its finite-start trajectory uses exact ISCO constants and a start
inside the ISCO, unlike the small energy excess in 2609.09531. The curvature
and metric amplitudes differ by -2/omega^2 in its conventions. Source derivatives
can be eliminated using the homogeneous radial equation, leaving an operator
on R and R'. These definitions must not be interchanged across papers.

Earlier source 2609.09531 Eqs. 24-29 gives stress-energy, trajectory equations
and the integrated source definition, but refers to the standard tetrad source
operator without expanding its coefficients there. Eq. 29 includes a factor
1/2; the reduced response alone does not determine absolute source normalization.

## Local work

Implemented `scripts/direct_wave_source_operator.py`, a pure coefficient
function for exterior, inward equatorial motion. It takes angular eigenvalue,
harmonic and angular derivative as inputs. It does not invent an angular solver
or convert a bound-orbit API to a plunge API. Radially forbidden inputs fail
explicitly; negative radial potentials are not silently clipped.

`tests/test_direct_wave_source_operator.py` compares the full operator
`A0*R - A1*R' + A2*R''` with `Q0*R + Q1*R'`, using the homogeneous radial
equation for R''. Eighty deterministic cases span spins 0,.5,.7,.9, positive
and negative real frequencies, and four exterior radii per spin. Relative
agreement threshold is 1e-10. Another test checks forbidden-region rejection.
These are algebra checks with arbitrary angular inputs and local R,R' values,
NOT physical eigenfunctions, boundary solutions or waveform validations.

Executed:

```
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_source_operator.py
.venv/bin/python -m unittest discover -s tests -p 'test_direct_wave*.py'
```

Results: two new tests pass; complete matching suite passes ten tests. No new
NR comparison, event posterior, trajectory integration or waveform generated.
No installation or running background job. Acquisition session exited normally.

## Decision

An explicit source calculation is feasible in principle; a validated numerical
implementation is not yet established. Stop treating the source as wholly
unspecified, but do not spend on a full frequency grid yet.

Next bounded gate: establish angular normalization/eigenvalue conventions and
one ingoing radial solution with its derivative and incident amplitude, then
cross-check the assembled operator at fixed physical parameters. Prefer an
existing tested solver. Only after that gate should the generic-energy orbit
and continuous-frequency integral be implemented. Preserve the radius mismatch
as unresolved; do not tune initial conditions to make it disappear.

Research limit: this builds a GR control. No current result supplies a
quantum-gravity parameter constraint, let alone a bridge between theories.
