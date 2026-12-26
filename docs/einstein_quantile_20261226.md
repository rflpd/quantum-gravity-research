# Closing the high-energy tail by quantiles

Project Einstein · 26 December 2026 · E135–136

**Conditional result.** At this fixed charge we can replace the
entire continuous spectrum above Δ=42.25 by positive integer
primary counts, retaining exact modular invariance and the prescribed
low-energy gap. This holds for the signed E108 construction.
The failure is confined to 8.25<Δ<42.25, which still contains
continuous weights and negative mass. No positive full spectrum,
CFT, gravity dual or physical discovery is established.

## Setup

Use the [E108–109](einstein_edge_floor_20261226.md) signed modular
trace as input. All its hypotheses remain in force, including the
continued kernel, E28 arithmetic inputs and absolute thermal variation.
At cL=cR=64 write p=2π, t=Δ−21/4, g=11/4, and use a separate measure
for each signed integer spin J, j=|J|. The nonvacuum has t≥max(g,j).
Parity is imposed on this construction. The unit Virasoro vacuum
is unchanged. The input has exactly 166000000000000000000 scalar
copies at t=g in the band t≤3, no threshold atom, and negative scalar
mass below −9·10²² on (3,3.05]. At t≥37 it has only density f_J
relative to dω_J=dt/√(t²−J²) with

    f_J(t) ≥ 0.005 H(t),    H(t)=exp(2π√(10.5t))/(701+21√t)^(5/2).

The central idea is to round a corrected density. The rounding
error has modular images, which in turn determine the correction.

