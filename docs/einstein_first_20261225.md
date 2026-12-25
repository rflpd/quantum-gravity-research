# Which spins can occupy the first band?

25 December 2026. [Project Einstein](project_einstein.md), E44–45.

**Result for every candidate spectrum.** Let N₀ count primary
copies with J=0 and 8≤Δ<8.25. Let N₁ count both signs of spin one
with 8≤Δ<8.1875. Then

    N₀ + N₁ ≥ 9,978,214,448,848,909,795.

With no scalars in the band, N₁ alone must be at least
13,401,468,095,159,426,224. A band made entirely of spin two is
impossible. A multiplicity counts repeated states, even at the
same dimension and spin. This does not force both spin classes
to occur, nor does it determine the spin of the very first state.

**Result for finite tests.** All 157 selected equations admit
positive integer solutions with only scalars in the first band
and also with only spin one there. A further necessary equation
fails for each example. The two possibilities remain unresolved
for a full spectrum.

## Conventions and comparison

Use cL=cR=64, one Virasoro vacuum and no extra chiral currents.
Ordinary nonvacuum primaries have positive integer multiplicities,
integer J and t=Δ−21/4≥max(11/4,|J|). Assume local finiteness,
absolute thermal convergence at every positive temperature and
torus modular invariance. Use q=exp(−2π). No spin-reflection
symmetry is needed for the exclusion. The finite examples use
paired spins.

[E15](einstein_clear_20261223.md) forced a large total population
in 8≤Δ<8.25 without specifying its spin. The new test constrains
its composition. The [rotation study](einstein_rotation_20261223.md)
explains why replacing intermediate spins by endpoint spins can
lose essential angular constraints. Above the first band both
searches allow interior spin choices. The proof of exclusion
covers *every* allowed spin and energy.

## E45. The exclusion

For the [supplied coefficients](../data/derived/einstein/first-separator.json)
write P as the sum of 134 terms

    cₘₙ tᵐ Tₘ(J/t) Lₙ^(2m)(4πt).

