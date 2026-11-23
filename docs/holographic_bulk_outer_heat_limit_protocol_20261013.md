# Exact heat outer remainder protocol

Previous goal turn made progress: Bessel finite parts and exact-source
boundary completion bounds verified. Now test the finite-heat outer vector
against that completion, with wall removed FIRST. G=1, Fourier amplitude1.

For p>0, a=(p ell)^2/4, s=sqrt(a), Mn=integral cos^(2n)(nu)
exp[-a cos^2(nu)]dnu over0..2pi. Elliptic loop coordinates predict

    sigma=-p/(2sqrt2)[exp(-a)M1 sqrtpi/(2s)-M2*pi*erfc(s)/2]
    Delta=p/sqrt2[exp(-a)(M0-2M1)sqrtpi/(2s)
          +M2*((1.5+a)*pi*erfc(s)/2-exp(-a)*sqrtpi*s/2)].

Subtract sigma_div=-pi sqrtpi/(2sqrt2 ell) inside the first formula.
Evaluate M0-2M1 using its positive Bessel identity to avoid cancellation.
Targets without fitting: remainder=3pi^2*p/(16sqrt2),
Delta=9pi^2*p/(16sqrt2); epsilon_L=Delta/(2ip).

Freeze p=.5,1,2; ell=.08,.04,.02,.01,.003. Both relative target errors
must decrease, finest<.005. Compare independent elliptic formulas to
polar subtracted loop quadrature at p=.5,2 and ell=.08,.01 with
relative tolerance1e-7. Angular orders64/96 must agree within1e-10.

Regulator-order control: wall=c ell^2, c=.5, p=1, same ell sequence.
After subtracting only sigma_div, the limit must differ from the
wall-first target by c*pi/sqrt2; error finest<.02 and less than coarsest.
This is a finite contact shift, not numerical failure or permission to
fit it away. Do not assert this tests every possible joint path.

Prove exact-source multiplier convergence separately. Never use a finite
source quadrature as a Schwartz function. The outer remainder limit is
not a vanishing shrinking-collar functional or physical QES charge.
