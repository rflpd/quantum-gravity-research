# Actual Modular Source and State Conventions

October 9, 2026. Previous turn: verified progress. This batch returns to
the actual published source/observable rather than another compact bulk
diagnostic. Full reconstruction remains ACTIVE and incomplete.

## Source Dictionary

The archived primary paper
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt),
equations4.2-4.13, uses a Euclidean-source state and a modular-time integral.
Equations4.47-4.52 retain the mixed metric/double-trace correlator and
vertical contours. The code now implements the modular smearing for OUR
fixed preparation in that formula, not a claim that the paper chooses
our specific profile.

Keep the cylinder profile j(s)=exp(-s-1/s-1/(2-s))/(2pi),0<s<2, gap.5,
uniform angular measure and reflected bra. At leading composite dimension3
in d=2, a=tan(pi/8), A=a+i, B=a-i, the exact maps are

```text
q=exp(Y+i tau)=(A z+B)/(B z+A), z=(B-q A)/(q B-A),
s=abs(log|z|)-.5,
D=|dlogq/dlogz|=|4ia z/((A z+B)(B z+A))|,
J_R(tau,Y)=D j(s), with zero extension outside 0<s<2.
```

The source has ONE factor D. The source-coordinate measure transforms
with D², so an integrated insertion carries D³. Adding that Jacobian
again to the pointwise source would double count it. An independent
integration from the original cylinder rule gives total source measure
.011590424745780148; direct Rindler integration at the fine rule gives
.01159042534566736. Their difference is a quadrature diagnostic, not a
changed normalization.

The actual modular source weight is

```text
W_tau(u)=1/[4sinh²((u+i tau)/2)],
m(u,Y)=int_0^2pi J_R(tau,Y) W_tau(u) dtau.
```

It is real and even in u for this reflected real preparation. It remains
compact in source Y but is NOT compact in modular time. This is not the
old compact Lorentzian bump supported at boundary times .7 to1.3.
At u=12, the improved source calculation gives m=-1.25484420499e-8,
-2.43992148439e-8,-2.71265518819e-9 for Y=0,.3,.8 respectively.

## Signs, Normalization and State Families

Our physical action convention is S_E+lambda int J Q. Its normalized
linear density tangent has the minus insertion sign. If j_tan denotes
the coefficient in delta_rho=int j_tan rho Q_E (with centering), then
j_tan=-J_action. The modular formula applied to that tangent gives

```text
delta_K = -int dY du m_action(u,Y) Q(u,Y) + identity term.
```

The identity term enforces normalization and drops out of a commutator.
The paper's displayed density-tangent convention must not be conflated
with the action-source convention. No textual error in the paper is
claimed from extracted equations. The zero-frequency identity
int_R W_tau(u)du=-1 independently fixes this sign in the commuting case.

Our unit composite Q=:OO:/sqrt(2) differs from the paper's non-unit
O^(2)=:OO:. At fixed action, J_paper=J_unit/sqrt(2). Its bilinear source
measure is halved while the non-unit correlator is doubled, leaving the
same observable. Do not add another reflection or identical-particle
factor on top of this dictionary.

Paper S^(2) denotes the SECOND lambda derivative. It is twice the
lambda² coefficient used in our conditional primary-source targets.
The finite-matrix control verifies this explicitly. It does not identify
the pure primary, affine primary/vacuum mixture and Euclidean-source
families. Their global states differ; equality of a regulated tangent
or a particular observable is weaker than equality of those states.
The interacting composite/source prescription and order-G matching
remain required for the full entropy and matter calculation.

## Numerical Evidence and Retained Failure

The [original protocol](holographic_bulk_modular_source_protocol_20261009.md)
and [report](../data/derived/holographic-bulk-modular-source-v1/report.json)
retain all values. NINE of ten gates pass. Global tau-panel refinement
at Y=0,u=6 and12 fails1e-5, with errors1.02349409e-5 and1.05284071e-5.
The failed report was replayed completely and matches, with exit1.

The [followup protocol](holographic_bulk_modular_panels_protocol_20261009.md)
uses exact annulus-level panels rather than a larger global order. At
fixed Y, |z|=r obeys

```text
(1-r²)[(1+a²)coshY-(a²-1)cos tau]+2a(1+r²)sin tau=0.
```

Its roots at r=exp(-.5-s),s=0,.5,1,1.5,2 and reflected roots supply the
partition, retaining the whole circle and zero-source regions. Independent
reconstruction verifies the levels. The [panel report](../data/derived/holographic-bulk-modular-panels-v1/report.json)
passes FIVE of five gates and its full replay (exit0). Maximum20/32
refinement is1.21278256e-7; the largest sparse/dense panel difference
is1.41082457e-11. No old report or threshold was changed.

Qualification: at Y=.8 the declared sparse/dense panel sets coincide,
so that partition comparison is degenerate, not independent evidence.
The nontrivial20/32 order comparison there passes. Its values also agree
with the original DIFFERENT global-panel fine rule to4.53e-10 relative
or better. These sampled tests are not a uniform source error bound.

