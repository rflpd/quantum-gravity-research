# E132 isolated first verdict

**Conditional pass.** Taking E59's projected moment enclosures as given, I get
the following strict lower bounds for N_j D exp(-2πaD), with N_j counting
primary copies in 1/12 < δ < 2 separately at each signed spin. Here
a = 21/4 and D = sqrt(2|j|/a).

| Spin magnitude | l | upper cap rounded up | lower bound | weakest magnitude |
|---|---|---|---|---|
| 11–21 | .23 | 697.489786 | 8178.9255 | 11 |
| 22–160 | .16 | 732.746064 | 11021.4391 | 160 |
| 161–399 | .09 | 770.539631 | 11112.9235 | 399 |

The script uses full internal caps. The weakest computed lower estimate
is about 8178.9255061. No distinct-dimension or outside-range claim follows.

## Conversion and challenges

Orient the larger weight on the left. The reduced chiral energies are
|j| + δ/2 and δ/2. At r = 1+k/16 each copy contributes
exp(-2πl|j|) x^(16(l+1)) x^k. Hence contracting the 21 moments with
ascending coefficients of F gives S ≤ N_j exp(-2πl|j|) B for any positive
upper cap B on x^p F, p = 16(l+1), in the window. Multiply the lower
endpoint of S by D exp(2π(l|j|-aD))/B. Swapping chiral labels preserves
the hypotheses and the universal moment enclosures, so both signs obey
the bound without parity symmetry or a factor of two.

The square makes F nonpositive throughout both excluded regions including
δ=0 and the whole infinite tail. Both boundary values vanish. Inside, I
bisected the closed x interval using Arb. Where x F' + p F has strict sign
on a whole box the corresponding endpoint suffices by monotonicity.
Otherwise the entire box is evaluated at depth 56. This covers internal
zeros and extrema without assuming simple roots or sampling between them.

## Scope

I used the stated cL=cR=64, sole unit vacuum, no currents, integer spin,
Δ≥8 and δ≥0 for nonvacuum primaries, positive multiplicities, local
finiteness, thermal convergence and full S,T. The reduced vacuum product
exp(πa(l+r))(1-exp(-2πl))(1-exp(-2πr)) gives signs +,−,−,+ at levels
00,10,01,11. Its direct spins 0,±1 miss all requested residues mod 2048.
The twist phases give exp(2πi J t), consistent with positive DFT index.
Positivity and δ≥0 allow chiral temperature comparisons. The complex
S continuation, dual trace error and alias bounds are shared E59 inputs
and remain provisional. I found no further gap in the filter or conversion.

Only the brief, quota and review instructions, permitted E59 code and
dependencies and flint were used. No prior verdict or author solution.
A 192-bit attempt stopped at the shared imaginary-residual check in the
last band. At 512 bits the check stayed enabled and all 389 magnitudes
passed, including a repeat with explicit threshold checks.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts" python scripts/review/e132/review.py
```
