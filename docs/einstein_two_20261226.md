# Spin two on a closed interval

26 December 2026 · E78–81 · [Project Einstein](project_einstein.md)

**Upper bound for a full spectrum** — at most 282,765,463,085,857,669,872
primary copies with |J|=2 and 8≤Δ≤8.25, including both endpoints and
both signs combined. No positive lower bound has been proved here.

**Ambiguity in the finite tests** — both zero copies and every even
count through 500,000,000,000,000,000 can pass the same 133 equations
and 205 inequalities. Two further equations each reject every member
of our constructed family. Other solutions of those finite tests
remain possible.

We assume the [E57 torus problem](einstein_prefix_20261226.md).
Both central charges are 64, the algebra is Virasoro only, there is one
vacuum, no other currents, integer spins and positive integer primary
multiplicities. Write p=2π, a=21/4, g=11/4, t=Δ−a≥max(g,|J|).
Require local finiteness, thermal convergence at every positive
temperature parameter and full modular invariance for the upper
bound. The finite examples relax modular invariance. The target is
inside the interval of [E77](einstein_local_wave_20261226.md).
Direct crossing avoids needing unknown Maass amplitudes.

## E78 · Control and search record

The [E58](einstein_strip_20261226.md) integer example has no spin two
in this interval. Its replay passed 125 equations and 205 caps with
an interval Newton displacement below 4.84e−309. Its normalized S
residual at (0.21,1.9) was about −0.968. Adding that row admitted a
positive real fit, which missed (0.22,1.84) and (0.165,2.1) by about
−0.249 and −0.361. We included all three and five other rows in E80.

Search used a sparse extension of the E58 support with half-step
energies and points near the high-spin boundary, whitening the
cost-scaled equality matrix by SVD and using HiGHS interior point
proposals. Requiring a 0.99995 safety factor on every cap lost
feasibility even for a control with slack near 3e−12. We dropped this
extra requirement. Of nine nearly active caps two are already linked
to S equations. The other seven and 140 selected nodes are recorded
in two-nodes.json. Search diagnostics are approximate. Verification
starts from those nodes and reconstructs the weights.

## E79 and E81 · All spins and all energies

Use the exact decimal coefficients in two-cap.json and the odd rows

    P(t,J) = Σ c_mn t^m T_(m/2)(1−2J²/t²) L_n^(2m)(4πt)
    V(P) = Σ_{l,r∈{0,1}} (−exp(−p))^(l+r) P(l+r−a,l−r)
    V(P) + Σ N exp(−pΔ) P(t,J) = 0.

Here m is even through 12, n odd, m+n≤45. The [independent
derivation](einstein_two_referee_20261226.txt) checks crossing
membership and uses a common alternative normalization exp(pa).
The degree-45 proposal came from a floating linear program. Its
solver status was inconclusive, degree 39 was weaker and a degree-51
attempt timed out. No optimization claim is needed.

The Arb replay covers each integer |J|=0,…,14 from max(g,|J|) to
15. For t≥15 each coefficient in powers of t−15 is positive over
the entire angular range −1≤1−2J²/t²≤1. The two checks took 137
and 200 pieces respectively. Also pP−∂tP>0 at spin two on [g,3].
Thus the smallest weight per copy there occurs at t=3 and the count
is bounded by the floor of −V(P) exp(33p/4)/P(3,2).

* E79 gives 296472490411450259012. An isolated internal reviewer
  independently reconstructed the polynomial and verified this floor.
* E81 substitutes Q=P+0.73 F using the [E55](einstein_mixed_20261226.md)
  witness F. Recheck E55 everywhere outside its exceptional |J|=1
  interval. Check Q>0 there directly and recheck pQ−∂tQ>0 for spin
  two on [g,3]. V(Q)≈−0.043581692048326 and
  exp(−p/4) Q(3,2)≈1.0420759797415. The ratio before flooring is
  282765463085857669872.218149… versus the simple self-dual thermal
  ceiling of about 6.47148e22. This roughly 229-fold improvement
  has not had a separate independent replay of the combination.

## E80 · Uniform finite construction

Inject any finite collection with |J|=2 and g≤t_i≤3, equally split
between signs with positive even total n_i per level, subject to

    Σ n_i exp(−p(t_i−g)) ≤ 5 × 10^17.

The empty collection is allowed. There exists an integer completion
for these finite rows with no other spin two in the interval. Combine
coincident copies. The completion can depend on the injection.

