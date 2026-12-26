Project Einstein | First independent verdict | 2026-12-26

PASS under the specified assumptions. G >= 0 on [11/4,infinity), G' < 0
on [3,4]. The total primary measure of [3,69/20] over all spins is at most
27183706214896159262007.86695227709847514 (+/- 1.07e-18 on the quotient).
For integer multiplicities the upper bound is 27183706214896159262007.
The measure hypothesis alone does not justify taking the floor.

Exposure before verdict
User brief including quota rules, generic physics certificate review skill,
quota tools, allowed einstein_band.py (including its bound and combined
source and comments), cover_halfline source in its dependency, and supplied
P=100 nodes via nodes(100). No other physics inputs, results, or discussions.
Did not invoke bound or combined. Shared witness nodes and Arb arithmetic.
Independent recurrence and normalized systems as well as the supplied
functional construction tested in scripts/review/e121/review.py.

Crossing and vacuum
Write p=2 pi, g=11/4, u=-21/4. Multiplication of the thermal partition
function by sqrt(y)|eta(iy)|^2 preserves inversion symmetry by the eta
transformation. This removes the generic Virasoro descendants and shifts
the energy to t. The unit vacuum has one null translation in each sector.
Its four terms inside the common sqrt(y) are
  sum_{i,j=0,1} (-1)^(i+j) exp[-p y (u+i+j)].
All other terms inside sqrt(y) are exp(-p y t) integrated against the
spin-summed primary measure. No chiral primaries require extra subtractions.
Set y=(1+x)/(1-x) and divide by sqrt(1-x^2). The result is even. For
each energy s the kernel is
  exp(-p s) (1-x)^(-1) exp[-2 p s x/(1-x)].
On a small complex disk Re y > 1/2, so thermal finiteness permits coefficient
extraction under the integral. After removing exp(-p s), the coefficient
of x^n is L_n(2 p s) by expansion, exactly the basis in the supplied file.
Odd coefficients vanish in the total. The independent recurrence follows
by multiplying the kernel derivative by (1-x)^2, giving (1-x-2 p s)
times the kernel.

For either normalized polynomial or their difference D=H-F, the resulting
identity after multiplication by exp(p g) is
  integral P(t) exp[-p(t-g)] dmu = -sum_{i,j} (-1)^(i+j)
                         P(u+i+j) exp[p(g-u-i-j)].
For D this is -exp(8p)[D(u)-2 exp(-p)D(u+1)+exp(-2p)D(u+2)].
Both spin signs enter with weight one. There is no spin reduction or
extra degeneracy factor.

Exact roots and signs
Interpret each node string as an exact decimal inside its Arb ball. The
49 nodes are distinct and exceed 4. At 1120 decimal digits the raw f(g)
is strictly negative and h(g) strictly positive. Divide by the respective
exact evaluations. As an independent check impose P(g)=1 directly, together
with value and first derivative zero at each node and, for F only, F(3)=0.
Use the first 100 odd polynomials for F and 99 for H. For each matrix A
the midpoint V of the validated inverse gave ||AV-I||_infinity below
2e-628 and 3e-639 respectively. This proves uniqueness. The independent
coefficient enclosures overlap the supplied normalized construction.
The normalized homogeneous-root solutions coincide by uniqueness.

The exact equations imply
  D(t)=(t-g) product_i (t-x_i)^2 Q(t).
Interval remainders containing zero alone would not establish divisibility.
Monic interval division encloses the exact quotient by those known factors.
All 101 coefficients of Q(g+x) are strictly positive, verified also with
the node order reversed. Thus the whole half-line is covered, including
the zeros. F(3)=0 does not give a zero of D.

For R=pD-D', positive_interval on [3,4] passes. In general with l<r,
reversing d+1 coefficients of R(l+(r-l)x) and shifting by 1 produces
(1+z)^d R(l+(r-l)/(1+z)). The constant tests r and the degree-d
coefficient tests l. The length check and strict tests suffice. A failure
would be inconclusive. Independent homogeneous Horner evaluation verified
all coefficients positive for (1+z)^d R((3+4z)/(1+z)) too. Hence
G'=-exp[-p(t-g)]R < 0 throughout the closed interval.

Numerical consequence
  integral G = 94576980410962213656.66190427116949829258 +/- 1.52e-22
  G(69/20) = 0.003479179022290044057332866167484205189295 +/- 1.49e-43
The exact rational endpoint was used. Nonnegativity outside and the closed
band minimum inside give G(69/20) mu([3,69/20]) <= integral G. Both
constructions enclose the quotient strictly between the same consecutive
integers. This upper bound implies no existence or saturation claim.

Replay from project root
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts python scripts/review/e121/review.py
