# A close spin distribution can conceal a large energy mismatch

## Question and assumptions

Can a spectrum match the spin probabilities at a fixed temperature almost
perfectly, yet require substantial rearrangement of its energies? The
[457-group example](../../../data/derived/einstein/thermal457.json) gives a
conditional separation. If any full spectrum exists, compare it with
this example by weighting primary copies by exp(−πt) and normalizing
each population separately.

* Total variation between their **signed spin distributions** is below
  8.4 × 10⁻¹⁵.
* In **every coupling** of their joint spin and energy distributions,
  more than 42.85% of the probability must change spin residue modulo
  96 or move by more than .05 in t. Requiring identical spins only
  strengthens the mismatch.

This is a fraction of normalized thermal weight. It does not specify how
many primary copies change. The example fails exact crossing. Existence
of another full spectrum, CFT realization and gravitational interpretation
all remain open.

Use the [rectangle conventions](crossing-rectangle.md) for cL=cR=64,
a=21/4, p=2π, t=Δ−a≥max(11/4,|J|), one Virasoro vacuum and signed integer
spin. Require positivity, local finiteness and convergence at all positive
heights. The example pairs both signs. No such symmetry is imposed on
the unknown full spectrum.

## What I tried

Change the low population of the [previous failed example](integer-rectangle.md).
Use the same coarse search, odd derivative basis through degree 55 and
integer recovery, adding scalar crossing at .43, all 49 distinct even
samples x=i/96, 0≤i≤48 at .50, and the previous residue-five square with
**centered** representatives. The 457 equations guide discovery. Refine
the full row basis with repeated singular value conditioning in high
precision before finding positive weights. Round to even counts, take
two energy corrections and round up to the 4⁻⁸⁰ lattice. The verifier
uses only the stored integers and the public polynomial. No exact
vanishing of the fitted rows is assumed.

The new test retains phase information about energy by comparing
characteristic functions at 17 frequencies within each spin residue.
It turns a complex-temperature estimate into a lower bound on how
much probability must move.

## First verdict and evidence

All 6,400 rectangle nodes and the heat and copy caps pass. The maximum
|D| on the grid is below 3.80 × 10⁻⁴¹. Away from it, normalize the
absolute crossing residual by H(0,y). For the square use the signed
difference of direct and reflected charges divided by the direct charge.

| Test | Observed value, rounded |
|---|---:|
| Maximum at y=.50, x=i/96, −48≤i<48 | 1.15 × 10⁻⁴⁸ |
| Maximum at y=.49 on the same angles | 0.022934 |
| Independent point x=.031, y=.46 | 0.032153 |
| Square with centered representatives | −1.27 × 10⁻⁴⁸ |
| Square with 0≤i<96 | −716,224,803 |
| Single point x=95/96, y=.50 | 458,552 |

The last two failures matter. Changing x by one preserves the direct
trace. A finite trial's reflected expression need not be periodic.
This is why we specify the actual representatives in each test. A full
solution must work on both.

### A bound for every full spectrum

At y=.5 set u=k/25 for k=0,…,16. For x=i/96 in the centered range set
b=y+i₀(u−x), c=y+i₀(u+x), where i₀ is the imaginary unit. Write

    f(b) = exp(pa b/2)(1−exp(−pb))
    V(b,c) = f(b)f(c)
    P(b,c) = Σ exp(−p[(t+J)b+(t−J)c]/2)
    L = 2 V(2,2) − V(.5,.5) > 0.

The scalar crossing identity gives P(y,y)=L+2P(2,2).
Differentiation of scalar S at one gives P(1,1)≤C=5·10¹⁴ by the
gap g=11/4. Specifically, divide the negative sum of
(2pt−1)exp(−pt) over signed vacuum terms by 2pg−1.
Bound scalar P(s,s) by E(s)=C exp(−pg(s−1)) for s≥1 and by
[V(1/s,1/s)+C]/s−V(s,s) otherwise.

S continues to the two right half-planes, taking (b,c) to (1/b,1/c)
with prefactor 1/(√b√c). Indeed the gap and |J|≤t give absolute local
convergence. A holomorphic difference vanishing on the physical slice
vanishes first in the separate complexified real coordinates near the
slice and then throughout the connected domain. Use the square roots
positive on the positive axis.

