# What the 234 middle tests can and cannot force

26 December 2026 · E86–87 · [Project Einstein](project_einstein.md)

**Decision.** The [E85](einstein_census_20261226.md) S equations alone
cannot force a spin-two population in the first band. Even the closed
band admits zero. The integer test nevertheless rejects some integer
middle data that admit positive real low completions on the whole
sample. This is one reason to preserve integrality. A single additional
thermal comparison already excludes every member of the family below.
This is a statement about necessary conditions, with no full solution.

## Input and scope

Keep E85 notation and assumptions, except for relaxing S to the
234 sampled equations and temporarily allowing a real parameter λ.
Use the four signed vacuum terms and the following nonvacuum levels.

* At t=11/4 take 2×10¹⁹ scalars, 10¹⁹ copies at |J|=1 and λ copies
  at |J|=2 with 0≤λ≤10⁷. Split every nonzero spin equally between
  its two signs. The counts are integers whenever λ is even integral.
* Use the [middle table](../data/derived/einstein/sample-interior.json).
  Its first list gives 1,329 fixed [16t,|J|,N] triples. The second
  gives 233 [t,|J|,N] triples with decimal centers, allowing each
  dimension to vary by ≤10⁻¹². Counts never move. Every middle
  group is admissible throughout this box and has integer counts
  per sign. There is no |J|=2 at t=3.
* Prescribe any paired integer tail at t≥120 obeying the milestone
  support, local finiteness and thermal convergence, with
  Σ N exp(−2π·0.21t) ≤ U(0.21)/2 where U is the primary ceiling
  from [E47](einstein_rank_20261226.md). The empty tail suffices
  for E86. Pairing here means at the same energy.

For every such λ and tail, shifts within the box give exact S at
all 234 points and respect the primary thermal ceilings at 1 and
0.21. The shifts depend on the inputs. T holds directly. When
λ=0 the solution has no spin two through Δ=8.25 inclusive. Its
lowest nonzero-spin populations meet the count floors of E55
and E56. We do not impose all other crossing equations from
previous experiments.

## Discovery and failed controls

We normalized the real S differences on the E85 grid using a
Cardy scale exp(4π√(21t/4)), then applied high-precision Cholesky
whitening. Zero-based row 225 (height 5/4, angle 0) is the negative
of row 90 (height 4/5, angle 0). Removing it leaves 233 equations.
Initial floating solves reported success, yet a direct solution
on one returned basis gave three negative weights. In a rescaled
SVD solve, direct substitution showed a maximum residual around
5×10⁻⁸ despite a transformed residual near 10⁻¹³. Recomputing the
left factors from the original columns after scaling helped.

The first wide grid extended to t=60. Its proposed solution used
over 72 times the thermal ceiling at 0.21. We shortened the grid
and removed the exact endpoint (3,2). For the selected middle take
i=16t from 48 to 576, step 1 through 144, then multiples of 4
through 272, 8 through 400 and 16 thereafter. Take all spins
0,…,floor(t) through floor(t)=24. For larger k=floor(t) use
0,…,4, floor(k/d) for d=6,4,3,2, floor(2k/3), floor(3k/4) and
k−2,k−1,k, without duplicates. A positive interior proposal used
the two low integer groups fixed at λ=0. After rounding middle
multiplicities, we selected free dimensions with pivoted QR of
the scaled derivative subspace, excluding support boundaries.
Newton iteration reduced the maximum correction from 1.40×10⁻⁷
to below 3×10⁻⁵¹. The printed centers and integer data suffice to
replay the proof. No numerical optimization status is a premise.

## Certificate

Let f(h) be direct minus transformed trace on the 233 rows
including √y and the vacuum, for the empty tail and λ=0.
Pairing makes the full complex trace real. Set Q=f′(0)⁻¹,
r=10⁻¹², and let b be the response to one unit of λ. The
[checker](../scripts/einstein_sample.py) uses interval arithmetic.
In the maximum vector and induced matrix norms it gives

    ‖Q f(0)‖ < 2.748×10⁻⁵¹,   ‖Q b‖ < 4.315×10⁻²⁰,
    ‖Q tail‖ < 6.966×10⁻¹⁹.

Both heights lie in [1/2,2], so the tail cost before Q is at most
√2 U(0.21) exp(−2π(1/2−0.21)120). The factor two for the two
sides cancels the half in the tail allowance.

Each moving column is a difference of terms c exp(sh), s=−2πy,
where c includes √y, the count, the centered exponential and
the cosine. Form matrices Dₖ from the kth column derivatives at
zero. Since each column moves independently, bound
‖Q(f′(h)−f′(0))‖ first by summing ‖Q Dₖ₊₁‖ rᵏ/k! for k=1,2,3.
For the remaining terms add ‖Q‖ ‖A‖ exp(4πr)(4πr)⁴/24 where A
sums |cs| on the two sides. The combined bound is <2.02×10⁻⁸.
Thus subtracting Q times the full residual is a contraction into
the box. The exact solution has admissible energies and unchanged
counts. The [independent internal check](einstein_sample_referee_20261226.txt)
handled λ=0 and the empty tail by a separate direct interval solve
in a much smaller box, with maximum shift <2.748×10⁻⁵¹.
The uniform extension is a lead calculation.

## A genuine integer obstruction

Set λ=1 with empty tail. All **middle** multiplicities remain
integers. The low real solution puts half a copy at each signed
spin two, an integer in aggregate. Apply E85 to this middle.
Its low mass bound holds directly, the tail is empty and the
sample identities hold exactly. Hence its spin-two sum estimate
is within 0.09 of one and the difference estimate within 0.09
of zero. Every admissible integral completion with the same middle
obeys the same error bounds. Each pair of allowed intervals
has only one possible integer target, respectively one and zero.
Those targets have opposite parity. Thus even allowing all low
and high levels to be replaced and dropping pairing, no integer
completion obeying the E85 hypotheses exists. This uses the
thermal bounds as well as the sampled rows. It does not use a
fractional state as a physical example.

## Failure of the whole family

The primary ceilings at 0.21 and 1 cost at most 0.501 of their
budgets including the allowed tail. Nevertheless the middle alone
is incompatible with S at y=7/20, x=0. Allow arbitrary changes
below t=3 and from t=120 inclusive. Use the E85 bound
U(1) exp(6π) on total low multiplicity, the full U(0.21) for
the replacement tail, and the largest possible middle trace over
all boxes. With V the unnormalized vacuum at zero angle this gives

    y [V(y)+P(y)] / V(1/y) < 0.117.

Exact S requires at least one by positivity. The extra test
also rejects the integer examples. The finite inverse cannot
certify modularity even when every count looks right.

Under AGENTS.md with python-flint and one BLAS thread run

    python scripts/einstein_sample.py
    python scripts/einstein_sample_referee.py
    python -m unittest tests/test_einstein_sample.py

The referee file uses the tracked input in place of the temporary
path in the original verdict. The uniform solve took about eight
CPU seconds and the independent zero control about five.
