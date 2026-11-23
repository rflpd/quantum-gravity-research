# Frozen complete quartic-NLED logarithm audit

Previous goal turn: PROGRESS. Static physical reconstruction and the
missing-invariant log difference passed. This batch derives the COMPLETE
ell2 far-zone logarithmic coefficient in the local quartic electromagnetic
model and compares to the published restricted action. No finite Love
constant, higher-derivative gravity term, observation or discovery is assumed.

## Equations and two derivations

Use L=Fcal-alpha Fcal^2-beta Gcal^2 in R/(2kappa^2)-L. Normalize classical
rplus=1, mu=1+eta, eta=kappa^2 Qm^2/2. In kappa=1 computational units let
a=alpha eta,b=beta eta. With x=1/r:

```
f=1-mu x+eta x^2-a eta x^6/5
A=1-2a x^4, E=1+(4b-2a)x^4
Lbar=eta x^4-a eta x^8
A'=8a x^5, A''=-40a x^6
f'=mu x^2-2eta x^3+6a eta x^7/5.
```

Compute the canonical potential from BOTH the compact matrix and the
independently transcribed expanded2111.06273v2 Eqs12-14. Extract its
x^6,x^7,x^8 coefficients by75-digit differentiation at x=0. Compare
them with the exact first-order-in-(a,b) potential variation

```
dV=[[ -(8/5)a eta x^8, -4sqrt(eta)a x^7 ],
    [ -4sqrt(eta)a x^7, (20a-24b)x^6-24mu a x^7+20eta a x^8 ]].
```

Check this variation separately by differentiating the FULL compact
potential with respect to a common amplitude at finite x=1/2,1/4,1/10.
The first log is independent of terms starting too late in the far-zone
series; this does not authorize a weak-field action near a strong horizon.

Route1: RN leading source r^3 I-(T/4)r^2, where
D=[[-3mu,4sqrt(eta)],[4sqrt(eta),0]], T=3mu I+D. Solve the r^-3 and
resonant r^-4 coefficient equations exactly. The proposed result is

```
Clog=[[0,(24/5)sqrt(eta)(a-b)],
      [(24/5)sqrt(eta)(a-b),(18/5)mu(3a-2b)]]
Psi=r^3 I+...+[Clog log(r/L)+Kfinite(L)]/r^2+...
```

Route2: use the exact RN regular matrix
Psi0=r^3 I-(T/4)r^2+eta T/4-eta^2/r I. Expand the entire first-order
Green density `Psi0^T dV Psi0+df Psi0'^T Psi0'`, df=-a eta/(5r^6),
with Fraction arithmetic. Its r^-1 coefficient must equal -5Clog.
Include the kinetic/background term before showing it contributes no
log residue. Independently quadrature-check its integral over r=2..10
for the pure-alpha and Dirac cases at each frozen charge. This is an
integral control, NOT horizon-to-infinity matching or a finite Love constant.

## Published normalization and physical scope

Retained2602.00349v2 has action R/(2kappa^2)-F_nc^2/(4e^2)+c2(F_nc^2)^2,
F_nc=e F_c, canonical Qm=Q. Thus alpha=16e^4 c2 and beta=0. At a general
classical radius Rplus:
a=alpha Q^2/(2Rplus^4), sqrt(eta)=kappa Q/(sqrt(2)Rplus),
mu=kappa^2 M/Rplus. Do not erroneously insert an extra kappa^2 into a.
The source's magnetic master has the opposite electromagnetic sign:
S=diag(1,-1). Its Eq3.8 defines betaK=-dK/dlog(L). Therefore Eq5.13 must
match `betaK=-S Clog S` in normalized units. Check three exact sets of
Rplus,kappa,e,c2 at all frozen charges. Use Q=sqrt(2)Qbar so the comparisons
are rational; Qbar=Rplus sqrt(eta)/kappa. Also check AppE EqE.10 at eta1,
which is the ELECTRIC restricted case: flip the mixed sign relative to
the magnetic result. This is a far-zone extremal coefficient comparison,
not a near-horizon extremal numerical solution or a full Dirac duality claim.

Compare beta=7alpha/4 (known Dirac quartic ratio) with beta=0 using the
same gauge/normalizations. Candidate ratios are mixed -3/4 and electric
diagonal -1/6; gg is zero in both and its ratio is undefined. Check the
beta-only case and the beta=alpha quartic Born-Infeld control too. Sign
changes of a log coefficient are not negative kinetic energy or instability.
Recover the previously checked missing-invariant difference with c=4b.

Finite response is still scale dependent. In the convention above
Kfinite(L2)-Kfinite(L1)=Clog log(L2/L1). Do not silently use an arbitrary
constant as a physical Love number. Actual worldline normalization and
full EFT/lifetime remainders stay null. No new fundamental theory claimed.

## Frozen scope

sqrt(eta)=1/4,1/2,3/4,1; five(a,b) choices from config. Four workers,
600seconds each primary/replay,10MB derived, zero new source bytes,
100GiB disk reserve. Numerical tolerance1e-60 at75digits; exact residuals
must be zero. Unit tests include fresh holdouts as well as the immutable
ledger, and same-code replay is identified as such. No installations,
author-code execution, paid work, outreach, QNM solve, fit or deletion.
