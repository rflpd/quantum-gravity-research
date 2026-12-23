# Can the c = 64 gap survive the ST test?

23 December 2026. Internal pilot. See the [approved plan](proposed_goal_gap_consistency_20261223.md)
and the [frozen comparison](https://github.com/rflpd/quantum-gravity-research/commit/2393107).

## What is being tested

Assume a compact unitary bosonic 2D CFT with left and right central
charges 64, one vacuum, no additional chiral currents, and no other
Virasoro primary below dimension 8. Degeneracy is allowed. We relax
multiplicities to nonnegative real numbers, retain integer spins and
require both weights h and hbar to be positive for each non-vacuum atom.
An atom denotes a pair (Δ,J) with adjustable multiplicity. It need not
denote one state. Every equation here is even in J, so one may split
nonzero spins symmetrically.

## Derivation at finite central charge

Write τ=x+iy, t=Δ−21/4. Multiply the torus partition function by
√y |η(τ)|² to form the modular invariant H. After stripping descendants
an ordinary primary contributes

    √y exp(−2πyt + 2πixJ)

per copy. Treat the vacuum as the four signed terms with (Δ,J) equal
to (0,0), (1,1), (1,−1), (2,0) and coefficients +1,−1,−1,+1.
This implements both level-one null factors. In every row use weights
w=d exp(−2πΔ) including the signed terms, with d=1 at the origin.

* Start from the [earlier S rows](finite_spin_pilot_20261223.md#proof-for-reviewers),
  P odd thermal Laguerre indices up to 2P−1 and P/2−1 angular rows
  up to index P−3.
* Equate H(ib) and H(i/b) at b=3/4. Dividing by √b and removing a
  common exponential gives the additional row
  exp(2π(1−b)t) − exp(2π(1−1/b)t)/b.
* ST maps τ to −1/(τ+1). At ρ=−1/2+i√3/2 its derivative rotates by
  −120 degrees, so invariance forces the gradient to vanish. The
  second derivative of the map multiplies the zero gradient in the
  Hessian transformation. A symmetric matrix invariant under this
  rotation is scalar. Thus ∂yH and (∂yy−∂xx)H both vanish at ρ.
  The remaining first and second derivative constraints are odd in J.
  The phase (−1)^J comes from the value x=−1/2 in the Fourier series.

Let y=√3/2, z=4πyt, A=(−1)^J exp(2π(1−y)t). Rescale the two derivatives
by 2y and 4y² respectively and remove common positive factors. This gives

    A (1−z)
    A (z²−2z−1+(4πyJ)²).

All rows must sum to zero including the vacuum. This uses convergence
of the character expansion near the points sampled. No large-c limit
or estimate of omitted higher derivatives enters the equations.

For calibration we used the self-dual compact boson. After stripping
oscillators the c=1 lattice has Δ=(m²+n²)/2, J=mn and zero shift.
The square |m|,|n|≤10 gives absolute residuals below 10⁻⁹⁰ for the three
added equations. This is a numerical convention check. It uses the full
oscillator vacuum and does not assume this model satisfies the gap or
current hypotheses.

## Outcome

**The gap passes the finite test.** Each cell gives the number of
non-vacuum atoms and the exact first dimension of one verified solution.
The solutions differ across columns. These are examples, not optima.

| P | Original S | S plus b=3/4 | Plus both ST rows |
|---:|---:|---:|---:|
| 20 | 29 at 103/12 | 30 at 17/2 | 32 at 17/2 |
| 40 | 59 at 33/4 | 60 at 49/6 | 62 at 49/6 |
| 80 | 119 at 8 | 120 at 8 | 122 at 97/12 |

Every original solution fails the additional thermal equation and each
of the ST equations. At P=80 the respective residuals are approximately
−7.348 × 10⁻⁶⁸, −14377 and 1167738. Even the tiny thermal residual has
a validated sign. All three new thermal-only examples fail both ST rows.
Rejecting these particular weights would have been insufficient to
rule out the gap.

The [122-point input](../data/derived/gap-consistency/full-80.json) has
SHA256 f929fd46a0f3d92e8d96c48177a874f3974155826ca02ef2218b5e6b2ba9624e.
The smallest weight is between 1.85331 and 1.85332 times 10⁻⁸⁹.
The nonzero-spin weight W in [8,9) lies between 0.03006677 and
0.03006678. This value belongs to one solution. It gives no improved
universal lower bound. The first dimension 97/12 ≈ 8.08333 is below
our [P=200 thermal ceiling](modular_bootstrap_replication_20261223.md)
8.087719. The two figures refer to different systems.

### Why this is decisive for the finite question

The numerical search uses high-precision whitening followed by a floating
point linear program on a 1/12 mesh from 8 to P+16. At fixed Δ the rows
are affine in J² separately for even and odd spins. We keep both endpoint
spins for each parity, and the two overall endpoints without ST. The
search output supplies rational points only. The verifier reconstructs
the original Laguerre rows from explicit coefficients and the new rows
from logarithmic derivatives, builds the four vacuum terms and solves
the unscaled square system with Arb ball arithmetic at 320, 520 or 920
decimal digits. It requires a validated solve and strictly positive lower
bounds on every weight, then checks the residual enclosures.

Let v be the vacuum column and M the matrix of the 122 non-vacuum
columns. Since v+Mw=0 with every w positive, no linear combination
of those equations can be positive on the vacuum and nonnegative on
all allowed primaries. It would already fail on the supplied points.
Even the alternative with zero vacuum value and nonnegative action
on every column forces zero action on all 122 independent columns.
This argument does not require interpolation on a grid or a dual tail
estimate. The proposed thermal tail control would need a new uniform
sign proof if ever used for an exclusion.

These finite examples cannot themselves be complete spectra. Along
the imaginary axis a finite character sum gives H(ib) → 0 as b → 0,
while H(i/b) grows exponentially from the vacuum. An infinite spectrum
would have to solve all temperatures simultaneously. No integer
multiplicities, operator products, full CFT or gravity dual follow.

## Priority and limitations

An independent internal literature review and the lead's checks found
no verified exclusion covering these hypotheses, and no direct prior
implication of W > 0.0000227. This bounded search cannot establish novelty.

* [Tierz, Theorem 3.6](https://arxiv.org/pdf/2512.00361#page=9)
  would put an odd-spin state below 5.25. PG1 specifies non-degeneracy,
  whose scope for arbitrary multiplicities needs clarification. More
  directly, [§4.4](https://arxiv.org/pdf/2512.00361#page=12) attempts to
  project out even spins using exp(2πiJ/3). Spins 0 and 3 give the same
  phase. No function of that phase alone can implement the proposed
  projection. The actual Fourier sign gives a difference of the two
  sectors and retains heavy even spins. We cannot use equation (11) on
  this basis. This identifies a gap in the argument, leaving open the
  truth of the claimed conclusion under its own assumptions.
* [Gliozzi §2](https://arxiv.org/pdf/2007.00684#page=5) accounts for
  both parities and degeneracies. The semiclassical error and the
  Cardy-based truncation for moments do not give us a uniform sign
  bound at c=64 for every moment needed by that argument. The suggested
  scale 5.25+1/(2√3π) is not a certified finite-charge exclusion here.
* [Chang, Liu and Ma, Theorem 2.2](https://arxiv.org/pdf/2609.39930#page=9)
  constructs modular spectra for sufficiently large charge. Part (ii)
  would require the threshold for shift 11/4 to be at most 21/4 for
  direct application. We did not find such an estimate. Their asymptotic
  result neither supplies this example at 64 nor constructs its CFT.
* See the [earlier comparison](finite_spin_pilot_20261223.md#comparison-with-prior-work)
  for thermal, scalar and spin bounds. A high-energy asymptotic
  distribution or an odd spin somewhere need not imply the specific
  unit-band count.

## Replay

Use Python 3.14 with the [pinned dependencies](../requirements-spin-pilot.txt).
Respect the project quota guard before research. Verification needs
only python-flint and the stored data.

```sh
python scripts/research_quota_guard.py
python tests/test_modular_spin_pilot.py -v
python tests/test_modular_gap.py -v
python scripts/modular_gap_verify.py
```

Optional search reproduction in a scratch directory follows. A different
numerical basis can occur with different library builds. The original
90-second batch timeout interrupted only the last search, before it
wrote a candidate. Repeating that identical case separately took 60.2
seconds. All solver and verification work, including the interrupted
attempt and review allowance, fits within 6 minutes of the 30-minute cap.

```sh
export OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
for p in 20 40 80; do
  for mode in thermal full; do
    python scripts/modular_gap_search.py "$p" "$mode" --output "$work"
    PYTHONPATH="scripts:${PYTHONPATH:-}" python -c \
      'import sys,json,modular_gap_verify as v; print(v.check(json.load(open(sys.argv[1])),sys.argv[2]))' \
      "$work/$mode-$p.json" "$mode"
  done
done
```

## Independent challenge and decision

The fresh internal referee received the equations to test and only the
denominator and pairs, with no optimizer metadata, results or project
history. Packet SHA256 was
95a6e2e5cc25956d8f189624ced88174df1a21d64efa7044fb413ab9237a2463.
First verdict before feedback was yes, a unique positive solution on
the specified points. No disagreement. Both implementations use Arb.

The referee derived the extra rows independently, including a product
rule check on the vacuum. For matrix M, inverse candidate B, midpoint
weights w₀ and vacuum v, the infinity norm q of I−BM was below
2.835 × 10⁻²⁴¹. This proves invertibility. The uniform weight error is
bounded by ‖B(Mw₀+v)‖∞/(1−q) < 3.663 × 10⁻³³⁰. The referee checked both
a recurrence and explicit polynomial expansion. All spins are integral,
and the minimum Δ−|J| is 4/3. Replay the referee's code with assertions
enabled using `python scripts/modular_gap_referee.py`. The lead replayed
this version with paths adapted and scratch output removed.

**The same points cannot give an integral solution.** The referee found
that the scalar at 97/12 needs multiplicity w exp(2πΔ) strictly between
171912869450541774261.4858 and 171912869450541774261.4859.
The lead confirmed this separately using the original 920-digit solve.
Uniqueness rules out rounding the weights while keeping the support and
the equations. Changing or adding points could change this conclusion.

**Stop this route at the registered cutoff.** Keep the previous spin
certificate as conditional. The enlarged test has eliminated individual
examples and shown a precise limitation of these rows. It leaves the
original existence question unresolved. Repeating this search cannot
exclude the premise over real weights. For a separate future decision,
prioritize a bound that applies to all allowed supports, for example
an independently validated additional modular constraint or an
integrality argument that permits changing the levels. No additional
scaling or outside review was initiated.
