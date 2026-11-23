# Full local coupled curvature Hessian

Date: 2026-09-24. Previous batch: progress, exact gauge quotient.
Contract: `allfield_coupled_hessian_contract_20260924.md`.
All576 tasks completed and all predeclared checks pass. This is the full
local33-coordinate Hessian for the RETAINED curvature/gradient action in
the selected spherical ell=2,m=0 sector, not a complete physical operator.

## What was computed

All561 independent symmetric entries were differentiated at zero perturbation,
r2,theta1,eta.5,mu1000,chi_h1,e.3,t_proper=.7,u12,60digit arithmetic. The
complete F,D,H,R dependence and sqrt(g) variation are included. No expected
zeros were skipped.473 entries store exact zero at this precision and88 do
not; that observation is not proof of the same sparsity at all points.
Mirroring the upper triangle enforces symmetry; it is not an independent
mixed-partial symmetry check.

Metric coordinates use the existing normalization. The15 electromagnetic
quotient coordinates are kernel-normalized. If x denotes ORIGINAL canonical
52-slot input, y=Qx and z=S y, where S is diagonal with1 for metric slots
and e/mu^2=3/10000000 for electromagnetic slots, the saved matrix is H_z.
The original canonical Hessian is

    H_x = Q^T S^T H_z S Q.

Using Q^T H_z Q alone would omit unit factors. These remain local derivative
coordinates, not33 independent global fields. Compatibility relations are
required before spacetime differentiation, constraint elimination or IBP.

## Independent directional comparisons

Three predeclared dense directions are constructed in the ORIGINAL52-slot
representation, including s and higher G slots. Each contraction of the
assembled quotient Hessian is compared with a second variation evaluated
without the quotient lift using the independent full-matrix kernel.
Its nonzero-point stencil avoids singular inverse matrices and is refined
from h1e-4 to5e-5 and u12 to20. No new parameter or angular grid was run.

| Probe | Hessian contraction | Relative route error | Relative h change | Relative weak-limit error | Mixed-block omission |
| --- | --- | --- | --- | --- | --- |
| 0 | -5.69255697759667e-8 | 4.06708e-11 | 1.22012e-10 | 4.95731e-9 | .0871100 |
| 1 | -5.46856361908561e-8 | 4.25615e-10 | 1.27684e-9 | 4.61061e-9 | .0842775 |
| 2 | -6.46808514908588e-8 | 1.06497e-10 | 3.19490e-10 | 3.87699e-9 | .1245564 |

All u changes are below6.4e-39 in the chosen normalization; relative imaginary
Hessian norm iszero. These are numerical controls, not rigorous bounds on
all errors. Three contractions do NOT independently determine all561 entries
or validate every angular/proper-time component. The routes share geometry
and action conventions, although their matrix-function evaluations differ.

The weak reference independently differentiates the raw SI invariant bracket
including metric changes, using the formula already recorded in
`weak_loop_boundary_20260924.md` from
[Bastianelli et al.,0812.4849v1, section5](https://arxiv.org/html/0812.4849v1).
It is compared to the full projected kernel with all gauge tensors scaled
bylambda=.001 and the derivative divided bylambda^2. Geometry is held fixed
WITH RESPECT TO lambda; it still varies with the probe amplitude. This is
an off-shell weak-coefficient control, not another physical RN solution.

Dropping the metric/electromagnetic mixed block changes these local probe
responses by roughly8-12% in the contract's normalization. That establishes
sensitivity to coupling terms in this retained loop calculation. It is NOT
an8-12% prediction for black-hole absorption, gravitational waves, or any
observation. Likewise negative local Euclidean Hessian entries are not by
themselves physical instabilities or violations of general relativity.

## Verification and resources

32 worker processes, one native thread each as confirmed in live process
inspection. Wall time447.758seconds (7.5minutes), longest task39.13seconds.
Every task was flushed to a checkpoint. Files:

* `data/derived/allfield-coupled-hessian-v1/checks.json`:150,902bytes;
* `data/derived/allfield-coupled-hessian-v1/entries.jsonl`:85,239bytes.

Combined236,141bytes, below4MiB budget; free space remained about120GiB,
above the100GiB floor. Source hashes, all561 entry identities, all15 probe
tasks, checkpoint equality, nonzero-stencil samples and decision replay
verify. The p0,r diagonal entry matches the previous electric pilot within
the1e-35 relative test threshold. Deliberately corrupting an entry makes
the directional checks fail. No frozen input or earlier result was changed.

Four new tests pass; the combined invocation with the quotient and electric
pilot passes12 tests in0.884seconds. No full repository test suite was run.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_coupled_hessian tests.test_allfield_gauge_quotient tests.test_allfield_electric_pilot -v

## Remaining physical work

Do not repeat this full matrix at arbitrary points. Next assess an angular
reduction using the spherical harmonic structure before committing to a
large angular/proper-time grid. Any proposed exact angular quadrature needs
its own derivation and verification; none is established by this batch.
Then address the angular/proper-time projected coefficients and radial
dependence with bounded cost and uncertainty controls.

The derivative-free loop sector, induced background, gravitational constraints,
order reduction, Wick/Fourier continuation, physical action normalization,
conserved flux, EFT remainder and novelty still need their complete accounting.
This matrix alone is not the corrected radial wave operator or a quantum-
gravity observable. Production stays NO-GO. No new retained scientific data,
downloads, installs, deletion, ongoing jobs or discovery; full goal active.
