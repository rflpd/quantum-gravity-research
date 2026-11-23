# Cap scalar representative has a nonuniform source-boundary limit

## Boundary condition consequence

The explicit particular constraint response from the preceding milestone
is small on fixed real bulk compacts, but not uniformly small near the
Euclidean preparation source. Its conformal and tensor pieces must have
matched, inhomogeneous boundary data if their sum is to preserve the
leading boundary metric. A separately homogeneous tensor inverse is
not justified for this decomposition. This is not nonexistence of a
physical solution or a new gravitational degree of freedom.

## Fixed-heat boundary limit

In Euclidean coordinates X=(x,y), define the normalized Poisson kernel

```text
P_z(v)=z/[2*pi*(z^2+|v|^2)^(3/2)], integral P_z=1
K_z(v)=sqrt(2*pi*z)*P_z(v)
f_b(u)=chi_cap(u_y)*exp(-|u-b|^2/(2*ell^2))/(2*pi*ell^2).
```

Thus L_b=sqrt(2*pi*z)*(P_z*f_b). At fixed ell>0 the approximate
identity property and bounded smooth f imply

```text
S_ell=-2*pi*sqrt(2)*z*integral_caps J(b)*f_b(X)^2 db + o(z).
|S_ell| <= sqrt(2)*z*M/(2*pi*ell^4), M=integral_caps |J|.
```

The bound uses |f|<=1/(2*pi*ell^2) and holds without exchanging a
singular kernel with a pointwise value. In particular z*S_ell goes to
zero. For the zero-heat source, the normalized kernel z^4/(z^2+r^2)^3
has integral pi/2. Hence

```text
z*S_0 -> -sqrt(2)*J(X)/4.
```

This is pointwise at continuity/Lebesgue points and distributionally.
Our actual source extends smoothly by zero; one must not extrapolate
the pointwise statement to arbitrary discontinuous cap edges.

For psi_delta=-pi*G*(S_ell-S_0), therefore,

```text
z*psi_delta -> -pi*G*sqrt(2)*J(X)/4
z^3*h_conf,ij -> -pi*G*sqrt(2)*J(X)*delta_ij/2.
```

This conclusion holds at every fixed positive ell. At fixed z>0 the
Euclidean kernel is smooth and cap smoothing instead converges to the
original kernel, giving psi_delta->0. Consequently the two iterated
limits of z*psi_delta are different wherever J is nonzero. The same
fixed-compact convergence holds in the already controlled Lorentzian
region, but no analytic continuation of a source-boundary singularity
is being assumed here.

## Required compensation

The old baseline h_0 has at most a z^-1 tangential source-supported
term, from the retained Hessian-minus-metric cancellation; it has no
z^-3 term. If h_total=h_0+h_conf+h_correction is required to obey
z^2*h_total,ij->0, a necessary condition is

```text
z^3*h_correction,ij -> +pi*G*sqrt(2)*J(X)*delta_ij/2.
```

A correction with separately homogeneous leading Dirichlet data cannot
provide this cancellation. This is only the leading necessary condition;
subleading pieces, normal components, constraints, source-dependent
counterterms, and physical contour remain to be matched. If the allowed
sourced total boundary metric differs from this condition, the argument
must be applied to that actual boundary condition instead. Neither local
bulk equations nor this coefficient chooses the physical boundary domain.

## Actual-source verification

The inverse conformal map c=(w+i)/(i-w), s=-log|c|-.5 gives
J(w)=Omega*j(s)/(2*pi), Omega=2|c|/|1+c|^2, on 0<s<2;
J is zero otherwise, and the bra is the reflection. This density is
checked against the existing source_grid Jacobian Omega^2 ds dphi.
Both reflected supports are retained, not doubled at the same point.

Polar compactification r=z*sqrt(v/(1-v)) gives the exact integral

```text
z*S_0=-sqrt(2)/(4*pi)*integral_0^1 (1-v)dv
                           *integral_0^(2*pi) J(X+r*n(theta))dtheta.
```

The predicted limits at X=(0,-.5),(.1,-.5) are
-0.001068875481680791 and -0.0010667161368504948. At z=.0025,
relative errors are 1.04801e-4 and 1.05721e-4. Maximum independent
quadrature refinement error is 1.178e-8 on the target scale. The total
source mass is about 0.06356570838083121, with refinement 5.074e-13.
The report includes the Gaussian supremum bound using this estimated
mass. It is deliberately coarse (about 40% of the target at the finest
sample), not a direct finite-heat evaluation or interval certificate.
The fixed-heat vanishing assertion follows from the analytic bound,
not a fit to these numbers.

## Reproduction and review

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_boundary.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_boundary.py
```

Three gates, full replay with four input hashes and three tests pass.
Report: data/derived/holographic-bulk-cap-boundary-v1/report.json
SHA256: 55a206091565f2364c34c8dfa5a2857d9fabb279dd4717115ecf2987bc171a7d.

Averroes (01a135e7-e88a-7892-93b3-9286c7146cb4) independently reviewed
constants and the boundary implication without editing. The review
agreed, and required the continuity-point, fixed-cutoff, total-boundary
condition and necessary-not-sufficient qualifications recorded above.
Internal review is not external expert validation or a novelty claim.

Next: construct the tensor correction with this compensating boundary
coefficient and the remaining source/state data, or use a decomposition
whose paired boundary cancellation is retained from the outset. Do not
apply the old homogeneous TT inverse to the correction without supplying
its required boundary lifting. Physical modular and QES terms remain open.
