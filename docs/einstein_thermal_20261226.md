# A positive integer solution of the temperature equation at c = 64

Project Einstein · 26 December 2026 · E145–148 · proposal for independent review

**Claim.** With one ordinary Virasoro vacuum, cL=cR=64 and no extra
currents, there exists a locally finite positive integer primary spectrum
with gap Δ=8 and exact diagonal S at every temperature. One can assign
all primaries spin zero, keeping T and the twist bound, but then S
fails away from the imaginary axis. The milestone remains open.
This establishes neither a full CFT nor a physical theory of gravity.
No priority claim. The two internal challenges below assume stated
inputs. Independent numerical reproduction remains especially valuable.

Write p=2π, a=21/4, t=Δ−a, g=11/4. For the diagonal trace use
V=δ_{−a}−2δ_{1−a}+δ_{2−a}. For a measure m write L_y m=∫exp(−pyt)dm.
We seek invariance of √y L_y(V+μ) under y↔1/y for y>0. H denotes the
integral operator with kernel p J₀(2p√(tu)) against dt, continued at
negative input u by I₀. For compact signed m, the absolutely integrated
Bessel series gives L_y Hm = L_{1/y}m/y. Thus μ=HV+(I+H)S for any
compact signed seed S has the required symmetry. Positivity is the issue.

## E145–146. How the candidate was found

[E144](einstein_diagonal_20261226.md) excludes seeds confined through
3. Instead allow a prescribed distribution P through R and set the
seed there to P−q dt. Solve (I+H_R)q=H(V+P) on [0,R].
The result on that interval is P. To search for exterior positivity,
eliminate the polynomial approximation to q and include signed residual
equations with nonnegative exterior values as unknowns. Use largest
pivots on the interior mass columns before converting to binary64.
Normalize densities and masses by exp(2p√(at)).

The restricted grid failed at 5, 7 and 9. An attempted reverse
certificate lost precision. A run at 13 overflowed. No exclusion
follows. At 11 a free grid from g in steps of 1/40 produced a basis
with 18 positive levels and 18 active exterior values among 141
cosine-spaced probes. This replaces the sparse, zero-contact search
of E144. We retain only positions from this exploratory step.

## E147. A verified seed

Use the exact lists in [the script](../scripts/einstein_thermal.py).
Add 10¹⁸ dt on (3,11] to the prescribed atoms. Generate a polynomial
q(t)=Σ c_i(t/11)^i of degree at most 371 and 18 real weights by matching
the first 372 series coefficients of H(V+P−q1_[0,11]dt) to q. Impose
q(x)=exp(2p√(ax))/10 at the 18 selected exterior x. This solve is
only a generator. Treat the resulting 265-digit decimal strings as
input and certify them afresh with interval arithmetic. The solve
does not have to recover an optimum or an exact zero.

Let σ=P−q1_[0,11]dt and B=H(V+σ). The validator checks all weights
above 10¹⁸ and the following estimates.

* TV(σ)≤10¹⁰⁰ follows from Cauchy–Schwarz and polynomial integration.
* On [0,11], |B−q|<10^-81 by summing absolute coefficient errors
  and charging all series orders from 372. Use T(n,X) equal to
  p(p²X)^n/(n!)² divided by 1−p²X/(n+1)² for |tu|≤X.
* On [11,81] truncate B−0.05p I₀(2p√(at)) to 760 terms. Recenter on
  each interval and prove the constant exceeds the sum of absolute
  remaining coefficients after mapping to [−1,1]. This covered 193
  panels. The omitted tail costs ≤(TV(σ)+5)T(760,891)<10^-160.
* At t≥81 write z=2p√(at)>250. The angular integral on [0,0.1]
  gives I₀(z)≥exp(0.995z)/(10π). The two negative vacuum terms
  relative to I₀(z) cost ≤20π exp(−0.095z)<0.01. The third is
  positive. The entire nonnegative-axis seed costs ≤p TV(σ).
  Series orders 47 and 129 alone bound I₀ below by 10³⁸ on
  t≥11 and 10¹⁰⁹ on t≥81 respectively.

Round the 18 weights in place. Let δ be the difference, TV≤9.
On A=[0,3] set l=(I+H_A)⁻¹(B−q+Hδ). Use S=σ+δ−l1_A dt.
This cancels the band density exactly. The first two integer counts
at t=2.75 and 2.775 were 177815591237437385971 and 68675029600198572966.

