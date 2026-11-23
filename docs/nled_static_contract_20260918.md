# Frozen static physical-field and asymptotic audit

Previous turn: PROGRESS. This batch checks the finite static reconstruction
of the already verified local NLED model. It does not promote this model
to a complete EFT, asymptotic Love measurement or new theory.

Source2004.07560v2 Eqs3.25-3.47 has now been read. Let u,v be the previous
canonical master fields, z=f(u',v'), j2=ell(ell+1), k=j2-2,
s=sqrt(k/2), qhat=kappa Qm=sqrt(2eta), t=qhat/s, C=2qhat s.
Use H=h0/kappa and B=f02/s=-delta A_t/(s Y_lm). In fixed Regge-Wheeler
and electromagnetic angular-potential gauges, the static reconstruction is

```
H=f u+r z_u
B=(z_v+f A' v/(2A))/sqrt(A)-t H/r^2
H'=(k+2f)u/r+2z_u+C sqrt(A)v/r^2
P=r^2 E B'=j2 sqrt(A)v.
```

h1 and f12 vanish when omega tends to zero with finite master fields.
This does not mean fixed nonzero h1 has a finite limit. At exactly zero
frequency check all surviving original equations, not a division by omega.
The direct physical system in the order(H,B,H',P) is

```
H''=(f''+j2/r^2)H/f+C A B/(r^2 f)
B'=P/(r^2 E)
P'=j2 A(B+t H/r^2)/f.
f''=-2(1-f)/r^2+4eta A/r^4.
```

Define the4x4 state map K from the displayed reconstruction. Check
`K'+K M-N K=0`, where M and N are the master and physical first-order
generators. Independently differentiate analytic polynomial NLED backgrounds
L=Fcal-alpha Fcal^2-beta Gcal^2, with kappa=1, qhat^2=2eta,
f=1-(1+eta)/r+eta/r^2-alpha eta^2/(5r^6), A=1-2alpha eta/r^4,
E=1+(4beta-2alpha)eta/r^4. Use45digits, two charge/ell/coupling settings
and radii1.2,2,5. Removing the -tH/r^2 term is a deliberate failure control.

For the saved fine513-node full Dirac model, chi_h0.01/100, full/S-only,
integrate the direct physical system using DOP853 and Radau and compare
with a fresh master solve and the immutable previous ledger. Reuse the
two horizon offsets and radii3,10,30. Four one-thread workers, no larger
parameter scan. Starting data are mapped from the same regular master
series; this comparison is independent evolution, not independent horizon
data or independent variation of the full4D action.

At finite R form D_phys=X' X^(-1), X=(H,B) as two regular columns.
Also check K_phys=diag(j2/k,R^2 E) D_phys is symmetric. This is a specified
equation-normalized flux convention, not a derivation of the physical
Einstein boundary action or an apparatus. Check the state symplectic form
transforms by -j2. Adding a local quadratic boundary functional shifts
the flux response by its Hessian; do not call its absolute contact part
an invariant. The fixed-gauge field/gradient map itself is explicit.

Finally derive the missing-invariant far-zone logarithm without fitting.
Normalize the master growing solution as r^3 I for ell2. Set
c=7lambda chi_h^2/15. Then deltaV=diag(0,-6c/r^6)+O(r^-10).
With RN Dmat=[[-3mu,4sqrt(eta)],[4sqrt(eta),0]], T=3mu I+Dmat,
the proposed difference is deltaPsi=b/r+[Clog log(r)+Kfinite]/r^2+...
with b=3c Pa/2 and Clog=-3c(T Pa+Pa T)/10, Pa=diag(0,1).
Verify the r^-3 and r^-4 coefficients exactly for rational sqrt(eta)
values1/4,1/2,3/4, c=1. Check the physical leading logarithm obtained by
the reconstruction, including distinct gravitational/electric source powers.
An unknown finite matrix remains: do not infer it from this local recurrence.
Higher-field powers and repeated weak-field insertions start too late in
the inverse-radius series to change this particular log obstruction.

Numerical controls: local intertwining/symplectic residual1e-35, incorrect
map residual above1e-8 in at least one case; direct/master boundary maps
scaled1e-7, solver/offset scaled1e-7, flux symmetry scaled1e-7,
boundary source-matrix condition below1e6; exact far-zone residual zero.
The coefficient interpolant makes derivatives only approximately consistent;
do not demand45-digit residuals for the saved double-precision profile.
All finite comparisons report absolute and scaled discrepancies.

Primary/replay each at most600seconds, derived10MB, four workers,
zero additional downloads beyond the source gate;100GiB disk reserve.
Record same-code replay separately from mathematical/source checks.
Unknown physical boundary-action normalization, finite Love constants,
full EFT remainders, lifetime and observational sensitivity remain null.
No discovery claim, source-error attribution or new observational fit.
