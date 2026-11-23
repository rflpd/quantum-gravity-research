# Finite-cap source requires a trace response

## Decision

The zero-heat transverse-traceless particular solution cannot simply
be reused as a purely TT solution for the finite-cap canonical source.
The latter has a resolved nonzero trace in the smooth bulk. This is a
regulator/inverse compatibility obstruction, not a failure of Einstein
gravity or of the prepared state. A general metric response remains
possible. No entropy coefficient is computed here.

## Unequal-leg identity

For K_u=(z/D_u)^(3/2)/sqrt(2*pi), D_u=z^2+(x-u_x)^2+(it-u_y)^2,
let q=3/2 and r_uv^2=(u_x-v_x)^2+(u_y-v_y)^2. Direct differentiation gives

```text
grad K_u . grad K_v = q^2 K_u K_v [1-2 z^2 r_uv^2/(D_u D_v)].
tr B[K_u,K_v] = q^2 z^2 r_uv^2 K_u K_v/(D_u D_v).
```

The second identity uses the three-dimensional minimal canonical trace
tr B=-grad K_u.grad K_v/2-3 m^2 K_u K_v/2 with m^2=-3/4.
Equal legs at the SAME boundary coordinate have zero trace. Independently
smeared legs at the same source center include unequal boundary
coordinates and do not share that cancellation. SymPy checks the first
identity exactly as a rational function, without assumptions about
numerical source samples.

Put M_f=E[chi_-(u_y) f(u) K_u/D_u] over the Gaussian centered at b.
The smeared trace is exactly

```text
tr B[L_b] = 2 q^2 z^2 (M_1 M_(u_x^2+u_y^2)-M_ux^2-M_uy^2).
tr T = -2 sqrt(2) integral_ket J(b) Re tr B[L_b].
```

At general real time these are complex bilinear moments, not variances
of positive random variables, and their sign need not be positive.
At t=0, however, chi*K/D is positive on its support. The bracket is
M_1^2 times the sum of two variances under its normalized measure,
strictly positive for nondegenerate finite Gaussian smoothing. The
actual positive source weights therefore imply strictly negative tr T
at t=0, independently of the sampled numerical values. The code compares this
formula against direct smearing of K, partial_t K, partial_z K and
partial_x K followed by the canonical stress contraction.

## Numerical evidence

Actual-source traces at ell=.04,.02,.01 are respectively:

```text
(t,z,x)=(0,.2,.1):   -5.43237425e-7, -1.24181949e-7, -3.03606787e-8
(t,z,x)=(.15,.2,.1): +3.41955753e-7, +7.65967319e-8, +1.86351434e-8
```

Direct versus pair-moment errors are below 2.44e-20; zero-heat residuals
are below 1.06e-20. Maximum heat refinement is 7.11e-12, and source
refinement 3.26e-13. Both nonzero traces are resolved. Four frozen gates
pass, with full replay of four input hashes, as do two focused tests
including the symbolic identity. Convergence
of the trace to zero locally is consistent with the previous C^k theorem;
it does not permit dropping it before a noncompact modular operation.

## Necessary scalar constraint

Define E_ab=delta(G_ab-g_ab) about unit-radius AdS3, so the equation is
E_ab[h]=8*pi*G*T_ab. Its background trace is -delta R/2. For TT h,
delta R=0, hence a purely TT solution is incompatible with the displayed
smooth nonzero trace. A linearized diffeomorphism cannot repair this:
delta R is gauge invariant since the background scalar curvature is
constant. Boundary-supported contacts cannot cancel a smooth interior
trace while leaving this specified canonical source unchanged.

A useful formal decomposition, not a selected inverse, is

```text
h_ab=2 psi g_ab+h_remainder,ab
E_ab[2 psi g]=-nabla_a nabla_b psi+g_ab Box psi-2 g_ab psi
(Box-3) psi=4*pi*G*tr T.
```

Subtracting this conformal response leaves a conserved traceless source.
Solving the scalar equation requires boundary and state/contour data;
homogeneous solutions and admissible gauge remain undetermined. The
remainder may be treated in an appropriate TT gauge only if its boundary
and global conditions permit it. This decomposition does NOT establish
the physical mixed inverse, QES surface term, or a controlled limit.

Here TT refers to the full spacetime metric perturbation, not spatial
components alone. The required scalar contribution is a gravitational
constraint response, not a newly discovered propagating scalar graviton.
Nonzero delta R does not require a nonzero metric trace in every gauge.

## Independent internal challenge

Maxwell (01a135e0-a16c-7721-bd59-cd6af0a24846) reviewed the inference
without editing or running the production calculation. The review agreed
and supplied the t=0 positive-variance argument above. It stressed the
full-spacetime TT qualification, distinction from a propagating scalar,
and the fact that local stress convergence does not control the inverse.
This is an internal analytic review, not external expert validation.

## Reproducibility and failure record

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_trace.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_trace.py
```

Report data/derived/holographic-bulk-cap-trace-v1/report.json has SHA256
83589a3acc03a1616018c39ae728fd040cbb05c68db4ab9e16547f8df9b728ae.
The supplementary test file, not included in the original four report
inputs, has SHA256
26834699c86769c6546addbd538bf0c087a322e773c2d51ee895a0a5c33739d4.

The first run failed during serialization of a NumPy Boolean. Its partial
report and script are preserved as report.serialization-failure.json
and script.serialization-failure.py in the report directory. Converting
gates to native Boolean and serializing before opening the destination
corrected the failure; scientific formulas and thresholds did not change.

Next required work: determine the scalar-constraint Green prescription
from the same Euclidean preparation, including gravitational boundary
conditions, and bound its contribution before the modular endpoint.
Do not project away this trace or use an improved/conformally coupled
stress tensor: that would change the fixed minimally coupled model.