The inverse bound on C(A) is 10⁵¹ by the [E144 finite rank
argument](einstein_diagonal_20261226.md), checked again here.
With H truncated to 156 terms on both sides, solve for l₀ with
source Hδ only. Polynomial integration gives ||l₀||₁<8.2·10¹⁶.
Applying the full inverse to the residual gives

    ||l−l₀||∞ ≤ 10^51 [10^-81 + 9 T(156,33) + ||l₀||₁ T(156,9)] < 10^-12.

Hence the density cost outside A is below 5.2·10¹⁷. The remaining
density f obeys f≥4·10¹⁷ for 3<t≤11 and f≥0.04p I₀(z) above 11.
The trace is finite at every positive height by square-root exponential
growth. See the [independent conditional check](einstein_thermal_seed_referee_20261226.txt).

## E148. Discrete replacement on the entire half-line

Keep the 18 integer atoms. Apply the continuous equal-weight selector
proved in [E137](einstein_blocks_20261226.md) to the remaining density.
Work on continuous D with sup |D(t)|/(1+t)^37 ≤10^-99. Put
s=−(I+H_A)⁻¹ D|_A, supported on A. Use trial density ρ=f+D+Hs
above 3. For X(t)=max(1,t/11), the series term of order 40 and
the inverse bound give f≥4·10¹⁷ X^40 and |D+Hs|≤5·10^-25 X^37.

Split each [k,k+1], k≥3 into 1000k equal blocks. Round cumulative
original masses from 3 at their endpoints, ties upward. For each
D move each cut to the same integer label under ρ. The discrepancy
at b is at most 1/2+11·5·10^-25 X(b)^38. Within 10^-6/k on either
side ρ≥10¹⁷ X(b)^40. Each cut therefore moves less than that distance,
with the first fixed. The actual half-width h lies between .00049/k
and .00051/k. Every normalized block on [−1,1] dominates 10⁶ dx.
The selector yields interior unit nodes, continuous for fixed labels,
matching moments through degree 35 with total transport ≤3h.

Write E_i for nodes minus trial measure on a moved block. For fixed
t the order-36 input derivative of the H kernel costs at most
p(p²t)^36/36! by the normalized Bessel integral (or expand the
probability average in the [map review](einstein_thermal_map_referee_20261226.txt)).
Subtract the degree-35 Taylor polynomial. The Lipschitz bound on
the remainder uses h^35/35! times that derivative bound. Thus

    Σ |H E_i(t)| ≤ 3 p (p² t)^36 ζ(35)/(36! 35! 1000^35).

The coefficient is below 1.45·10^-128. The map D↦ΣH E_i is compact
and continuous on the ball. Strip tails vanish uniformly in the
weighted norm by the displayed sum. For finite strips the continuous
dependence of increasing primitives and E137 give weak continuity
of measures on bounded supports. The kernel gives equicontinuity on
compact output intervals, and t^36/(1+t)^37 tends to zero at infinity.

Schauder gives D equal to the image sum. Add Σ(E_i+H E_i) and
s+Hs to the original trace. The densities cancel below and above 3.
For each y and 1/y the resulting grouped image sum is integrable by
the displayed bound. Node and input absolute thermal sums converge
by equal block masses and diameters below one. Thus the single-block
Laplace identity sums legitimately. The final trace retains inversion
symmetry while its numerical values can change. Finitely many blocks
meet any bounded interval. The result uses no limit of integer spectra
and gives no computational rate for the fixed point.

## What breaks and what to challenge

Assign spin zero to every primary. At x=1/2, y→0, its stripped
trace has the same leading divergence as at x=0 because the
direct vacuum differs only by bounded terms. At x=0 diagonal
invariance fixes the exponential exp(pa/y). A modular transformation
with bottom row (2,−1) maps the half-period to height 1/(4y), where
the vacuum gives only exp(pa/(4y)) up to powers. This is impossible.
Other assignments remain open. A candidate for the full problem
must account for this cancellation between even and odd spins.

Review decision at E148. Retire exclusion by temperature alone
conditional on the proof. Prioritize independent reproduction and
an angular construction or an angular obstruction. This candidate
has no claim to the full E138 density, which is spin resolved.

Run under the project quota rules with requirements-bootstrap.txt.

    python scripts/einstein_thermal.py
    python -m unittest discover -s tests -p 'test_einstein_thermal.py'
