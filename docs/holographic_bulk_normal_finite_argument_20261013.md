# Finite boundary jets versus canonical bulk stress

This concerns the same fixed minimally coupled scalar and linear
fixed-induced-metric warp as the previous diagnostic. It does not replace
minimal coupling by curvature coupling or identify a physical graviton.
All scalar traces below are per unit source mass, before sqrt(2)*pi.

## Two fully specified finite parts

Write aj=a^(j)(0), a(0)=0, and

    c0=a1/2, c1=a2/4-a1/(2zeta),
    c2=a3/8-a2/(4zeta)+a1/(4zeta^2).

Subtract c0/(4pi ell^2)+c1/(4sqrt(pi)ell)+c2*log[1/(mu ell)]/(2pi)
from the heat trace. These are all divergent terms in this uniform sector.
At finite ell, integrate the a' term in the Born response by parts.
The endpoint vanishes because a(0)=0 and the heat moments are finite.
The zero-heat canonical bulk kernel is

    K(s)=3/(4s^4)-1/(2s^3(zeta+s))-1/(4s^2(zeta+s)^2)
        =3/(4s^4)-1/(2zeta*s^3)+1/(4zeta^2*s^2)
           -1/(4zeta^2*(s+zeta)^2).

Define P_FP as the finite part of integral_epsilon^infinity aK/(2pi),
subtracting A3/(4pi epsilon^2)+A2/(2pi epsilon)+c2*log[1/(mu epsilon)]/(2pi),
where A3=3a1/4 and A2=3a2/8-a1/(2zeta). This specifies a distributional
extension of the canonical interior stress, not a uniquely preferred
physical prescription imposed without a scheme choice.

## Deriving the local difference

For I_m[f]=integral dr r^m exp(-ell^2*r^2) integral ds exp(-2rs)f(s),
the zero-heat kernel is m!/(2s)^(m+1). Matching the logarithmic scale,
the heat and radial finite parts differ by

    f^(m)(0)/2^(m+1) * [log2+EulerGamma/2-H_m],

with H_m the harmonic number. This follows from the Mellin/Gamma
expansion at the logarithmic pole; lower Taylor terms give the power
subtractions. Standard identities used in the expansion are recorded in
[NIST DLMF5.4](https://dlmf.nist.gov/5.4) and
[DLMF6.6](https://dlmf.nist.gov/6.6), consulted October13.

Apply m3 to a with prefactor1/pi and m1 to a'/(zeta+s) with prefactor
-1/(2pi). Radial-cutoff IBP additionally contributes the finite endpoint
a2/(16pi*zeta)-a1/(8pi*zeta^2), with a PLUS sign. Thus, with L=log2+gamma/2,

    F_heat_ren-P_FP=Bjet,
    Bjet=L*c2/(2pi)-11a3/(96pi)+3a2/(16pi*zeta)-a1/(4pi*zeta^2).

The difference depends only on the first three boundary derivatives, not
the rest of a(s). Both finite parts shift by c2*log(mu2/mu1)/(2pi), so
Bjet is scale independent when the scales match. No coefficient is fitted.

## Geometric representative and limitation

In this warp, delta Rnn=2zeta*a1-2zeta^2*a2,
delta R=8zeta*a1-4zeta^2*a2, and delta(n.R)=-8zeta*a1+4zeta^3*a3.
One local functional whose linear variation gives Bjet has density

    B=[5*(Rnn+2)+(3L-7)*(R+6)]/(96pi*zeta^3)
       +(L-11/6)*(n.partial R)/(64pi*zeta^3).

It vanishes on pure AdS but its off-shell normal variation does not.
Converting heat to this canonical FP would require subtracting its
source-weighted variation with the same normalization. This is an explicit
scheme translation, not an automatic authorization to change the joint
gravity/matter action or discard a boundary condition. Only its uniform
linear variation has been identified; uniqueness/general completion is
not established. The frozen reports retain the heat result and label the
FP comparison separately rather than silently replacing one by the other.

The four profiles s^n exp(-beta*s), n1..4, have jets
(1,-2beta,3beta^2), (0,2,-6beta), (0,0,6), and (0,0,0).
The first three resolve independent coefficients. The fourth has an
absolutely integrable canonical pairing and a nonzero bulk response but
zero scheme difference. It is not a compact-interior-support probe.

Reviewer Euclid independently checked the Mellin constants, endpoint sign,
scale convention and geometric representative. Alignment does not prove
total stationarity. The remaining condition is that the declared full
gravity-plus-matter action, at fixed induced metric, have only its sourced
bulk Euler-Lagrange pairing and no unmatched boundary-normal-jet functional.
The sourced bulk equation must also hold; the scalar pairing itself need
not vanish. Nonuniform independent components are necessary before any
claim beyond this sector.
