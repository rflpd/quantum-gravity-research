# Independent Bounded Review: Nonperiodic Exterior Scalar Stress

2026-10-15. Write scope is this new document only. The prior TT-domain
review is unchanged. No parent production/refinement job, exterior trace
calculation, tensor convolution, or goal change was performed.

## Verdict and Findings

**ACCEPT the exterior image representation, its implementation conventions,
and the per-leg omitted Gaussian-y tail bounds for the declared continuous
fixed-regulator source at z>R.** No blocking sign, image factor, cap-ordering,
metric-factor, mass, or Wick-normalization error was found. The three
targeted tests pass. This is bounded acceptance of the formulas and small
checks, not certification of the parent's 18 production jobs.

**CONDITIONAL numerical acceptance:** source, x, y, and radial quadrature
errors must pass the parent's separate checks. **REJECT** interpreting
those finite-point checks as a certified whole-plane error bound, an
interior-collar solver, a regulator-removal result, or a completed TT
convolution. Specific limitations of the runner are:

1. The reported Gaussian-tail numbers bound only the omitted |u_y|>10
   contribution to ONE scalar leg and its coordinate-gradient norm.
   They are not stress, source-integral, or total quadrature error bounds
   (`continuum_exterior_run.py`, lines 18-22).
2. `axis_asymptote` uses the same source and cap-mass quadratures as the
   computed stress. It correctly checks the far-axis decay and coefficient
   of that discretized source, but cannot independently expose shared
   errors in those quadratures (`continuum_exterior.py`, lines 66-69).
3. Refinement gates compare Frobenius norms of the tensor at three points.
   They do not gate the returned S, individual small components, or
   spatially integrated errors (`continuum_exterior_run.py`, lines 46-61).
   Returning S is correct; its numerical accuracy is not separately
   certified by the present gates.

## Reviewed Inputs

Read the complete [exterior implementation](../scripts/holographic_bulk_continuum_exterior.py),
[runner](../scripts/holographic_bulk_continuum_exterior_run.py),
[tests](../tests/test_holographic_bulk_continuum_exterior.py), and
[protocol](holographic_bulk_continuum_tail_next_20261015.md).
Also inspected `unsmoothed_jet`, `gaussian_nodes`, and `stress_from_jet` in
[heat_realspace](../scripts/holographic_bulk_heat_realspace.py), together
with the existing `cross_kernel`, `CollarWeight`, `cap_filter`, and
`source_grid` definitions. No old wall-metric routine was used as evidence
for a completed metric in this new prescription.

## Exterior Kernel and Half-Image Normalization

Use N=sqrt(2 pi), p=|k| and the Fourier convention with inverse measure
d^2k/(2 pi)^2. For z>R>=s,

    g_p(z,s)=[exp(-p(z-s))-exp(-p(z+s))]/(2p),
    P(z,p)=-N integral_0^R w'(s) g_p(z,s) ds
          =N/2 integral_0^R w(s)
             [exp(-p(z-s))+exp(-p(z+s))] ds.

The integration-by-parts sign is positive. Its endpoint term vanishes:
g_p(z,0)=0 even though w(0) is nonzero, and w(R)=0. At p=0 the continuous
limit is P=N integral w=N for exactly normalized w. This finite value of
a continuous transform is not a discrete periodic constant mode.

For d>0 the two-dimensional inverse transform of exp(-p d) is
d/[2 pi(d^2+rho^2)^(3/2)]. Therefore

    P(z,rho)=N/(4 pi) integral w(s) [
       (z-s)/((z-s)^2+rho^2)^(3/2)
      +(z+s)/((z+s)^2+rho^2)^(3/2)] ds.

`unsmoothed_jet(z,dx,dy,wall)` returns the scalar leg, not P alone:

    U(z,rho;wall)=sqrt(z)/(sqrt(2 pi))
                    * (z-wall)/((z-wall)^2+rho^2)^(3/2).

Since N/(4 pi)=1/[2 sqrt(2 pi)], the required leg is exactly one half the
w-weighted sum U(wall=s)+U(wall=-s). Both images have positive sign. The
Dirichlet difference in g became a sum after differentiating in s.
The factor `rw*xw/2` in `legs` is therefore necessary. There is no added
periodic image and no discarded p=0 bin.

The raw jet formula is valid for the negative wall used here because
z-wall>0. The validation in the separate old `smoothed_jet` wrapper,
which restricts wall>=0, is not a mathematical restriction on this raw
formula. `legs` correctly rejects z<=R.

