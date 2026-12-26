E112 | Independent first verdict | 2026-12-26
PASS conditional on the supplied hypotheses. The stated test certifies
TV(f) > 5.620846813610057e25 on the full signed domain.
First 512-bit Arb cover with tolerance 1e-16 gave a conservative quotient
56208468136100572667939937.8466 +/- 0.0000212.
Exposure through first verdict: user challenge (including witness and constants),
operating instructions, quota tools, supplied JSON (rows threshold and 12..24,
other keys visible but unused), local FLINT API, my own arithmetic and replay.
No project history, reference result, other research scripts, agents or external
research. Preliminary point evaluations did not establish the verdict. The
closed-interval calculation below did. No validation of the physical premises,
data generation, mass cap or stipulated error size is implied.

Derivation and final outward rounding

Write c_T = -5874740137700000 and for 12 <= y <= 24 use
 c_y = sum_{i<=y-12} a_i (-1)^(y-12-i) binom(12-i,y-12-i)
with the four specified nonzero a_i. All weights use exact rationals.
The threshold contributes zero to the full observable. The weighted sum S
therefore integrates W against the positive moment measure. Each summand of
W is nonnegative on [0,1]. At X=0 all vanish, and W(1)=a_12 by polynomial
continuity. This uses only S>=0, allowing even a zero measure.

Combine input balls using c before forming the polynomial. R is the combined
raw plus -6 c_T. The tip is just the weighted tip. For spin k add the constant
c_T times (-1,2,4)[k] to the combined response. For k=0 put x=sqrt(u)/3.
The normalized functions are x and x^(2i) for i=1..224. For k=1,2 use
T_i(u/k)/T_i(9/k) by the three-term recurrence. Denominators are positive
since 9/k>1. Input ball uncertainty is retained throughout.

Enclosures with python-flint 0.9.0, Arb at 512 bits

Map the closed domain of x (or u for k>0) affinely from [0,1]. Then for
each closed dyadic cell [c-h,c+h] form g(t)=q(c+h t) by ball polynomial
composition. If g'([-1,1]) excludes zero, g is monotone and both max g and
max |g| occur at endpoints. Otherwise use the interval image of [-1,1].
Take the one-sided upper bound for mu and the absolute upper bound for f.
Subdivide when needed. Every leaf contributes its full upper bound, with
no tolerance deducted. Subdivision includes shared endpoints. The 1e-16
tolerance controls refinement only. This includes atoms at 11/4, 3, 6, 9.
The separate k=3 response at u=3 is below 1 and included in the maximum.

Rounded upper bounds before analytic error
 k     mu on [11/4,3]          |response| on [6,9]
 0     28834.421756581          1.001352319224045166
 1     28834.42176306430680943  0.956899764728006
 2      4061.813633453          0.999999999885816
The largest mu bound comes from spin 1 at u=11/4. Spin 0 has an interior
absolute value above 1.00135 on [6,9]. Its endpoints are both below 0.42
in magnitude. Endpoint-only estimates would be insufficient.

Let R0 = 85926265500883306075059700, M0 = 28834.42176306430680943,
F0 = 1.001352319224045166. The replay checks R < -R0, response <= M0
on the full mu domain including the tip, and |response| <= F0 on the
full f domain. The analytic allowance per raw or unit response including
direct omissions is 10^(-27) sum_{r including T} |c_r|
= 6.014056650773615944024e-12 < E0 = 6.014056650773616e-12.
It applies to the tip in exactly the same way as other mu atoms.

Using positivity of mu, its mass cap, and the variation inequality for
signed f (the infinite variation case is immediate),
 0 <= S <= -R0 + E0 + 1028 * 10^18 (M0 + E0) + (F0 + E0) TV(f).
The exact rational check gives
 TV(f) >= (R0 - E0 - 1028 * 10^18 (M0 + E0))/(F0 + E0)
       > 56208468136100572616473210.
This is a sufficient bound from this witness, with no optimality claim.

Replay from the project root
PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages" python scripts/review/e112/review.py

Recorded replay
sha256 8ce1ceefdd1ac31dfcc086bde66c7dbbf48e126375f0ee7a2db60531235cf1f9
error 751757081346701993003/125000000000000000000000000000000 [6.0140566507736159440e-12 +/- 2.41e-32] raw [-8.59262655008833060750598e+25 +/- 6.45] tip [0.336326118287146819958450 +/- 4.69e-26]
k, left u, left response, right response
0 11/4 [28834.4217565804099798021 +/- 6.29e-21] [-7308.38044240886243764722 +/- 1.63e-21]
nodes, sampled lower, certified upper 5 [28834.4217565804099798020937144 +/- 3.27e-26] [28834.4217565804099798020937144 +/- 3.27e-26]
0 6 [-0.342945650969795219576972 +/- 4.07e-25] [0.415385453880033384179050 +/- 2.68e-25]
nodes, sampled lower, certified upper 133 [1.00135231922404507599387104552 +/- 1.01e-30] [1.00135231922404516508313266732 +/- 3.75e-30]
1 11/4 [28834.4217630643068094295 +/- 1.06e-20] [18.8078171979192442031032 +/- 4.31e-23]
nodes, sampled lower, certified upper 5 [28834.4217630643068094294894979 +/- 4.71e-26] [28834.4217630643068094294894979 +/- 4.71e-26]
1 6 [0.479467691797629152207774 +/- 3.22e-25] [-0.342951925599769957886751 +/- 4.70e-25]
nodes, sampled lower, certified upper 177 [0.956899764728005704537906308522 +/- 4.11e-31] [0.956899764728005746859349714547 +/- 2.54e-31]
2 11/4 [4061.81363345284065141110 +/- 3.91e-21] [-1.41909294128185553985673 +/- 9.70e-25]
nodes, sampled lower, certified upper 5 [4061.81363345284065141110390554 +/- 3.48e-27] [4061.81363345284065141110390554 +/- 3.48e-27]
2 6 [0.175469524596688875137518 +/- 1.18e-25] [0.999999999885815978409136 +/- 4.58e-25]
nodes, sampled lower, certified upper 17 [0.999999999885815978409135542914 +/- 3.51e-31] [0.999999999885815978409135542914 +/- 3.51e-31]
M,F [28834.42176306430680942949 +/- 5.03e-22] [1.001352319224045165083133 +/- 3.33e-25]
[56208468136100572667939937.8466 +/- 2.12e-5] 1.404871115
PASS: TV(f) > 56208468136100572616473210
