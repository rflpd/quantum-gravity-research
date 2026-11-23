# Stable Capped Fourier Source

For b<=-d, d=GAP, a=(-d-b)/ell>=0, write the bottom source Fourier
transform as full Gaussian minus its y>=-d tail plus the transition:

    h_b(q)=exp(-iqb-ell^2*q^2/2)
      -.5 exp(-a^2/2+iqd) erfcx((a+i*ell*q)/sqrt(2))
      + integral_-d^-d/2 chi(y)G_ell(y-b)exp(-iqy)dy.

The scaled erfc removes the separate growing/decaying exponentials.
Its argument has nonnegative real part for the actual source centers.
The transition is compact and uses128 Gauss points, refined to256.
No hard y=-8 window is needed in this formulation.

Compare against independent weighted cosine/sine adaptive integration
at b=-d,-.5,-1,-3 and q=0,1,48,128,512,1024; require max absolute
error<1e-11. These sample checks are not a uniform error certificate.
Check reflection h(-q)=conj(h(q)), finite values through1024, and
transition refinement for every source_grid(64,128) center at sampled q.
Recompute the original Q48 base response with transition128 and256;
require relative agreement with frozen pilot and refinement<1e-6.
No response at Q1024 is computed by this source audit.
