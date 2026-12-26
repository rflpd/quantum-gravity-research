E116 | First verdict | 26 December 2026

PASS for exact 35-row feasibility under the stated column assumptions.
One local issue in the supplied defect diagnostic is corrected below.
There is no conclusion here about full spectral positivity.

Exposure
I saw the task, operating instructions, einstein_relocate.py (including
its chosen active set, normalization and target TV), einstein_spin_cost.py,
the specified spin-cost note and both supplied tables. I consulted the
imports for COUNT, observations, basis and expand. The supplied 220-digit
solve and its weights were visible before my independent computation.
This is an independent arithmetic check of that choice of columns, not
a blind selection of the support. No other reviews or external data used.
I assume E28 and the stipulated smooth response errors, including the
retained scalar at 11/4 under E28. I do not rederive the input tables.

Reproduction from the project root
PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts" python -B scripts/review/e116/review.py --compare
Omit --compare for the table-only proof. The optional comparison imports
the supplied system after the proof. SHA256 in order 12-24, points
8ce1ceefdd1ac31dfcc086bde66c7dbbf48e126375f0ee7a2db60531235cf1f9
bfe2969cb42f01b17ae30c0706f972423a8fdedea45d055f2f54fa47b34602ea

Construction and normalization
Set S=10^26, N=166*10^18. Divide all physical rows by S. The fixed part
is (raw + N times the scalar column at u=11/4)/S. Subtract 6 once in
threshold raw and include constants (-1,2,4) on threshold unit columns.
I used the stored basis normalized at 9, evaluating the anchor directly
as sqrt(11/36) followed by (11/36)^n for n=1,...,224.

For zero-based packet index h the sign is positive below 600, negative
otherwise. Spin is floor((h mod 600)/200), i=(h mod 200)-99. Uniform
averaging is in z about i/100 with HALF-width 10^-6. The full candidate
grid runs from -0.99 to +1 in steps of 0.01, with +1 one-sided. None
of the 19 selected packets use that endpoint. All lie strictly inside
(-1,1). For spin zero sqrt(u)=(5+z)/2, for spin 1 or 2 u=(13+5z)/2.
Thus even the lowest packet stays above 4 and all are below 9. Direct
input vanishes in a neighborhood of every tested point and edge.

I integrated scalar powers of sqrt(u)/3 with exponents 1,2,4,...,448.
For j>0 I averaged T_n(v)/T_n(9/j), v=u/j, using the primitive
T_(n+1)/(2(n+1)) - T_(n-1)/(2(n-1)) for n>=2 and exact constant and
linear means otherwise. Each packet variable multiplies its signed mean.
A mass S times the variable is total over the two signs of nonzero spin.

Row 0 enforces threshold zero. Rows 1 through 21 are three right limits
and 18 point observations at the six specified energies in increasing
order, spin 0,1,2 within each. Each equals 10^-9 in scaled units plus
a nonnegative extra on rows 3,4,5,6,7,21 only. Thus the physical lower
bound is 10^17. No positive margin is demanded on the threshold.

Rows 22+k, k=0,...,12, use the alternating binomial sum of powers
12+k through 24, hence X^(12+k)(1-X)^(12-k), X=exp(-2*pi*(u-3)).
I included errors per raw and per unit before differencing, 10^-50
for threshold and 10^-27 otherwise. This charges at most 2^(12-k)
times 10^-27 for each smooth moment combination. For scalar packets
the omitted direct term per unit lies between zero and exp(-24*pi)
<1.799*10^-33 since u>4. Its sign reverses for negative packets.
I added symmetric 2*10^-33 once per combined packet entry, safely also
for spinning packets. The fixed scalar is outside the open moment domain.
No extrapolation of the old u>=6 direct estimate is needed.

The moment right side in scaled units is sum_m w_m x_m^k(1-x_m)^(12-k)
for x_m=m/200, m=1,63,64,127,128,146,188,195,196,199. There is no
binomial multiplier. These nodes are in X, independent of the packet z
grid. Each w_m absorbs x_m^12, so the physical representing mass is
S*w_m/x_m^12 at t=3-log(x_m)/(2*pi)>3. This positive representation
matches the 13 tests only. It is not an extra input to the edge or
point rows.

Existence proof
Move extra slacks and moment columns to the left, fixed parts to the
right. For any exact A,b in the resulting intervals take the fixed
dyadic C=mid(inv(mid(A))), x=mid(C mid(b)), E=I-CA, r=C(b-Ax).
At 190 decimal digits the maximum of upper endpoints of absolute row
sums gives d=||E||_infty <4.932*10^-7, and ||r||_infty <7.582*10^-7.
Thus CA and both square factors are invertible. The unique exact solution
is enclosed by x+r+Er+E^2 r plus a componentwise symmetric radius
d^3 ||r||_infty/(1-d) <9.096*10^-26. The true columns may be correlated.
This argument holds for every admissible realization, with a solution
depending on that realization. Rounded displayed weights are not exact.

Certified lower bounds on the minima of the 19 packet magnitudes, six
extra slacks and ten node weights are respectively 0.00855297,
9.88018*10^-6 and 3.84368*10^-17. The same-spin supports are disjoint,
so the signed exterior variation is S times the sum of packet magnitudes,
between 2.92065293*10^27 and 2.92065369*10^27, below 2.921*10^27.
This excludes the fixed anchor, inverse changes and representing nodes.

Diagnostic finding
All A,b entries overlap their supplied counterparts. The supplied solve
passes, but max on overlapping Arb balls can retain an earlier row when
the comparison is undecidable. It printed [+/- 2.45e-8] for the defect.
On that same supplied matrix the maximum upper endpoint was about
4.931970832*10^-7. My initial attempt to bound it by 3*10^-8 failed.
Use max(sum(abs(v) for v in row).upper() for row in D.tolist()).
The corrected bound is still below 0.01. The proof above uses contraction,
not residual containment alone. Nothing tests positivity between sample
points, unrestricted moments, physical completion or optimal cost.
