# Next Analytic Gate: Light-Front Mode Projection

Working notes, NOT a completed calculation or discovery. The preceding
full-tensor controls pass. The formulas below outline the next derivation;
the mass integral has not yet been numerically checked here, and the
absolute gravitational response coefficient has not been derived by this
route. Freeze a separate contract before that computation.

## State-Defined Starting Point

For U=u-u'>0 before conjugate points, use

    W(x,x')=integral_0^infinity dp/(4pi p)
        exp[i p(v-v')-i m^2 U/(2p)] K_p(x_perp,x'_perp;U),
    K_p=p/[2pi i sqrt(a_1 a_2)]
        exp{(i p/2)sum_i[(b_i/a_i)(x_i^2+x_i'^2)-2x_i x_i'/a_i]}.

Use the full stress Wick tensor and the legitimate complex graviton mode
from `stress_bitensor.py`. Its nonzero contravariant indices are v,x,y,
so the trace-free contraction only requires those mixed field derivatives;
do not drop longitudinal v components. The endpoint Ward checks remain
the control on this reduction, not a reason to omit terms beforehand.

The commutator is formed before projection. On causal support away from
U=0, theta(future)=theta(U). For a source mode exp(i omega v'), omega>0,
the v' integral of the W^2 term imposes

    integral dv' exp[i(omega-p-q)v']=2pi delta(omega-p-q).

The conjugate term has delta(omega+p+q) and no support for p,q>0. Thus
the light-front retarded projection can select i theta(U) times the
positive-frequency product. This is a prospective derivation from the
specified state, not permission to replace an arbitrary Feynman function
by a retarded one. Check distributions, endpoint support, factors of2pi,
the real-scalar Wick factor, stress projection norm, and source coupling1/2.

Set p=omega xi, q=omega(1-xi). The mass phase becomes

    exp[-i m^2 U/(2omega xi(1-xi))].

Next perform the transverse Gaussian integral with the FULL source mode
phase and tensor. Derive the coefficient and xi weight rather than
assuming the relative kernel from an earlier calculation is an absolute
answer. A separated-u stress response kernel has dimension length^-5;
after integrating du', it must act as a length^-4 stress response on h.

## Candidate Mass Integral

If the algebra yields the anticipated xi^2(1-xi)^2 weight, define

    I(z)=integral_0^1 dxi xi^2(1-xi)^2 exp[-i z/(xi(1-xi))],
    z=m^2 U/(2omega), with z approached from Im(z)<0.

Changing variables r=1/[xi(1-xi)] and then r=4(1+t^2) suggests

    I(z)=exp(-4iz)/16 * integral_0^infinity dt
                              exp(-4iz t^2)/(1+t^2)^(7/2)
        =sqrt(pi)/32 * exp(-4iz) U_hypergeometric(1/2,-2,4iz).

The notation U_hypergeometric is Tricomi's function, not the null separation.
Check this identity by an independent damped integral and continuation,
not only two wrappers around the same function. The proposed zero limit
is I(0)=1/30. The first two derivatives suggest
I(z)=1/30-iz/6-z^2/2+O(z^3 log z); higher ordinary Taylor derivatives
encounter endpoint divergences. Do not expand uniformly before examining
those endpoints. Even if this scalar identity is correct, it does not
prove it multiplies the entire tensor kernel or fix its prefactor.

## Physical Gates

In the flat limit a mode exp[i k_u u+i omega v] has k^2=2omega k_u.
The mass phase and the u' Fourier transform must recover the pair cut
at s=-k^2>=4m^2 and the already checked beta^5 normalization/sign. A
massless field may have a nonzero delayed-u projected kernel even though
its strict timelike point commutator vanishes: spatial/light-front
integration includes the light-cone distributions excluded from the
previous worldline probes. Do not treat their exclusion as a zero kernel.

Use a finite pre-caustic interval at first, with a smooth envelope in u'
if an integrated delayed observable is selected. An envelope is a specified
driven metric probe, not automatically a homogeneous vacuum wave. No
discontinuous switch, arbitrary decay interpretation or extrapolation
through caustics. For a full propagation prediction, derive coincidence
extensions, local metric-variation terms and independent gravitational
couplings. The old published-kernel and journal-sign discrepancies remain
unresolved/excluded exactly as documented.

Finally ask what this adds beyond published plane-wave matter-loop
responses. Correcting our normalization or reproducing a known kernel is
not new quantum gravity. Do not scale up the computation without a precise
new theoretical question or a justified change to a physical inference.