For 0<tau<2pi, the independent modular Fourier control uses

```text
int du exp(i omega u) W_tau(u)
 = -2pi omega exp(omega tau)/expm1(2pi omega),
omega=0 limit = -1.
```

Direct quadrature agrees to3.15e-11 relative at the declared test points,
with finite-tail bounds retained. For the actual J_R, numerical interior
integration plus exact tails verifies int m du=-int J_R dtau to1.35e-14.
For a tail cutoff L, int_|u|>L |m|du <=2 int|J_R|dtau/(exp(L)-1).
This bounds the SOURCE WEIGHT ONLY, not its product with an unbounded
bulk tensor or its derivatives, and does not remove QES contours.
The analytic inequality uses the exact source mass; substituting the
numerically integrated mass does not produce a certified error enclosure.
The near-roundoff sum rule shares the same tau rule on both sides, so
it checks modular-time integration and tails, not continuum source accuracy.

A faithful three-state matrix test independently compares the derivative
of -log(rho), the spectral modular formula and direct matrix-log differences.
Spectral agreement is2.90e-16 relative, finest matrix-log difference
7.16e-11, and the deliberately wrong sign differs by relative2. Its
lambda² coefficient5.47945416753e-6 and second derivative1.09589083351e-5
differ by exactly the required factor2 to numerical precision. These are
FINITE-MATRIX convention tests, not CFT entropy predictions.

## Analytic Interior Bridge

Using the previously reviewed scalar distribution with the frozen ordering,

```text
f_E(x;tau,Yb)=[2r cosh(Y-Yb)-2sqrt(r²-1)cos(tau-it)]^-3,
C_f(x;u,Yb)=pi sign(t-u) delta''(2r cosh(Y-Yb)-2sqrt(r²-1)cosh(t-u)),
<C_f,W_tau>=2pi partial_t f_E.
```

For fixed interior x, the causal roots are
u=t+/-acosh(r cosh(Y-Yb)/sqrt(r²-1)). Compact source Y support bounds
both roots uniformly on a compact neighborhood of x inside r>1. A
common smooth compact cutoff equal to one near these roots defines the
distributional pairing. The strict tau gap makes W_tau and its needed
derivatives smooth there. Thus source integration and differentiation
can be interchanged in this finite-order distributional pairing; this
is not an assertion of absolute-integral Fubini for delta derivatives.

Define F=int J_R f_E. Then the actual scalar modular continuation is
q_mod=int J_R <C_f,W_tau>=2pi partial_t F. For H=nabla nabla-g and
xi=2pi partial_t, the Killing identity gives H(Lie_xi F)=Lie_xi(HF).
Conditional on the particular continued mixed metric response being
the intended physical commutator, k=3G/sqrt(2) and h_prep=-kHF imply

```text
i<[h,delta_K]> = -k H q_mod = Lie_xi h_prep.
```

This analytic interior dictionary is NOT an identification of the full
inverse-defined response, canonical interacting metric, constraints or
boundary completion. As r approaches1 the root bound diverges, so no
common compact modular-time cutoff controls that limit. The paper's
vertical contours and QES surface contribution therefore remain open.

## Verification and Next Work

Seven new tests and25 existing source/state dependency tests pass (32
total). The entire bulk suite was not rerun; its prior438/439 run retains
the known coarse Ward failure. All13 immediate report provenance entries
match. Both fresh full replays are terminal with their respective retained
9/10 and5/5 outcomes. The
[bounded final review](holographic_bulk_modular_source_review_20261009.md)
is complete, read and its agent closed. It independently checks source
geometry, signs, Fourier integrals, saved matrix and panel controls, and
the distributional interior argument. All batch jobs are terminal.
Internal review is not external validation or novelty certification.
Some comparison summaries do not save their alternate complex values;
the full replays check those computations, not saved-value arithmetic alone.

Review SHA256:
493ea92cce929215e59cce2f6423d0c3b137bb2f4a27695f6f9a7b8b27821a89

```text
original report SHA256
5b1ea343e8af6c360545a214a652178fa911ee22cc544d6f108c85dfd1b176a7
panel report SHA256
8d1a181a12e185293f3376df4eeadd66d690b99b66de874de3cdf5e10904d6fe
```

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_modular_source.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_modular_panels.py --verify
```

NEXT independently match F defined by the actual Rindler source integral
to the frozen prepared scalar and then test whether the particular mixed
metric response has the required physical constraint and boundary data.
Follow the [physical mixed-response plan](holographic_bulk_physical_mixed_next_20261009.md).
Use the actual noncompact modular weight, not the old bump. Retain source
normalization, canonical endpoint/contact prescriptions and QES contours.
No selected entropy plus surface, interacting state map, complete matter/
reference ledger, unfitted replica sum, novelty or unification is claimed.
