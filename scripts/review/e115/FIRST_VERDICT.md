E115 isolated review. Exposure before first verdict limited to user brief, quota instructions and guard/watch output, generic physics-certificate-review skill, named three tables, local flint API and own calculations. No project history, solver, other review or answer key. During basis checks I tested two discarded scalar variants (threshold folded into sqrt, or sqrt prefactor on all powers). The stated basis has sqrt only at index zero and an additive constant threshold correction.
First verdict: pass conditional on supplied assumptions. Full closed intervals certified with exterior absolute cap 1.005, second low upper cap 3 including tip, errors included. Hence TV(f) > 6.5343e28 fixed and > 3.3527e28 general.

Independent replay from workspace root
PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages" python scripts/review/e115/review.py

The moment multiplier on y=12+i+j gets w_i (-1)^j binom(12-i,j). All w_i and point multipliers are positive and 0<=i<=12, so positivity and threshold equality imply the combined observation W>=0. With combined row coefficients a, let E=10^-27 sum |a|. Use E separately for raw and each unit response, including tip, in addition to all table radii. For nominal raw A and response P, W <= U + B TV(f), where B=1.005 bounds |P|+E outside. In order,
  U = A+E + h(P_0(11/4)+E) < -6.5670177e28
  U = A+E + 3M < -3.3695393e28, M=1.028e21.
The second uses P+E < 3 everywhere low including the already complete tip. Test U+B*bound<0 directly with the integer rounded down bounds.

Arb 512-bit interval arithmetic. Scalar variable t=sqrt(u/9) yields c0 t + sum_{i>=1} c_i t^(2i). Other spins use t=u/9 with T_i(9t/k)/T_i(9/k) by polynomial recurrence. Add the threshold shifts as constants. Each full normalized domain is covered by 32 closed pieces, then recursively halved as needed. Accept a piece by direct interval evaluation or by derivative excluding zero and both endpoints passing. Counts below give accepted leaves. The spin 1 interior check for witness 1 also rules out a unit exterior cap even allowing E. Printed low values and U are interval expressions for upper bounds. Printed TV lower intervals enclose the computed quotient, not TV itself.

1 raw [-8.1400877249590504e+28 +/- 1.05e+11] tip [2.96891280541 +/- 2.67e-13] error [3.603992883e-9 +/- 3.20e-19]
outside 0 45
outside 1 44
outside 2 51
k=1 at u=1911/256 [1.002057055257060 +/- 3.71e-17]
low cap [94763252.0809354 +/- 1.88e-8] upper [-6.567017740415523e+28 +/- 8.17e+11] B [1.00500000 +/- 3e-13] TV lower [6.53434601036370e+28 +/- 4.56e+13]
certified TV > 65343000000000000000000000000
2 raw [-3.3695396805073015e+28 +/- 3.65e+11] tip [2.96293461790 +/- 2.24e-12] error [2.124971382e-9 +/- 2.57e-19]
outside 0 49
outside 1 46
outside 2 45
inside 0 32
inside 1 32
inside 2 32
low cap 3.00000000000000 upper [-3.369539372107301e+28 +/- 4.64e+12] B [1.00500000 +/- 3e-13] TV lower [3.35277549463413e+28 +/- 8.10e+12]
certified TV > 33527000000000000000000000000
