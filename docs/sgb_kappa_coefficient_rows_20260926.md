# Surface Gravity In Coefficient Space

## Derivation

Set p=r_plus, q=p(2-p)=a^2, S=p^2+q*u^2, and K=g_tphi^2/g_phiphi.
The horizon lapse derivative is

    A1=-H1_r+K_r*(2H2-H4)+K*(2H2_r-H4_r)
    kappa1=(p-1)/(4p)*(A1/A0-H3), A0=S*(p-1)/(2p^2).

At the horizon, K=q*(1-u^2)/S. Direct symbolic differentiation verifies

    S^2*K_r = q*(1-u^2)*[S*(2/p-B_r/(4p^2))-2p]
    B_r = 4p^2+2p*S+2q*(1-u^2).

Therefore S^3*kappa1 is a polynomial of angular degree at most lmax+6 for the
current polynomial H basis. The factor S is strictly positive outside the
extremal/degenerate cases under study; clearing it introduces no angular zero.
Construct this numerator directly by Legendre polynomial multiplication.

Constant kappa is equivalent to

    N(u)-S(u)^3*N(0)/S(0)^3=0, where N=S^3*kappa1.

Enforce each Legendre coefficient of this expression instead of angular sample
values. The value of constant kappa remains free. No new physical condition or
chosen numerical value is introduced. The implementation uses q=p(2-p); its
last-bit difference from saved a^2 is covered by the direct formula comparison.

## Executed Checks

- Symbolic identity for S^2*K_r passes exactly.
- At degrees6/6 and26/26, reconstruct the existing direct kappa-row formula at
  47 independent angles; max scaled errors3.085e-15 and1.120e-13.
- Combine the new rows with the Chebyshev angular boundary matrix and existing
  asymptotic rows, then test every boundary nullspace vector at those angles.
  Maximum direct kappa variation is1.420e-14 and1.430e-12.
- Remaining degrees of freedom:67 and1347. The26/26 count matches the preceding
  sampled-kappa candidate, providing a rank check rather than a success claim.

These are algebra and subspace checks, NOT a newly refitted metric. Floating
coefficient rows do not guarantee exact enforcement after solving and storing
binary64 coefficients. In particular, angular-derivative leakage must still be
measured on the resulting fit; no improvement is assumed from representation
alone.

## Next And Reproduction

Replace only the sampled-kappa rows in the controlled26/26 Chebyshev-boundary
fit with these coefficient rows. Keep interior data, weights, other constraints
and rank threshold fixed. Repeat the unchanged high-precision horizon and
ingoing audits. If leakage remains, separate nullspace/solve rounding from
representation error before changing precision or physical conditions.

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_kappa_coefficient_rows.py --verify`

Report and dependency hashes:
`data/derived/sgb-kappa-coefficient-rows-v1/report.json`.
No new physical prediction, qualified metric, or discovery.