Use Chebyshev polynomials of the first kind and generalized
Laguerre polynomials. Read decimals in order m=0,2,4,6,8 with
odd n ascending through 159,77,13,9,5 respectively. The
[angular derivation](einstein_rotation_20261223.md#scope-and-crossing-identities)
extends to these higher radial indices. In detail, set
X=2π(t+J), Y=2π(t−J), s=X+Y, z=(X−Y)/s.
The sum of the two chiral Laguerre differential operators
X∂²_X+(1/2−X)∂_X and Y∂²_Y+(1/2−Y)∂_Y becomes

    s∂²_s+(1−s)∂_s+[(1−z²)∂²_z−z∂_z]/s.

On sᵐ Tₘ(z)Lₙ^(2m)(s) the angular equation contributes −m²/s,
cancelling the radial singular term. The eigenvalue is −(m+n).
The polynomial basis of products of chiral Laguerre polynomials
of parameter −1/2 diagonalizes the sum. Only total degree m+n
can occur in this basis, so every term is odd under simultaneous
inversion of the two chiral temperatures. The identity is
polynomial and applies also to the vacuum inputs. Absolute
convergence at smaller inverse temperatures permits each derivative.

For nonvacuum copies with multiplicities N this gives

    0 = V + Σ N q^Δ P(t,J),
    V = P(−21/4,0) − 2q P(−17/4,1) + q² P(−13/4,0).

The [interval checker](../scripts/einstein_first_bound.py) gives
0.00773412<V<0.00773413. It checks the following statements.

1. For 11/4≤t≤3 and j=0,1 the derivative of q^Δ P(t,j)
   is positive. This follows from positivity of ∂ₜP−2πP.
   Both weights are negative at 11/4.
2. P is positive through t=80 for j=0 from 3 onward, j=1 from
   47/16 onward, j=2 from 11/4 onward and every integer absolute
   spin 3≤j<80 from t=j onward. This includes the two excluded
   upper endpoints in the count. On each closed interval [l,r]
   the code checks positive coefficients after substituting
   t=l+(r−l)/(1+x) and clearing the denominator. It bisects when
   necessary. The final cover uses 290 intervals.
3. For t≥80 expand each radial block including tᵐ in powers of
   t−80. For every power through 159 the thermal coefficient
   exceeds the sum of absolute angular coefficients. Since
   |Tₘ(J/t)|≤1, positivity follows uniformly up to |J|=t.

Set Cⱼ=V/[−q⁸ P(11/4,j)] for j=0,1. Only the two counted
regions can cancel the vacuum, and even there the largest
negative contribution per copy occurs at the lower endpoint.
Consequently

    N₀/C₀ + N₁/C₁ ≥ 1,
    9978214448848909794.70 < C₀ < 9978214448848909794.72,
    13401468095159426223.38 < C₁ < 13401468095159426223.39.

Rounding up gives the two integer bounds. An isolated internal
referee independently proved the combined bound for the wider
window 8≤Δ<8.25 for both spins, with a separate Laguerre
recurrence, 239 finite intervals, join at 64 and a check of
both adjacent integers. The narrower spin-one endpoint is a
lead extension, also tested with join 64. No external review or
priority claim.

## E44. What remains possible in the finite equations?

Use the same rows with the thermal block extended to n=199.
This includes the [E15](einstein_clear_20261223.md) thermal tests.
Add the three E16 rows. With z=2π√3 they have functions

    exp(πt/2) − (4/3) exp(−2πt/3),
    (−1)^J exp[(2π−z/2)t] (1−zt),
    (−1)^J exp[(2π−z/2)t] ((zt)²−2zt−1+(zJ)²).

These are the thermal comparison at 3/4 and two elliptic-point
constraints. They use the same four vacuum contributions. The
[search](../scripts/einstein_first_search.py) first finds a
positive square solve. To fix Δ=8 while making all counts
integers, add one movable atom. If A is the original matrix,
w the positive solution and v the solution for the new column,
the weights (w−λv,λ) keep the equations fixed. Choose a point
inside that positive segment at which the first multiplicity
is an integer. Round the other counts to integers, even for
nonzero spin, and solve for the remaining 157 dimensions by
[Newton iteration](../scripts/einstein_first_integer.py).

| Band at Δ=8 | Copies there | Next Δ, rounded | Correction bound | Contraction bound |
|---|---:|---:|---:|---:|
| [Spin 0](../data/derived/einstein/first-0.json) | 184424123628914281975 | 8.333333 | 5·10⁻⁴⁸⁹ | 2·10⁻²⁴⁸ |
| [Spin ±1](../data/derived/einstein/first-1.json) | 157032289058493677962 | 8.258333 | 5·10⁻⁴⁸⁹ | 5·10⁻²⁴⁹ |

Spin counts are combined over both signs. Each packet fixes its
first triple exactly and gives a box of radius 10⁻³⁵⁰ for the
other dimensions. The [checker](../scripts/einstein_first_check.py)
rebuilds the polynomials from binomial coefficients and encloses
the Jacobian J over the whole box. For the residual F at center
x and the fixed dyadic preconditioner C, the table bounds
‖CF(x)‖∞ and ‖I−CJ‖∞. Their sum with the latter multiplied by
the radius is strictly less than the radius. Thus u↦u−CF(u)
contracts the closed box into itself. C is nonsingular by the
same norm bound, so the fixed point solves the equations exactly.
An isolated internal reviewer independently accepted both boxes
using a recurrence and a 2600-bit interval check.

After freezing the packets we selected the additional m=10,n=1
row. Its residual must vanish. It lies between −104 and −103
million for the scalar packet and between −112 and −111 million
for the spin-one packet in this normalization. No full theory is
claimed. The failed row does not exclude other choices of levels
with either kind of first band.

## Reproduction and failures

From the repository root with python-flint 0.9.0 and assertions
enabled, observe the project quota guard and watcher rules.

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
python scripts/einstein_first_bound.py
python scripts/einstein_first_check.py
python -m unittest tests/test_einstein_{first,rotation}.py tests/test_modular_spin_pilot.py
```

Optional proposal replay requires SciPy and NumPy.

```sh
work=$(mktemp -d)
for c in scalar vector separator; do
  python scripts/einstein_first_search.py "$c" "$work/$c.json"
done
python scripts/einstein_first_integer.py "$work/scalar.json" "$work/a.json" 12
python scripts/einstein_first_integer.py "$work/vector.json" "$work/b.json" 120
cmp "$work/a.json" data/derived/einstein/first-0.json
cmp "$work/b.json" data/derived/einstein/first-1.json
cmp "$work/separator.json" data/derived/einstein/first-separator.json
```

All three files reproduced byte for byte locally. The verifier uses
the decimal packets independently of how a linear optimizer selects
its basis. Sixteen related tests passed.

The first grid failed when a square of an interval containing zero
returned an indeterminate value. Direct multiplication fixed it.
A coarse solver failure on a spinning band was inconclusive. Adding
fine nodes just above 3 and changing the LP method found the
spin-one witness. The order-79 separator search was inconclusive.
An order-199 proposal passed the grid but became negative between
samples near t=7.13. The regression suite includes a minimal dip
missed by endpoint sampling. Only the verified order-159 proposal
is used. Earlier 800-digit weight arithmetic did not determine
integer rounding reliably. The replay uses 1550 digits there.
