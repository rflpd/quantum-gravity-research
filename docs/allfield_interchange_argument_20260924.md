# Local proper-time interchange argument for the restricted family

Date: 2026-09-24. Previous batch: progress, numerical integration of the
assembled covariant mixed current. This batch addresses the mathematical
interchange question locally. It does not independently recompute that current.

## Precise domain

Use the SAME diagonal Euclidean profiles and perturbations:

    x in [39/100,41/100], epsilon,eta in [-1/100,1/100]
    g00=2+x+x^2/3+epsilon*(1+x^2/3+x^3/7)
    g11=1+x^2/7, g22=3-x/4+x^2/5, g33=1
    A_y=x+x^3/9+eta*(2-x+x^3/5).

The nonzero orthonormal field block has frequency
f=A_y'/sqrt(g11*g22). The other two-dimensional block has frequency zero
identically, not a small nonzero frequency divided numerically by itself.
The two block planes are fixed on this family. We make no assertion here
about general rotations, rank-changing families, Lorentzian electric poles
or the complete black-hole perturbation space.

`scripts/allfield_interchange_domain.py` bounds the polynomials using exact
rational endpoint inequalities, without numerical sampling. It proves
2.4<g00<2.5, positive g11,g22,A_y', and1/2<f<7/10 throughout the box.
For example its exact frequency-squared enclosure is

    189867441483783/526160044300000 < f^2
      < 1786809428108047/4711674742200000.

Strict bounds leave an open neighborhood for the finite coordinate-jet
partial derivatives used in the scalar-action boundary formulas. All
polynomial profile derivatives and rational metric contractions needed at
any fixed finite derivative order are bounded on a sufficiently small compact
neighborhood. This does not require solving any field equation.

## Small proper time

Let K(t) be the retained scalar kernel including its +tR/12 subtraction.
At t=0, the coincident matrix functions have B=-I/6, dotB=G_F=0,
ddotB=-2I,dotG_F=0 and determinant1. Thus the Ricci term contributes
-tR/18 and the explicit Riemann term -tR/36, using
sum R_maam=-R. Their sum is -tR/12 and cancels the subtraction exactly.

The next curvature terms are O(t^3): the determinant and even coincident
functions have even expansions, whereas dotB and G_F start at O(t).
The explicit F-R term and H term carry t^2 times an odd function, and the
gradient-square term carries t^3. All apparent zero-frequency singularities
in the Green functions are removable. Their Taylor coefficients are smooth
in the field/metric jets, and the separated functions' coefficients are
uniformly bounded over u in [0,1]. Consequently

    partial_parameters^n K(t) = O(t^3), t -> 0,

uniformly on the compact domain, for every fixed finite n. The same is true
after the finite coordinate-jet partial derivatives and spatial derivatives
used to construct the canonical boundary potential and mixed current.
Multiplication by exp(-t)/t^3 therefore leaves a locally bounded integrand.
This statement uses the retained subtracted kernel, not an unrenormalized
effective action. Omitting the +tR/12 term invalidates this cancellation.

## Large proper time

For t>=1 put z=tf>=1/2 and d=1-2u with |d|<=1. The separated high-block
functions are combinations of powers of1/z and

    sinh(zd)/sinh(z), cosh(zd)/sinh(z),
    sinh(zd)/cosh(z), cosh(zd)/cosh(z).

Their absolute values are bounded by1, coth(1/2),1,1 respectively. Every
fixed-order z derivative is bounded uniformly in u: differentiating the
numerators produces powers of d bounded by1, while denominator derivatives
produce bounded coth/tanh factors on z>=1/2. Rational1/z factors and their
derivatives are bounded there. Terms linear in z in ddotB,dotG_F and
z*coth(z) grow at most linearly. The zero block uses the exact bounded
free-field polynomial formulas in u.

Thus each Green function and its n-th parameter derivative is bounded by
C_n*(1+t)^(1+n); the rank-two determinant has the same conservative bound.
Spatial/jet differentiation only supplies finitely many additional parameter
derivatives and bounded coefficient factors. The kernel contains at most
three Green functions, an explicit t^3 prefactor, and one determinant.
For some finite constants C_n this gives the deliberately loose bound

    |partial_parameters^n K(t)| <= C_n*(1+t)^(7+n), t>=1.

The field-independent subtraction satisfies this bound too. No term has
uncancelled positive exponential growth on this restricted Euclidean domain.
The same argument bounds every finite derivative combination needed by the
canonical current, increasing n if necessary.

## Consequence and limits

Together the two regimes provide an integrable majorant: a constant on
0<t<=1 and C_n*exp(-t)*(1+t)^(7+n) on t>=1. Dominated differentiation
therefore permits the finite parameter, coordinate-jet and spatial derivatives
used here to pass through the EXACT proper-time integral of the retained
action on this domain. Uniform u bounds also permit the finite u integral
and these derivatives to be interchanged. This is a local argument for the
specified family and canonical variational construction, not a claim that
every QED or quantum-gravity action has this property.

The constants C_n are not evaluated. The argument supplies existence of an
integrable majorant, NOT a numerical bound on the saved t>90 tail, finite-
difference bias, or quadrature errors. It also does not establish that every
implemented covariant-current component equals the canonical expression at
every t. That implementation comparison remains distinct from legitimacy of
the formal interchange. No new physical prediction or discovery follows.

## Verification and decision

Three tests in `tests/test_allfield_interchange_domain.py` pass: exact
domain/frequency enclosure, rejection of a much wider domain, and exact
arithmetic for the displayed small-t curvature cancellation. These tests do
NOT machine-prove the whole functional-analysis argument. The latter is the
explicit derivation above and remains subject to independent review.

Run: `env OPENBLAS_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_interchange_domain -v`.
The source functions were inspected in `nled_curvature_action.py:coincident`
and `separated`, and the raw operator list in `nled_jet_response.py`.
No frozen source/receipt was modified; no full-suite run or new numerical grid.

Record the restricted formal interchange as analytically justified for this
retained family. Do not call it an independent numerical certificate of the
integrated current or extend it to physical/Lorentzian modes. Next complete
the independent integrated-action/current implementation comparison or assess
the physical-mode extension explicitly; do not add more arbitrary domain boxes.
Background, constraints, order reduction, EFT remainder and observable gates
remain; production stays NO-GO. No jobs/downloads/discovery; source ledger
4,375,978,153bytes unchanged; full objective active.
