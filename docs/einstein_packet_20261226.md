# E60 · An integer high-spin spectrum with two controlled limits

26 December 2026. **The specific completion fails.** A discrete spectrum
for every |J|≥23 passes both [E20–21](einstein_farey_20261223.md)
asymptotic tests. Adding 129 groups of positive **real** weight at
|J|≤22 satisfies the 125 equations and 205 inequalities of
[E58](einstein_strip_20261226.md). One more S equation fails by a
certified nonzero amount. Whether a different completion works is open.

## Construction

Set a=21/4, p=2π, C=πa, α=p√(2a), β=p√(2a−4), D=√(2j/a).
Use the exact E20 G and I with its inverse-residue phase convention.
For j≥23 and m≥0 integers, take the N-point Gauss–Legendre rule in
s on [m,m+1], with weights w. At each node put the following number
of primary copies at each of J=±j, Δ=a+j+2s².

    N = 32+floor(√j)+m²
    Q = floor((j+m²)^(1/4))
    g_q(j,s) = 2s G_{j,q}(s²)
    copies = floor(1/2+w Σ_{q≤Q} g_q(j,s))

The code rejects unresolved ties. Both image count and resolution
grow at fixed spin. The [internal first review](einstein_packet_referee.md)
gives the proof of positivity even at the smallest node, integrability,
local finiteness and the following error bounds. Write T_j(B) for
the sum over one sign with weight exp(−pBs²). For its difference from
Σ_{q≤K} I_q(B) the bounds are

* O((1+D+K) exp(C(2D/(K+1)+BK²))) on compact positive B ranges
  as j grows, uniformly for integer 1≤K≤D.
* O_{j,K}(1+B^(−3/2)+B^(−1/2) exp(4C/(B(K+1)²))) at fixed j≥23
  and fixed positive integer K as B decreases to zero.

These are separate limits. They give no joint estimate at arbitrary
complex temperature. The internal reviewer checked the analysis
independently of the implementation. Numerical checks below are by
the lead. No external review was requested.

The support also avoids the growing high-energy gaps of E21.
For fixed j the maximum spacing in V=s² tends to zero. In angle
coordinates u=√sinθ P_N(cosθ) satisfies
u″+((N+1/2)²+1/(4sin²θ))u=0. An open zero-free interval longer
than π/(N+1/2) would contain a closed subinterval exactly that long.
Choose u positive there and integrate its equation against the
positive sine half-wave. Subtract the sine equation times u.
Both the boundary term and the excess potential integral are
positive, a contradiction. This covers the endpoint gaps too.
Mapping to s then V gives gaps O((m+1)/N), including the sum
of the two edge gaps between cells.

## Numerical checks

For each positive spin 23 through 129 the [probe](../scripts/einstein_packet_probe.py)
encloses the sum inside each of 32 E59 projected intervals at M=512.
Use (7/40,1+k/14) for 0≤k≤28, (0.21,1.9) and two reserved pairs
(0.22,1.84) and (0.165,2.1). All 3,424 inclusions hold. The largest
distance from center divided by interval radius is below 9.36×10⁻⁹.
For the two reserved pairs it is below 7.85×10⁻¹⁶ and 1.30×10⁻¹⁶.
The negative sign follows by exchange. At spins 45–129 the minimum
node counts in the required open offset intervals (0,1) and (1,3.5)
are 24 and 29 respectively.

At (0.21,1.9) the positive-spin contributions divided by the
E57 ceiling reproduce the [E59 ranges](einstein_twist_20261226.md).

| Spin interval | Fraction rounded |
| --- | ---: |
| 23–82 | 0.989020488100 |
| 31–99 | 0.999621385555 |
| 45–74 | 0.886131178754 |

