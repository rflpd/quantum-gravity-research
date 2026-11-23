# Frozen physical-flux scattering pilot

Previous goal turn: PROGRESS. Static finite gg calibration is complete in
its specified basis, not a physical full EFT prediction. This batch tests
whether the missing second invariant changes an asymptotic channel
probability. No discovery, measured effect or full-theory validity assumed.

## Physical energy normalization

Retained Nomura/Yoshida/Soda2004.07560v2 Eqs3.31-3.47 gives
u=fh1/(-i omega kappa r), h0=kappa f(ru)', and electromagnetic master v.
For j=ell(ell+1), k=j-2, s=sqrt(k/2), asymptotically f02=s v' and
f12=-i omega s v; metric-magnetic mixing falls as1/r and cannot carry
leading radiation flux. The Maxwell stress tensor with L=-F^2/4 gives
P_e=j s^2 omega^2 |v|^2/2=jk omega^2 |v|^2/4 for a real normalized
angular harmonic and real field Re[v exp(-i omega t)].

Martel/Poisson gr-qc/0502028v1 Eqs5.17-5.18 relates the Regge-Wheeler
master to the Cunningham-Price-Moncrief master by RW=(1/2)partial_t CPM
in the asymptotic vacuum region. Here RW=fh1/r=kappa partial_t u, so
CPM=2kappa u for nonzero frequency. Restoring G in its Eq6.16 gives
P_g=jk/(64pi G)*<|partial_t CPM|^2>=jk omega^2 |u|^2/4, kappa^2=8pi G.
Only this radiation-zone relation is imported, not Schwarzschild interior
equations. The two flux weights are therefore equal, not chosen by fiat.

The original NLED quadratic action3.40 has equal positive time-kinetic
coefficients after expanding its r u and sqrt(A)v derivatives, for A>0.
Time-independent integrations by parts yield the symmetric canonical
wave system. Its conserved Noether flux, normalized by the asymptotic
calculation, extends the total energy balance to the horizon. This is not
an independent full4D action variation. Do not interpret individual
horizon channel labels as uniquely separated physical gravity/electric
energy; the TOTAL absorption matrix and outgoing conversion are targets.

## Radial scattering and asymptotic basis

Use d^2Psi/drstar^2+[omega^2 I-fV]Psi=0, z=f Psi', and solve
Psi'=z/f, z'=V Psi-omega^2 Psi/f. The ingoing basis at rh+delta is
q=I+Vh delta/(fph-2i omega), z=-i omega q+f q', corresponding to
Psi=exp(-i omega rstar)q with arbitrary unit-modulus starting phase.
Do not force initial flux to its target numerically; measure its residual.

At infinity Jsign=exp(sign i omega rstar)Q, Q=sum Qn/r^n, Q0=I.
The equation is f Q''+(f'+sign 2i omega)Q'-VQ=0. With fk the coefficients
of f and Vk those of V, its recurrence is

```text
Qn=[sum_(m+k=n-1) m(m+k+1) fk Qm
    -sum_(k+m=n+1) Vk Qm]/(sign 2i omega n).
```

Through order8, use f0=1,f1=-mu,f2=eta,f6=-a eta/5 and the verified
V2,V3,V4,V6,V7,V8. Higher full-field terms first enter V10 or later.
a=lambda chi_h^2/15,b=7a/4(full), b=0(S-only), lambda=g^2/(12pi^2).
This uses weak FAR-ZONE coefficients, not a weak action near a strong horizon.
At each extraction radius the overall Jost phase can be set to0: it
changes only common phases of R,T, not R^dagger R,T^dagger T or |Rij|^2.
Retain subleading Q and derivatives; plane waves at finite radius are a
negative control, not the adopted basis.

Solve [Jin Jout; zin zout][Ain; Aout]=[Psi;z]. Define
R=Aout inverse(Ain), T=inverse(Ain), Abs=T^dagger T.
Check Abs=I-R^dagger R, hermiticity, eigenvalues in[0,1], reciprocity of R,
Jost self/cross flux and incoming-matrix conditioning. Report gravitational
absorption Abs_gg and reflected conversion |R_eg|^2, plus full matrices.
Do not clip negative eigenvalues or unitarize matrices to make checks pass.

## Frozen grid and independent controls

eta0.5,g0.3,ell2,omega Rplus0.2/0.5. Full/S-only chi_h0.01/100 with513
profile nodes; RN baseline; quartic full-Dirac weak controls chi_h0.01.
Repeat strong full/S-only with257 nodes. These are16 independent cases,
each DOP853 and real-block Radau from offsets1e-5/1e-6 toR240; read
R120/240, Jost orders6/8. rtol2e-11,atol2e-13,max_step0.5.
Sixty-four radial integrations. Reuse hash-pinned existing loop profiles.

Exact/rational physical flux equality for ell2/3/4, independent angular
quadrature for a normalized real m0 harmonic, flat centrifugal exact Jost
solution, RN constant-basis diagonalization, and a fresh numerical holdout
are required. T doubled is a deliberate flux failure. Compare plane-wave
extraction against the Jost result but do not require it to violate flux:
flux closure alone cannot detect an incorrect asymptotic physical basis.

Flux/reciprocity/solver-offset-radius-order tolerance1e-7, profile1e-6,
weak quartic/full probability tolerance1e-7, incoming condition ceiling1e8.
Numerical spreads are empirical diagnostics, not rigorous error bounds.
Strong contrast is called RESOLVED only above10 times the maximum relevant
numerical spread; weak unresolved contrasts remain explicitly unresolved.

## Scope and resources

Sixteen actual worker slots, one native thread each, each primary/replay
1200seconds,10MB derived, no additional sources beyond the separately
completed source gate. Counted acquisition now2,181,846,815bytes.100GiB
reserve. mRplus1000 is a specified necessary derivative-scale example:
omega/m<=0.0005, not a full EFT or lifetime bound. Use the full proper-time
action at chi100, not the quartic control. No QNM search, observations,
author code, installation, paid work, outreach or deletion. Full EFT,
quantum distinguishability, lifetime, measurement reach and novelty remain
unestablished. Standing broad goal remains ACTIVE.
