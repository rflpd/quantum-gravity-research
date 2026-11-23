# Source Transport and Physical Pair Correction

October4,2026. This batch identifies and evaluates the nonuniform source
component of the order-G tangent when the plane preparation is held fixed.
It advances the state and counterterm dictionary. It does not complete the
interacting tangent, physical selected diagram, or full bulk reconstruction.

Read the [prospective protocol](holographic_bulk_source_transport_protocol_20261004.md),
[completed internal analytic review](holographic_bulk_source_transport_review_20261004.md),
and [physical pair supplement](holographic_bulk_source_pair_transport_protocol_20261004.md).
The review checks the coordinate map, Fourier moments, pair factorials,
polarized Fisher coefficient and scale transport. It did not rerun parent
numerics; the supplementary numerical controls were completed separately.
This is internal AI review, not external specialist validation.

## Actual Source Map

The implemented Cayley chart is w=i(z-1)/(z+1), not the older angularly
rotated version of that chart. With z=exp(-tau+i phi), tau=s+1/2,
Omega=2exp(-tau)/|1+exp(-tau+i phi)|^2. Holding
J_plane,0=Omega J_cyl,0 fixed for D=3+GK gives

```text
J_cyl,G=Omega^(3-D) J0,
J1=-K log(Omega) J0,                   K=-9/2.
```

Holding the cylinder source fixed is a different G-dependent family.
A nonzero difference between them is not a violation of coordinate
invariance. One physical family gives the same result in both charts when
its operator, source, scale and interval are all transported consistently.

For M(E)=integral ds j exp[-E(s+1/2)], exact Fourier-Laplace moments are

```text
L(E,0)=log(2)M(E)+M'(E),
L(E,ell)=(-1)^abs(ell) M(E+abs(ell))/abs(ell), ell!=0.
```

The uniformly convergent logarithm series on the gapped source annulus
proves this formula. Its alternating sign depends on the actual angular
origin. It cannot be dropped just because the leading source is uniform.

## Physical Tangent and Norm

The source-induced correction to the actual free scalar pair amplitudes is

```text
K_ab^(1,source)=-sqrt(2)c_a c_b[-K L(omega_a+omega_b,ell_a+ell_b)],
|chi_1,source>=(1/2) sum_ordered K_ab^(1,source) a_a^dagger a_b^dagger|0>.
```

It contains all total spins, while remaining reflection even. It is NOT
the interacting Hamiltonian/eigenvector, gravitational dressing or vacuum
reference correction. Those other pieces of the full tangent remain unknown.

Ordered physical pair enumeration agrees with the auxiliary primary norm
using the independent binomial convolution

```text
sum_partitions c_a^2 c_b^2=(3)_P(3)_Q/(P!Q!),
||chi_log||^2=sum_PQ (3)_P(3)_Q/(P!Q!) L(3+P+Q,P-Q)^2.
```

The factor1/2 in the ordered pair norm cancels the2 from the squared
pair amplitude. At cutoff P,Q<=48 the logarithmic-source norm is
4.6071867614603285e-7; the physical source correction has K^2 times
this norm. Nonzero total spins carry34.1127878percent of this norm.
The convolution error is below4.67e-15. Equal norms are not equality of
the physical and auxiliary local stress tensors.

An analytic tail bound uses |log Omega|<=C=2.0586514397... and
M(E)<=exp(-E/2)/(E+1). The square-cutoff remainder is contained in total
levels n=P+Q>N, with coefficient sum(6)_n/n!. Set

```text
U_n=C^2 binom(n+5,5) exp(-(3+n))/(4+n)^2,
r_N=exp(-1)(N+7)/(N+2),
omitted_norm <= U_(N+1)/(1-r_N),             r_N<1.
```

This follows by bounding successive positive terms; it is a continuum norm
bound, not an extrapolation from unchanged floating sums. At N=48 its
ordinary floating evaluation is2.0921e-19. That decimal is not outward
rounded and excludes source-quadrature/roundoff errors.

## Computed Fisher Contribution

