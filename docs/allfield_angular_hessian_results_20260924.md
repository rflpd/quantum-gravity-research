# Full angular curvature Hessian

Date: 2026-09-24. Previous batch: progress, angular support rule established
and checked on held-out directions. Contract:
`allfield_angular_hessian_contract_20260924.md`. All predeclared checks pass.

## Calculation completed

All561 symmetric quotient-Hessian entries were computed at BOTH distinct
polar nodes x=cos(theta)=0,sqrt(3/5):1122 tasks in total. No single-angle
zero pattern was reused to skip entries. Each node matrix differentiates
the retained curvature/gradient coordinate density divided bysin(theta).
The full angular matrix is

    H_angular = 2*pi*[(8/9)*H_0+(10/9)*H_1].

The saved33x33 matrix therefore includes the azimuth factor and angular
measure. It is still at one radius r=2 and proper time t=.7, with u12,
60digit arithmetic, eta=.5,mu1000,chi_h1,e=.3 and zero perturbation.
It is not the proper-time-integrated radial wave operator.

Coordinate conventions remain z=S Q x, with canonical original jets x,
the33-coordinate quotient Q, and S diagonal: metric1, electromagnetic
e/mu^2=3/10000000. Reconstruct the original canonical Hessian as
Q^T S^T H_angular S Q. These are local derivative coordinates, not33
independent global fields. Subsequent differentiation and constraint work
must preserve the original compatibility relations.

## Verification against earlier angular integrals

At each node, contractions with the three previously fixed original52-slot
directions agree with the separately differentiated saved values. The full
angular contractions agree with their earlier five-point Gauss integrals:

| Probe | Angular contraction | Largest node relative error | Integrated relative error | Mixed-block omission |
| --- | --- | --- | --- | --- |
| 0 | -4.97240824325665771e-7 | 5.36e-55 | 4.18e-56 | .0812380 |
| 1 | -8.82185847939934406e-7 | 2.20e-55 | 7.53e-56 | .0585683 |
| 2 | -5.65520001245052435e-7 | 1.16e-54 | 1.87e-55 | .0557109 |

All meet the1e-25 relative thresholds. Relative imaginary matrix norm iszero.
The roughly6-8% omission effect concerns these normalized LOCAL LOOP
responses only, not measured or predicted changes in black-hole absorption.
Near-storage-precision agreement is numerical consistency, not physical
measurement precision or a complete error certificate.

The symmetry/finite-angular-support argument applies to the intended
covariant quadratic action. Independent implementation comparisons remain
directional; they do not individually validate all561 angular functions.
The matrix is symmetric by construction, not by a separate mixed-partial
test. No eigenvalue or stability discovery is inferred from it.

## Proper-time interchange assessment

The companion derivation `allfield_rank_changing_interchange_20260924.md`
addresses the field-rank issue before the next integration. For the current
two angular nodes and normalized parameter cube |z_i|<=.001 it gives the
exact conservative metric bound lambda_min(g)>=357/1000.

Writing A=i*t*F as Hermitian permits removable matrix-function extensions
at zero eigenvalues and finite first/second derivative bounds without a
spectral-gap assumption. The retained small-t subtraction cancels the
linear curvature term, leaving K and its first two parameter derivatives
O(t^3). Polynomial large-t growth is suppressed by exp(-t). This supplies
a local dominated-differentiation argument for the mathematical Hessian
integral, including rank-changing directions.

It does NOT compute the bounding constants, certify a numerical tail cutoff,
validate differentiated algorithms at every t, establish higher radial
derivative bounds or extend to Lorentzian electric poles. The three companion
tests verify the metric margin and scalar transcriptions/removable limits,
not the full functional-analysis proof. That argument remains reviewable
mathematics rather than independently certified physical evidence.

## Resources and reproducibility

32 single-native-thread worker processes, confirmed by live inspection.
Wall time859.338seconds (14.3minutes). Files under
`data/derived/allfield-angular-hessian-v1/`:

* `checks.json`:299,562bytes, including the full33x33 matrix;
* `entries.jsonl`:127,478bytes, all1122 checkpointed node entries.

Total427,040bytes, below4MiB; free disk remained about120GiB above100GiB
reserve. Source hashes, complete node/entry coverage, checkpoint equality,
matrix reconstruction and decision replay pass. Deliberately corrupting a
node entry causes the directional checks to fail. All previous inputs and
results remain intact; no retries, discarded results or threshold retuning.

The combined angular-matrix, angular-support, local-Hessian and rank-changing
interchange tests pass13 methods in0.320seconds. No full repository suite
was run; the full matrix calculation was not independently rerun.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_angular_hessian tests.test_allfield_angular_reduction tests.test_allfield_coupled_hessian tests.test_allfield_rank_changing_interchange -v

## Next bounded work

Plan and execute a cost-bounded proper-time integration with independent
endpoint, quadrature and derivative controls. Do not blindly multiply this
full-matrix workload by a large t grid. Any removal of zero entries must be
justified from the retained derivative/operator structure, not merely from
zeros at the saved point. Preserve complete reconstruction of the coupled
operator and its canonical units.

Radial dependence, derivative-free loop terms, induced background,
gravitational constraints, order reduction, continuation, physical
normalization/flux, EFT remainder and novelty remain outstanding. The
production NO-GO and broad research objective are unchanged. No new physics,
retained raw source downloads, installs, deletion or ongoing jobs.
