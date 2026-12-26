E123 independent first verdict — PASS for the union.
Only research exposure before verdict was the user brief and occupation-spin.json
SHA256 10b5f0b03dc8dc389e0ab3617fbe468126d97c127ef98e14d5786067bc1cf3cd.
Operational inputs were quota checks and the installed flint arithmetic API.
No other project research, history, agents, or outside sources.
The even-m odd-n modes have Fourier sign (-1)^(m+n)=-1 on the two real
Gaussian coordinates with squared values t+J,t-J. The reduced vacuum
gives +403395679619.7843 approximately. Strict complement positivity passed
including the closed edges and the entire tail. The required combined
primary multiplicity in 3.76<t<4.74, |J|=0,1,2 is greater than
51324620826264809550556.02, hence at least 51324620826264809550557
for integer counts. No separate occupation of each spin follows from
this single inequality.

Derivation and final checks, same exposure

Write tau=x+iy and reduce Z by multiplying by sqrt(y)|eta|^2,
S-invariant by the eta transformation. For c=64 the nondegenerate
character numerator is q^(h-63/24) on the left and similarly on the
right. Thus with u^2=t+J, v^2=t-J and r^2=u^2+v^2=2t, each reduced
primary has kernel
 K_tau=sqrt(y) exp(i pi tau u^2-i pi conjugate(tau) v^2).
With Fourier phase -2 pi i times the dot product, separate 1D Gaussian
integrals give F K_tau = K_{-1/tau}, since sqrt(y)/|tau|=sqrt(Im S tau).
At tau=i the x,y derivatives span exp(-pi r^2) times all polynomials
in u^2,v^2 by triangularity in u^2-v^2 and r^2. Hence any such test
function is D K at i for a finite differential operator D. Applying
D to the S difference gives (1-F)D K at i. This argument is on the
individual kernels, with no Fourier transform of a spectral sum.

H=2^(-m) Re (u+i v)^(2m) is harmonic and equals t^m T_m(J/t)
on the real plane. Use its even polynomial extension for vacuum terms.
Writing d=2m, the generating series of the specified modes including
the Gaussian is
 H (1-z)^(-d-1) exp(-pi r^2 (1+z)/(1-z)).
The Fourier transform of H exp(-pi a r^2) is
 (-i)^d a^(-1-d) H exp(-pi r^2/a)
by differentiating the Gaussian, with traces zero by harmonicity.
Thus the generating series transforms by z -> -z and factor (-1)^m.
Every supplied mode has sign (-1)^(m+n)=-1. Divide the S difference
by two to get exactly the stated polynomial P_J times exp(-2 pi t),
denoted f_J(t). Polynomial continuation in u^2,v^2 after extracting
the Gaussian validates the identity also at negative vacuum shifts.
Thermal convergence at smaller y absorbs the finite polynomial growth
of all derivatives since |J|<=t. T gives integer J and even m makes
the result identical at both signs without a parity assumption.

The vacuum numerator (1-q)(1-conjugate(q)) contributes
 V=f_0(-5.25)-2 f_1(-4.25)+f_0(-3.25)
in (403395679619.78426,403395679619.78427). No other current terms
occur. The sum rule is V + sum multiplicity*f_J(t)=0.

Replay from project root with assertions on
 PYTHONPATH=$PWD/.venv-bootstrap/lib/python3.14/site-packages python -B scripts/review/e123/review.py
Arb at 1024 bits encloses the exact decimal strings and pi. Q_m is
the radial Laguerre sum by its three-term recurrence. The angular
polynomials obey H_0=1,H_1=J,H_{m+1}=2J H_m-t^2 H_{m-1}.
For t=45+s each coefficient of Q_0 dominates the sum of absolute
corresponding coefficients of t^m Q_m over m>0. Since |T_m|<=1,
positivity holds for every s>=0 and |J|<=t. For j=|J|=0,...,44 the
closed complement up to 45 starts at max(2.75,j), removing only the
open requested window for j<=2. On 155 accepted intervals [a,b]
all 120 coefficients of (1+z)^119 P_j((a+bz)/(1+z)) are strictly
positive. Constant and leading coefficients include both endpoints.

For each target spin the same transformation on [3.76,4.74] has two
sign changes for P and one for P'-2 pi P. Signs at the endpoints
and at 4 force both roots of P, with negativity precisely between them.
Derivative signs force a unique minimum of f. Sign bisection encloses
these three points. A separate recursive interval check uses derivative
sign where definite and shifted polynomial evaluation otherwise.
The two maximum-cost computations agree. See replay output below.

Let N_j count both signs without doubling zero, in these open intervals
enclosing the respective negative regions
 0  (3.76088039,4.73771788)
 1  (3.76074082,4.73809989)
 2  (3.80154201,4.66611798)
and B_j=max(-f_j) on the original closed target interval. Positivity
elsewhere gives sum B_j N_j >= V. In particular, rounding upwards,
 N_0 + 0.987161562961978 N_1 + 0.640464221099829 N_2
 > 51324620826264809550556.02.
This also holds using the full requested open window for each N_j.
The bound counts primaries with multiplicity, with no existence claim
for a theory satisfying the assumptions.

Replay output
10b5f0b03dc8dc389e0ab3617fbe468126d97c127ef98e14d5786067bc1cf3cd [0, 1, 2]
vac [403395679619.7843 +/- 3.91e-5] lead [3.311781453356352e-126 +/- 2.93e-142]
tail passed
0 9 0.107855149
5 55 0.235067442
10 87 0.318163761
15 108 0.368893256
20 123 0.404721883
25 133 0.426664561
30 141 0.442861586
35 146 0.451745505
40 151 0.46001906
complement passed 155 0.466585666
0 [7.859691374735903822431437457248528747795e-12 +/- 4.16e-52] [51324620826264809550556.02189023397270332 +/- 5.05e-18]
1 [7.758785221883071258603334271108321992493e-12 +/- 2.62e-52] [51992118364359027475350.49492218177477465 +/- 3.65e-19]
2 [5.033851114405269490529095925917173220006e-12 +/- 4.22e-52] [80136593326210033903895.06229472854010489 +/- 9.42e-19]
bound [51324620826264809550556.02189023397270332 +/- 5.05e-18] 1.169865794
V [403395679619.78426091515041739031198081824214451896 +/- 2.80e-39]
0 roots [3.76088039688436541752776 +/- 4.24e-24] [4.73771787311117980832292 +/- 7.47e-25] peak at [3.88325120154978623551424 +/- 2.23e-24] cost [7.85969137473590382243143745724852875e-12 +/- 2.21e-48]
relative cap [1.0000000000000000000000000000000 +/- 1e-36]
1 roots [3.76074082133150167393141 +/- 4.57e-24] [4.73809988780556491033531 +/- 3.06e-24] peak at [3.88294538650965541139791 +/- 2.98e-24] cost [7.75878522188307125860333427110832199e-12 +/- 2.50e-48]
relative cap [0.98716156296197786188827299966798 +/- 3.48e-33]
2 roots [3.80154201960072171125019 +/- 1.62e-24] [4.66611797765572617317804 +/- 4.26e-24] peak at [3.91961630554198410977516 +/- 2.82e-24] cost [5.03385111440526949052909592591717322e-12 +/- 5.7e-51]
relative cap [0.64046422109982831777424432089581 +/- 2.68e-33]
PASS 1.337314474
