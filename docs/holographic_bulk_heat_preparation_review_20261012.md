# Resumed preparation audit and leading free-state limit

Goal resumed by user after the saved pause. Prior goal turn classified as
PROGRESS: completed calculations and checkpoint were preserved and jobs
closed. This turn resumes the unfinished review, not the completed grids.

## Independent internal review

Reviewer Galileo (01a1306d-a894-7ec0-b9e5-446aea803e8c) inspected the two
frozen preparation scripts, protocols and reports read-only. No error
found in the half-line formulas, cross-insertion sign/factor, reflected
source factor, continuum spectral density, or cap-support construction.
This is internal agent review, not external specialist validation.

Important qualification: unrestricted half-line legs behave as h_ell(b)/E
at large positive E and fixed k. Since rho(E,k) grows as E/pi, their
one-particle squared norms contain a logarithmically divergent energy
integral. The compact-energy normalized packet remains valid. Its finite
negative quadratic-form matrix element excludes any positive state family
differentiable in that matrix element and reproducing the prescribed
insertion, for sufficiently small positive lambda. It does not establish
a trace-class density tangent or finite-coupling existence.

Separated spectral correlators do not fix the coincident Euclidean
distributional extension. Identity-valued subtraction/contact terms cannot
cancel this orthogonal matrix element. Operator-valued slice/contact terms
would require a newly specified state prescription. Radial contacts and
metric variations are still separate unfinished requirements.

The spectral formula can be checked analytically using p=(E+k)/2,
q=(E-k)/2: dE dk=2 dp dq, rho=2 sqrt(pq)/pi. The two gamma integrals give
(tau-i*x)^(-3/2)(tau+i*x)^(-3/2)=(tau^2+x^2)^(-3/2), tau>0.

## Verification on resume

Both saved report hashes still match the pause checkpoint. All fourteen
immediate provenance entries match. No frozen scripts or reports changed.
New tests in `tests/test_holographic_bulk_heat_wavepacket.py` cover the
spectral kernel at three nonzero spatial separations, packet norm/energy,
and a direct adaptive time/momentum/energy integral against the implemented
wavepacket calculation on a single-source control.

Command:

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m unittest discover -s tests -p 'test_holographic_bulk_heat_*.py'
```

Eleven tests pass (four preparation, four wall, three new wavepacket).
Initial attempt with `.venv/bin/python` failed imports because SymPy is
absent there. System `/usr/bin/python` supplies SymPy1.12, NumPy1.26.4,
SciPy1.11.4; no dependencies were changed. Full suite not run; earlier
unrelated scientific failures are not erased. The reviewer did not run
these tests independently. Prior full-grid replays were not repeated.

## Cap-preserving leading state limit

Use the existing reflected filters, d=tanh(.25), and the spectral
one-particle Hilbert space L2(dE dk), E>|k|. For a ket source center b_y<=-d,

```
f_cap(b_y,E) = integral du chi_-(u) h_ell(u-b_y) exp(E*u)
v_b,ell(E,k) = sqrt(rho(E,k)) exp(-ell^2*k^2/2)
               * exp(i*k*b_x) f_cap(b_y,E).
```

Here h is the normalized one-dimensional Gaussian. The filter satisfies
0<=chi<=1 and vanishes at u>=-d/2. Consequently, for every ell>0,

```
0 <= f_cap <= exp(-E*d/2)
||v_b,ell||^2 <= integral_0^infinity exp(-E*d) (E^2/2) dE
               = 1/d^3.
```

The bound is uniform in ell and source center. It uses the full allowed
momentum interval, not a compact-energy test packet. For fixed E,k,
Gaussian approximate-identity convergence gives f_cap -> exp(E*b_y),
because chi(b_y)=1. The squared difference of regulated and unsmoothed
vectors is bounded by 4*rho*exp(-E*d), integrable in dE dk. Dominated
convergence therefore gives strong one-particle convergence as ell->0.

With the vacuum contraction subtracted, the first-order ket correction is

```
psi'_ell = - integral_ket d^2b J(b)
            (a_dagger(v_b,ell))^2 |0> / sqrt(2).
```

Its integrand has norm ||v_b,ell||^2. For the actual positive integrable
source, ||psi'_ell|| <= J_ket/d^3. Continuity of the symmetric tensor square
and source dominated convergence give strong convergence to the original
unsmoothed first-order ket correction. Same-cap time ordering contributes
a vacuum contraction and this two-creation term; the subtraction removes
the former without changing the latter. The subtraction must use the same
time-ordered vacuum contraction as the cap prescription.

This is a leading generalized-free, first-source-derivative statement.
It proves neither finite-coupling path-integral existence nor convergence
of entropy, stress, metric derivatives, modular contours or gravitational
corrections. Strong vector convergence does not control those unbounded
observables. The previously observed one-mode convergence is no longer the
only evidence for the leading state tangent, but all larger limits remain
open.

The same independent reviewer completed a separate analytic follow-up and
approved the spectral bound, dominated-convergence argument, Fock factor,
and source-integrated strong ket-tangent limit. It explicitly checked the
source-support endpoint b_y=-d and the time-ordering qualification above.
For signed sources the bound uses integral |J| instead of J_ket. No
external peer review or new-physics claim follows from this internal audit.

Background source check on resume: [Examples of reflection positive
Euclidean field theories](https://arxiv.org/abs/1703.07735) distinguishes
reflection positivity and positive Hilbert-space reconstruction. This was
background orientation only, not evidence for our specific regulator,
novelty, or the convergence proof above, which is explicit and local.

## Next boundary calculation

Select the cap prescription for the next candidate boundary-response
derivation; do not transfer the old translation-invariant heat moments.
Each ket-source boundary profile is f_b(u)=chi_-(u_y) h_ell^(2)(u-b).
At the flat wall the scalar leg has boundary value sqrt(2*pi*zeta)*f_b
and radial derivative sqrt(2*pi*zeta)*(f_b/(2*zeta)-|D|f_b).
These supply the new canonical stress; they are not radial functions of
u-b. Specify slice/filter transport before metric variation. Retain the
fixed-reference support result, radial contact ledger and Dirichlet-as-
conjugate-response interpretation. No entropy ledger entry is complete.
