# Frozen occupied-bank preparation diagnostic

2026-10-25. A new, distinct contribution within the same adopted analytic
cycle. The completed initial-face campaign is reused unchanged. This
protocol qualifies computation of B and V=J+B on the occupied bank; it
does not replace the actual selected modular E/L completion requirement.

Use the independently accepted
[covariance reduction](holographic_bulk_occupied_bank_reduction_20261025.md),
original fixed w,ell,cap and minimal scalar. Set kappa=1, q=+E, E=1,3.
Source pair: ket47 and reflected-bra83 of source_grid(8,16). The occupied
bank is beta=-1 for the ket and beta=+1 for the reflected bra. Center
weights are recorded, not multiplied into an individual b,b attachment.

The exact spatial source product is
exp(i E bx) exp[-ell^2(l^2+E^2/4)], k=l-E/2.
The temporal factors are evaluated on the real omega line. For ket
reflection sign r=+1 and bra r=-1, they are

```
cap_transform(r omega,by)
 *exp(E by+E^2 ell^2/2)
 *cap_transform(-r omega,by+E ell^2).
```

The original cap mask and its real endpoints remain fixed. These four
cases have shifted centers still below -GAP. No mask is continued to a
complex coordinate. C,D,C_U use the real unshifted P=hypot(k,omega).

Compute radial symbols on the triangle0<s<r<R, splitting at R/2 in
both variables to handle the original cutoff. The analytic kernels are
2g for C, (r^2+s^2)g for D, and2g+P partial_P g for C_U, each weighted
by N^2 tau(r)tau(s). Preserve the full piecewise normalized radial weight.
Stable expm1 expressions handle small P; exact limits are used at P=0.

| Rule | l per panel | omega per panel | omega cutoff | radial triangle order | symbol nodes | cap order |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| coarse | 16 | 16 | 256 | 48 | 257 | 96 |
| fine | 24 | 24 | 512 | 72 | 513 | 144 |

The l range is [-48,48], split symmetrically at0,.05,.2,.5,1,2,4,8,16,
32,48 andE/2. Omega is split symmetrically at0,.125,.5,1 and every
positive multiple of4 up to its cutoff. The symbol table grid is
expm1(linspace(0,log(601),node_count)), including0 and600. Use cubic
splines with no extrapolation. The maximum sampled P is below600.

Before worker calculations, qualify the symbols at the fixed points
P=0,.03,.1,.4,1,3,8,17,37,73,151,307,511. The independent reference is
the previously accepted original radial moment code: tail_moments(0,P)
with96 outer and96 inner radial order, giving C=-N V, D=-N W,
C_U=-N U. This uses the full radial derivative in U, not a differentiated
interpolation table. Check C(0)=2pi integral w^2 independently. This is a
needed implementation check for the new B contribution, not a repeat
of the completed scalar leg campaign.

Prospective gates:

1. All eight source/E/rule tasks finish and all values are finite.
2. Both interpolated radial tables agree with the independent symbol
   reference within1e-10+1e-6 abs(reference), in every component/point.
   Direct fine triangle values are checked against that reference too.
3. Positivity and bounds0<=C_U<=C,0<=D<=R^2 C hold at all table nodes,
   allowing1e-11 absolute roundoff; C(0) agrees with2pi integral w^2
   to relative1e-10. The script never clips failed symbol values.
4. For each B component, B sum and occupied-bank V=J+B, refinement
   difference <=2e-8+2e-5 max(abs(coarse),abs(fine)). Use the matching
   saved coarse/fine J values; do not rerun or modify the J campaign.
5. After removal of the known spatial phase, the imaginary part of B
   and V is <=1e-12+1e-10 abs(value). The full complex coefficients
   and all three B terms are saved.
6. Deliberately omitting B must fail the retained-term diagnostic:
   abs(B_fine)>10*(2e-8+2e-5 abs(V_fine)
      +abs(V_fine-V_coarse)). Apply separately to all four cases.
   This is a numerical-resolution control, not statistical significance.
7. All frozen inputs, including the prior J report, remain unchanged.
8. At most eight workers, BLAS threads1, <=600 seconds total numerical
   computation including symbol work/failures, and<1GB new artifacts.

Save source/energy/rule records, table and control values, individual
contributions, complete B,V, exact input/script/protocol hashes and
snapshots. A parent deadline terminates workers, retaining completed
artifacts and a failure report. No automatic retry or gate relaxation.
No extra physical cases or follow-on numerical campaign in this batch.

Refinement jointly changes quadrature, interpolation and the omega
cutoff. Agreement does not certify their separate tails or the total
error. The earlier exact radial-tail bound applies only to J's omitted
radial tail. A passed B+J diagnostic does not identify the full physical
metric inverse, modular regions, RT/source traces, selected E/L residual
or the complete entropy correction.