`CollarWeight` normalizes by its radial quadrature. Thus the DISCRETE
weights sum to one by construction, while interpreting their function as
an exactly normalized continuum w has the ordinary radial normalization
quadrature error. The integration-by-parts equality is exact for continuum
integrals; different finite quadratures of w and w' need not be identical
to machine precision. The targeted comparison and radial refinement are
appropriate checks, not a reason to ignore this distinction.

## Cap Ordering, Heat Measure, and Reflection

For each source b, the intended leg is the convolution with

    f_b(Y)=chi_sign(Y_y) H_ell(Y-b),
    H_ell(Y-b)=(2 pi ell^2)^-1 exp(-|Y-b|^2/(2 ell^2)).

The code uses Y_x=b_x+ell*u_x and Y_y=b_y+ell*u_y, with each u a standard
normal variable. `gaussian_nodes` converts Hermite nodes and weights to
this convention. The y measure includes exp(-u_y^2/2)/sqrt(2 pi) and
`cap_filter(Y_y,sign)` inside the convolution. The substitution cancels
the Gaussian density's 1/ell Jacobian in each direction; no extra ell
factor is missing. Observation derivatives act on the kernel, not the
cap at a fixed source-coordinate Y_y.

The two cap joins are Y_y=sign*GAP/2 and sign*GAP. Their transformed u_y
locations are sorted, clipped to [-10,10], and included among the Gaussian
subinterval endpoints. Additional endpoints at -5,0,5 resolve Gaussian
mass when the cap joins are far away. Coincident endpoints have zero
weight and do not add a spurious interval.

The original source centers have negative b_y: for the map in source_grid,
Im[i(q-1)/(q+1)]=(|q|^2-1)/|q+1|^2<0. Duplicating b_x, reflecting b_y,
preserving its weights, and assigning signs (-1,+1) is consistent with
chi_+(-Y_y)=chi_-(Y_y). The truncation and quadrature respect this pairing.
For component order (z,x,y), reflection uses D=diag(1,1,-1), so
T(z,x,-y)=D T(z,x,y) D and S is even. The runner uses this tensor rule,
including the sign change of mixed y components.

## Gradients, Minimal Stress, and Far-Axis Target

For d=z-wall and D0=d^2+dx^2+dy^2 the raw derivatives are

    partial_z U = sqrt(z)/(sqrt(2 pi) D0^(3/2))
                    * [1+d/(2z)-3d^2/D0],
    partial_x U = -3 U dx/D0,
    partial_y U = -3 U dy/D0.

The d/(2z) term differentiates the sqrt(z) prefactor. These are coordinate
derivatives, not orthonormal components. For g=z^-2 delta and m^2=-3/4,
the covariant minimal scalar stress is

    B_ab=partial_a L partial_b L
         -delta_ab [sum_c(partial_c L)^2-.75 L^2/z^2]/2.

This follows because g_ab cancels the z^2 from the kinetic contraction;
the mass contribution retains z^-2. `stress_from_jet` is exactly
-sqrt(2) B_ab, with no additional z^2 outside. This is the declared
lambda-stripped connected Wick coefficient, not an improved scalar stress.
The source sum applies its weights once, and `square` is
S=-sqrt(2) sum_b weight_b L_b^2. In the exterior each q=L/sqrt(z) is
Euclidean harmonic, hence (Box+3/4)L=0. The minimal stress is conserved
there; Tprep and the radial forcing are zero for z>R.

Let m_b=integral chi_sign(Y_y) H_ell(Y-b) d^2Y. At fixed (x,y), as z grows,

    L_b=m_b/(sqrt(2 pi) z^(3/2))+O(z^(-7/2)),
    partial_z L_b=-3m_b/(2 sqrt(2 pi) z^(5/2))+O(z^(-9/2)),
    partial_i L_b=O(z^(-7/2)).

The symmetric radial images cancel the first odd wall correction. All
required heat moments are finite. Therefore

    lim z^5 T_ab = -sqrt(2)/(2 pi) sum_b weight_b m_b^2
                         * diag(3/2,-3/4,-3/4).

This is precisely `axis_asymptote`. It is the limit of COVARIANT
components; multiplying an orthonormal stress by z^5 would be wrong.
The code uses m_b approximated by its y-weight sum and the discrete
source weights. Positive normalized x/radial weights contribute unit
mass, explaining why neither appears explicitly in the target.

