E122 independent first verdict — YES

Exposure. I saw the challenge and its proposed root configuration. My only research input was data/derived/modular-bootstrap/high-p100.json, including a glimpse of a lower-P entry while locating the requested array. I used selected[-1].high (P=100), taking levels_t[2:] as exact decimal constants. I read no certificate code, prior verdicts, or external sources. The script scripts/review/e122/review.py is independent.

For the positive primary measure mu in t, I certify
  mu((3.76,4.74)) > 386092497315645051420887.4404154831144595193735009179986079717708638274640855185285357506085772438139.
This is a downward truncation of the vacuum divided by the maximum negative response. No integrality rounding or spin assumption enters.

Derivation. Write p=2 pi, w=-21/4. At zero angular potential the reduced S-invariant partition function sqrt(y)|eta(iy)|^2 Z(iy) has kernels sqrt(y) exp(-p y t), with the unique vacuum contributing at w,w+1,w+2 with weights 1,-2,1. Here no extra currents excludes mixed vacuum characters. Set y=(1+z)/(1-z) and multiply the reduced partition function by 1/sqrt(1-z^2). It is even in z. Each kernel becomes exp(-p t) times the Laguerre generating function exp(-2 p t z/(1-z))/(1-z). Thermal convergence at smaller positive y dominates all required derivatives. Thus for any odd-index Laguerre combination P(t) with argument 2 p t, F(t)=exp(-p t)P(t) satisfies
  0 = V + integral F dmu,  V = F(w)-2F(w+1)+F(w+2).

Certificate. Use coefficient -1 on L_199 and solve for the other 99 odd-index coefficients by 51 value and 48 derivative constraints. Arb at 2048 bits certifies the linear solve (preconditioned), with the Laguerre polynomials constructed by recurrence. The exact solution therefore has all prescribed factors. Divide them out by monic polynomial divisions. The exact constraints justify zero remainders independently of numerical containment checks. With a=94/25, b=237/50 and g=11/4,
  P(t)=(t-g)(t-a)(t-b) product_j (t-r_j)^2 Q(t).
All 101 coefficients of Q(g+x) are strictly positive by interval arithmetic. Thus the only zeros on [g,infinity) are the specified roots with exactly the stated orders. F is negative throughout (a,b), zero at its endpoints and nonnegative everywhere else on the allowed domain. The full vacuum is positive,
  V = [3.608716091077542973039672583778088745513e92 +/- 2.40e52].

For H=P'-pP, the coefficients in ascending order of
  (1+x)^199 H((a+b x)/(1+x))
are strictly negative at indices 0 through 22 and strictly positive at 23 through 199. Descartes' rule and H(a)<0<H(b) give a unique interior minimum of F. Certified sign bisection for 680 steps and interval evaluation give
  t* = [3.8733379850593501972435039727886953279123469370550 +/- 3.22e-50],
  M = -F(t*) = [9.3467656485624030380476638222891603127304053995774e68 +/- 1.88e18].
The script also cross-checks factored evaluations against direct evaluations. Since 0 >= V - M mu((a,b)), the asserted bound follows from the unrounded Arb ratio. This uses the exact extremum for this functional and makes no claim of optimality over other functionals.

Reproduce from the repository root with
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts python scripts/review/e122/review.py