Use B[J,J]=Q[J], where relative entropy=lambda^2 Q+o(lambda^2).
The correction from the source change is -2K B[J0,log(Omega)J0]. An
auxiliary dimension3 scalar evaluates this known primary two-point
bilinear; it is not an added physical scalar or a computed local matter
diagram. In the leading free bulk dictionary it represents the source
component on either leg, counted once through this factor2.

At a=tan(pi/8), the converged diagnostic is

```text
B[J0,log(Omega)J0] = -6.175940859254939e-7,
Delta Q1_transport = -5.558346773329445e-6.
```

Dropping nonzero angular modes misses55.2936866percent of B. This is a
different diagnostic from the34.1percent norm fraction. A global energy
or norm cross term projects onto total spin zero, but the interval wedge
does not. Its angular Killing weight has nonzero cosine moments.

Direct source integration on the Poincare half-disc agrees with the
full-angular Jacobi mode calculation. The field, radial and angular
derivatives agree within2.18e-13; all separate mode/source/radial/grid
refinements are below5.22e-13 in the report. The exact finite-D source
Omega^(3-D) gives a central dimension derivative approaching
partial_D Q_fixed_cylinder-2B. Its finest-step discrepancy is1.39e-7
and decreases by about four on halving the step. No coefficient is fitted.

## Separate Conditional Targets

For the unit primary, the new fixed-plane target is
Q1=1.959559089013311e-6, versus7.517905862342756e-6 for the fixed-cylinder
family. The difference is the source term above.

For the explicit OPE-projection at constant plane scale mu=1, the finite
amplitude factor adds(a1/2)Q0. Reading the CURRENT full-EFT rational a1
interval gives the following input-uncertainty ranges:

| Preparation prescription | Q1 input range |
| --- | --- |
| Fixed cylinder OPE source, mu_cyl=1 | [1.86943798668,1.86950885529]e-6 |
| Fixed plane OPE source, mu_plane=1 | [-3.68890878665,-3.68883791804]e-6 |

These ranges propagate only the a1 interval; they are not complete
certified bounds on Q1. A negative first correction does not imply
negative relative entropy, whose positive leading coefficient is Q0.
The two preparations are not the same family, and neither is proved
identical to the paper's unspecified finite composite prescription.

Scale covariance is explicit:

```text
T_plane(mu)=Omega^(-3) T_cyl(Omega mu),
effective unit-primary cylinder amplitude correction
       =a1/4-K log(mu)-K log(Omega).
```

Symbolic checks give exact zero for the coordinate identity and for scale
variation when the source runs with partial_log(mu)J=GK J. Common finite
normalizations cancel in the fixed-chart DIFFERENCE, not under arbitrary
independent changes of prescription. A dimension shift alone is not a
complete product-to-primary map.

No nonuniform boundary modular energy or entropy is inferred here. The
earlier uniform relation K_interval=2(1-alpha cot alpha)E_global does not
apply to this transported family at order G. The physical second metric
and its fixed-surface area term have not been set to zero by the first law.

## Verification and Next Action

All7transport gates and6pair/scale gates pass with full fresh replays.
All375bulk tests pass in121.081seconds, including7new tests.28unique
input hashes and the final review hash were verified. The old frozen
artifacts remain unchanged. Reviewer closed; all parent compute terminal.

NEXT: [return to the original physical contour](holographic_bulk_contour_return_20261004.md).
An order-G source change affects a leading order-G gravitational diagram
or shape term only at order G^2. Thus the remaining finite source
normalization question does not block reproduction of that leading
selected diagram in the original J0 state. It does remain essential when
assembling the full matter/state sum. Do not tune these corrections to
force agreement or repeat precision work on this completed source term.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_source_transport.py --workers 8 --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_source_pair_transport.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py' -q
```

[Transport report](../data/derived/holographic-bulk-source-transport-v1/report.json) SHA256:
e763b630b039a9be9b91f10896afb36ce58c5c5bd85a83c6118539a211967b06

[Pair report](../data/derived/holographic-bulk-source-pair-transport-v1/report.json) SHA256:
0a8be35cc98a898d470c1a174c97e9b5b209ab7b23584192512ce19d11797ddd

Review SHA256:
0f6bb549bbf55e929160e6919c1df840e5669be5ee1504bf5f95489c0911767e
