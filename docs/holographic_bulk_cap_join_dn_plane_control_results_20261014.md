# Numerical Controls Pass; Uniform Tail Certificate Fails

The previous turn produced a coupled full-plane pilot. This turn tests
the two missing numerical refinements and independently challenges a
rigorous first-derivative tail estimate. No objective or tolerance changed.

Base response: 3.54339241670464e-5.
Joint split-momentum response: 3.543393644029777e-5.
Higher split orders: 3.543393665675992e-5.

| Check | Relative response change |
| --- | ---: |
| eta quadrature192 to384 | 1.29896e-14 |
| split q at1 | 5.98459e-8 |
| split k at1 | 3.03823e-7 |
| split both | 3.46370e-7 |
| higher split orders versus base | 3.52479e-7 |
| higher split orders versus joint split | 6.10889e-9 |

All numerical gates pass at0.001. These remain empirical, not certified
global quadrature errors. No accepted continuum coefficient or entropy
claim follows from the successful refinements.

## Certified Bound and Its Failure

For t in(0,1), chi(t)=sigmoid(f(t)), f=1/(1-t)-1/t. On[1/4,3/4],
f'<=32 and sigmoid'<=1/4, so chi'<=8. For t<1/4 let u=1/t>=4:

    chi'(t) <= exp(4/3)*(u^2+16/9)*exp(-u).

The polynomial-exponential factor decreases for u>=4 since its
derivative is exp(-u)*(2u-u^2-16/9)<0. Its maximum gives
(160/9)*exp(-8/3)<8. Reflection handles t>3/4; endpoint derivatives
vanish. Thus ||partial_y chi||_infinity<=16/GAP, including the
constant extensions. This is a global bound, not a sampled maximum.

For N^2=||G_ell||^2=1/(2*sqrt(pi)*ell),

    ||G'_ell||=N/(sqrt(2)*ell),
    ||(chi G_ell)'||<=N*(16/GAP+1/(sqrt(2)*ell)).

The reviewed bounded-form estimate, x Gaussian integral and both-cap
mass<261 therefore give

    |delta response beyond Q|
       <=261*Cstar/(ell^2*Q)*(16/GAP+1/(sqrt(2)*ell)).

At Q48 this is11623.554864365717, or328034648.648 times the pilot
response. It fails the required0.001-relative certificate by a huge
margin. This proves only that THIS bound is insufficient; it does not
imply that the actual tail is large or that the model fails.

Independent Avicenna review verified the derivative proof, Gaussian
norms, response prefactor and numerical bound. It confirmed there is
no extra factor for reflected caps. No files edited by reviewer.

## Verification and Next Control

Twenty-one focused DN tests pass. Production intentionally exits1 on
the failed certificate gate, while all numerical gates pass. No
full-suite claim. The report contains27 provenance entries.
Full replay matches all values and provenance, then deliberately exits1
on the same certificate failure. All owned jobs terminal; reviewer closed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_plane_control.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Report: data/derived/holographic-bulk-cap-join-dn-plane-control-v1/report.json
SHA256: 744fe7e57b39e468bba8895ba5c2adb10d73ec63a4d3fe8fe7926b0433782af1

Next retain the actual source weighting instead of a global worst-case
Gaussian/transition and very loose mass bound. With both-cap measure mu,
the independently checked sharper route is

    |delta response| <= 2*Cstar*sqrt(pi)/(ell*Q^r)
       * sqrt[integral ||h_b||^2 dmu]
       * sqrt[integral ||h_b^(r)||^2 dmu].

Higher r helps only if its derivative constants remain controlled.
Certified derivative/source integrals or a sharper kernel-specific tail
bound are required; do not promote ordinary quadrature to a certificate.
Use the original smooth capped datum for derivative bounds and add the
separately bounded source-window error. The sharp numerical window is
not H1. Preserve the failed uniform certificate as an obstruction to
that route, not to all routes. Full state/modular/QES/matter and entropy
requirements remain open. Goal ACTIVE.
