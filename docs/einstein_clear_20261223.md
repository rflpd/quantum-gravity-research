# E14–E16. What survives clearing the first band?

23 December 2026. Use [the Project Einstein assumptions](project_einstein.md)
at cL=cR=64. Set a=21/4, t=Δ−a, p=2π, g=11/4. Count repeated
Virasoro primary copies, summed over all spins. These are constraints
on a mathematical model.

**Result.** Every full spectrum must have between
143,515,137,983,883,399,729 and 1,027,686,414,889,880,877,018
primary copies in 8≤Δ<8.25. At Δ=8 alone there are at most
238,092,118,394,845,613,385. The first bound is not a lower
bound on the count exactly at 8 unless all other levels in the
band are excluded. In particular our one-copy E3 initialization with
a cleared band through 8.25 cannot lead to a positive completion
preserving that band. This also rules out 10¹⁸ copies in its place.

## E14. The unrepaired scalar mass

Source reviewed [Chang, Liu and Ma v2](https://arxiv.org/pdf/2609.39930v2)
(11 October 2026), PDF SHA256
`0ce37142336d886046c2b2ab44ea897bec777f55779c0819b0a3fb52b040748e`.
Equations 2.18–2.22 distinguish the starting Maloney–Witten–Keller
(MWK) modular completion, the repair of an entire band and the
subsequent prescription of the first level. The continuous scalar
density in equation 3.7 is relative to dt/t. The negative atom −6
at t=0 is separate. The continued arithmetic term is absent at
output spin zero. Appendix D.1 continues the four vacuum seeds in
energy. The repair and anchor change the exterior continuum as
well. Neither preserves the initial integral.

For B>0 set x=2π√(aB), z=2π√((a−2)B). At scalar output the
Kloosterman sums for input spin 0 and ±1 are respectively Euler's
totient and the Möbius function. The second identity follows by
grouping roots of unity by their exact order. The cosine factors
become hyperbolic cosines for all four vacuum seeds. Using the
product formula and preserving the subtracted constants, the mass
of the positive-energy scalar continuum on (0,B] is the sum over
n≥1 of

    {ζ(2n)[(2x)^(2n)+(2z)^(2n)] − 2[(x+z)^(2n)+(x−z)^(2n)]}
    / [ζ(2n+1) n (2n)!].

Indeed summing over the arithmetic denominator m gives the Dirichlet
series of φ(m) and μ(m) at 2n+1. The divisor identities φ=μ*id
and μ*1=δ₁ give the zeta ratios by absolute convergence. Each
term in energy contributes the integral of (t/B)^n dt/t = 1/n.
Bounding the absolute sums before exchanging them by
16 (2x)^(2n)/(n (2n)!) uses |S|≤m and ζ(2n)<2. After 120 terms
the first omitted majorant and the geometric ratio bound
(2x)²/(244·243) give error <4.42 × 10⁻⁶⁴ at B≤3.

| B | Unrepaired positive-energy scalar mass |
|---:|---:|
| 11/4 | 11,511,880,811,709,250,553.9563 |
| 3 | 92,286,974,093,646,422,686.3807 |

Values rounded to four decimals. A second calculation integrated the
first 64 denominators directly, evaluating the Ramanujan sums over
units. It substitutes √(t/B) and uses sinh squares to remove the
origin singularity. For m>64 bound cosh products minus one by
(2x)²(t/B) exp(2x/65)/(2m²) and sum ∑m⁻²≤1/64 over the tail.
Both resulting intervals have radius below 1000 and contain the
series values. The much smaller threshold atom cannot be folded
into this integral.

**Interpretation.** Equation 2.19 explicitly removes the continuum
below the cutoff while compensating the threshold. In equation 2.22
the first-level atom is inserted afterwards. The integer cell selector
in section 4 acts above the processed endpoints. A large initial integral
therefore does not force any prescribed first multiplicity by itself.
The old failure of sufficient large-charge estimates in E3 also
settles no existence question. The following thermal argument is
independent of the particular repair scheme.

## E15. Count bounds for every positive completion

For any linear combination R of ordinary odd Laguerre polynomials
L_k(4πt) thermal S invariance gives

    Σ N exp(−pΔ) R(t) = −[R(−a)−2 exp(−p) R(1−a)+exp(−2p) R(2−a)].

Only primaries appear on the left. The Laguerre generating function
after the change of inverse temperature β=(1+z)/(1−z) makes the
reduced crossing relation even under z→−z. Absolute convergence at
a smaller temperature parameter dominates each fixed derivative.
See [the earlier thermal verification](modular_bootstrap_replication_20261223.md).

Use the 49 exact decimal nodes after the first in the high P=100
row of [the original inputs](../data/derived/modular-bootstrap/high-p100.json).
All exceed 3. Let T be the product of their squared linear factors.
Build F using odd indices through 199 with a simple zero at 3 and
the double nodes. Build G using odd indices through 197 with just
the double nodes. Normalize F(g)=G(g)=1. The lead fixes the highest
coefficient, solves and renormalizes. The independent referee fixes
the normalization in the system. The verified nonsingular solves
impose exact divisibility. Remainder intervals containing zero alone
would be insufficient.

Write F=(3−t) T Q_F and G=T Q_G. Both quotients are positive for
t≥g. The referee checked the coefficients after shifting by g,
including those of pQ−Q′. The lead verified the quotient signs and
the derivative signs on the band by interval transformations.
Consequently f=exp[−p(t−g)] F and h=exp[−p(t−g)] G decrease from
one to 0 and e=0.10696680935… respectively on [g,3].
Above the band f≤0 and h≥0. Thermal crossing gives

    A=Σ N f=143515137983883399728.36665…
    C=Σ N h=238092118394845613385.02855…

Thus the band count is at least A and the atom at g has count at
most C. The independent referee improved the direct upper bound C/e.
Take H=f+(h−f)/e, which is nonnegative past 3 and equals one at
both endpoints. On the band it has just one stationary point, a
maximum. For the polynomial part P of H, transform P′−pP under
t=g+(3−g)/(1+z), multiplying by (1+z)^degree. Its coefficients
in ascending order have a negative block then a positive block.
Descartes' rule and the endpoint signs prove the assertion. Hence

    A ≤ N([8,8.25)) ≤ A+(C−A)/e.

The upper test counts Δ=8.25 with weight one, which only weakens
the bound for the open right endpoint. Rounding inwards gives the
integer bounds above. The first independent verdict was pass.
The lead replayed the stronger combination with a separate solve.

## E16. What if the scalar is highly degenerate?

Allow just one scalar energy at Δ=8 and prohibit every other level
through 8.25. The first count is free. Search the earlier 119 thermal
and angular S equations, then the 122 equations including the thermal
b=3/4 comparison and two ST rows. At Δ=i/12 above the cleared band
keep spin 0 and floor(t), or both endpoint spins in each parity for
ST. At i=96 allow only spin zero. The search grid ends at Δ=96.
Every returned support was checked against the actual dimension and
twist constraints. Rebuild the signed vacuum and solve the square
matrix with explicit Laguerre coefficients in 1100-digit Arb.

| Rows | Positive real first multiplicity | Next dimension |
|---|---:|---:|
| [119](../data/derived/einstein/clear-s.json) | 1.64476312405 × 10²⁰ | 25/3 |
| [122](../data/derived/einstein/clear-st.json) | 1.66438953439 × 10²⁰ | 25/3 |

These magnitudes are in the E15 interval. Neither example has integer
counts or the infinite tail. Their first multiplicities alone lie
inside the new bounds. The E15 crossing equations are not included
in either finite solve. A choice of order 10²⁰ for the initial scalar
is therefore worth considering in a genuine modular construction.
No full solution is certified. Do not infer that an isolated scalar
is necessary or that choosing its multiplicity fixes the exterior
continuum.

### Reproduction

Use the live guard and monitoring rules in AGENTS.md with python-flint
0.9.0. Local Python 3.14 setup from the repository root is shown
below. The last two commands require SciPy and NumPy for proposal
generation. Searches write to new paths only.

```sh
python scripts/research_quota_guard.py
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_scalar.py
python scripts/einstein_scalar_check.py
python scripts/einstein_band.py
python scripts/einstein_band_referee.py
python scripts/einstein_clear_verify.py
python tests/test_einstein_inverse.py -v
work=$(mktemp -d)
python scripts/einstein_clear_search.py S scalar 1 "$work/s.json"
python scripts/einstein_clear_search.py ST scalar 1 "$work/st.json"
```

The final regression ran 36 tests across the new and earlier modules
and seven shared-spectrum tests. All 43 passed. A first default-path
invocation stopped at import because python-flint was outside that
path. The exports above fixed it. The entire batch including search,
tests, replays and internal checks stayed within the cumulative
1800-second local solver cap.

```sh
python -m unittest tests/test_{einstein_inverse,einstein_feedback,einstein_joint,einstein,modular_integer,modular_gap,modular_spin_pilot}.py
python tests/test_einstein_shared.py -v
```
