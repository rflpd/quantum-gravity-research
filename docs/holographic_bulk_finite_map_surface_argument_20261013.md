# Total finite map on the actual surface: argument and interpretation

Here finite means a regulator-finite LINEARIZED vector, not an exact
nonlinear finite diffeomorphism. G=1, C=3/sqrt2. Choose the fixed xi_b
cutoff to equal1 on an open neighborhood of the entire RT semicircle,
for example with transition only above z=2R. Keep all transition terms
in any global calculation; their absence locally is not a global gauge
admissibility claim.

On the actual source-separated time-zero slice, A-AFP=-I and
B-B0+z^2 AFP=D, where

    I=integral_0^z F(t)/t dt, D=integral_0^z(z^2-t^2)F(t)/t dt.

The earlier interior map plus PBH completion therefore gives

    gamma^z=Cz*(zF_z-I)/2
    gamma^x=C*(D_x+2z^2 F_x)/4
    q_comp,xx=C(F+I)+C D_xx/2, q_comp,zmu=0
    h_comp-h_part=Lie_gamma g.

The last equality follows from I_z=F/z, D_z=2zI and the scalar
equation. Reflection makes gamma's time component odd and zero ON
the slice; its FIRST time derivative generally survives, while its even
time derivatives vanish there. The scalar F is even and has nonzero
even time derivatives. These distinctions matter for the full charge.
This corrects the earlier ambiguous/incorrect attribution of even time
derivatives to gamma's time component, identified by reviewer James.

For z=R sechY, x=R tanhY, the tangent and outward unit normal in
coordinate order(z,x) are u=(-zx/R,z^2/R), n=(z^2/R,zx/R).
They are orthonormal in the hyperbolic metric and u=dX/dY. Hence

    gamma_parallel=gamma^x/R-x gamma^z/(Rz)
    gamma_N=gamma^z/R+x gamma^x/(Rz)
    (Lie_gamma g)(u,u)/2 = d_Y gamma_parallel.

This is the geodesic first-variation identity. Its integrated endpoint
value can vanish even when the local normal displacement is nonzero.
It does NOT imply vanishing quadratic gravitational surface charge.

Uniform source separation from the endpoints gives
F=z^3 f(x)+O(z^5), f(x)=integral J(b)/|x-b|^6 d^2b. Therefore

    I=z^3 f/3+O(z^5), D=2z^5 f/15+O(z^7)
    gamma^z=4C z^4 f/3+O(z^6)
    gamma^x=8C z^5 f_x/15+O(z^7).

On the RT curve gamma_parallel=O(exp(-3|Y|)), while
gamma_N=O(exp(-4|Y|)). These follow from actual source gap and compact
support, not merely the previous compact-interior convergence theorem.
The integrated first area variation vanishes in endpoint exhaustion.

The earlier independent canonical matter calculation supplies
s_p=s_m=-C F_p/8 at leading G^0. A radius variation has
delta ell_N=coshY delta R/R, delta p=delta m=-delta ell_N. Thus

    s_N=-(s_p+s_m)=C F_p/4=prepared.endpoint_shift(Y)/2.

The geometric pairing P_shape=integral s_N gamma_N dY has positive
contraction sign for displacement +gamma. The compensating embedding
displacement -gamma associated with the metric change +Lie_gamma g
has the OPPOSITE shape contribution. It must not be counted twice.
Since the already established source bound gives s_N=O(exp(-4|Y|)),
the pairing density is O(exp(-8|Y|)) and its tails are integrable.
No numerical error bar is inferred from the big-O statement alone.

Restoring G: gamma is O(G), s_N is O(G^0), so P_shape is O(G) at
quadratic preparation order. It is not the entire order-G entropy,
the actual QES displacement, or the published selected diagram.

Internal read-only analytic reviewer Aristotle,
01a13574-132a-7030-9d29-8e91999b0c0b, independently confirmed these
identities, orientation, shape normalization, endpoint estimates and
the opposite sign for compensating embedding displacement. Review
did not rerun numerical calculations. No external review is claimed.

Next obtain the missing time/normal jets and the actual local Einstein
surface form for this TOTAL map, retaining both metric and embedding
changes. Do not substitute the previously computed charge of a different
specified vector. Source/reference contact matching and physical mixed
inverse selection are still required before a full entropy claim.
