# Two finite spectra that cannot be completed above Δ = 24

26 December 2026 · [Project Einstein](project_einstein.md) · E46

Both choices of first spin still pass 187 exact equations with
positive integer counts. For each particular solution, even
replacing **all** states at Δ ≥ 24 fails to restore full modular
invariance. This constrains the low levels of these solutions.
It leaves both first spins and the existence question open.

## What the finite equations establish

Use the hypotheses, vacuum, polynomial basis and three extra rows
of [E44](einstein_first_20261225.md). Keep all its rows and add
every missing even m, odd n ≥ 1 with m+n ≤ 21. The maximum n in
ascending even m from 0 to 20 is now 199, 77, 17, 15, 13, 11, 9,
7, 5, 3, 1. This gives 184 polynomial rows and three extras. The
old failed m=10, n=1 test is included. Nonzero spins are paired,
and each count includes both signs.

| Only level at Δ=8 | Copies | Upper bound on ‖I−CJ‖∞ | Upper bound on ‖CF‖∞ |
|---|---:|---:|---:|
| [Scalar](../data/derived/einstein/angular-0.json) | 159771500491943045928 | 2.15 × 10⁻²⁴⁸ | 5 × 10⁻⁴⁸⁹ |
| [Spin one](../data/derived/einstein/angular-1.json) | 157563259669764720932 | 2.10 × 10⁻²⁴⁷ | 5 × 10⁻⁴⁸⁹ |

Both second dimensions are about 8.25833. The [interval verifier](../scripts/einstein_first_check.py)
uses binomial polynomials independently of the search recurrence.
Each Jacobian J encloses the entire box of 187 moving dimensions,
radius r=10⁻³⁵⁰. C is the fixed approximate inverse at the center.
The bounds give ‖CF‖∞ + r‖I−CJ‖∞ < r and ‖I−CJ‖∞ < 1.
The contraction and nonsingularity argument of E44 proves an exact
root in each box, with the strict twist and band margins checked.

## Why changing the high states cannot suffice

Use the real part of the reduced partition function √y |η|² Z.
At τ=x+iy a primary contributes

    N √y exp(−2πy(Δ−a)) cos(2πJx),   a=21/4.

Include the vacuum as (Δ,J,N) = (0,0,1), (1,1,−2), (2,0,1).
The real part works without reflection symmetry. Compare (x,y) =
(1/4,3/4) to its S image (−2/5,6/5). Keep all entries below D,
including the full interval uncertainty. Let R be the first sum
minus the second. Thermal S and positivity give the
[E4 bound](einstein_threshold_20261223.md) B(b) on the unweighted
primary trace at b=1/2, before multiplying by √b. Thus both
omitted contributions together have absolute difference at most

    E = B(b) Σ_{y=3/4,6/5} √y exp(−2π(y−b)(D−a)).

This includes all multiplicities at the endpoint D and arbitrary
allowed spin choices. No assumption about the discarded levels is
needed. A completion requires |R| ≤ E.

| D | First spin | Retained triples | R / 10¹⁶, rounded | Upper bound on E |
|---|---|---:|---:|---:|
| 64.0625 | 0 | 175 | −6.9010 | 5.88 × 10⁻¹² |
| 64.0625 | ±1 | 175 | −6.4728 | 5.88 × 10⁻¹² |
| 24 | 0 | 102 | −6.9162 | 1.258 × 10¹⁶ |
| 24 | ±1 | 101 | −6.5225 | 1.258 × 10¹⁶ |

All four intervals violate the inequality. An isolated internal
reviewer reproduced the original D=64.0625 result from the raw
files at 1536 bits, independently bounding the omitted thermal
trace at b=0.3 using the retained levels. The stronger D=24 test
was selected afterward. The finite root proofs and D=24 are lead
checks only. No external review, gravity dual or empirical claim.

## Failures and replay

The coarse grid suggested positive separation even for the union
of the two choices. It missed allowed support. A 164-row polynomial
check with exact twist endpoints yielded both positive real controls.
The smaller order comparison was stopped. Adding points 1/120 above
the twist floor and extra interior spins allowed both 187-row
solutions. The numerical search only proposes nodes. The stored
solutions independently refute exclusions based on these rows.

Run under AGENTS.md with python-flint 0.9.0, NumPy and SciPy.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_angular_check.py
python -m unittest tests/test_einstein_{angular,first,rotation}.py tests/test_modular_spin_pilot.py
```

Optional regeneration from the saved rational nodes (denominator
120). To repeat the numerical search, replace the copy command with
`python scripts/einstein_angular_search.py "$work"`. Numerical
optimizers can select different nodes.

```sh
work=$(mktemp -d)
cp data/derived/einstein/angular-nodes-*.json "$work/"
for j in 0 1; do
  python scripts/einstein_angular_search.py "$work" "$j"
  cmp "$work/angular-$j.json" "data/derived/einstein/angular-$j.json"
done
```
