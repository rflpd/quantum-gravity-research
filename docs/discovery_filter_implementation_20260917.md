# Causal Filter: Pre-Run Implementation Contract

Date: 2026-09-17. The five-step pilot was approved. This contract is written
before the first pilot run. The original proposal is preserved unchanged;
`config/discovery_causal_filter_execution_v1.json` resolves implementation
choices and pins it by SHA256. Runs retain copies/hashes of the implementation
and both configurations. No new source acquisition is needed or authorized.

## Mapping To The Source

Pinned source: `fan_yang_2511.12886v2.pdf`, section 4, equation (4.1), pp. 22-23.
The cached text was rechecked in this turn. It describes forming both
transformed components from the current measured pair and averaging them
with that pair, then repeating. Our complex notation is

```text
H f(x) = (1/pi) PV integral f(u)/(u-x) du
g = R+iI
P g = (g-i H g)/2.
```

We match that simultaneous linear map. The source's exact grid, interpolation,
finite integration rule, noise samples, contact-term subtractions and tail
implementation have not been recovered. We do not claim an exact replication
of its figures or of its full inverse-scattering calculation. Our decaying
rational signals are not the paper's growing CFT scalar correlators.

## Independent Limits

On the full-line square-integrable domain, `H^2=-Id`, giving
`P^2-P=-(Id+H^2)/4=0`. Causal responses satisfy `H g=i g`; their complex
conjugates on the real frequency line satisfy the opposite sign. Thus `P`
retains the former and removes the latter. Adding a causal contaminant does
not make it removable by this identity. These are standard mathematical facts,
not our novelty claim.

Verify the sign/causal pair by independent scalar principal-value quadrature
for lower-half-plane rational poles. A separate odd-length periodic Fourier
control uses multiplier `+i sign(k)` and explicitly removes DC. This verifies
algebra on its own periodic zero-mean domain, not equality of periodic and
nonperiodic boundary conditions. Repeating a formula used to generate its
own target would not be independent validation.

The initial regression check caught a reversed label in the periodic test
fixture: with our `+i sign(k)` convention, `exp(+i m theta)` is retained,
not `exp(-i m theta)`. The fixture was corrected before the first pilot run;
the transform, proposal and tolerances were unchanged. The initial failed
test log is retained as `discovery_filter_tests_initial_20260917.log`.

## Finite-Window Operator

For odd N, centres are `x_i=(2W/N)(i-(N-1)/2)`. Interpolate linearly between
centres and extend constantly to the edges `a=-W,b=W`. At every centre x,
integration by parts yields

```text
pi H_W f(x) = f(b) log|b-x| - f(a) log|a-x|
              - sum_j ((f_(j+1)-f_j)/(x_(j+1)-x_j))
                * [L(x_(j+1)-x)-L(x_j-x)]
L(v) = v log|v|-v,   L(0)=0.
```

The cancelling PV logarithms are handled analytically; x never equals a or b.
Test this matrix against constant data with a known logarithmic transform
and an independent quadrature of `(f(u)-f(x))/(u-x)` plus the exact constant
term. Include outer cells, centre and interior locations. No infinity is
replaced by an arbitrary finite number. The full score includes every cell;
central scores clip cell weights to [-2,2].

The zero-completion update is linear. The oracle update instead adds the
fixed Hilbert tail of the true baseline, integrated outside the window by
SciPy adaptive vector quadrature with one worker. It is affine. The oracle
knows the baseline outside the window, not the contaminant or noisy data;
this supplies external truth and is not a deployable denoising claim.

## Cases, Budgets And Failure Handling

Three windows, three grids, two completions, three deterministic controls
and eight fixed noise seeds give **198 histories / 990 saved iteration rows**.
Draw noise with PCG64 in the specified order and impose even-real/odd-imaginary
parity. Reuse the same initial array across tails/iterations. Reusing a seed
on a different grid is not an identical physical realization across grids.

One worker and one inner numerical thread. Controls, stress calculations and
plot generation count toward the shared 300-second experiment budget.
Regression tests and implementation time are separately reported. Enforce
1 GiB address-space limit, record peak RSS, retain at most 20 MB aggregate
pilot output and preserve 100 GiB free disk. No acquisitions, observations,
MCMC, physical fits, outreach or holdouts.

An exclusive lock prevents concurrent pilots. Failed finalized attempts charge
their elapsed time; an unfinalized attempt conservatively charges its entire
reserved remainder. The runner never deletes older attempts to reclaim time
or output allowance. Controls must pass before stress cases run. Partial
results and exceptions are retained; successful code tests are not physics
evidence. The final decision must distinguish known controls from any genuinely
method-specific result and retain the option to stop/pivot.
