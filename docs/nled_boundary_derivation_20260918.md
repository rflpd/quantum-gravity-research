# Coupled NLED boundary response: derivation and conventions

Status: checked within the specified local one-loop model. Not a complete
QED+gravity prediction or a discovery. The immutable numerical specification
is [the frozen contract](nled_boundary_contract_20260918.md); this note
clarifies the implementation, including its finite-start Green identity.

## Action and constitutive map

The retained [Nomura/Yoshida source](https://arxiv.org/abs/2111.06273v2),
Eqs.9-14, uses `R/(2 kappa^2)-L(Fcal,Gcal)`, where
`Fcal=F_c^2/4`, `Gcal=F_c dual(F_c)/4`. Our Dirac loop enters as
`L=Fcal-L1`. The magnetic background has Gcal=0, but electric perturbations
need not have delta Gcal=0. Therefore restriction to L(Fcal,0) before
variation is a different fluctuation theory.

Use classical rplus=1, eta=rminus/rplus, mu=1+eta,
`kappa^2 Qm^2=2 eta`, `chi=chi_h/r^2`, `lambda=g^2/(12 pi^2)`.
The previously checked proper-time functions H,F give

```text
f = 1-mu/r + eta[1-lambda F(chi)]/r^2
Lbar = kappa^2 L = eta[1-3 lambda H(chi)]/r^4
f' = (1-f)/r-r Lbar
D = chi d/dchi
M = 2H+D H
A = L_Fcal = 1-(3/2)lambda M
A' = 3 lambda D M/r
A'' = -3 lambda(D M+2D^2 M)/r^2
E = L_Fcal-2Fcal L_GcalGcal = 1+lambda J
J = log(a)-digamma(a)-chi, a=1/(2chi).
```

The S-only negative control sets E=A and changes no other coefficient.
In the weak-field limit, `A-1=-2lambda chi^2/15`,
`E-1=lambda chi^2/3`, so `E-A=7lambda chi^2/15` at leading order.
These are known one-loop electromagnetic coefficients, not new gravity.

## Coupled equations and partial independent derivation

For type I (odd metric, even electromagnetic perturbations), put
`j2=ell(ell+1)`, `S=A^(-1/2)`. The static canonical master equation is

```text
(f Psi')' = V Psi
V11 = [j2+3(f-1)]/r^2 + Lbar
V12 = V21 = 2 sqrt[eta A(j2-2)]/r^3
V22 = j2 A/(r^2 E) + 4 eta A/r^4 + f' S'/S + f S''/S.
```

The source's expanded V22 is independently evaluated using
`L_FF=-r A'/(4Fcal)` and
`L_FFF=(r^2 A''-20Fcal L_FF)/(16Fcal^2)`.
In its Eq.14 the minus sign applies to the entire parenthesis. This
compact/expanded check is an algebra check, not an independent derivation
of the full Einstein perturbation equations.

At fixed geometry, the electromagnetic second variation reduces to

```text
2 L2 = r^2 E (a_t'-dot(a_r))^2 + j2 A a_t^2/f - j2 A f a_r^2
Pi = r^2 E (a_t'-dot(a_r))
a_t = f Pi'/(j2 A), a_r = dot(Pi)/(j2 A f), Pi=sqrt(A) Psi.
```

Eliminating the constraints gives the A/E and S-derivative terms above.
The check uses arbitrary smooth f,A,E,Psi at 45-digit precision. The
metric coupling is still imported from the source, not independently
rederived by this fixed-geometry calculation.

## Finite boundary and Green identity

The actual outer horizon is the root of the corrected f. Two regular
columns form Psi. Define Z=f Psi', Y=Z Psi^(-1). This maps fixed canonical
master-field Dirichlet values to their radial flux, and obeys
`Y'=V-Y^2/f`. Report R Y at a specified areal radius R. It is invariant
under a constant change of the two regular solution columns, but is NOT
an invariant under arbitrary changes of the master fields or boundary
action. A physical metric/electromagnetic source convention is not yet
matched, and the zero-frequency reconstruction requires a separate check.

DOP853 evolves (Psi,Z); Radau independently evolves Y. Both start at
`r0=rh+delta`, with offsets delta/rh=1e-5 and1e-6, using regular first-order
series. Their agreement and offset dependence are numerical controls, not
rigorous error bounds on the full theory.

Let `U_i=Psi_i(r) Psi_i(R)^(-1)` and `Z_i^N=Z_i(r) Psi_i(R)^(-1)`.
Differentiation of the cross-Wronskian gives the exact finite-start identity

```text
Y_full(R)-Y_S(R)^T = W(r0) + integral_r0^R U_S^T deltaV U_full dr
W(r0) = U_S(r0)^T Z_full^N(r0) - Z_S^N(r0)^T U_full(r0)
deltaV = diag(0, -j2 (E-A)/(r^2 E)).
```

The code includes the actual W(r0). Thus it does not silently discard
the horizon-to-start contribution assumed zero in the ideal regular-horizon
identity. Offset comparisons control the effect of the approximate starting
data. Quadrature orders96/192 supply a separate integral check of the
response difference. Wronskian and symmetry diagnostics are taken before
any symmetrization. The weak-field R30 direct difference competes with
floating-point roundoff and is not declared resolved component by component.

## Exact RN calibration

For ell2 the RN matrix is `6/r^2 I+Dmat/r^3+4eta/r^4 I`, with
`Dmat=[[-3mu,4sqrt(eta)],[4sqrt(eta),0]]`.
If d is either eigenvalue, `d(d+3mu)=16eta` and

```text
a = (3mu+d)/4
psi_d = r^3-a r^2+eta a-eta^2/r
```

is an exact horizon-regular solution. Direct substitution and its analytic
logarithmic derivative provide an independent calibration of both solvers.
The batch uses eta0.5; fresh unit checks also use eta0.3. This classical
identity is a control, not a claimed discovery.

## Remaining physical limitations

The constant-field one-loop action is solved without expanding its radial
response in lambda, but this is not an all-orders quantum calculation.
Higher-loop, derivative, mixed curvature-field, pure-curvature and lifetime
remainders are unbounded here. The diagnostic m rplus=1000 alone does not
supply those bounds. No observed object has been assigned this magnetic
charge or particle sector. No asymptotic Love matrix, measured response,
waveform or quantum-gravity completion has been calculated.
