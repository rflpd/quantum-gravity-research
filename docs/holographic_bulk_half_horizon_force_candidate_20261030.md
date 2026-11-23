# Original prepared scalar: a bounded half-horizon stress functional

2026-10-30. Parent candidate for independent challenge. Fixed n=1 AdS3,
the ORIGINAL minimally coupled real scalar m^2=-3/4, original radial
profile, Gaussian centers, gapped ket and reflected bra, and fixed C0.
This is a free-state force/domain calculation, not the full gravitational
entropy or an identification with the primary/affine state.

## HF1. Kernel and the uniform preparation gap

Write source coordinates (r,X,y), with0<r<=R and |y|>=g>0; observation
coordinates are (t,x,z) in the closure of the finite Poincare wedge,
|t|,|x|,z<=a. The continued Dirichlet scalar kernel is

 G= sqrt(zr)/(4pi) [D_-^(-1/2)-D_+^(-1/2)],
 D_+= (x-X)^2+(y-it)^2+(z+r)^2,
 D_-= (x-X)^2+(y-it)^2+(z-r)^2.

Use the branch continued from positive Euclidean distances, bank by bank.
Set D_v=(x-X)^2+(y-it)^2+z^2+r^2+2zr v for -1<=v<=1.
If |t|<g/2, Re D_v>=3g^2/4; otherwise |Im D_v|>=g^2.
Thus all these denominators stay uniformly away from zero. No Gaussian
mask or radial profile is evaluated at a complex argument.

The exact image difference is
 G=z^(3/2)r^(3/2)/(4pi) integral_-1^1 D_v^(-3/2) dv.
The original source measure is N r^(-1/2)tau(r)f_c(X,y) dr dX dy,
N=sqrt(2pi), tau=-w_original'. Consequently

 L_c(t,x,z)=z^(3/2) A_c(t,x,z),
 A_c=N/(4pi) integral r tau(r) f_c(X,y)
                         [integral_-1^1 D_v^(-3/2) dv] dr dX dy.

A_c and every fixed finite ordinary derivative are uniformly bounded
on this closed observation region and the original compact center set.
The proof differentiates the nonsingular kernel: remaining polynomial
source factors have finite original Gaussian moments, and r tau(r) is
integrable. It uses no extra derivatives or vanishing of the radial
profile at zero. Reflected real weights give conjugate continued legs.

## HF2. The actual first state-order minimal null stress

For action+lambda Q_J with Q_c=(O_c^2-C0_cc)/sqrt(2), the normalized
Gaussian covariance derivative is
 partial_lambda G_lambda(X,Y)|0=-sqrt(2) integral dJ(c) L_c(X)L_c(Y).
This is the original ket-plus-reflected-bra measure, counted once.
Minimal stress on a null tangent k has T_kk=(k.partial phi)^2. Hence

 t_kk:=partial_lambda<T_kk>|0
       =-sqrt(2) integral dJ(c) [k.partial L_c]^2.

The square is NOT an absolute square. The full reflected source makes
the physical expression real; it supplies no sign theorem. Distinct
centers are not averaged before squaring. The state-dependent two-point
difference is smooth here, so its point-split stress derivative is finite
without changing the original vacuum reference or adding a counterterm.

## HF3. Affine generator and a compact integral

At RT let x0=a tanh ell,z0=a sech ell; n=z0 partial_t and
m=z0(x0 partial_x+z0 partial_z)/a, outward from the disk. For
k_+=(n-m)/sqrt(2), put c=sech(ell)/sqrt(2). The proposed affine future
generator is u=1+c v_aff,

 t=a(1-u^-1), x=x0/u, z=z0/u, 0<=v_aff<infinity.

The normalization and invariant RT measure are under separate geometric
review. Let p=u^-1 and A_c,p=A_c(a(1-p),x0 p,z0 p). Then exactly

 integral_0^infinity (partial_v_aff L_c)^2 dv_aff
   =c z0^3 integral_0^1 p^3[(3/2)A_c,p+p partial_p A_c,p]^2 dp.

HF1 therefore bounds the absolute integral by C sech(ell)^4, uniformly
over the source centers. The same argument after any fixed finite ell
derivative retains this power: normalized derivatives of sech, tanh and
the bounded observation coordinates introduce only bounded coefficients.
Thus the source-integrated half-null stress and its tangential derivatives
are L1 and weighted L2 on RT for every weight cosh(ell)^delta, delta<4.
Both infinite affine distance and the two conformal RT endpoints are
controlled. This is stronger than the required anchored H^-1 condition.

With the primary's future-null shape convention, the candidate free
entropy force is k_+(ell)=-2pi integral_0^infinity t_kk dv_aff. Algebraically,

 k_+(ell)=2pi a^3 sech(ell)^4 integral dJ(c)
            integral_0^1 p^3[(3/2)A_c,p+p partial_p A_c,p]^2 dp.

No numerical sign, nonzero value or fitted entropy coefficient is claimed.
The opposite horizon and null-to-parallel-normal conversion must retain
their independently checked signs and affine normalization.

## HF4. Interpretation and limits

HF1--3 establish a source-specific stress functional if the reviewed
kernel/state dictionary and affine normalization are accepted. Calling
it the entropy shape force additionally uses the original fixed-background
first-law/shape derivative and its allowed order of limits, as stated in
the primary2.8--2.14 and WS5. Do not silently claim joint continuum
entropy differentiability from a stress bound alone. The full physical
metric, reference/region mapping, gauge/cut terms, quantum gravitational
entropy, counterterms and missing same-order matter remain required.
This route does not turn the n=2 classical auxiliary mean into an n=1 QES.
