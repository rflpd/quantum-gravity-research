# Full symmetric induced-boundary response

## General endpoint and heat operator

Keep the finite-heat, wall-fixed radial solution from the growing bridge.
For v_ij=2A_ij(s,P), with symmetric A, write Q=r+t, d=k.l and

```
F[A]=trA*(rt+d)-2ki Aij lj,
X[A]=2ki Aij lj+(p^2/2)*trA.
```

The bulk scalar DN integrand is exp(-Qs)(F[A]-trA'/(2z)).
Transport to boundary half densities adds -trA0*Q/2. Comparing with
the raw gravitational derivative integral gives

```
DN_eff-Graw=F[A0]/Q-trA0*Q/2=-X[A0]/Q.
```

At the same time delta Lbar=X[A0] for the negative half-density
Laplacian. Equivalently delta(-Lbar)=-X. Both heat legs therefore give
the intrinsic spectral kernel

```
-X*(r exp(-ell^2r^2)-t exp(-ell^2t^2))/(r^2-t^2).
```

The growing metric has only C2_LL for P along L. Its action contraction
trA0 trC2-tr(A0 C2) selects A_TT, not trA0. Thus subtract the previously
derived growing loop only from the TT component. The probe's interior
radial profile drops out; its upper data still must vanish appropriately.

## Independent longitudinal identity

For A_LL=1, X=2u_L^2=(r^2-t^2)^2/(2p^2). The spectral divided
difference simplifies before integration. Symmetry under u->-u and
k=u+P/2 gives

```
I_LL=-1/p^2 integral_k (2k.P-p^2)*|k| exp(-ell^2 k^2)
    =integral_k |k| exp(-ell^2 k^2)
    =F0=1/(8sqrt(pi)*ell^3).
```

The odd momentum term vanishes. The integral is convergent at finite
heat, so this is not inferred from a subtraction convention or numerics.
The LT response is odd under u_T reflection; it vanishes. The independently
computed trace and TT integration then give, before source weighting,

```
delta F_scalar,heat-Gbar_full
 =A_LL*F0+A_TT*(H+C-wB-F0).
```

All components here are coefficients of A, with delta g0=2A. If a
stress tensor is defined by delta F=(1/2) integral T^ij delta g_ij,
the same coefficient is T^ij in these normalized units. A raw functional
derivative with respect to g instead contains the factor1/2. Retain the
earlier sqrt2*pi conversion for the physical source/logZ convention.

## Contact-inclusive linear Ward check

At fixed scalar source, the unnormalized flat one-point contributes the
identity density F0*delta_ij. Its contraction with P is F0*P_j;
this is the expected source/measure term, not a violation to tune away.
Subtracting the same local identity functional that sets the flat
one-point to zero removes it. The remaining response is

```
Pi_ij(P) = (delta_ij-P_i P_j/p^2) * [H+C-wB-2F0] * Jhat(P).
```

Explicitly, for a boundary diffeomorphism with fixed scalar J,
delta_g F=-F[xi.partial J]=F0 integral J div xi. Joint source transport
would cancel this contact. The subtracted result, not the unsubtracted
functional, obeys the source-free linear Ward identity.

It is transverse at every nonzero P and finite heat in this declared
plane/radial domain. The general symmetric endpoint algebra, LL integral
and shear parity are what establish this, not just the symbolic fact
that a postulated transverse projector has zero divergence.

The induced curvature variation is
delta R0=2(p^2 trA-P_i Aij P_j)=2p^2 A_TT. Hence all remaining local
divergences are removed by the same induced-only representative from
the trace calculation. It acts only in the transverse channel; no
normal-derivative counterterm is introduced by this full-tensor extension.

After the specified heat-first subtractions at fixed w,mu,p, the coefficient
of the transverse projector is

```
-w*p^4/(256pi)*[log(16mu^2/p^2)-EulerGamma-3].
```

It vanishes in the subsequent fixed-momentum wall limit. This is agreement
with the necessary flat-primary mixed-response target within the chosen
linear prescription. It does not prove the full nonlinear reference,
global metric/gauge selection, physical causal inverse or entropy identity.
The p->0 projector by itself is direction-dependent; the subtracted
coefficient tends to zero, including the displayed p^4 log p term.
Uniform arbitrary-probe and finite-cap limit claims require their own
bounds and are not inferred from the finite mode grid.

## Verification

Seven gates, fresh full replay/five provenance hashes and three tests pass.
All command sessions terminated; no failed production gate. Longitudinal and transverse integrals
are evaluated separately, rather than defining TT as trace minus LL.
Maximum LL/F0 absolute error5.69e-14, TT/graph error1.45e-12,
angular96/144 refinement2.28e-13. Complete-angle shear controls are
below6.94e-18. These are implementation checks of the analytic identities,
not experimental precision or a novelty claim.

Report: `data/derived/holographic-bulk-induced-tensor-v1/report.json`.
SHA256: `a20cf00a838d10948c705b283839f5e0b5bb2b1b13d71fccf9bfdf6368fbcd3c`.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_induced_tensor.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_induced_tensor.py -v
```

## Independent internal review

Plato (01a135c4-e523-7791-8727-498cdbd74be0) independently derived
the exact LL integral, source-force contact, symmetric LT factor,
growing polarization and induced curvature variation. It confirmed the
full symmetric result within this plane/radial domain. Review emphasized
that a compact radial probe does not establish a globally finite action
or admissible state for the growing metric. Read-only analytic review,
no numerical reruns; completed and closed. No external review claimed.

The full original goal remains active. Next reconcile the finite-regulator
boundary response with the common physical metric/reference and permitted
modular gauge/surface transformation. Do not repeat polarization grids
or promote this necessary boundary Ward test to unique state selection.
