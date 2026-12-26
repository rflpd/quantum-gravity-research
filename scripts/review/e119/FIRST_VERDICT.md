E119 independent first verdict, 26 December 2026

PASS for the 61 specified rows, conditional on the supplied tables and inherited
error bounds. With exactly the frozen 3/fixed support there is a unique exact
solution for the packet magnitudes and the four extra slacks. In units of
10^26 every packet magnitude exceeds 0.00025603435 and every extra slack
exceeds 0.00767630597. The extra slacks are on q = 22, 24, 55, 58.
All 60 normalized cell values are at least 10^20 in original units and the
net threshold vanishes. No conclusion about other conditions.

External TV, in original units, satisfies
  23043270945309703784200000 < TV < 23043270945309703784220000.
This counts all 57 signed input packets, including those in (3,4], with
the two spin signs counted together. It excludes the retained scalar and
the inverse response. Each packet lies in its assigned region. Within a
spin and region I checked pairwise separation. Adjacent regions can touch
at an endpoint with zero measure, so the sum of magnitudes gives TV exactly.

Exposure before verdict
I used the supplied task and operating instructions, docs/einstein_cells_20261226.md,
docs/einstein_spin_cost_20261226.md, and data/derived/einstein/{spin-12-24,
spin-cells,cell-candidates}.json. The notes expose earlier results and the
reserved interval. I saw some dual entries in the candidate file prefix,
and row names including holdout. Only primal 3/fixed, the 60 cell rows
and threshold entered the test. I did not evaluate the holdout or use a
downstream solver, review, other research input or agent.

Derivation
Use z uniform over length 2e-6, shifting each boundary centre inward by
1e-6. The affine coordinate is sqrt(u) for scalars and u for spins, using
[3,4] as a whole for cell nodes and [4,9] outside. I integrated basis
functions before applying the table. In x=sqrt(u)/3 the scalar functions
are x and x^(2k) for k=1,...,224, averaged by endpoint power differences.
For spin j>0 average T_k(x) at x=u/j and divide by T_k(9/j). For k>=2
a primitive is (T_(k+1)/(k+1) - T_(k-1)/(k-1))/2. The first two means
before normalization are 1 and the midpoint.

Use S=10^26. At q=3i+j add 1/width for the own-cell scalar or 1/(2 width)
for a spinning input in that cell. I checked each width against the integral
of du/sqrt(u^2-j^2). Use threshold constants (-1,2,4) and subtract 6 once
from the raw threshold. In A put signed packet responses and negative unit
columns for extra slacks. The right side b is the target (1e-6 in cells,
zero at threshold) less the corrected raw vector divided by S and less
(166*10^18/S) times the scalar response at 11/4. On top of table intervals
allow absolute errors 1e-50 at threshold and 1e-27/width in normalized cells
for each raw and unit response, before scaling or multiplication by mass.

Take R from the midpoint inverse of the midpoint matrix, x from the midpoint
of R mid(b). For these fixed dyadic data, outward interval calculations give
  ||RA-I||_infinity < 8.783e-23
  ||R(b-Ax)||_infinity < 3.551e-25.
The matrix norm uses the largest upper endpoint of the absolute row sums.
Hence RA is invertible, so A is invertible. The Neumann series gives a
coordinate error at most ||R(b-Ax)||_infinity / (1-||RA-I||_infinity),
verified below 3.551e-25 using unrounded bounds. The positivity and TV
assertions use the enlarged solution intervals.

Replay from /home/rfl/jwst, after the required quota guard and subject
to AGENTS.md, with assertions enabled and python-flint (tested with 0.9.0).
  PYTHONPATH=$PWD/.venv-bootstrap/lib/python3.14/site-packages python -B scripts/review/e119/review.py
The script uses 512-bit Arb arithmetic and prints all 61 enclosures by index.