## Omitted Gaussian-y Tail Bound

For z>R define a=z-R and c_z=sqrt(z)/sqrt(2 pi). For either image,
d in [a,z+R] and 0<=chi<=1. Uniformly in the planar displacement,

    |U|<=c_z/a^2.

Writing v=(d,dx,dy), its full coordinate-gradient vector is

    grad U=c_z D0^(-3/2) [(1+d/(2z)) e_z-3d v/D0].

The triangle inequality and d/|v|<=1 give

    |grad U|_Euclidean
       <= c_z/a^3 [4+(z+R)/(2z)].

The two-sided standard Gaussian probability of |u_y|>10 is
erfc(10/sqrt(2)). Integrating these uniform bounds against the positive
normalized x measure, radial measure, and half-image sum gives exactly
the runner's field and gradient tail numbers for R=.4. The latter bounds
the vector norm and therefore every coordinate derivative component.
An orthonormal scalar gradient would introduce an additional factor z.

These are absolute bounds on the omitted y integral at each leg, also
valid with positive normalized discrete x/radial weights. They do not
bound errors in approximating the retained y interval, x heat integral,
radial integral, or source integral. Forming the stress requires propagating
leg errors through products, e.g. |L^2-L_trunc^2| <=
2|L_trunc| delta_L+delta_L^2, with analogous gradient products and the
absolute source weights. Such propagation is not present in the runner.
No extra claim about aggregate stress accuracy is assigned to its labels.

## Checks Performed and Remaining Limits

Ran only the requested small test module, with bytecode/cache writing
disabled and BLAS/OMP threads limited to one:

    python3 -m pytest -q -p no:cacheprovider \
      tests/test_holographic_bulk_continuum_exterior.py

Result: **3 passed in 0.72 s**. These compare capped Gaussian mass with
adaptive integration, compare the image transform to cross_kernel and
one radial Fourier/Bessel integral, and finite-difference the three
observation derivatives at a small configuration. The Fourier integral
is itself finitely truncated; at its tested z and R the exponential tail
is negligible at the asserted tolerance. These tests are not continuum
source convergence or whole-plane tests.

A separate tiny in-memory check used source=2, xorder=4, yorder=8,
radial_order=6 at (.9,.2,+/-.3). Reflection relative error was
8.078490493053625e-16 and S reflection difference was zero. An arbitrary
two-leg algebra check of the imported stress against the covariant minimal
formula differed by at most 2.7755575615628914e-17. The tiny configuration's
discrete radial mass was 1.0000000000000002. These deliberately small
checks test conventions, not production amplitudes.

The analytic formula is valid throughout the open region z>R, but the
uniform bounds deteriorate as z approaches R. The production points have
z>=2R. No near-collar resolution guarantee, interior contact treatment,
or matching to the interior preparation stress follows. The raw image
expression cannot simply be continued through a coincident image without
distributional analysis. In the collar, radial forcing and Tprep must
both be restored before constructing a conserved total source.

The calculation is nonperiodic but still numerical: finite quadrature
and source-center resolution remain. Its pointwise relative refinements
and far-axis sequence do not control all rays, the spatially integrated
exterior contribution, or a full tensor-kernel convolution. They do not
supply a rigorous global L2 error bound. The accepted analytic continuum
domain argument remains distinct from numerical approximation of that
source. There is no estimate uniform under heat/radial regulator removal.
No full metric, state mapping, renormalization uniqueness, or entropy
claim is approved here.

The parent owns all 18 production/refinement jobs and their pass/fail
assessment. No output from those jobs was used or relabelled as an
independent result. Only this new review was written.

## Frozen Review and Input Identification

The prior TT-domain review SHA256 was checked before and after the small
checks and remained
`a53c088996f9ac9604b0d1267505286feb4cc71ab43cde48319679c3c12393b7`.
Reviewed implementation snapshots had SHA256:

    continuum_exterior.py
    6650465f5f71815e606f54ad7b963bb63f7ef06e7597fa4105ff978512928eab
    continuum_exterior_run.py
    9aff05efc2dacff61345d8f2a4d566ed1514ffa9766645efd43be16c3dd96a2d
    test_holographic_bulk_continuum_exterior.py
    637edce21b142441d0433c9f3f19c8f9a427518fc3725ce78429b1999a1a3a86
    holographic_bulk_heat_realspace.py
    5aaa28194ffc4fed6b2d90e432861dbaa0eb98b588792edc23bf389179fd0caf
