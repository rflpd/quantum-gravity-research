# Conformal-orbit boundary heat response protocol

This tests a boundary candidate, not the actual finite-wall bulk derivative.
Use normalized generalized-free O of dimension3/2, distributional flat
C(x)=|x|^-3 with analytic homogeneous extension C_hat(k)=-2pi|k|.
For g=e^(2sigma)delta use primary covariance at both endpoints and scalar
H_g=exp(ell^2 Delta_g/2), holding ell fixed in physical boundary units.
Take J fixed; source transport cannot contribute at linear order once the
base subtracted one-point is zero. No radial or replica variation is tested.

Compute D(P)=delta_sigma <(H_g O)^2> before reference variation. Constant
reference c=-sqrt(pi)/(4ell^3) cancels the flat one-point. In units v=ell P,
D=ell^-3 d(v), with

```
d(v)=-2 integral_0^infinity k^2 exp(-k^2) [
 k^2 integral_0^1 exp(-t v^2/2) I0(t k v) dt
 - (3/2) exp(-v^2/2) I0(k v)] dk.
```

Symbolic Taylor coefficients through v4 must be 0,-sqrt(pi)/16,
sqrt(pi)/256. Thus candidate local reference is c+c_R R with
c_R=-sqrt(pi)/(32ell), since delta R=2P^2 sigma.
These are coefficients of O squared; divide by sqrt2 for unit composite Q.

Compare Bessel quadrature to independent angular exponential quadrature
at v=.1,.3,.7,1.3 with absolute discrepancy <2e-11. Refine radial/time
orders48/48 to80/80, discrepancy <2e-11. Constant mode residual <2e-13.
At v=.05,.1,.2, renormalized response divided by v4 must approach
sqrt(pi)/256; finest relative discrepancy <.002. Raw omission of curvature
subtraction must remain discriminating: |d(.1)| >1e-4.
Save exclusive report with input hashes and full replay. Tests cover both
independent quadratures and the fixed symbolic coefficient; no coefficient
is fitted from numerical points. Internal analytic challenge must qualify
distributional, curved-background and finite-wall scope before acceptance.
