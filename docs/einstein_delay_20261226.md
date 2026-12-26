# E62 · Distributed image cutoffs and joint integer rounding

26 December 2026. This is a candidate **high sector**, with no proposed
low completion. The [E61 contradiction](einstein_edge_20261226.md)
rules out a sharp switch, including a fixed shift to either side.
Here a deterministic weighted average of delayed switches removes
that contradiction. We give an integer construction with a stronger
estimate at *every fixed rational angle*. Exact modularity remains open.

## Result and normalization

Use [E61 conventions](einstein_edge_20261226.md). For reduced u/v
modulo one take u' inverse, with u=u'=0 when v=1. Put

    W_θ(l,r) = exp(C(1/l+1/r)/v²)/(v√(lr))
           · (1−exp(−p/(v²l)−2πiu'/v))
           · (1−exp(−p/(v²r)+2πiu'/v)),   θ=u/v.

The trace P_hi with both signs and |J|≥23, including exp(2πiθJ)
in each weight, obeys for every fixed r>0, as l decreases to zero,

    P_hi(l,r;θ) = W_θ(l,r) + O_{θ,r}((1+|log l|)^6).

This controls an absolute remainder after subtraction of the
exponentially large image with both null factors. If a full modular
spectrum has no U=0 primaries, it must give a remainder o(l^(−1/2)).
Indeed the transformed primary sum tends to zero by dominated
convergence at real parts 1/(v²l),1/(v²r). The prefactor is
1/(v√(lr)). The direct vacuum and all spins J≤22 are bounded at
fixed r by comparison with a positive temperature trace. At the
allowed equality U=0 one must keep its transformed trace. The
candidate estimate at θ=0 would force any positive completion to
have no U=0 states. Exchange the two temperatures for V=0. This
distinction concerns the candidate, not all possible spectra.

The same proof below gives O_θ(exp(cB)+(1+|log l|)^6) when
r≥1 and B=l+r, for a fixed sufficiently large c. This suffices for
the [two growing temperatures](einstein_edge_20261226.md). Neither
bound controls arbitrary growing v or the full functional equation.

## Construction

For j≥23, 2^k≤j<2^(k+1), m≥0, keep the E60 nodes in [m,m+1]
with a common order N=32+floor(√(2^(k+1)))+m². Use the weight
of each image q in the unrounded node count

    w_q(j,m) = Pr[D_q ≤ j+m²−q⁴],
    D_q = sum of q² independent uniform integers in {0,…,q−1}.

The probability is a rational coefficient computed before rounding.
There is no random realization. Image 1 has weight one and at most
the E60 denominators contribute. Hence the [positivity proof](einstein_packet_referee.md)
still applies, including N≤4x² for x=√(j+s²)≥4. Its lower bound
exceeds four. The new rounding changes each count by less than two.
Use the same positive integer for each sign. Dimensions, spin lattice,
local finiteness and thermal convergence follow as in E60.

The E60 fixed-spin hot and compact-temperature large-spin estimates
survive. The absolute quadrature and excess-image estimates still
apply by positivity of the rule, the lower bound on N and weights
at most one. A missing fraction of q≤K requires j+m²<q⁴+q³≤2q⁴.
Thus at fixed j,K only finitely many blocks change, and in the
large-spin estimate √j/q≤√2 K still gives
O(K exp(CBK²)) by absorbing a linear exponential in the quadratic
one on compact positive B intervals. The rounding estimate per
spin uses the same growth of N.

## Off-resonant images

First replace the unrounded quadrature by integration. The E61
disk bound is unchanged after multiplying by unit angular phases.
The total error over positive spins is O(exp(cB)) for B bounded
below, since the large-j estimate decays exponentially in √j.
All groupings before limits are absolutely convergent at l,r>0.

The [isolated reviewer](einstein_delay_referee.md) proved uniform
boundedness of the sum from h/q≠θ modulo one, even existence of a
finite Abel limit at fixed r. There a,b denote α,β. The mechanism
is worth making explicit. For each c=α/q or β/q the Hankel
integral for cosh(c√t)/√t uses exp(tz+c²/(4z))/√z, t=j+s².
On summing j from n=max(23,q⁴+D_q−m²), the geometric factor is

    exp(w n)/(1−exp(w)),    w=z−pl+2πi(θ−h/q).

The nonzero phase is at least 2π/(vq) away from 2πℤ. Deform
the circle to radius η/q³ for small fixed η, so the denominator
costs O_v(q). If q⁴−m²≥23 the delay average gives the extra factor

    [ (1/q) Σ_{d=0}^{q−1} exp(dw) ]^(q²).

On that contour and its two negative real rays the bracket is
bounded in modulus by a constant strictly below one for all
sufficiently large q, depending on v. It overwhelms exp(O(q))
from the rest of the kernel. For m²>q⁴−23 the right Gaussian
alone controls the q sum. The same domination holds for r≥1
by retaining the r=1 Gaussian. These estimates depend on taking
the average before absolute values of the transformed j sum.

## Resonant image

For q=v and h=u only, the phase in j vanishes. Apply the integer
endpoint identity of E61 conditional on each delay. The lower
endpoint n is bounded between 23 and 23+v⁴+v³. Endpoint and
vertical corrections are uniformly integrable by Gaussian decay
in s against exp(O_v(s)), using the fixed-q ray estimate. For the
continuous term let x=√(j+s²) and extend the lower x limit to
zero, at bounded cost by the same argument. The full integral
factors into the two half-Gaussians, with factor 8/v and the
two phases of W_θ. This gives precisely W_θ including its signs.
The opposite spin sum is bounded for l→0 by thermal convergence
and spin symmetry, since V≥U on that half. All these bounds can
be taken uniform for r≥1.

## Controlling integer errors across spins

For each k,m arrange unrounded counts in a rectangle with h spins
in increasing order and N nodes in increasing order. The common
order is essential. Approximate each count by a rational to within
2^(−2^(k+1)−m²). These approximation errors are absolutely summable
even before thermal damping. Take aligned dyadic subintervals in
each axis, clipping the last interval if necessary. Intersect all
their products with each residue class of j modulo d, 1≤d≤k.
A cell occurs in at most

    T = k (1+floor(log₂ h)) (1+floor(log₂ N))

sets. Round each rational to one of its two adjacent integers,
keeping every set sum within T. Here is a direct finite proof.
Freeze integral entries. While any set has more than T floating
entries, preserve all such sums. There are strictly fewer of those
equations than floating entries by incidence counting. Move along
a nonzero rational null vector until some entry first reaches
a neighboring integer. Freeze all entries reaching an endpoint.
At termination round remaining entries arbitrarily. Once a set
ceases to be protected, at most T of its entries can still move
and each changes by at most one. This proves the discrepancy bound.

For fixed v and k≥v each two-dimensional prefix splits into
O((1+k)(1+k+log(2+m))) aligned boxes per residue class. Therefore
every prefix sum of signed rounding errors with the angular phase
is O_v((1+k+log(2+m))⁵). The finitely many smaller k use absolute
bounds summable in m with the Gaussian. By two successive partial
summations against decreasing exp(−plj) and exp(−pBs²) the block
error costs at most the prefix bound times
exp(−pl 2^k−pBm²). Summing over m, then k up to log₂(1/l) and
over the doubly exponentially decreasing tail proves the asserted
sixth power. This is stronger than bounding each spin separately.

## What remains

This result only removes a particular obstruction. In fact the high
construction has s≥1/(2N²) on the first block and hence V≥c₁/j²
for a constant c₁>0. For a putative low completion the fixed-spin
low sector has a positive minimum U by local finiteness, the gap,
the finite number of low spins and the absence of U=0 shown above.
For the transformed negative high spins U≥c₁/j², V≥j, so the
transformed primary sum at fixed v,r is O(exp(−c₂ l^(−1/3)))
by minimizing c₁/(lj²)+j/r and retaining half the exponent for
thermal convergence. All other spins are exponentially suppressed
in 1/l. Thus the remaining high trace after subtracting W_θ would
have to match the negative direct vacuum and low traces up to
a flat error after allowing the prefactor. These traces are analytic
in l near zero at fixed r because their spin is bounded. A polylog
bound has yet to meet even the boundedness part of that requirement.

## Replay and controls

Follow AGENTS.md in the bootstrap environment. The two independent
internal derivations cover the E61 filtered sum and the E62
off-resonant integral respectively. The constructions, modular
reductions and checks are by the lead. No external review.

    export OPENBLAS_NUM_THREADS=1
    python scripts/einstein_delay.py
    python scripts/einstein_delay_probe.py
    python -m unittest tests/test_einstein_{delay,packet,strip}.py

The finite example uses deterministic rational arithmetic for each
rounding move. For k=4,6 and m=0 we checked 333 and 2,752 nodes
against 2,232 and 35,868 distinct sets. Maximum discrepancies were
below 5.53 and 28.20 against bounds 96 and 252. Repeated fractional
part 0.49 is an adverse control where nearest rounding violates the
full rectangle bound. The code checks the actual integer inputs,
node ordering, phase reversal and exact convolution coefficients.
It aborts on insufficient precision.

The probe encloses every count within two of its unrounded value.
The E60 block bound still holds since the total per sign is at most
16 exp(α√j+2α(m+1))+2N, below the E60 envelope. With the same
omission bounds all 3,424 E60 spin projections pass, with worst
distance below 9.36×10⁻⁹ of an interval radius. All 205 upper
budgets pass with minimum relative slack about 7.63128×10⁻²⁵
at (1/8,9/4). The 125-equation low fit has not been transferred.

## Subsequent test

[E63–64](einstein_laguerre_20261226.md) excludes this candidate
including any reweighting of its nodes at sufficiently large spins.
See [E65](einstein_dense_20261226.md) for the revised construction.