Let A≤B be the ordered real parts of 1/b and 1/c. The modulus of the
transformed primary sum is bounded by E(A). For A≤r≤B one can lower
the larger height to r before applying S to the resulting positive
sum. This gives another upper bound

    [exp((pa/2)(1/A+1/r)) + E(1/r)] / √(Ar).

Drop the subtracted positive direct vacuum and use the gap at the
smaller inverse height. The bound works in either orientation of the
two heights. The code rounds both heights down first, then minimizes
over these valid bounds. Call the result Uᵢ.

Take the normalized discrete Fourier transform in x of

    [V(1/b,1/c)/(√b√c) − V(b,c)] / L.

Denote the resulting vector by Rₖ. It estimates the full solution's
normalized vector Mₖ of exp(−ipu t) moments restricted to each signed
spin residue. All aliases are included. Parseval followed by
Cauchy–Schwarz and the change of normalization give

    ||Mₖ−Rₖ||₁ ≤ eₖ = [√Σᵢ (Uᵢ / |√b√c|)² + 2 E(2)] / L.

Indeed the Fourier transform uses the mean, so the factor √96 from
the vector norm cancels the Parseval factor. The absolute sum of
the unnormalized moments is at most P(y,y).

At k=0 this already controls the folded spin distribution. To unfold,
bound the mass at |J|≥48 in each population. In the full solution
average the chiral heights y±v in both orders with v=.28 to insert
cosh(pvJ). With d=y²−v² the transformed heights both exceed one.
Thus the outside probability is at most

    2 exp(−48pv) [exp(pa/(2d))+C] / (√d L).

Compute the trial tail directly. Moving each tail to canonical signed
representatives costs at most its probability in total variation.
This gives the stated signed-spin comparison.

### The joint distribution

Use weights w proportional to
(94,75,76,89,65,55,28,14,5,14,28,55,65,89,76,75,94).
For each copy put the rank-one projector of the unit vector with
entries √wᵢ exp(−ip i t/25), i=0,…,16, in its residue block. Mix using
the normalized thermal probabilities. The blocks have entries
√(wᵢwⱼ) Mᵢ₋ⱼ, using conjugates at negative lags.

Use half the trace norm as distance. Replacing the full spectrum's
moments by R costs at most

    E = (1/2) Σᵢⱼ √(wᵢwⱼ) e_|i−j| < .000667.

This follows by the triangle inequality on matrix units of trace norm
one. The distance from trial to reference exceeds .47024. For each
block the script proposes a sign matrix by floating diagonalization.
It then bounds its squared operator norm by the maximum absolute row
sum of its Gram matrix in interval arithmetic. After scaling to a
contraction, pairing with the block difference gives a certified
lower bound by trace duality. The floating eigensolver need not be
accurate for this step.

Under any coupling, distinct blocks or large moves cost at most one.
Within a block the pure projector distance is √(1−|overlap|²), by
diagonalizing the difference on the span of the two vectors. For
|δt|≤.05, center the frequencies at 8. Symmetry cancels the sines,
and every cosine remains positive and decreases with |δt|. Hence
the cost is at most

    η = √[1−(Σᵢ wᵢ cos(π(i−8)/250))²] < .07182.

If β is the probability of a residue mismatch or larger move, convexity
bounds the distance by η+(1−η)β. Using the unrounded interval bounds
gives β>.42853. The weights were chosen after exploring this trial.
The inequality applies to any fixed choice and is checked on the
specified integers. This is a mathematical certificate, not a blind
statistical prediction.

## How to reproduce or challenge it

Use Python with NumPy and python-flint 0.9.0.

    python scripts/einstein_thermal_fit.py
    python scripts/einstein_thermal_transport.py
    python -m unittest discover -s tests -p 'test_einstein_thermal_transport.py'

The stored rows are decimal tick, absolute spin and decimal total count.
Split nonzero spins evenly. Independently check the normalization at
lag zero, orientation of the two real heights for asymmetric populations,
and the sign witness before trusting the lower bound. The raw population
and weights fully specify the claim.

## Prior exposure, assistance and credit

Agent-assisted work for rflpd using the linked public definitions.
A separate agent replayed the grid and both representative conventions.
Another received the population, proposed weights and argument, and
checked the transport calculation with a separate rounded integer matrix
witness. These are internal checks with shared inputs. No external data
or human endorsement is claimed.

## What changes next

Use a violated moment inequality as a constraint on the next search.
The next population should reproduce spin and energy jointly. Reserve
a different set of phases for evaluation. A finite success still needs
control at unbounded resolution.
