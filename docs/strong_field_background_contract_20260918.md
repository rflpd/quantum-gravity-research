# Frozen strong-field background gate

This is a post-literature, unblinded validity calculation, not a discovery
search or a reproduction of the coupled tidal differential equations.

Use one minimally coupled charged Dirac field, natural units and canonical
physical coupling g=e|q|. Keep q=1 for illustrative recipes. The gauge-field
normalization in2602.00349v2 is `-F^2/(4e^2)`. Start from the retained
Bastianelli0812.4849v1 Eq.1.1 with charge/vacuum subtractions, set electric
field zero, and retain all magnetic-field orders at one loop. No new source
download, author code, fit, QNM, observational forecast or install.

## Derivation to implement

Define chi=abs(q B)/m^2 and L1=m^4 chi^2 H(chi)/(8pi^2). Then

```
k(z) = 1/3 - coth(z)/z + 1/z^2
H(chi) = integral_0^infinity exp(-t) k(chi*t) dt/t.
```

Use the regular Taylor series near zero, not cancellation of singular
terms. Independent double-precision log-variable and high-precision
proper-time quadratures must agree at four frozen chi values.
The leading weak-field corner is H=chi^2/45+O(chi^4).

Let rplus=1 temporarily, eta=rminus/rplus in[0,1), x=m rplus,
lambda=g^2/(12pi^2), and keep physical asymptotic mass and charge fixed.
Spherical Einstein equations give `(r f)'=1-kappa^2 r^2 rho`.
For a pure magnetic field the loop energy density is rho1=-L1. Integrating
outward with fixed ADM mass gives

```
F(chi) = 3 integral_0^1 H(chi*u^2) du
f1(rplus) = -lambda*eta*F(chi)
F(chi) = chi^2/75 + O(chi^4) in the weak-field corner.
delta rplus/rplus = lambda*eta*F(chi)/(1-eta).
delta rplus/(rplus-rminus) = lambda*eta*F(chi)/(1-eta)^2.
```

The first equality integrates through the entire field transition within
the local constant-field one-loop approximation. It does NOT integrate the
tidal equation or include curvature/gradient operators. Check F by adaptive
quadrature and fixed Gauss-Legendre orders48,96,192. These are different
radial integrations of the same H; they are not independent QFT calculations.
The metric weak-field coefficient must match the c2 F^4 Einstein equation.

Use exact RN relations to derive `kappa*m=g*sqrt(2eta)/(chi*x)` and
`sqrt(K)/m^2=sqrt(12-24eta+20eta^2)/x^2`. The angular derivative proxy is
sqrt(ell(ell+1))/x. Horizon-shift screens do not apply at eta=1; a corrected
extremal expansion is a different problem, not an invalid black-hole state.

Report the source's ell2 inner-region beta matrix in two algebraically
equivalent forms (Eq.6.9 and the eta=1 limit of Eq.6.11). This is a source
consistency control ONLY, not independent tidal replication. It is not a
finite Love constant, far-zone response or detection forecast. Its entries
are not subject to an assumed positive-semidefinite static-matrix constraint.

## Frozen recipes and screens

chi:0.01,1,100,10000 for integration controls. Validity recipes onlychi10000,
x1000,ell2,g0.3/1/4pi,eta0.5/0.9/0.99/0.999. No optimization or expansion
after results. Coupling4pi is an intentionally uncontrolled literature
forecast diagnostic. Keep it, label failed screens; do not extrapolate it.

Necessary screens: g^2/(16pi^2)<=0.01; abs(L1/LMaxwell)=3lambda H<=0.1;
1/x^2<=0.01; sqrt(K)/m^2<=0.01; angular proxy<=0.1; kappa/rplus<=0.01;
abs(delta rplus/(rplus-rminus))<=0.1. Thresholds are declared diagnostics,
not a complete remainder proof. Full validity and lifetime stay null.
For a separated inner source require L/rplus>=3 and chi(L)>=10; record its
available interval, not a sensitivity claim. No magnetic monopole spectrum
is assumed, so no stationarity/lifetime certification is possible here.

Pure-curvature, mixed curvature-field, derivative and higher-loop terms
remain unbounded remainders. Unknown particle content and a global state
cannot be supplied by a power-counting pass. All failures are preserved.

Budget:4 one-thread workers,600s primary plus600s replay,2MB per ledger,
no new source bytes,100GiB free-disk floor inherited from parent protocol.
