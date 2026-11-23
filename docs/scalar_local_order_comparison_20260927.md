# Local Scalar Cubic And Quartic Order Comparison

## Result

Combined the checked Schwarzschild axial ell=2 fundamental-mode responses
with the published one-real-scalar local Wilson coefficients. This is a
restricted known-physics EFT prediction through the first two nonzero local
curvature orders, not a full finite-mass response or a new discovery.

Define `u=m_scalar*M_BH`, `g=G/M_BH^2`, and use units hbar=c=1.
The retained action coefficients and response normalizations give

```
delta(M_BH*omega) = g/(30240*pi*u^2)
                   * [K3 + (11*K1+K2)/(20*u^2)].
K3 ~  0.2460611 - 0.1321339i
K1 ~ -0.0793814 - 0.0576077i
K2 ~ -0.1990070 - 0.3523199i.
```

The coefficients refer to the canonical action with the half-epsilon dual.
The source b1 sign and b2 factor-four conversions are applied before combining.
The numerical variants, not just the displayed rounded values, are used.

At u=10 the quartic-to-cubic ratios are:

- Complex magnitude: about 0.00260773, or 0.260773 percent.
- Real component: about -0.00217873; partial cancellation of the leading
  real-frequency correction.
- Imaginary component: about +0.00373108; reinforcement of the leading
  damping correction, both imaginary terms being negative.

These are ratios to the cubic correction, NOT fractional changes relative
to the GR mode or a detector signal. They scale as u^-2. At u=30 and u=100
the magnitude ratios are about 0.028975 percent and 0.0026077 percent.

At u=10, the combined shift per g is approximately
`2.58443e-8 - 1.39605e-8 i`. No numerical g or actual particle/black-hole
mass was selected, and no inference about detectability is made.

## Validity And Uncertainty

The scope follows `local_vacuum_matching_scope_20260927.md`: local,
asymptotically flat vacuum, minimally coupled real massive scalar, linear
order in loop-induced coefficients, and admissible field redefinitions.
It excludes cubic-squared contributions at higher loop order, additional
bare UV terms, graviton loops and state-dependent/nonlocal effects.

The chosen u>=10 screen alone does not prove all EFT conditions. Weak
curvature, loop perturbativity and appropriate frequency scales must also
hold. A small ratio of the first two orders does not bound the uncomputed
remainder or establish convergence of the complete expansion.

All 96 combinations of the available K3/K1/K2 numerical variants were
propagated. Their ranges quantify only variation among correlated numerical
settings, not confidence intervals, independent samples or certified errors.
The earlier literature discrepancy remains documented even though the
canonical quartic coefficients have independent table corroboration.

## Reproduction

```
python3 scripts/scalar_local_order_comparison.py
python3 -m unittest discover -s tests -p 'test_scalar_local_order_comparison.py' -v
```

Five focused tests pass, including exact Wilson-coefficient ratios, inverse
mass scaling, hash rejection and invalid-domain rejection. Four upstream
reports are pinned by SHA256. This batch combines saved verified results;
it does not rerun their ODE solvers or independently derive loop amplitudes.
Report: `data/derived/scalar-local-order-comparison-v1/report.json`.
The full suite was not rerun. No downloads or observations were added.

Next: validate the linear combination with a direct mixed-operator solve,
then use the existing reach analysis to decide whether any genuinely new,
controlled observable remains worth pursuing. Do not market this successful
reproduction as a new quantum-gravity theory.