The least relative slack of the high sector alone among the 205
budgets is 7.63128×10⁻²⁵ at (1/8,9/4). Subtract in ball arithmetic
before conversion to a numerical search. A fit on the E57 grid
restricted to j≤22 with the remaining budgets suggested 127 groups.
For reproducibility, [the input](../data/derived/einstein/packet-nodes.json)
lists (32t,j) with t=Δ−a, then two additional points with fixed
weights N exp(−pΔ), combined across signs. Refit the 127 by imposing
the 118 polynomial rows, seven S equations and 0.99999 of the
remaining budget at (0.24,2) and (0.4,1). The original basis requires
negative weights at (277,8) and (504,11). Two additional spin-10
groups at 32t=376,468 selected by solving for positive weights among
nearby grid points restore positivity. The interval
matrix inverse verifies invertibility and strict positivity. All 205
ceilings leave more than 9×10⁻⁶ of the remaining low budget.

At (0.21,1.9) the normalized S residual lies between −8.545×10⁻⁷
and −8.543×10⁻⁷. The normalization is the direct E57 ceiling.
The E58 integer control failed below −0.9676. The comparison uses
different low-spin assumptions. The pair was already known and was
omitted from the linear solve. This is a deterministic rejection,
with no statistical discovery significance.

## Infinite remainders

Each block per sign has at most
64(j+1)(m+1)² exp(α√j+2α(m+1)) copies by the first review.
For temperatures l≤r put B=l+r and ignore angular phases.
The [tail code](../scripts/einstein_packet.py) treats m≥9 using
α√j≤p(l−0.01)j+C/(l−0.01). Sum (j+1)exp(−pj/100) from zero.
Bound the m sum by its first term times a geometric series with
ratio 2 exp(2α−19pB). For m<9 and j≥J use the sharper block
exponent α(√j+m+1+(m+1)²/(2√J)) by concavity, using the same
polynomial prefactor. Tangency at J leaves geometric ratio
exp(α/(2√J)−pl) and the linear prefactor costs at most
(J+1)/(1−ratio)². Include both signs and propagate through S.

The [polynomial sum](../scripts/einstein_packet_rows.py) includes
every node with t<300. For the rest, Σ N exp(−pt/4)<exp(300).
Indeed apply the first block estimate with l=r=1/4. The spin sum
costs at most exp(C/0.24)/(1−exp(−p/100))². In the remaining
sum bound 2α(m+1)−πm² by 2α+α²/(0.9π)−0.1πm².
The sum of (m+1)² exp(−0.1πm²) is below 120 by comparison
with (m+1)² exp(−0.3m). Include the factor 128. For each
degree d≤399, t^d exp(−3pt/4) decreases beyond 300. Apply that
bound coefficientwise with |T_k|≤1 and include exp(−pa).

## Replay and next decision

Follow AGENTS.md. With the bootstrap environment activated, run

    export OPENBLAS_NUM_THREADS=1
    python -m unittest tests/test_einstein_{packet,strip}.py
    python scripts/einstein_packet_probe.py
    python scripts/einstein_packet_fit.py --workers 4

The fit regenerates the high polynomials, the 118 moments, the
205 caps, both sides at seven S samples and the held pair.
Workers affect the two parallel sums. The probe took about 12 s
on the host. With ten workers the moment sum took about 38 s and
the cap sum about 24 s elapsed, excluding coefficient generation.
Count aggregate worker time within the 1800 s batch limit.

The low part has finite support and therefore also fails the
fixed-spin hot limit where applicable. Preserve the high part as
a candidate only. Next compare the residual as a function of
the two temperatures against all low measures, allowing arbitrarily
large Δ. At fixed B the low part is a positive Laurent polynomial
in exp(π(r−l)) of degree ≤22 in each direction. Use this restriction
with rigorous bounds on the dual low trace before tuning more
weights. Test a separating combination on all allowed low support
or build low tails at fixed spin. The high construction uses a
choice of quadrature and equal signs. Its rejection alone would
leave other spectra open. No CFT, bulk dual, physical observation
or quantum-gravity claim follows from this test.
