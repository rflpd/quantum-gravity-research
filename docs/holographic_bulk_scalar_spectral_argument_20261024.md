# Free spectral continuation of the actual radial normal operator

2026-10-24. Parent derivation for independent challenge. This supplies a
candidate free scalar continuation at the existing fixed radial regulator,
not a physical gravitational covariance, interacting source definition or
completed modular diagram. The minimally coupled scalar has m^2=-3/4 on
unit-radius AdS3. No conformal improvement is made under metric variation.

At this background only, phi=sqrt(z) psi has the flat half-space Dirichlet
covariance. Keep the original normalized compact w and N=sqrt(2pi),
O_w(t,x)=N integral_0^R w(z) partial_z psi(t,x,z) dz. Its definition on a
single real-time slice is distinct from the Euclidean cap smearing used to
prepare the state. Put e_nu(z)=sqrt(2/pi) sin(nu z) and
wc(nu)=sqrt(2/pi) integral w(z) cos(nu z) dz. The radial mode coefficient
of O_w is N nu wc(nu).

## Positive spectral measure and time continuation

The already reviewed full Euclidean covariance, including the radial contact,
is

```
K_w(omega_E,k)=2pi integral_0^infinity
       nu^2 |wc(nu)|^2 / (omega_E^2+k^2+nu^2) dnu.
```

It is a positive superposition of free 1+1 dimensional scalar covariances.
For E=sqrt(k^2+nu^2), the proposed vacuum Wightman boundary value is

```
W_w(t,x)=integral dk/(2pi) integral_0^infinity dnu
       2pi nu^2 |wc(nu)|^2 exp(-iEt+ikx)/(2E),
C_w(t,x)=i<[O_w(t,x),O_w(0,0)]>
        =integral dk/(2pi) integral dnu
          2pi nu^2 |wc(nu)|^2 sin(Et) exp(ikx)/E.
```

For the real compact profile, wc is real. In ordinary separated coordinates
the latter is

```
C_w(t,x)=pi sign(t) Theta(t^2-x^2)
          integral_0^infinity nu^2 wc(nu)^2
              J0(nu sqrt(t^2-x^2)) dnu.
```

Boundary/light-cone values require a stated distributional convention. The
positive measure, fixed w, and free spectral construction establish the
intended scalar candidate; positivity of a Euclidean gravitational form
is not asserted. Spatial or temporal Gaussian smearing changes the support
statement; do not assign sharp point-local causal support to its label.

For Euclidean separation r=sqrt(tau^2+x^2)>0, two independent formulas are

```
C_w(r)=integral_0^infinity nu^2 wc(nu)^2 K0(nu r) dnu
      =(1/2) integral dz ds w'(z)w'(s)
        [1/sqrt(r^2+(z-s)^2)-1/sqrt(r^2+(z+s)^2)].
```

The second formula follows by integration by parts against the Dirichlet
field, retaining its boundary condition; it is not contact subtraction.
At coincident boundary points this ordinary formula is not a license to
discard the full covariance's distributional/contact prescription.

## The original cap preparation can be retained

For a ket center b with b_y<=-GAP, retain
f_b(x,y)=chi_-(y) H_ell(x-b_x,y-b_y), ell=.16 and GAP=tanh(.25).
For real positive E define the original cap Laplace transform

```
A_b(E)=integral dy chi_-(y) exp(-(y-b_y)^2/(2ell^2))
                       exp(Ey)/(sqrt(2pi)ell).
```

Its support has y<=-GAP/2; A_b(E)<=exp(-E GAP/2). This is a bound, not an
assertion that it equals an unsmeared exponential. The old cap_leg routine
evaluates this same function. On a Lorentzian observation phi(t,z,x),
the ket-prepared scalar leg is predicted to be

```
L_b(t,z,x)=sqrt(z) integral dk/(2pi) integral_0^infinity dnu
   N e_nu(z) nu wc(nu)/(2E)
   exp(-iEt+ik(x-b_x)-ell^2 k^2/2) A_b(E).
```

The reflected bra is obtained by conjugation on real observations with the
corresponding source reflected. Do not replace a complex source bilinear
by an absolute square or multiply independently averaged crossed legs.
For t=0 this formula must match the old continuous Euclidean preparation
evaluated at y=0, where the observation lies strictly outside both caps.
Since the cap has a positive time gap, the integrals and finite observation
derivatives have exponential spectral damping. This statement is at the
existing free background; it does not establish gravitational dressing.

For numerical evaluation set nu=E cos(theta), k=E sin(theta),
-pi/2<=theta<=pi/2. The psi leg then has measure

```
dE dtheta/(2pi) [E cos(theta) wc(E cos(theta)) sin(E cos(theta) z)]
 exp(-iEt+iE sin(theta)(x-b_x)-ell^2 E^2 sin(theta)^2/2) A_b(E).
```

Its z derivative replaces sin(nu z) by nu cos(nu z), its x derivative
multiplies by ik, and its time derivative by -iE. For phi retain the
sqrt(z) derivative. With tau=i t the Euclidean normal derivative is related
by partial_t=i partial_tau; this sign must be checked against the old leg.

For a real-time unsmeared Q_w=:O_w^2:/sqrt(2), the separated scalar stress
kernel follows from Wick's theorem:

```
<T_ab(X)Q_w(s,y)>=sqrt(2) S_ab(W_phiO,W_phiO),
i Disc <T_ab Q_w>=2sqrt(2) S_ab(W_phiO,av,C_phiO).
```

This is a difference of composite Wightman products, not the product of
two commutators. The original metric-dependent O_w[g], its variation,
preparation contacts, contour joins and gravitational constraints remain
necessary in the interacting mixed metric leg. The radial regulator is
anchored to the original boundary representative: a Rindler transformation
must transport this operator, not silently replace it by a fresh constant
width smearing in the new chart.

## Bounded check and exclusions

Compare positive Euclidean spectral and position-space covariance formulas,
the analytic cosine transform against direct radial quadrature, and actual
cap-prepared Lorentzian t=0 legs/first jets against the old Euclidean method.
Keep two quadrature rules, immutable reports, and no source truncation hidden
inside a quadrature comparison. These tests can qualify a free scalar
building block; they cannot certify the full field error, recover the
graviton covariance, or complete a modular volume/surface identity.
