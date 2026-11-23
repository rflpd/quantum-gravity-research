# Frozen full-NLED finite-boundary response pilot

Previous goal turn: PROGRESS. It confirmed a missing constitutive invariant,
changed which equations can be used, and retained all failed validity screens.
This batch advances to an actual coupled, static radial response in a stated
local one-loop model. It does not certify the complete QED+gravity EFT.

## Scope and sources

Use retained Nomura/Yoshida2111.06273v2 Eqs.9-14, Bastianelli0812.4849v1
Eq.1.1 and the previously checked full Dirac magnetic constitutive response.
The source action is R/(2kappa^2)-L(Fcal,Gcal), with canonical gauge field,
Fcal=F_c^2/4, Gcal=F_c dual(F_c)/4. Our positive loop correction L1 enters
as L=Fcal-L1. Use type I: odd metric plus even electromagnetic modes.
The source magnetic charge is denoted Qm here, not the particle charge.

No new downloads, author code, package installs, QNM solves, fits or observations.
Only g0.3, eta0.5, ell2 and chi_h0.01/100 are used. Here chi_h means field
at the CLASSICAL rplus=1, not at the slightly corrected horizon. x=m rplus1000
is a diagnostic, not an independently certified derivative remainder bound.
The chi10000 rows from the previous audit are NOT adopted as physical pilots.

## Conventions and full matrix

Set rplus_classical=1, mu=1+eta, kappa^2 Qm^2=2eta, chi(r)=chi_h/r^2,
lambda=g^2/(12pi^2). Reuse H and radial F from the previous background
contract. For the local one-loop magnetic action the static background is

```
f=1-mu/r+eta[1-lambda F(chi)]/r^2
Lbar=kappa^2 L=eta[1-3lambda H(chi)]/r^4
f'=(1-f)/r-r Lbar
A=L_Fcal=1-(3/2)lambda[2H+chi H']
E=L_Fcal-2Fcal L_GcalGcal=1+lambda J(chi).
```

Compute the actual outer root of f; do not integrate from the classical
horizon. Full and S-only models share the background and A. The S-only
negative control sets E=A, not E=1, and therefore removes ONLY L_GG.

Let j2=ell(ell+1), S=A^(-1/2). The source matrix, with the off-diagonal
sign fixed by a canonical electromagnetic-field choice, is

```
V11=[j2+3(f-1)]/r^2+Lbar
V12=V21=2 sqrt(eta A (j2-2))/r^3
V22=j2 A/(r^2 E)+4eta A/r^4 + f' S'/S+f S''/S.
```

The master equation is `(f Psi')'=V Psi` at zero frequency. Check the
compact V22 against the independently transcribed expanded Eq.14 using
L_FF=-r A'/(4Fcal) and L_FFF=(r^2 A''-20Fcal L_FF)/(16Fcal^2).
The minus sign before the entire parenthesis in Eq.14 is essential.
The S-only compact potential also agrees structurally with2602.00349v2
Eq.4.66 after reversing the sign of its electromagnetic master variable.

For the electric-sector second variation at fixed geometry, the reduced
action is one half the integral of
`r^2 E (a_t'-dot(a_r))^2 + j2 A a_t^2/f - j2 A f a_r^2`.
Eliminate a_t,a_r using Pi=r^2 E(a_t'-dot(a_r)) and Pi=sqrt(A) Psi.
This independently gives the angular A/E and S''/S terms. It does NOT
independently rederive the complete metric mixing, which is imported from
the general source. Retain this distinction in any verification claim.

## Response, boundary conditions and independent solvers

Impose regular static solutions at the corrected, simple outer horizon.
At finite R define the symmetric matrix Y(R)=f Psi'(R) Psi(R)^(-1), with
Psi containing the two regular fundamental columns. It maps canonical
master Dirichlet data to their outward derivative. Report R*Y(R), including
full, S-only and classical RN values. This finite-domain response has fixed
variables and radius; it is NOT an asymptotic Love number, a waveform,
measured susceptibility or a claim about an astrophysical population.

Use both a fundamental first-order system with DOP853 and matrix Riccati
flow Y'=V-Y^2/f with Radau. Initialize at horizon offsets1e-5 and1e-6;
use first-order regular data and retain offset convergence. Keep matrices
unresymmetrized before checking Wronskians and Y symmetry.

For full and S-only, the exact cross-solution identity is

```
Y_full(R)-Y_S(R) = integral_rh^R U_S(r)^T [V_full(r)-V_S(r)] U_full(r) dr
U_i(r)=Psi_i(r) Psi_i(R)^(-1).
```

Check it with two fixed radial quadrature orders, including the negligible
but explicitly bounded/estimated omitted initial interval. This checks a
response difference directly, not just agreement of large backgrounds.
Do not interpret a response smaller than its numerical controls as detected.

## Exact RN control

In RN the matrix is `j2/r^2 I+D/r^3+4eta/r^4 I`, where
`D=[[-3mu,2sqrt(eta(j2-2))],[2sqrt(eta(j2-2)),0]]`.
For ell2 and either eigenvalue d, `d(d+3mu)=16eta`. The regular solution

`psi_d=r^3-(3mu+d)r^2/4+eta(3mu+d)/4-eta^2/r`

solves the decoupled equation exactly. Verify its residual and compare
both numeric solvers with its analytic log derivative. This is a derived
classical calibration, not a discovery.

## Fixed numerical scope and decision

Coefficient profiles use257/513 uniform log-field nodes from1e-8 to100.
Evaluate H, M=2H+chi H', D M and D^2 M by differentiated proper-time
integrals (D=chi d/dchi), not differences of near-equal table values.
Obtain F by `D F=(3H-F)/2` with its weak-field starting value. Check direct
quadratures at chi0.01/1/100. Never extrapolate a spline beyond its domain.
Test all four field kernels against high precision at these points.

Boundary radii3,10,30; physical pilot chi100; chi0.01 is the weak-field
control. Root and ODE tolerances, coefficient controls and absolute/relative
floors are frozen in config. A failed numerical control remains a failure,
not a reason to loosen tolerances after looking at the response.

Higher-loop, derivative, mixed curvature-field, pure curvature and lifetime
remainders remain null. Local power counting cannot replace their bounds.
A limited metadata check found derivative2108.02068v1 and higher-loop
1903.06998v2, plus critical comment2403.09745v1. No formula from these was
adopted; an all-loop resummation is not justified merely by its abstract.
Do not escalate to large lambda*chi while those issues are unresolved.

Budget:8 one-thread coefficient workers, at most5 solver workers,
1200s primary and1200s replay,10MB derived per run, no new source bytes,
inherited100GiB disk reserve. Proceed without routine questions.
