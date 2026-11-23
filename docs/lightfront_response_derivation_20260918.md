# Absolute Light-Front Response Derivation

Known-QFT reconstruction, not a discovery. The contract was frozen before
the calculation; this exposition was finalized after the first ledger.
Use the [previous full tensor](stress_bitensor_derivation_20260918.md),
minimal real scalar, and its explicitly chosen positive-p_v state. The
observable is a projected stress response to an infinitesimal prescribed
metric probe, not a self-consistent metric solution.

## Causal Selection

Set observer (u,v,x,y)=0 and source u'=-U, U>0. Let

    a_i=sin(sqrt(H_i)U)/sqrt(H_i), b_i=cos(sqrt(H_i)U),
    d_i=U/a_i, r_i=b_i/a_i, f_i=H_i a_i/b_i,
    M_i=r_i+f_i=1/(a_i b_i), Delta=d_1 d_2,

with sinh/cosh and flat limits as before. Require sqrt(h)U<pi/2 so that
the source Rosen mode and the positive Gaussian branch are both regular.

The Wightman p-measure at these endpoints is

    dp B exp[-i p v'+(ip/2)sum_i r_i y_i^2-i m^2 U/(2p)],
    B=1/[8pi^2 i sqrt(a_1 a_2)], p>0.

The connected stress has two Wick contractions. Retarded response is
i theta(future)(N-N*), with N the connected Wightman tensor. On its causal
support away from U=0, theta(future)=theta(U). The source phase has
exp(i omega v'), omega>0, hence integrating v' gives2pi delta(omega-p-q)
for N and2pi delta(omega+p+q) for N*. Only the first survives. This is a
state-specific support argument, not a general Feynman/retarded equivalence.
U=0 light-front distributions require separate treatment below.

## Full Gaussian Vertex

Observer tensor P has only transverse indices. At fixed internal p,
mixed derivatives of the scalar mode divided by that mode are

    R_p,ik=p^2 y_i r_k y_k/a_i-ip delta_ik/a_i,
    R_p,iv'=-p^2 y_i/a_i.

The source mode has amplitude A'=1/sqrt(b_1 b_2), transverse Q_kl,
mixed v-k component -sum_l f_l y_l Q_lk, and

    h_source^vv/A'=sum_kl f_k y_k Q_kl f_l y_l
                      -i tr(Q f)/omega.

All multiply exp[i omega(v'+sum f_i y_i^2/2)]. Both stress trace terms
drop only after contraction with these genuinely traceless full modes.
No longitudinal component is omitted. Their inclusion replaces r_k by
M_k in the quadratic derivative terms and adds the intrinsic vv term.

Since p+q=omega, the remaining transverse Gaussian has exponent
i omega sum_i M_i y_i^2/2, integral

    G_perp=(2pi i/omega)sqrt(a_1 a_2 b_1 b_2),
    <y_i y_j>_Gaussian=i delta_ij/(omega M_i).

In the fourth moment, two mixed quadratic/constant terms cancel the
constant product because p+q=omega. The longitudinal term changes
tr(Q M) to tr(Q r). The final polynomial mean is

    <S>=-p^2 q^2/(omega^2 U^2) K_PQ,
    K_PQ=tr(P b d)tr(Q b d)+2sum_ij Pij Qij d_i d_j.

The code obtains this by explicitly multiplying the Brinkmann derivative
and mode polynomials. A separate rotated Hermite rule verifies the
Gaussian moments; the earlier proper-time vertex is not its input.

## Absolute Prefactor

Divide the output projection by P:P=2. Changing p=omega xi supplies dp=
omega dxi. Before multiplying the polynomial mean, the factors are

    i                  retarded commutator
    2                  connected real-scalar Wick contractions
    2pi                v' Fourier delta function
    omega              p-to-xi Jacobian
    -1/(64pi^4 a_1a_2) two scalar Wightman measures B^2
    G_perp             transverse integration
    1/sqrt(b_1b_2)     full source-mode amplitude
    1/2                output polarization normalization.

Multiplying these and <S> gives the tensor-channel kernel per unit du':

    C_PQ(U;omega)=-omega^2 K_PQ sqrt(Delta)/(16pi^2 U^3) I(z),
    z=m^2 U/(2omega),
    I(z)=integral_0^1 dxi xi^2(1-xi)^2 exp[-iz/(xi(1-xi))].

There is no G in this stress kernel. It has dimension length^-5, so a
dimensionless metric profile integrated over du' produces stress of
dimension length^-4. The extra source coupling1/2 enters delta<T>=C*h/2;
it is not included twice in C. In flat space K=4 for either polarization.

## Mass Integral

Using r=1/[xi(1-xi)] and r=4(1+t^2),

    I(z)=exp(-4iz)/16 * integral_0^infinity
                          exp(-4iz t^2)/(1+t^2)^(7/2) dt
        =sqrt(pi)/32 exp(-4iz) U_Tricomi(1/2,-2,4iz).

For positive real z the separate t=exp(-i pi/4)s contour gives

    I(z)=exp(-4iz-i pi/4)/16 * integral_0^infinity
                          exp(-4z s^2)/(1-i s^2)^(7/2) ds.

The deformation crosses no branch point at t=+/-i. It is exponentially
convergent when Re(z)>0. Real-z boundary values are checked directly
against this representation, not inferred from a finite imaginary
regulator. At z=0 a real beta integral gives1/30. Two Im(z)<0 cases also
use the original, absolutely damped xi integral. No shared special-function
implementation underlies that third check.

## Flat Distributional Check

For m>0, k^2=2omega k_u and q=k^2/m^2, define three subtractions at k_u=0.
For each xi write w=xi(1-xi), a=m^2/(2omega w), kappa=k_u. The Abel finite
part of the causal U integral is

    J(a,kappa)=integral_0^infinity dU/U^3 exp(-iaU)
                   [exp(-i kappa U)-1+i kappa U+kappa^2 U^2/2]
             =a^2{(1+r)^2 log(1+r-i0)/2-r/2-3r^2/4}, r=kappa/a.

The displayed i0 is the positive-frequency boundary on the real cut.
For complex kappa continue from Im(kappa)<0. For real r>-1, rotating the
U contour downward gives an independent nonoscillatory integral

    J/a^2=r^3/6 * integral_0^infinity exp(-t)
                                    1F1(1;4;-r t) dt.

This form avoids catastrophic cancellation at U=0. The small-r closed
expression likewise uses r^3 2F1(1,1;4;-r)/6. Substituting J into the
flat kernel yields

    C_T(k^2)=1/(16pi^2) integral_0^1 dxi
       [-X^2 log(X/m^2-i0)/2+m^2 b/2+3b^2/4],
    b=k^2 xi(1-xi), X=m^2+b.

It agrees with the independently calibrated spectral function from
Anderson-Molina-Paris-Mottola, https://arxiv.org/abs/gr-qc/0209075v1 .
For s=-k^2>4m^2, the absorptive part is

    Im C_T=1/(32pi) integral_(xi_minus)^(xi_plus)
                                     [m^2-s xi(1-xi)]^2 dxi
          =s^2(1-4m^2/s)^(5/2)/(960pi).

This specifies the flat subtracted distribution, not curved contact
terms. U=0 includes a whole null-front support before the remaining
spatial transform; it is not synonymous with four-dimensional coincidence.
Do not freely add imaginary k_u polynomials and call them arbitrary local
covariant counterterms. The retarded branch, covariance and stated flat
subtractions jointly fix the expression above. Massless real-part
subtractions require a separate scale; no such full massless flat
renormalization is claimed by the finite delayed calculation.

## Local Action Check

For H=(h,-h), Ksqrt(Delta)=4+a_P h^2 U^4+O(h^4 U^8), with
a_cross=1/15 and a_plus=11/15. The Einstein equation on a slowly modulated
vacuum mode gives delta G_P=-i omega A', while delta<T>_P=C*A/2. With
A=exp(i omega theta), n_eff=1+2theta', the local index relation is

    delta n=8pi G/omega^2 * integral dU delta C(U).

For the formal local term only, the Abel identity integral U exp(-i aU)
dU=-1/a^2 gives

    delta n_P=2 a_P Beta(5,5) G h^2 omega^2/(pi m^4),
    Beta(5,5)=1/630.

This recovers (1,11) G h^2 omega^2/(4725pi m^4), independently of fitting
a constant. The comparison uses the previous R4 action variation, not
just the earlier vertex expansion. Extending this *local Taylor term*
for asymptotic matching is not a global contour for the actual curved
kernel. No caustic is crossed in the finite pulse calculation.

## Delayed Probe and Scope

Let h_source=epsilon H_mode f(U), f=exp[1-1/(1-s^2)], s=(U-1/2)/(1/4),
supported on U in(1/4,3/4). Report the coefficient delta<T>_P/epsilon=
integral C_PP f dU/2. It is an infinitesimal driven metric probe; epsilon
is not the background tidal magnitude h. The mode is spatially extended,
so this is a per-mode response, not a finite-energy laboratory experiment.

No coincidence-local or U=0 contribution intersects this support. Light-
cone contributions at U>0 are nevertheless present through the mode
representation. Thus the nonzero massless delayed response does not
contradict the previous zero strictly-timelike point commutator. The
complex output is a mode amplitude, not an attenuation rate. No full
gravitational solution, state change to Schwarzschild/Unruh, or QNM shift.

The independently derived curvature bracket and phase prefactor have the
functional structure of Stanley-Hollowood Eqs.3.38-3.39,
https://arxiv.org/abs/1106.4675v2 . This is a reconstruction of established
plane-wave matter-loop physics. Their inconsistent intermediate tensor
normalization and printed off-shell threshold remain excluded as recorded;
there is no blanket validation, silent correction or publisher-error claim.
Close this calibration branch after verification. Further work needs a
specific unresolved question, not a larger known-kernel scan.
