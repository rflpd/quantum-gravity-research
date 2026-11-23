# Static scalar quantum information benchmark

September 30, 2026. Frozen before benchmark execution. Implements step 3
of the [approved successor goal](holographic_quantum_extension_goal_20260930.md).
This is reproduction of known physics, not a discovery or a dynamical result.

## Model and observable

AdS radius and hbar are 1. Einstein gravity has G_N << 1. At quadratic
order add one real, minimally coupled free scalar with Lorentzian action
-1/2 integral sqrt(-g) [(grad phi)^2 + m^2 phi^2]. Background phi=0.
Primary benchmark: Delta=3/2, m^2=Delta(Delta-2)=-3/4, above the AdS3
Breitenlohner-Freedman bound -1. Impose standard quantization: the
z^(2-Delta) boundary source is zero, normalizable behavior z^Delta.
Choose the AdS-invariant vacuum by Euclidean regularity, with reflecting
AdS boundary conditions. Do not substitute alternative quantization.

Boundary intervals A=[-R_A,R_A], B=[r-R_B,r+R_B] lie on t=0. Their cross
ratio is x=4 R_A R_B/[r^2-(R_A-R_B)^2]. Work at x << 1, strictly below
the classical disconnected/connected transition x=1/2. The observable is
the scalar-sector order-G_N^0 contribution to I=S(A)+S(B)-S(A union B).
An explicit microscopic dual CFT/string completion is NOT constructed.
Other quantum sectors are not computed. Assuming no lighter fields, the
Delta=3/2 scalar leads over stress-tensor exchange in small x, but this
does not make its full one-loop answer equal to the full theory's answer.

The FLM correction contains bulk entropy, metric-backreaction area change
and local renormalization terms (1307.2892v2, printed Eq2.12). On the
disconnected branch, local surface terms cancel in this mutual-information
combination (printed Eq3.16). We test the remaining leading coefficient,
not individual renormalized entropies or the quantum-shifted transition.

## Target and independent arithmetic

Agon and Faulkner 1511.07462v2, printed Eqs3.15-3.17 and section4,
give the leading long-distance term. In the cross-ratio convention above,

```text
I_scalar = b(Delta) x^(2 Delta) + higher powers,
b(Delta) = sqrt(pi) Gamma(2 Delta+1)
           / [4^(2 Delta+1) Gamma(2 Delta+3/2)]
         = (1/2) integral_-infinity^infinity
                    [2 cosh(s/2)]^(-4 Delta-2) ds.
```

The primary target is b(3/2)=1/280. This coefficient is not fitted.
Using x rather than 4 R_A R_B/r^2 changes higher orders for unequal radii;
the leading formula is not an exact finite-x mutual information.

Independent integer-replica control for p=2 Delta in {3,4,5}:

```text
S_p(n) = sum_(j=1)^(n-1) csc(pi j/n)^(2p)
       = -Res_(z=0) [(n cot(nz)-cot(z)) csc(z)^(2p)]
b(Delta) = S_p'(1)/2^(2p+1).
```

Construct the polynomial using the residue and exact Bernoulli coefficients,
not interpolation or a stored formula. Compare with direct sums at n=2..12.
Analytic continuation assumes the physical replica prescription; integer
checks alone do not establish uniqueness. The positive sign follows from
I_n=(log Z_AB+n log Z-log Z_A-log Z_B)/(n-1). Printed intermediate
1/(1-n) signs in 1511.07462v2 conflict with its positive final coefficient;
retain the source unchanged and test the sign through this definition.
This is a local consistency observation, not an author-confirmed erratum.

## Bulk propagator route

Derive the AdS3 Euclidean radial Green function by its differential equation,
normalizable boundary behavior and unit short-distance flux:

```text
G_Delta(d) = exp[-(Delta-1)d]/[4 pi sinh(d)]
G'' + 2 coth(d) G' - Delta(Delta-2) G = 0, d>0
lim_(d->0) -4 pi sinh(d)^2 G'(d) = 1.
```

For equal radial positions z and boundary separation D=2 cosh(s/2),
d=2 asinh[D/(2z)]. Define K_z(s)=2 pi z^(-2 Delta) G_Delta(d).
It tends to D^(-2 Delta). Evaluate

```text
b_z = (1/2) integral K_z(s)^2/[4 cosh(s/2)^2] ds
b_z = b(Delta) - 4 Delta b(Delta+1/2) z^2 + O(z^4).
```

The second line is our pre-run expansion of this regulator, NOT a new
physical quantum correction. Check its coefficient independently. b_z
itself is a regulated asymptotic-kernel check, not finite-cutoff physical
mutual information. This does not compute a full two-region density matrix,
replica determinant or independent proof of the FLM dictionary. It checks
the propagator normalization feeding the published leading-coefficient route.

## Fixed coverage and gates

- Dimensions {1.25,1.5,2,2.5}; 50 decimal digits, repeat quadrature at 70.
- Integrate over |s|<=20 with fixed breakpoints 0,1,3,8,20 and reflection.
  The omitted coefficient tail is <=exp[-(2 Delta+1)*20]/(2 Delta+1).
  Require relative integral/gamma agreement <1e-24 and precision change <1e-40.
- Replica polynomials p={3,4,5}, direct sums n=2..12: relative error <1e-40;
  the symbolic n->1 coefficient must equal the gamma expression exactly.
- Green function radial equation residual and unit-source flux exactly zero
  after symbolic simplification (flux minus1).
- Primary Delta=1.5, z={.02,.01,.005,.0025}: coefficient bias negative,
  decreases with z, finest relative bias <2e-5; successive bias ratios in
  [3.95,4.05]; regulator-expansion coefficient agrees within .002 relative.
- Equal radii R_A=R_B=1, r={8,12,20}: classical area comparison selects
  disconnected surfaces; leading scalar estimate positive. Doubling all
  lengths leaves x and the leading estimate unchanged.
- Two deliberate errors must be rejected: omit pair-count factor1/2
  (coefficient doubles); use wrong replica-sign convention (negative MI).
  These test implementation sensitivity, not unknown quantum theories.

Use existing mpmath/SymPy libraries, no new packages, no full covariance
lattice or high-volume parameter scan. Reports are exclusive-create with
source/script/protocol hashes. Exact report replay and focused unit tests
are required. Existing classical completion audit must still replay.

## Feasibility boundary

Success here licenses planning a quantum-state evolution calculation; it
does NOT qualify plugging b(Delta) into the old single-interval QNEC model.
Before dynamical numerics: specify an in-state and its two-point function,
its evolution, covariant wedge regions and disconnected branch, and prove
which local terms still cancel. A complete entropy/QNEC result additionally
requires renormalized stress and same-order metric response. Literature
already contains dynamical local-quench quantum calculations (2004.15010v3);
"add time dependence" is not itself a novel question.
