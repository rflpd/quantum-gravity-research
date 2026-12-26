# An arbitrary infinite tail can pass the combined finite tests

26 December 2026 · E82–83 · [Project Einstein](project_einstein.md)

**Result.** The two equations that separately excluded the [E80
family](einstein_two_20261226.md) still allow zero spin two in
8≤Δ≤8.25 when imposed together with its 133 equations and 205
bounds. This holds even after prescribing any paired high-energy
tail of the following kind. A different S test rejects the whole
new family. Milestone 1 remains open.

Keep the E80 conventions, p=2π, a=21/4, t=Δ−a≥max(11/4,|J|).
Prescribe the entire primary spectrum at t≥1024. Assume positive
integer multiplicities N, integer spins, local finiteness, thermal
convergence for every positive parameter and equal counts at ±J
**at each t**. The empty choice gives E82. Require

    Σ_tail N exp[−π((t+J)/16 + 3(t−J)/8)] ≤ exp(510).

Then there is a finite paired addition below 127 with no spin two
at t≤3, and no states from 127 to 1024 exclusive of 1024, satisfying
the 135 equations and 205 inequalities. Include the usual vacuum.
This gives the actual integer counts and dimensions existentially
by a uniform contraction. A different addition can be needed for
each tail. No such combined example is modular invariant.

## Coverage of the tail condition

Even the full primary sum at these arguments would have log below
310 by the [chiral ceiling](einstein_chiral_20261226.md), so a
hypothetical paired solution's tail qualifies. A nonempty explicit
example comes from restricting [E65](einstein_dense_20261226.md)
to t≥1024. For j≥23 the envelope per sign on t=j+2s², m≤s≤m+1,
is 64(j+1)(m+1)² exp(α√j+2α(m+1)), α=p√10.5. Both signs together
are bounded in the trace by

    128 Σ_{j≥23} (j+1) exp(α√j−pj/16)
        · Σ_{m≥0} (m+1)² exp(2α(m+1)−7pm²/16).

Sum to j=4095 and m=31, then bound each remainder by its first
term divided by one minus its first consecutive ratio. The ratios
decrease by concavity of the logarithms. The upper bound has log
below 477. Replacing a finite portion of E65 retains its asymptotic
properties invariant under such changes. [E66](einstein_links_20261226.md)
already excluded E65 if only spins through 22 may change. Here we
allow changes at much higher spins and test a different requirement.

An [isolated internal review](einstein_graft_referee_20261226.txt)
proved a log bound below 494 by completing squares. It also gave
a counterexample to exchanging spins based on aggregate sign totals.
We included that example as a regression. The review covered the
tail estimates given the envelope. The numerical inverse, contraction
and previous E65 derivation remain separate.

## Proof and replay

Let T=1024. For each direct or dual trace with arguments l,r and any
real phase take d=min(min(l,r)−1/16,max(l,r)−3/8)>0. Swap the seed
temperatures if necessary using pairing. Each additional damping
factor is at most exp(−p d T) by t±J≥0. Thus the absolute primary
trace from this tail is at most exp(510−p d T). Apply this on each
side of every S equation including the inverse square root factor
and common exp(−pa) normalization from E80.

For each polynomial row with angular factor of modulus ≤1 after
removing t^m, write its radial polynomial as Σ c_k t^k. The seed
suppression is at worst exp(−p·3t/8). Bound the total absolute
row from the tail by

    exp(510−p(a+5T/8)) Σ |c_k| T^(m+k).

Indeed each remaining exponential times monomial decreases for
t≥T, checked by degree. For E79 sum this estimate over angular
blocks. This argument retains every term, including the edges.

The search extended the E80 floating matrix with the held S row at
(0.2,1.8) and E79 divided by minus its vacuum, using the same
1,461 columns, whitening and HiGHS interior point search. It found
141 positive columns and eight nearly active inequalities. As before
remove indices 40 and 53 in favor of the exact S rows. Only the
[selected grid](../data/derived/einstein/graft-nodes.json) enters
the proof. Use E80's shift by 1e−7 on all grid nodes t≥3, append
the six selected targets at 0.99995 of budget and invert the
141-by-141 matrix. For the empty tail the first 141-column
rounding estimate was 1.62e−8, too large for our proof. Adding
(8.5,4) only reduced it to 1.11e−12. An exploration of additional
columns identified (97/8,3) as useful by itself.

Allocate this one extra anchor a quarter of the least absolute
weight-to-response ratio as in E80. Preserve the real equations by
subtracting its response in the original basis. All 142 weights w
stay positive. For any prescribed tail subtract the inverse times
its enclosed column, leaving the extra anchor unchanged. The maximum
relative change is below 0.002396. Round the resulting populations
to the nearest integer at spin zero and nearest even integer otherwise,
then split equally. The ratios of rounded weights to w lie between
0.99760 and 1.00240. Lock indices 0,1,126,130,132,136,139 from zero,
so 135 dimensions remain free with clearance exceeding 1e−16.

Use the [E80 contraction](einstein_two_20261226.md#e80--uniform-finite-construction)
with the two additional derivatives, including the Boltzmann derivative
on the E79 polynomial. The inverse-weighted initial residual is below
2e−17 (observed 1.687e−17), the derivative variation below 0.01
(observed 0.003711) for displacements at most 1e−16. With diagonal
D of rounded ratios the cube in y=Dh of radius 3e−17 is admissible
since D>0.9 entrywise on the diagonal. The map sends this cube into
radius 2e−17+0.01·3e−17 and contracts. This proves exact equalities
at admissible real energies with fixed positive integer populations.

Enclose rounded weights, motion and the tail directly for 203 caps.
At the other two use the dual thermal ceiling as in E80. All 205
pass with relative slack in the comparisons above 1.44e−5. At the
unused (0.13,1.8) drop positive dual primaries. Even this upper
bound on the direct-minus-dual residual divided by the E57 ceiling
is below −0.8919. These are finite checks of an infinite family,
not a limiting sequence restoring the modular equation.

Under AGENTS.md with python-flint and OPENBLAS_NUM_THREADS=1 run

    python scripts/einstein_graft.py
    python scripts/einstein_two.py
    python -m unittest tests/test_einstein_{graft,two,strip,window,local_wave,joint}.py

The two 700-digit replays took 138 and 139 seconds respectively.
The second guards the original E80 behavior after sharing derivative
code. All 27 targeted tests passed. The [follow-up](einstein_census_20261226.md)
asks whether modifying both ends at once can fix the middle.