Use 91 low rows through degree 25 and 27 higher rows from E55.
Add the seven S equations in einstein_chiral.samples and the eight
in einstein_two.EXTRA. For grouped weight w=N exp(−pΔ) the trace
column in this normalization is

    C(l,r,x) = exp(π(2−l−r)t) cosh(π(l−r)J) cos(2πxJ)
    A_S = C(l,r,x) − C(r/d,l/d,−x/d)/√d,   d=lr+x².

Only use x≠0 for l=r. Include the signed vacuum. Use the 205 E58
pairs and [E57 budgets](einstein_chiral_20261226.md).

1. Read the 140 pairs (32t,|J|), raising t≥3 by 1e−7. Append seven
   trace equations targeting 0.99995 times the direct budget scaled
   by exp(−pa). Invert the resulting square matrix B. Add one column
   at (8.5,4) with weight one quarter of the minimum absolute weight
   to response ratio for nonzero enclosed responses. Subtract that
   weight times the transformed column from the original solution.
   Check all 141 resulting weights w_i are positive.
2. For each injection subtract its aggregate column transformed by
   B⁻¹ from the first 140 weights. To bound this uniformly set
   t=(23+z)/8, |z|≤1. Compose the polynomial columns exactly. For
   each exponential v exp(uz) use degree 160 with absolute remainder
   |v| exp(|u|)|u|^161/161!. Transform the coefficients before
   interval evaluation. Take the hull with zero and multiply by
   5×10^17 exp(−8p). This contains every allowed weighted sum.
3. At each anchor divide adjusted weight by u_i=exp(−pΔ_i), round
   to the nearest even count for nonzero spin and nearest integer
   otherwise. Either tie choice works. The weight error is at most
   u_i. Rounded weights b_i have ratios ρ_i=b_i/w_i between 0.18244
   and 1.50232. Lock indices 0,1,125,128,131,132,134,135 from zero.
   The remaining 133 levels can move by 1e−16 without leaving the
   support or entering the target.
4. Let A_i be the 133 crossing entries per weight and put
   L_i(h)=exp(−ph)A_i(t_i+h). Form J from free columns w_i L_i′(0).
   The infinity matrix norm of J⁻¹ times all columns u_i A_i(t_i)
   is below 3.675e−18. For free columns w_i(L_i′(h_i)−L_i′(0)) the
   corresponding bound is 0.002165 throughout |h_i|≤1e−16. Expand
   radial polynomials in displacement before evaluation. With D the
   free diagonal of ρ and R the residual after rounding, the map
   y → y−J⁻¹R(D⁻¹y) sends the radius 1e−17 cube into itself with
   Lipschitz constant below 0.01. Hence exact real shifts exist,
   bounded by 4.05e−17. The [second isolated review](einstein_family_referee_20261226.txt)
   checks this implication conditional on the estimates and domain,
   without independently verifying the numerical inputs.
5. The seven active traces can grow by at most a factor
   (1+10 max_i u_i/w_i) exp(π(l+r)1e−16) from rounding and motion.
   For the others bound every term including the injected mass.
   At indices 40 and 53 use the exact S rows at (0.17,2) and
   (0.175,2.25) and bound the dual primary sums by the thermal
   ceiling at 1/r. This implies the direct budgets. The minimum
   relative slack in the comparisons used exceeds 4.99e−5.

Finally drop positive dual primaries at the unused S point (0.2,1.8).
Even the normalized upper residual is below −0.123. Independently
drop the injected nonnegative E79 contributions and enclose every
moving anchor. The E79 residual is above 0.00528. Both contradict
the required zero throughout this family.

## Replay

Follow AGENTS.md and the quota guard. From a bootstrap Python with
python-flint, run the following in Bash with assertions enabled.
The tracked referee script replaces the temporary path in the verdict.

    export OPENBLAS_NUM_THREADS=1
    python -m unittest tests/test_einstein_{two,strip,window,local_wave}.py
    python scripts/einstein_two_referee.py
    python scripts/einstein_two_cap.py
    python scripts/einstein_two.py

17 tests passed. The two main 700-digit checks took 122 and 135
seconds elapsed respectively. Quick tests alone do not run them.

The quantities here are boundary primary counts. Even a proof of
modular feasibility would still need operator consistency, a gravity
dictionary and observational evidence. See [thresholds](einstein_threshold_20261223.md).
