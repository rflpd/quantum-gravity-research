# Finite-cap necessary wall data, before production

Use the same minimally coupled m^2=-3/4 scalar, the existing positive
source weights, support-preserving cap filter and heat length ell=.16.
No retuning of the source, energy target or entropy coefficient.

Compute the integrated Lorentzian energy density on t=0 by Fourier
transforming x analytically. If a=-u_y>0 and b=sqrt(z^2+a^2), the
unsmeared transform divided by z^(3/2) is

    U(k,z,a)=sqrt(2/pi)*k*K1(k*b)/b.

Apply the spatial heat factor exp(-ell^2*k^2/2) and temporal integral
chi(-a)*Gaussian(a-a_center;ell) to U, Uz and Ua separately, THEN square.
Use positive-k Parseval integral

    e_b(z)=1/(2*pi) integral_0^infinity dk [
      (1.5*U+z*Uz)^2 + (z^2*k^2-.75)*U^2 - z^2*Ua^2 ].

The actual reflected source density is -2*sqrt(2)*sum weights*e_b.
Obtain E_collar=integral_0^w e(z)dz and necessary integrated wall offset
q_wall=-8*pi*G integral_0^w (w^2-z^2)e(z)dz, conditional on vanishing
full linear energy, zero inner constraint charge, fixed conformal
boundary and admissible fixed radial frame. G=1 in numerics. This is
not a sampled charge of an independently constructed metric.

Freeze w=.08; ell=.16. Refine source order24 to32, temporal panels
8 to12 with transition32 to48, k order96 to144, k cutoff120 to180,
and radial order12 to20 separately. Require each energy and wall-value
relative change <.005. These are empirical quadrature controls, not
certified continuum error bounds. Temporal Gaussian tail is cut at
max(source a)+10*ell and recorded, not silently renormalized.
Require single unsmeared Fourier energy checks against the earlier
analytic x integral at a=.3,.6,1.2 and z=.02,.08 to relative1e-7.
Retain a failed report if any gate fails.

In parallel derive the positive-energy spatial operator and domain
conditions yielding full linear same-cap energy zero; keep this distinct
from finite-region energy. Prove a sufficient pointwise collar sign
for z<d/(2*sqrt(11)) using positivity of cap weights. This provides a
non-numerical small-wall obstruction, not a sign theorem at w=.08.
