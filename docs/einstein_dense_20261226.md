# E65 · A denser integer high sector on the moving circle

26 December 2026. Keep the [E62](einstein_delay_20261226.md) image
weights, switch distribution and joint integer rounding. At 2^k≤j<2^(k+1)
replace the Gauss–Legendre order on [m,m+1] by

    N = 32 + 8 floor(√(2^(k+1))) + m².

This is a prescription for both signs from j=23, without a low
completion. The [E64](einstein_laguerre_20261226.md) density
obstruction applies to the previous support. It does not apply
to this replacement. We verify directly that the new sum satisfies
the complex circle test underlying that obstruction.

## What carries over

At x=√(j+s²), m≤s≤m+1, we still have N≤4x² because
32+8√(2j)≤4j for j≥23. Thus the E60 smallest-node bound
with the E62 coefficients still gives unrounded multiplicity
greater than four. The change by less than two copies leaves
positive integers. Local finiteness follows by bounding j,m at
bounded Δ. The per-block total is at most

    16 exp(α√j+2α(m+1))+2N ≤ 64(j+1)(m+1)² exp(α√j+2α(m+1)).

This gives thermal convergence and retains the E60 tail enclosures.
Common order on each dyadic block, ordered nodes and log N of the
same growth retain the E62 discrepancy proof. All fixed rational
angle estimates, compact-temperature large-spin and fixed-spin hot
expansions there remain valid. The actual rounding algorithm may
need increased precision for large blocks. The infinite construction
uses exact rational approximations with the stated error guarantee.

## Absolute accuracy at growing complex temperature

Use the notation of E64. On either circle in that proof we have
Re B≥1 eventually and |B|²/Re B≤D/2+o(D). For every j fix
the cell coefficients before integrating. On the complex disk
of radius one centered at m+1/2 continue the square root
√(j+s²) from its positive value and conjugate only the constant
phase in the right bracket. With s=u+iv,

    |exp(−pBs²)| ≤ exp(p |B|² v²/Re B).

The absolute sum of the image kernels on this disk is bounded
by 32 exp(α(√j+2m+3)), by the factorization at ±i√j in the
[E60 argument](einstein_packet_referee.md). Cauchy approximation
by the degree 2N−1 Taylor polynomial, positive weights and exactness
give a total absolute quadrature error after summing all m bounded by

    const · exp(α√j+pD/2+o(D)−16 log(2) √j)
          · Σ_m exp(2αm−2 log(2) m²).

In units of D the exponent is below 3C/2 by a fixed margin since
16 log(2)√(a/2)>C/2+p/2+6. All included images beyond q=1
in the integrals together cost O(exp(α√j/2)) by the real-axis
absolute bound, Q/√(j+s²)≤1 and Re B≥1. The q=1 integral is
exactly I(B). Rounding costs O(1+√j) on these circles even
without cancellation. Consequently the candidate obeys (1) in
E64 with room to spare. This concerns one-spin traces and does
not imply a modular relation between temperatures.

## Controls

The [finite replay](../scripts/einstein_coupled.py) admits every
rounding perturbation of two copies per node, including the tail
estimate from m=9 onwards. Numbers below bound the distance of
the entire new interval from the center of the E59 enclosure,
divided by its radius. All rows use l=1/(2D).

| j | r | Upper fraction |
| ---: | --- | ---: |
| 1023 | D/4 | 1.85 × 10⁻³⁶ |
| 1023 | D/8 | 1.10 × 10⁻¹⁸ |
| 2047 | D/4 | 3.40 × 10⁻⁵¹ |
| 4095 | D/4 | 5.12 × 10⁻⁷² |
| 3071 (reserved) | D/5 | 3.32 × 10⁻⁵⁰ |

The original E62 row also fails at the reserved point, with relative
gap about −2.478 × 10⁻¹¹². The E65 rule separately passes all 3,424
previous spin checks and 205 high-sector budgets. Worst interval
fraction is below 9.36 × 10⁻⁹ and minimum relative budget slack
is about 7.63 × 10⁻²⁵. No low fit was reused. The first rounded
block (k=4,m=0) has 648 integer groups and all 4,402 tested
rectangle discrepancies are below 8.56 against bound 112.

Follow AGENTS.md in the bootstrap environment.

    export OPENBLAS_NUM_THREADS=1
    python scripts/einstein_coupled.py
    python scripts/einstein_delay_probe.py --factor 8
    python -m unittest tests/test_einstein_{coupled,delay,packet,strip}.py

These are lead calculations. The E63 independent check concerned
the old proposal at 2047. A construction can satisfy these comparisons
while its sum across spins still fails S. E61 demonstrates this risk.
The fixed-angle regular remainder must still be matched to bounded-spin
data up to a flat error. The E62 necessary condition retains the same
exponent since V≥const/j² for the new first nodes as well.

## Subsequent test

[E66–67](einstein_links_20261226.md) excludes the full weighted
proposal even allowing arbitrary completion through spin 22.
The separate one-spin accuracy statements remain valid.
