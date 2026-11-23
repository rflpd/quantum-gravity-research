# Collar-Supported Radial Weyl Transport

Fix a collar larger than R and normalize w=e^-z/e *kappa(z)/(e Z).
Take kappa=1 on[0,R/2], kappa=1-10t^3+15t^4-6t^5 for
t=2z/R-1 in(0,1), and zero at and beyond R. This is C2, not C-infinity;
it suffices for the integrations and vanishing boundary terms here.
The radial support now lies entirely where the local FG Weyl vector is
defined. No uncut polynomial vector is needed in the deep interior.

Compute three weights w, b=z w'+w/2, d=integral_z^R s w(s)ds+z^2w/2.
Here b=a+w incorporates one boundary half-density factor. For each
external momentum K, compute their Dirichlet covariance bilinears directly:

    C[f,g;K]=2pi integral f g
      -pi K integral integral f(z)g(t)[exp(-K|z-t|)+exp(-K(z+t))].

Split the direct exponential integral into ordered triangles to avoid
quadrature across the absolute-value cusp. Split every radial integral
at R/2, including nested tails. Do not reuse the uncut exponential
covariance formula. Then delta Cbar_Q=C[w,b;|k|]+C[w,b;|k+Q|]
 +Q.(k+Q) C[w,d;|k+Q|]-Q.k C[w,d;|k|].

Test R=.4,.8, e=.08,.04,.02,.01, k=(.7,.2), Q=(-.3,.5), radial
orders40 and64. Require relative refinement<1e-6, normalization error
<1e-12, positive full C[w,w], and uncut agreement<1e-6 at e=.01.
Require some larger-width uncut difference>.001 to detect cutoff effects.
These fixed-momentum checks are not uniform momentum or contact-locality
proofs and do not replace the actual-source tensor contraction. Preserve
any failed gates. Tests separately compare raw and integrated radial modes.
