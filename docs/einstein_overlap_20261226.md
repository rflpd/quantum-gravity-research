# Testing signed corrections inside the observed intervals

26 December 2026 · E118–120 · [Project Einstein](project_einstein.md)

Allowing the signed input to overlap the tests changes the finite
problem substantially. A correction nearly minimizing that problem
fails two local density checks and the universal thermal test. See
[E121–122](einstein_occupation_20261226.md) for the independent
constraints on arbitrary positive spectra.

## Scope and conventions

Assume the [E111 response bounds](einstein_spin_cost_20261226.md)
and [E117 interval construction](einstein_cells_20261226.md).
Use exactly the E109 high-spin correction and E28 band inverse.
The external signed input f has |J|≤2 and energies in the indicated
range. Variation counts both spin signs before the inverse. The
fixed band is 166·10¹⁸ scalars at g=11/4. The free band allows
any positive mass on [g,3], with |J|≤t, including the spin-three tip.
E118 uses the E15 free-band ceiling of 1.028·10²¹. E120 instead
applies the joint thermal bound below.

For i=0,…,19 and j=0,1,2, let Cᵢ=(3+i/20,3+(i+1)/20], Wᵢⱼ the
reference integral of dt/√(t²−j²) there, m₀=1, m₁=m₂=2.
Test the 60 normalized outputs Dᵢⱼ=μ(Cᵢ,|J|=j)/(mⱼ Wᵢⱼ), where μ
denotes final mass. The threshold equation is also required.
The smooth table omits direct exterior inputs. Add 1/(mⱼ Wᵢⱼ)
for a unit of either spin sign inside the corresponding cell only.

## E118 · Lower bounds for 60 cell signs

Multiply the D rows by the frozen nonnegative numbers in
cell-candidates.json and add the threshold with its signed coefficient.
The result has form U+∫B dν+∫K df for retained mass ν. A positive
result or zero is necessary. Use the exact fixed term or cap the
retained response by 1.028·10²¹ times max(0,sup B). If the upper
bound on the first two terms is negative, divide its magnitude by
an absolute cap on K. This gives a lower bound on the variation.

The [checker](../scripts/einstein_cell_cost.py) encloses every spin
branch. Use the E111 normalized polynomials in √t or t. Split the
outer range into 16 pieces and enclose the value at each subinterval
center plus a derivative bound times its radius. Apply the same test
on each inner cell with its own direct term. Use closed enclosures
covering both one-sided limits at every jump, including 4. Treat t=3
itself as retained with no direct contribution. Include the E111
errors before dividing, weighted in absolute value, for raw and each
unit. Thus the argument covers arbitrary finite signed measures and
atoms. The discovery grids do not certify continuum signs.

| Support of f | Fixed lower bound | Free lower bound |
|---|---:|---:|
| (3,9] | 2.304·10²⁵ | 1.370·10²⁵ |
| (4,9] | 7.34·10²⁸ | 7.03·10²⁷ |
| [6,9] | 6.05·10³¹ | 7.48·10³⁰ |

## E119 · Continuous control

Use the [frozen index convention](einstein_cells_20261226.md#unverified-e118119-search-seeds).
The 57 signed packets have uniform z with half-width 10⁻⁶, clipped
at the boundary of their assigned region. At a boundary this leaves
length 10⁻⁶. The affine coordinates are √t for scalars and t otherwise
on [3,4] or [4,9]. The [solver](../scripts/einstein_cell_control.py)
integrates the smooth polynomial exactly over each window and includes
the direct term. It divides physical rows by 10²⁶ and imposes margin
10⁻⁶, with four extra positive slacks at zero-based rows 22,24,55,58.
The 61st equation cancels the threshold. For the fixed dyadic
preconditioner C the maximum upper endpoint of absolute row sums
of CA−I is below 1.3·10⁻²⁴. Thus the exact system is nonsingular.
Validated solution balls give every scaled magnitude and slack above
0.000256. The solution depends on the exact response columns.

External variation is below 2.3043·10²⁵. Thus at fixed band, overlapping
the tests permits a cost over 3,180 times smaller than any separated
input. The lower and upper bounds for this particular finite problem
differ by less than 0.014%. The [first reviewer](../scripts/review/e119/FIRST_VERDICT.md)
shifted the windows inward, keeping length 2·10⁻⁶ at boundaries.
This gives a second control with variation below 2.3044·10²⁵.
The lead added the --clip replay to the separate calculation after
the verdict. It reproduces 2.30429993415·10²⁵ for the shorter windows.

For the clipped case only, the [weighted Gram calculation](../scripts/einstein_cell_norm.py)
gives band variation below 1.610·10³⁹. Adding the direct inputs and
the E108 inverse error fits the E109 budget 6·10³⁹ for t≥37.
No packet meets a neighborhood of t=3.01. There the E115 smooth
densities for spins 0 and 2 are below −1.31·10²⁶ and −3.81·10²⁵.
Thus interval positivity hid negative densities.

## E120 · Charge the thermal budget once

Let H be the normalized order-100 E15 upper polynomial times
exp(−2π(t−g)), nonnegative everywhere on the support and decreasing
through 4. Its integral is below L=2.381·10²⁰. Use signed cell
weights y and signed threshold multiplier from cell-thermal.json.
For r≥0 chosen so that yᵢⱼ≥−r mⱼ Wᵢⱼ H(sup Cᵢ), positivity implies

    U + ∫B dν + ∫K df = Σ yᵢⱼ Dᵢⱼ ≥ −r (L − ∫H dν).

For a free band also choose r with B≤rH on the retained band and
at the spin-three tip. For fixed band use B(g,0) and H(g)=1.
This counts each retained and observed state once. The [checker](../scripts/einstein_cell_thermal.py)
computes r after rounding the witness. It uses right-endpoint floors
for H over 4096 band intervals. Scalar energy is convex in its affine
coordinate so the linear chord gives a safe upper endpoint.

| Support of f | Fixed lower bound | Free lower bound |
|---|---:|---:|
| (3,9] | 2.307·10²⁵ | 2.248·10²⁵ |
| (4,9] | 8.32·10²⁸ | 6.88·10²⁸ |
| [6,9] | reuse E118 | 3.37·10³¹ |

The fixed overlapping bound excludes both E119 budgets even for
other inputs of that variation in this family. A lower bound on
external variation alone cannot exclude larger inputs or other
constructions. E121 removes this dependence for the excessive
cell masses themselves.

## Replay

Follow AGENTS.md. From the root with the pinned environment and
assertions enabled, run each batch under the guard and watcher.

```bash
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_cell_cost.py
python scripts/einstein_cell_control.py
python scripts/review/e119/review.py
python scripts/review/e119/review.py --clip
python scripts/einstein_cell_thermal.py
```

Run python scripts/einstein_cell_norm.py separately. This regenerates
the large inverse and took about 150 user CPU seconds here.
