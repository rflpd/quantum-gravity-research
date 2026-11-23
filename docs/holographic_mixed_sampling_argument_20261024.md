# Exact normalized sampling representation and its statistical limits

2026-10-24. Prospective derivation for the actual T=1 finite-source
wavepacket/vacuum mixture, fixed D=3/2 and interval alpha=pi/4. This
addresses four-leg source integration, not independent bulk entropy.
The source, all-channel tree amplitude and primary control are fixed.

## The bilocal probability density simplifies on the cylinder

Let

```
dw = j(t)e^(-Dt) dt/I(D) * dphi/(2pi), 0<t<2,
j(t)=exp[-t-1/t-1/(2-t)],
zeta=exp[-T-t+i phi],
J(zeta)=[2sin(alpha)/|1-2cos(alpha)zeta+zeta^2|]^D.
```

The conformal two-point identity implies exactly

```
J_i J_j d12^(-D)
 = k_T(i,j)=[1-2r cos(phi_i-phi_j)+r^2]^(-D),
r=exp(-2T-ti-tj).
```

It follows either by the cylinder two-point function at separation
2T+ti+tj divided by its primary exponential, or by direct substitution
of the thermal coordinates. The interval dependence cancels. Hence

```
dmu_ij = dw_i dw_j k_T(i,j)/Zbar_T,
integral dw_i dw_j k_T = Zbar_T,
0<k_T <= R_T=(1-exp(-2T))^(-2D).
```

Rejection from two independent dw draws with probability k_T/R_T
therefore yields exactly the positive normalized bilocal measure. The
acceptance probability is Zbar_T/R_T, and the normalizer need not be
numerically divided out. The sharper cylinder envelope replaces the
much looser product of separate J and thermal-denominator extrema.
Draw two independent accepted pairs, retaining all four labels; this
does not Wick-factorize their connected four-point function.

To sample dw itself, propose t uniformly on(0,2), with phi uniform on
(0,2pi). Put f(t)=exp[-(1+D)t-1/t-1/(2-t)]. Since
(1+D)t+1/t>=2sqrt(1+D) and1/(2-t)>=1/2,

```
f(t)<=A=exp[-2sqrt(1+D)-1/2].
```

Acceptance f/A gives the required normalized time density, with
acceptance I(D)/(2A). This is an exact-arithmetic probability statement.
Pseudorandom generators, transcendental evaluation and rejection decisions
in finite precision have not thereby acquired a certified error bound.

## Modular variable and a fixed primary control

The exact source coefficient is

```
Q1_T=(1/2) integral_R w(s) ds E_(mu x mu) F1_T(s),
w(s)=pi/[2cosh^2(pi s)].
```

For each fixed four-leg configuration, changing s to -s conjugates
the continued correlator. Thus on |s|<=L, x=tanh(pi s) gives

```
Q1_T,compact = (1/2) integral_0^xL dx E Re F1_T(x),
xL=tanh(pi L).
```

Draw x uniformly on(0,xL), independently of the two accepted source
pairs. At the same x the primary control has
z=sin(alpha)^2(1-x^2), LU=2log z, LV=2log(1-z).
Let Q1_primary be the already computed full primary coefficient.
Then the estimator

```
Qhat = Q1_primary + mean Y,
Y=(xL/2) Re[F1_T(x)-F1_primary(x)]
```

has expectation Q1_T up to the difference of the two omitted modular
tails and the error of the reused primary number. The control coefficient
is fixed at one before sampling; it is not fitted on these draws.
Both complete-tree tails are bounded by the existing T>=1 majorant,
so their difference is bounded by twice its L=3 value, about1.202e-12.
The reused primary number still has its documented final-quadrature/
floating exclusions; do not call it an exact number.

For sampler validation, the G0 connected reduced function is

```
F0=exp(D LU)+exp[D(LU-LV)].
```

Its same estimator can be compared with the independently integrated
G0 source coefficient. In the modular tail, the existing U_+ bound gives
|F0|<=2 U_+^D exp(-3sigma), sigma=2pi|s|, hence
|Q0_tail|<=U_+^D exp(-8pi L)/2. Both terms and both modular halves
are included. This validation uses the known free result to test the
sampler, not to fit the unknown interacting coefficient.

## What a finite sample can establish

The existing compact and tail inequalities give an explicit global
bound |F1|<=M for T>=1. A loose usable choice is M=4e9: combine
K<4000, Wc<12914, Rc<16.92 and C_eta<2.182 in the compact formula;
the separately bounded tail is far smaller. These are mathematical
enclosures to be independently checked, not measured sample maxima.
The primary belongs to the same uniformly bounded limit. Thus
|Y|<=B=xL*M. For ideal independent exact draws and exact F1,

```
Pr(|mean Y-EY|>e) <= 2 exp[-n e^2/(2B^2)],
e(delta)=B sqrt[2log(2/delta)/n].
```

This valid worst-case concentration statement is likely useless at a
modest sample count. A sample standard deviation divided by sqrt(n)
estimates a standard error; it is not a finite-sample probability bound.
Replicate agreement is useful evidence but does not exclude rare events.
Neither statement controls errors of the numerical F1 evaluator.

Therefore the proposed small run is a variance/resource and sampler
pilot. It may yield an exploratory Q1 estimate with clearly empirical
uncertainty, but cannot close the full source-accuracy requirement merely
by reporting a small estimated standard error. Evaluate both the honest
worst-case bound and empirical quantities. A better weighted-variance/
stratification bound or a justified descendant/compression remainder is
still needed for a precise controlled source integral. No global-state
norm tail is substituted for that interacting-observable estimate.
