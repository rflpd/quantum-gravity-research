# Classical coupled flux from the checked bulk action

This is an additional bounded mathematical audit of the Maxwell/RN baseline,
not a new scattering run or quantum result. Source reconstruction formulas
are Nomura/Yoshida/Soda2004.07560v2 Eqs.3.31-3.34,3.43-3.47, reread from
the retained PDF pages8-9 on2026-09-20. The previous scattering flux contract
is preserved. The new derivation uses the checked unreduced bulk action.

## Derivation

Set j=6, k=j-2, c=sqrt(k/2), kappa=sqrt(kappa^2), and use real harmonic
fields Re[amplitude(r)*exp(-i*omega*t)]. For the RN master functions R,E,

```
h0=kappa*f*(r*R)', h1=-i*omega*kappa*r*R/f,
p0=c*f*E'-chi*h0/r^2, p1=-i*omega*c*E/f-chi*h1/r^2,
q=p0'-partial_t p1=j*c*E/r^2.
```

The coupled RN equations, with x the tortoise coordinate, are
psi_xx+(omega^2*I-V)psi=0, psi=(R,E), where

```
Vgg=f*(j/r^2-3*(1+eta)/r^3+4*eta/r^4),
Vee=f*(j/r^2+4*eta/r^4),
Vge=Veg=2*kappa*chi*c*f/r^3.
```

Substitute them into w=h0'-partial_t h1-2*h0/r to obtain

```
w=kappa*k*R/r+2*kappa^2*chi*c*E/r^2.
```

The radial canonical momenta in the source gauge G=s=0 are
pi_h0=j*w/(2*kappa^2), pi_p0=r^2*q, pi_h1=pi_p1=0.
The six-field expression also has pi_G and pi_s, but the corresponding
field amplitudes vanish in this gauge. The period-averaged outward energy
current of this quadratic representative is

```
P = -omega/2 * Im(sum_i conjugate(field_i)*pi_i).
```

The mixed term h0^* j*chi*c*E/r^2 from pi_h0 cancels exactly against the
-chi*h0^*/r^2 term in p0^* times pi_p0. The remaining real term proportional
to |R|^2 contributes no current. Therefore

```
P = j*k*omega/4 * Im(R^* R_x + E^* E_x).
```

This is a finite-radius equality for local solutions of the classical coupled
equations. Its outgoing asymptotic value is j*k*omega^2*(|R|^2+|E|^2)/4,
recovering the previous equal channel normalization by a different route.
The symmetric real potential conserves the TOTAL current. It does not give
uniquely separated physical gravitational/electromagnetic energy inside the
interacting region. The two terms exchange energy when coupled.

## Bounded checks

At50 digits use r=3/2,3,7; chi=+2,-2; eta=1/2; omega=1/5,1/2.
These12 cases are local Cauchy-data audits, not global boundary solutions.
Use nonzero complex values in both channels and their first derivatives.
The RN ODE supplies the second derivatives. Compute all six canonical
momenta by mpmath differentiation of the existing bulk action, not the
simplified momentum formulas. Require normalized flux discrepancy<1e-35,
the q,w reconstruction identities, and the separately derived equal channel
weight. A source-mixing-only check must produce nonzero individual current
transfer but zero total transfer. Tests live in
`tests/test_nled_classical_flux_identity.py`. No downloads, installs or
science-ledger changes. Preserve the focused test receipt.

## Limits

This fixes the classical bulk representative's current and agrees with the
earlier asymptotic physical normalization. It does not compare the raw
Einstein-Hilbert boundary action, establish the corrected curvature symplectic
current, or apply this normalization unchanged to a corrected background.
Those require separate analysis. No quantum signature or novelty is claimed.