[Chang, Liu and Ma, §2 and §§3–5](https://arxiv.org/pdf/2609.39930v2#page=13)
use integer quadrature and modular repair recursively, with
successively protected regions and quantitative positivity conditions
at large central charge. Our construction uses their low-band
machinery through E108. Here the protected band is fixed at 3,
the cell replacements are simultaneous and a signed intermediate
region is allowed to change. Neither their large-charge conclusion
nor an unproved schedule is applied at this charge. No priority claim.

## E135. Unit masses and their modular images

Choose T≥37. Above A_J=max(T,j), suppose a trial density ρ against
dω_J is at least 0.0025 H and has absolutely convergent thermal
mass. Its density against dt is ≥H(t)/(400t)>1. Split each row
at the unique consecutive integer values of the cumulative mass
from A_J. This yields intervals [a_i,b_i] of mass one, sharing
only null endpoints. Denote the restricted measure by μ_i, its
mean energy by m_i and its width by w_i≤1. Set ν_i=δ_(m_i)−μ_i.
The centers lie strictly in their cells. The thermal mass of the new
unit atoms is bounded by the old one by Jensen. Atoms above R come
from cells above R−1. Local finiteness follows from finite mass on
bounded energy intervals and the spin bound. Replacing each sign
separately preserves pairing and integrality even under collisions.

By Cauchy–Schwarz, w_i²≤∫_cell 400t/H(t) dt, since the other
integral is bounded by the cell mass. Summing over both signs gives

    W=Σ w_i² ≤ 1200 I₂(T),      I_r(T)=∫_T^∞ t^r/H(t) dt.

This uses at most 3t rows, including the scalar once. For x=√T,
α=2π√10.5 and 0≤r≤4, change variables to √t. Bound the log
derivative of the polynomial factors by (2r+1+5/2)/x to get

    I_r(T) ≤ 2x T^r / [H(T) (α−(2r+1+5/2)/x)].

For a twice differentiable test φ, Taylor subtraction gives
|∫φ dν_i|≤w_i² sup|φ″|/8 by the variance bound. Sum the reduced
traces of ν_i over the modular translation cosets, grouping each
cell **before** summing over cosets. At transformed height Y a
cell costs ≤p² Y^(5/2) w_i²/8. The resulting lattice majorant
is locally uniformly summable. Reindexing proves modular invariance.

For an output (t,J) and input (u,k), write

    Φ_q=cos(p√((t+J)(u+k))/q) cos(p√((t−J)(u−k))/q).

With S(J,k;q) the positive-phase Kloosterman sum as in
[E107](einstein_edge_transport_20261226.md), the nonidentity
image density relative to dω_J is

    I_J(t)=2 Σ_i Σ_{q≥1} S(J,k_i;q)/q ∫Φ_q dν_i.

The first two derivatives of cos √x have moduli at most 1/2 and
1/12 for x≥0. Thus |∂²_u Φ_q|≤2p⁴ t²/(3q⁴) even at the edges.
Use |S|≤q. For C=4p⁴ζ(4)/3,

    |I_J(t)|≤(C/8) W t².

The [isolated image check](einstein_quantile_image_referee_20261226.txt)
derives the continuous Fourier kernel from two Gaussian integrals,
then evaluates the periodization. After setting v=√(t²−J²),
t²dω_J=t dv and t≥(j+v)/√2. This proves thermal summability of
the absolute grouped bounds, including scalar zero. The correction
has no hidden threshold mass. For scalar spin I₀(t)/t² extends
continuously to zero by the Taylor series for each cell followed
by uniform summability. Other rows are continuous through the edge.

## Fixed point and convergence

Let D be an even continuous trial image on all closed spin rays,
with norm sup |D_J(t)|/t², using the continuous extension of the
quotient at scalar zero. Work in the closed ball of radius
R_T=(C/8)1200 I₂(T), or the stated upper estimate for this radius.
Let σ(D) be the compact repair below, with total variation ≤M‖D‖.
Its induced density on t≥T is bounded by 6000√t M‖D‖ by E109.
Use ρ=f+D+Rσ(D) on the tail with R the induced kernel. The check

    R_T (T²+6000√T M) / H(T) < 0.0025

ensures the required trial floor, since both ratios to H decrease.
Send D to the actual image I from rounding this ρ. It lies in
the same ball. At a fixed point add the Poincaré correction for
the cells and the compact modular correction to the original trace.
On t≥T the remaining continuous density is exactly

    f + I + Rσ(D) − ρ = 0.

No compact direct term reaches this region. The only surviving
tail is the positive integer set of centers. This is an exact
identity of measures. The subtraction is legitimate under thermal
damping. Neither a sequence of growing cutoffs nor a loss of mass
at infinity is assumed.

For existence one can apply Schauder's fixed point theorem. In the
quotient norm the map is continuous and compact. Indeed, cells
starting above L cost at most (C/8)1200 I₂(L) uniformly. Only
finitely many labels can start below L, using the common upper
measure f+(t²+6000√t M)R_T. Large q cost the tail of Σq⁻⁴
uniformly. At a fixed label the endpoints and means vary continuously
with D because the primitives converge uniformly on compact sets
and have slopes bounded below. Their probability measures are weakly
continuous, with uniformly compact support. On compact output sets
the rescaled kernel extends continuously at zero after subtracting
the constant and the linear term in u, by its Taylor series. Thus
each retained integral is continuous in norm on such sets. For
fixed labels and q, the unscaled integral is bounded by two, so
division by t² controls infinity and all large spins. Weak compactness
of probabilities on a compact interval gives precompact image for
the finite truncations, hence for the whole map. An
[isolated fixed point check](einstein_quantile_high_referee_20261226.txt)
uses the high correction as variable and assumes a bounded lift.

## E136. Low-band feedback bound

Here and below T=37. Use [E28](einstein_repair_20261223.md) on
0<t≤3 in the even conventions. Let P=I+R_band, c the threshold
functional, d=P⁻¹D_band and η=‖D‖. Put z=√(t/3) for the scalar
and z=1 on the other rows. Then b=‖D_band/z‖∞≤9η, ∫z dω<8
including both signs and ‖c‖≤17 on this weighted sup space.
Spin three has no open band and no atom at its endpoint.

Use E108's unit threshold anchor A. In full, with Z=ζ_N on
[6,9], μ=du/u, L(u)=P⁻¹R_band(·,u), ζ=−1−c(L(u)),

    A = [ Z dμ − (∫ L(u) Z(u) dμ) dω ] / ⟨ζ,Z⟩,
    σ(D) = −d dω + c(d) A.

These denote compact seeds before modular completion. The anchor
has no completed band density and threshold one. The first seed
produces −D_band with threshold −c(d), so the net change on the
protected band and threshold after adding D is exactly zero.

The large coefficient bound on the inverse alone gives a poor
estimate. Rebuild E28's normalized basis Φ, G=Φ*Φ and
W=Φ*diag(1/z)Φ using dω with both signs. Take C₀ the midpoint
of U in P_N⁻¹=I−ΦUΦ*. With r=cΦ the interval checks give

    (r C₀) G (r C₀)ᵀ < 50,
    tr(C₀ᵀ W C₀ G) < 2·10⁵³.

The second is the squared integral kernel norm from the input
measure dω to dω/z. Apply Cauchy–Schwarz with ‖D_band‖₂≤√8 b
and multiply by another √8 for output TV. The threshold uses
only the first squared norm. Total entry radii of U below
10⁻⁷⁰ cost ≤8·10⁻⁷⁰ b in the weighted sup norm. E28 gives
inverse norm below 10⁴⁵ at order 225 and omitted operator norm
≤8·10⁻¹⁷⁵. The resolvent identity bounds the inverse change
by 2·10⁹⁰ times this omission. Including the identity terms,

    |c(d)| ≤ (17+√400+10⁻⁵⁰)b < 334η,
    TV(d dω) ≤ (8+8√(2·10⁵³)+10⁻⁵⁰)b < 4·10²⁸ η

for nonzero η. The truncated E108 isolated anchor term, scaled
by the E108 price of absolute value >6·10⁹, has weighted square
<3·10⁷⁸ and direct variation <5·10²⁵. Restoring the integrated L
tail costs <8·(2·10⁻⁵⁷)·5·10²⁵<1. Dividing the sum of these TV
bounds by the price gives TV(A)<9·10²⁹. Thus M=3.1·10³² works.
The [internal lift review](einstein_quantile_lift_referee_20261226.txt)
checked signs, weighted Gram factors and tails conditional on the
numerical inputs. The lead rebuilt the inverse with 285 digits.

## Contraction with moving boundaries

Tighten the trial floor to 0.004 H. Use P₀=250(2+1/T) in place
of 1200 by counting rows more closely. Then the certified ball
radius is ≤4.026·10⁻³⁹, compact seed TV <1.3·10⁻⁶ and the cost in
units of H below 1.5·10⁻⁴⁸. This proves the tightened floor.

Take a segment D_s=D₀+sE in the ball. In one row let G_s(x) be
the trial mass from A_J to x, affine in s, with derivative B(x).
The bounds on D and σ give

    |B(x)| ≤ ‖E‖ (x²+12000 M √x).

Indeed u dω=d√(u²−j²), and √u/√(u²−j²)≤1/√(u−j).
For unit cell n starting with n=0, its integral of φ is exactly

    φ(A_J) + ∫_{A_J}^∞ φ′(u) clip(n+1−G_s(u),0,1) du.

For each fixed cell the integrand vanishes beyond A_J+n+1.
The clipping boundaries each have measure zero in u by strict
increase. Differentiation therefore gives −∫_cell φ′(u) B(u)du,
including for φ(u)=u. The derivative of the barycenter error
is ∫_cell (φ′(u)−φ′(m_i)) B(u)du. No uniform derivative of the
moving endpoints is needed. Its absolute value is at most
sup|φ″| sup|B| w_i²/2 since m_i is in the cell. With r=1+1/T
use b_i≤r u on that cell. Sum the absolute derivative estimates,
then integrate along the segment. The same integrable majorants
control the energy and image tails uniformly. The Lipschitz cost is

    (C P₀ / 2) [r² I₄(T)+12000 √r M I_(5/2)(T)] < 0.373.

Thus the fixed point is unique **within this ball for this rule**.
Iterating from zero gives norm error ≤0.373ⁿ times the ball radius
after n steps. This is an infinite-operator result. The code checks
constants and does not enumerate the resulting infinitely many atoms.
The [slope review](einstein_quantile_slope_referee_20261226.txt)
uses separate rational estimates conditional on the kernel and lift.

## What remains wrong

On (3,3.05] the direct compact and cell seeds are absent. The
E109 induced kernel estimate 6000√t per unit of compact variation
also holds there by the same cosine and continued-term bounds for
0<u≤9, |k|≤2, excluding the direct term. The scalar mass change
is bounded by log(3.05/3) times the sup of the raw image plus this
induced cost, below 0.001. In particular the signed counterexample
still has a large negative scalar mass. Subdivision or finer tail
rounding alone cannot make this particular input positive.

The comparison with E99 concerns exact modularity. The high-spin
adjustment includes its own modular images and a change to the
scalar mean. The signed compact residual prevents transferring the
conclusion to positive spectra. Neither the E134 ratio nor agreement
with a thermal limit was assumed in the construction.

## Replay

Run in Bash from the project root with AGENTS.md guard and watcher,
normal assertions and the pinned bootstrap environment. E28 and
E108 are shared inputs. The four reviews are internal. All 32 targeted tests passed.

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_edge_floor.py
python scripts/einstein_quantile_lift.py
python scripts/einstein_quantile.py
python -m unittest tests/test_einstein_{quantile,edge_floor,repair,signed_gap,theta_tail,cusp}.py
```
