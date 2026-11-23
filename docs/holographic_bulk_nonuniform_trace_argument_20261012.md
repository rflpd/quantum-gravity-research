# Physical nonuniform quantum trace and linearized UV structure

The metric direction is the physical AdS cutoff graph h=-zeta*omega,
omega=cos(p*x), with fixed scalar J, cap chi and reference O_zeta
normalization. Work in the DN finite-part prescription. The source-linear
variation before counterterms is sqrt(2)*pi*deltaF, where

```
deltaF=Tr(deltaS*D)+Tr(S*deltaD_eff)
S=sum chi H J H chi, H=exp(ell^2*Delta/2)
deltaD_eff=-zeta*(D omega D+div(omega grad))-.5*{omega,D}.
```

## Actual cap-source reduction

At source center bx=0, use f_b(x,y)=h_ell(x)q_b(y),
q_b(y)=chi_-(y-distance)h_ell(y) in source-centered coordinates. In Fourier
space the heat variation is

```
deltaH(k,l)=(|k|^2+|l|^2) E(|k|^2,|l|^2)*omega_hat(k-l)
E(u,v)=(exp(-a*u)-exp(-a*v))/(v-u), a=ell^2/2.
```

The diagonal limit is a*exp(-a*u). For l_x=k_x+/-p, the squared-frequency
difference is independent of ky. Therefore the y kernel of deltaH is
A(kx)*h_ell+B(kx)*(-h_ell''), where A=.5 sum(kx^2+lx^2)E_x and
B=sum E_x. Multiplication by chi gives A*q+B*qdot/ell^2, with
qdot=(1-y^2/ell^2)q. This is why no derivative of chi occurs in the heat
variation with chi held fixed as a scalar profile.

The heat trace includes2 Re<f,D chi deltaH_b>. The conformal-weight and
shape DN traces use centered momentum pairs kx=t-p/2,lx=t+p/2, Gaussian
product exp[-ell^2(t^2+p^2/4)], with coefficients-(|k|+|l|)/2 and
-zeta*(|k||l|-k.l), respectively. Both are retained separately.

Translation to bx multiplies this real quadratic response by cos(p*bx);
the sine term vanishes by x parity. Reflection of a matched source/filter
pair preserves the response. Thus the actual source is2 sum w_j*cos(p*bx_j)
times its distance-dependent profile response, not total mass times a
representative profile. In the uniform limit the components reduce to
[V,-F,0], matching the previous derivative.

## Independent plane formulas

For unrestricted heat profiles, let t=ell^2 and P=(p,0). The response is
Jomega*(H+C-zeta*B), where Jomega=integral J cos(p*x) includes both caps.
Duhamel and angular integration give

```
H=(t/pi) integral_0^(1/2) dv exp(-t*v*p^2)
   * integral_0^infinity dr r^2 exp(-t*r^2)
     [(2*r^2+p^2)*I0(2*t*v*p*r)-2*p*r*I1(2*t*v*p*r)]
C=-exp(-t*p^2/2)/(2*pi)
   * integral_0^infinity dr r^2 exp(-t*r^2)*I0(t*p*r).
```

For B write u=(kx+p/2,ky), c=|p|/2, r_+=|u+P/2|, r_-=|u-P/2|.
Elliptic coordinates u_x=c*cosh(mu)*cos(nu), u_y=c*sinh(mu)*sin(nu)
have Jacobian r_+*r_- and r_+*r_--(u^2-c^2)=2*c^2*sin(nu)^2.
With a=t*p^2/8, elementary Bessel angular/radial integrals yield

```
B=p^4*exp(-2*a)/(128*pi)
  * [K1(a)*(I0(a)+I1(a))
     +K0(a)*(I1(a)+(I0(a)+I2(a))/2)].
```

This is an exact plane integral, independently compared with the production
Cartesian reduction. Scaled Bessel functions avoid overflow; the formula
is not inferred from the cutoff samples.

## Divergences, including the logarithm

The heat and conformal pieces expand as

```
H=3/(8*sqrt(pi)*ell^3)+p^2/(64*sqrt(pi)*ell)+O(p^4*ell)
C=-1/(8*sqrt(pi)*ell^3)+p^2/(64*sqrt(pi)*ell)+O(p^4*ell)
B=p^2/(16*pi*ell^2)
  +p^4/(256*pi)*[log(16/(p^2*ell^2))-EulerGamma-3]
  +O(ell^2*p^6*|log(|p|*ell)|).
```

The logarithm also follows from the large-|u| angular average
<r_+r_--(u^2-c^2)>=p^2/4+p^4/(64*u^2)+O(p^6/u^4).
Its second term integrates as du/u. It must not be omitted merely because
the power divergences dominate the numerical values.

Consequently, one representative local expression reproducing the
divergences along this LINEARIZED geometry family is

```
Fdiv[g0,K,J]=integral sqrt(g0)*J * [
  1/(8*sqrt(pi)*ell^3)
  +R[g0]/(64*sqrt(pi)*ell)
  -(K-2)/(16*pi*zeta*ell^2)
  +Delta_g0(K-2)/(128*pi*zeta)*log(1/(mu_ren*ell))].
r_div=-2*pi*Fdiv.
```

Outward K=+2 on the undeformed AdS wall. Along the tested graph,
delta R=2*p^2*omega, delta K=zeta^2*p^2*omega, and
delta Delta(K-2)=-zeta^2*p^4*omega. These reproduce the coefficients
above without fitting. J is not constant, so the integrated Laplacian
term cannot be discarded as a total derivative.

This does NOT uniquely distinguish intrinsic and extrinsic counterterms
away from this branch: at first order here delta K=zeta^2*delta R/2.
Nor does it select their nonlinear completion or additional finite terms.
The radial-normal contact prescription and its shape transport remain
separate from these DN finite-part divergences.

## Finite term and limits

After subtracting the displayed divergent response, the unrestricted
plane limit, before sqrt(2)*pi*Jomega, is

```
-zeta*p^4/(256*pi)*[log(16*mu_ren^2/p^2)-EulerGamma-3].
```

It contains a nonlocal p^4*log|p| part and a scale-dependent local p^4
term. Changing mu changes the latter as expected; choosing mu=1 for the
report is an explicit convention, not a physical determination of scheme.
H and C have no finite |p|^3 term: their exact Gaussian/Bessel expressions
are ell^-3 times functions analytic in (p*ell)^2 near zero.

Smooth flat cap modifications vanish faster than every fixed power in
the full-plane small-ell expansion: the earlier Taylor-flatness and
Gaussian/Sobolev bounds also control these finite heat derivatives and
DN shape quadratic forms for fixed p. This is not a statement uniform
in p->infinity, simultaneous wall/radial limits, or entropy observables.
Periodic y images can change finite remainders without changing the local
UV coefficients. Actual cap samples therefore are not required to equal
the limiting plane formula at finite ell or finite period.

The limiting finite term is proportional to zeta, but taking zeta->0 in
this one response does not establish the full asymptotic quantum state,
gravitational mixed propagator or selected modular/QES contribution.
