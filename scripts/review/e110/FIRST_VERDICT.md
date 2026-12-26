E110 isolated arithmetic review | First verdict PASS, conditional on the brief
The trial implies ||f||TV > 2.59486741834810092056167e26.
This is a one-sided certificate, with no assertion of attainability.

Exposure before verdict
User's operating instructions, neutral brief and supplied session context,
quota guard and watcher outputs, anchor-12-24.json, Python standard library,
python-flint and my own replay. The JSON key list (including auxiliary key
names) and a prefix of the threshold entry were visible. Only threshold
and keys 12 through 24 were used. No project history, other project scripts
apart from required quota tools, external requests, agents or other reviews.
Input error assumptions and moment interpretation were taken as given.

Derivation
Expand the nonnegative trial by the binomial theorem with exact rationals.
The sum of absolute numeric weights is 1106020082227743844189/5000000.
Write b=-4036831893395114, and P for the combined polynomial including
b times the threshold column. C is the same combination of raw values
minus 6b plus h P(sqrt(11/36)). C is about -2.59592287834540186182500721e26.
Let E = sum|w_y| 1e-27 + |b| 1e-50, about 2.212040164455488e-13.
For T=||f||TV and any upper bound U on |P| over [sqrt(2/3),1],
0 <= trial + b(threshold-6) <= C + (1+h)E + 1e-100 + (U+E)T.
The replay divides -C-(1+h)E-1e-100 by U+E with outward ball arithmetic.

Whole interval proof
Use t in [-1,1], s=sqrt(2/3)+(1-sqrt(2/3))(1+t)/2, g(t)=P(s).
Sum absolute monomial coefficients of g'' to get M < 58223 bounding
|g''|. For each cell with midpoint x and radius r, Taylor's theorem gives
|g| <= |g(x)| + r|g'(x)| + M r^2/2. Keep a nondecreasing lower bound
on max|g| from midpoint evaluations. Discard a cell only when its upper
bound is strictly less than that running lower bound plus 1e-23.
Bisect the rest. All cells closed after visiting 4795 cells to depth 46,
so the final lower bound plus 1e-23 bounds the entire interval.
U < 1.000406749103736041462602. The calculated TV lower bound is
[2.59486741834810092056167578e26 +/- 0.268] before rounding down.
Replay from project root
PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages" python scripts/review/e110/review.py
