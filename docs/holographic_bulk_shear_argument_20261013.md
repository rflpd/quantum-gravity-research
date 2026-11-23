# Independent shear and the next tensor gate

## Declared physical family

Take ds^2=z^-2[dz^2+exp(2s)dx^2+exp(-2s)dy^2]. For constant s this is
pure AdS by a linear coordinate change, unlike the arbitrary curved
product-metric family previously rejected. Keep wall zeta, Euclidean
normal-smear width, coordinate scalar source J and cap chi fixed. The
boundary determinant is identically one. This is a specified metric
response, not simultaneous transport of the complete prepared state.

At radial finite part C=-2*pi*D_s, with
D_s(k)=sqrt(exp(-2s)kx^2+exp(2s)ky^2). Both heat legs vary.
The separated x heat width is ell*exp(-s), y width ell*exp(s).
Changing x momentum Kx=exp(-s)kx gives the crucial exp(+s) Jacobian:

    F_s=exp(s) integral |qhat_s(ky)|^2 S(exp(s)|ky|,ell) dky/(2pi),
    q_s(u)=chi(u-b) exp[-u^2/(2ell^2 exp(2s))]/[sqrt(2pi)ell exp(s)].

The existing Bessel moment S obeys a*dS/da=Y, using standard modified
Bessel recurrences ([NIST DLMF](https://dlmf.nist.gov/10.29), consulted
October13). Therefore, with qdot=(u^2/ell^2-1)q,

    F'_0=integral [(S+Y)|qhat|^2+2S Re(conj(qhat)*qdot_hat)] dky/(2pi).

The two reported summands are the explicit x-momentum/operator derivative
and the y heat-leg derivative; the latter already includes both legs.
They are not the entire heat and entire DN contributions separately.
Positive operator moment and negative heat term nearly cancel. Keeping
only one would produce a false shear signal. Actual source integration
uses both caps and the unchanged frozen scalar source weights.

The source contribution to partial_s partial_lambda logZ is sqrt(2)*pi*F'_0.
The radial contact primitive cancels its own varied heat trace, even
though area is fixed. The local leading area UV primitive has zero shear
variation. A geometry-dependent finite reference, if chosen, is additional;
this result does not identify it with the full gravitational response.

## Limits and scope

Review exposed an exact reduction, valid even for this finite cylinder:
S(exp(s)*a,ell)=exp(2s)*S(a,ell*exp(s)) and q_s=q_0 at width ell*exp(s).
Consequently F_s=exp(3s)*F_0(ell*exp(s)) and F'_0=3F-V, where
V=-ell*partial_ell F. This means the constant-shear result is a transport
and implementation check of existing scalar data, NOT an independent
physical constraint. Separate postproduction scaling tests verify this
identity without modifying the frozen report or its test provenance.

On the unfiltered full plane, an area-preserving momentum change makes
F_s independent of s. For the smooth cap, all cutoff jets vanish on its
plateau; with source distances at least GAP, Taylor bounds to arbitrary
order control Gaussian leakage and its shear derivative. The same L2/H1
argument used for the uniform response makes the cap correction smaller
than every power of ell in the full-plane heat-removal limit. This does
not give a uniform estimate in momentum or a joint gravitational limit.

The Fourier calculation instead uses a periodic y cylinder. Its physical
period is exp(-s)*L. The unfiltered leading image term is consequently
-exp(3s)*zeta_R(3)/(pi*L^3) per unit source mass, and its shear derivative
is -3*zeta_R(3)/(pi*L^3), with O(ell^2/L^5) corrections. The finite-box
response need not vanish. This image interpretation is an analytic
cross-check, not an independently gated continuum extrapolation.

This p=0 probe does not determine T_yy(p) at p nonzero, prove the
contact-inclusive diffeomorphism Ward identity, or select homogeneous
gravitational modes. A coordinate shear also changes the meaning of a
coordinate-fixed filter relative to physical distance; no claim of full
state-transport invariance is made.

## Nonzero-momentum route

For sigma=cos(px), p nonzero, a fixed-embedding pure-AdS FG perturbation
can be generated to first order by the pullback vector

    v^z=-z*sigma,
    v^x=-sin(px)/p+(z^2/2)*partial_x sigma,
    v^y=0.

Direct Lie differentiation gives h_zz=h_zi=0 and

    z^2 h_xx=z^2*partial_x^2 sigma,
    z^2 h_yy=2*sigma, h_xy=0.

Its leading boundary metric is the desired transverse polarization,
not an arbitrary product extension. At finite wall the induced reference
metric also contains the zeta^2*partial_x^2 sigma term. Mapping to the
existing graph calculation requires old-coordinate graph displacement
-zeta*sigma AND tangential map -sin(px)/p+zeta^2*partial_x sigma/2.
The scalar source, cap, heat operator, operator normalization, reference
and contact must all be transported consistently. The boundary part of
this vector is not disposable gauge: it changes the prescribed metric.
The two-dimensional Weyl anomaly and transformed vacuum stress must also
be distinguished from the source-linear mixed derivative. Pure AdS does
not imply zero background stress in every boundary conformal frame.
There is no global uniform smallness at arbitrarily large z for this
sinusoidal vector. A regular interior extension or locality/limit argument
is needed before calling this a global propagator construction.

The symbolic geometry is checked in the separate transverse-geometry
tests. The quantum transverse response is NOT calculated here. Next:
derive that transported mixed variation in the existing prescription,
retain finite-wall terms until justified removal, test Ward contacts,
and only then compare full boundary data with the primary target. Do not
use an absent ordinary FG stress coefficient as proof of zero total
renormalized source response.

Independent planning review by Volta confirmed the Lie-derivative and
pullback signs and the need to keep leading versus induced metrics
separate. A smooth interior extension can retain the collar construction
while abandoning global FG gauge. This does not itself prove the physical
source-induced metric or its preparation/gluing conditions.
