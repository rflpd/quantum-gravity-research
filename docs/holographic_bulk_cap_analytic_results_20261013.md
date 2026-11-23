# Leading cap preparation in analytic energy norms

## Why this is needed

The full tensor boundary result uses unrestricted plane heat moments.
Those are not by themselves a physical pure-state preparation: the
earlier [cap review](holographic_bulk_heat_preparation_review_20261012.md)
identified cross-slice leakage and instead established strong leading
state convergence with support-preserving filters. Ordinary strong
convergence does not control unbounded generators. Here the estimate is
strengthened before any claim of physical modular continuation.

## One-particle bound and explicit rate

Let d=tanh(.25), b_y<=-d, chi_-(u)=0 for u>=-d/2 and chi_-(u)=1
for u<=-d, with the existing smooth transition. The vector is

```
v_b,ell(E,k)=sqrt(rho(E,k))*exp(ik b_x)*exp(-ell^2 k^2/2)*f_cap,
f_cap=integral chi_-(u) h_ell(u-b_y) exp(Eu)du,
rho(E,k)=sqrt(E^2-k^2)/pi, E>|k|.
```

For fixed m>=0 integer and 0<=alpha<d/2 put delta=d-2alpha.
The spectral momentum integral is integral_-E^E rho dk=E^2/2.
Since f_cap<=exp(-Ed/2), uniformly in heat length and source center,

```
||E^m exp(alpha E)v_b,ell|| <= A_m,
A_m^2=Gamma(2m+3)/(2 delta^(2m+3)).
```

The same bound holds for the unsmoothed vector v_b,0. To obtain a rate,
set Cj=sup|chi_-^(j)|, j=1,2, finite for the fixed smooth filter.
For g_E(u)=chi_-(u)exp(Eu),

```
sup|g_E''| <= (C2+2C1 E+E^2)exp(-Ed/2).
```

Centered Gaussian Taylor remainder with variance ell^2 gives
|f_cap-exp(E b_y)| <=ell^2 sup|g_E''|/2. The linear Taylor term
integrates to zero; there is no edge correction at b_y=-d. Including
the spatial Gaussian, 1-exp(-ell^2k^2/2)<=ell^2 E^2/2, gives

```
|exp(-ell^2 k^2/2)f_cap-exp(Eb_y)|
 <=ell^2*(C2+2C1 E+2E^2)exp(-Ed/2)/2.
```

Consequently

```
||E^m exp(alpha E)(v_b,ell-v_b,0)|| <=ell^2 B_m,
B_m^2=(1/8) integral_0^infinity E^(2m+2)
                    (C2+2C1 E+2E^2)^2 exp(-delta E)dE.
```

Equivalently expand the square with coefficients
(C2^2,4C1C2,4C1^2+4C2,8C1,4) and integrate each monomial by Gamma.
This is an analytic bound with explicit finite filter constants, not a
rate fitted to numerical data. The norm error is O(ell^2); its square
is O(ell^4). The estimate is uniform in the compact source centers, not
in m or at the excluded alpha=d/2 endpoint.

## Actual-source Fock tangent and continuation

For the same-cap time-ordered vacuum subtraction, the leading ket tangent
is -integral_ket J(b) v_b,ell tensor v_b,ell in the normalized symmetric
two-particle space. This uses (a_dagger(v))^2|0>/sqrt2=v tensor v.
With H=dGamma(E) and L_J=integral_ket |J|, tensor subtraction and
(E1+E2)^m expansion yield

```
||H^m exp(alpha H)(psi'_ell-psi'_0)||
 <=2 L_J ell^2 sum_(j=0)^m binomial(m,j) B_j A_(m-j).
```

No additional alpha<d/4 restriction is needed: the exponential weight
factorizes over both particles. Include m=0 when describing a full graph
norm. This analytically integrates the exact source; it is not a norm
of a finite quadrature replacement for the source.

For Psi_ell(z)=exp(-izH)psi'_ell, these bounds give a Hilbert-space-valued
holomorphic continuation to Im z<d/2, with O(ell^2) convergence of every
fixed time derivative locally uniformly there. The sign is fixed by
|exp(-izH)|=exp((Im z)H). Real-time evolution preserves the error norm,
so the graph-norm error is uniform for all real times. Including spatial
translations gives the sufficient tube Im z+|Im x|<d/2 because |P|<=H.
The unsmoothed vector alone has a larger guaranteed range alpha<d;
that cannot be assigned to the whole regulated family from this proof.

These statements concern the leading free state and its translation
orbit. Observable insertions still need domain/energy bounds. The proof
does NOT justify pointwise stress convergence, metric differentiation,
global modular boosts, vertical-contour endpoint interchange, order-G
state corrections, entropy convergence or finite-coupling existence.
In particular a translation analytic tube is not the whole modular strip.

## Computational evidence

Stable cap legs use a log-CDF for the complete plateau and a direct
transition integral. Scaling by exp(dE/2) avoids overflow in the earlier
exp(E^2 ell^2/2)*CDF representation. Generalized Gauss-Laguerre integrates
the full energy half-line; Chebyshev quadrature handles k/E with the
correct square-root spectral weight. This is not a finite-energy packet.

Cases m0,1; alpha=d/8,d/4; b_y=-d,-1.5d; ell=.02,.01,.005 all pass
the analytic norm bound. Maximum squared-error quadrature refinement is
1.24e-11. Finest/previous error-norm ratios range .24901 to .28135,
consistent with the proved quadratic rate, including the cap plateau edge.
The tests also compare the stable leg with the old implementation and
check energies up to10000 remain finite. These tests support the code;
they do not replace the infinite-energy proof.

Report: `data/derived/holographic-bulk-cap-analytic-v1/report.json`.
SHA256: `8b77822de83a347329a3c9553754ccb3b81e032730fdf4d99bdecef3438f3371`.
Four production gates, fresh full replay/four hashes and three focused
tests pass. All command sessions terminated; no failed production gate.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_analytic.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_analytic.py -v
```

## Independent internal review and next gate

Franklin (01a135ca-7f2a-7f12-aa01-1f0a0a13c20d) checked the filter,
spectral factors, Gaussian Taylor constant, tensor normalization and
complex-time sign; supplied the explicit B_m expansion and source/Fock
bound above. Read-only analytic review, no numerical reruns; completed
and closed. No external expert review or novelty claim.

The pinned paper's equations4.60-4.73 require an infinite modular boost
and a horizon-supported distribution. This result does not establish
that limit. Next control the relevant boost/surface matrix elements of
the cap-preserving mixed metric, retaining source/reference and matter
terms, or take the Euclidean regulator limit first under a separately
justified prescription. Do not transfer the unrestricted finite-heat
plane metric directly to the pure prepared-state modular contour.
The full original goal remains active.
