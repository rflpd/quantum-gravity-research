# Euclidean TT Inverse Boundary Test

October 4, 2026. Frozen before the calculations below. The preceding
metric batch is progress. This batch targets the missing Euclidean inverse,
not another fit of the local Einstein equation.

## Physical Domain and Target

Use canonical Einstein gravity in Euclidean global AdS3, radius one,
fixed vacuum filling and fixed leading boundary metric. Use the
fastest-falloff Landau propagator of hep-th/9902042v1, Section 5, with its
normalizable scalar/vector inverse prescriptions. Treat the compact source
as a distributional insertion of the unit leading primary T2. No finite
source-metric boundary vertex is added to this declared minimal scheme.
Whether that scheme suffices at the complete interacting entropy order
remains a separate question. No replica coefficient is an input.

Let P2 be the normalizable TT projector, L=-Box-2 on TT tensors,
E=L/2, and G2 the paper's kernel satisfying L G2=P2. Canonical covariance
is G_E=32pi G G2, so E G_E=16pi G P2. The mixed Q=:OO: response has
the canonical factor (1/2) integral G_E K_Q, K_Q=3H/(16pi).

The issue is the extension to H=(nabla nabla-g)FJ with FJ~pi J/(2z).
This H is pointwise TT but logarithmically non-L2. P2 H=H cannot be
inferred merely from its pointwise trace and divergence.

## Prospective Projector Argument

In n=3 the scalar part of P2 is

    (1/2) D_X D_Y (G3-G0), D=nabla nabla-g Box/3,

where Gm solves (-Box+m^2)Gm=delta and subscripts denote m^2=3,0.
Since G3(X;z,b)~z^3 [Z/(Z^2+|X-b|^2)]^3/(2pi), its radial component
contributes (2/pi) z H_X[u^3] to P2_ab,zz. The candidate corresponding
TT Green coefficient is

    lim_(z->0) G2_ab,zz(X;z,b)/z = (2/pi) H_ab[u^3].

Test this against the COMPLETE published bitensor, not only the scalar
piece. Other projector sectors, global/domain assumptions, and boundary
terms must be independently challenged before accepting the argument.

For a transverse/traceless kernel, integration by parts against H[FJ]
reduces to a single-derivative boundary flux. If the displayed coefficient
and the required other component bounds hold, this flux is

    integral sqrt(g) G2^cd H_cd[FJ] = H[FJ],

since the outward radial measure gives -z G2_zz partial_z FJ and
partial_z FJ~-pi J/(2z^2). This would yield the unfitted canonical
3G H mixed response. The two-derivative Green boundary form in the previous
review is different from this flux; they must not be conflated.

## Complete Propagator Control

Use x=cosh^2(r/2), D=x(x-1). Specializing the published expressions to n=3:

    g(x)=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
         -3/(10pi) hypergeom(2,4;7/2;1-x).

Build ALL five G_i from equations (5.47)-(5.51), and the bitensors of
(5.16), using the geodesic unit vectors and parallel propagator.
For observation points (Z,X1,X2)=(1,0,0),(.8,.3,-.2),(1.2,-.4,.6),
and Y=(z,0,0), test z=2^-6,2^-10,2^-14,2^-18. Use 60 decimal digits;
repeat the finest point at 90 digits. The full tensor boundary coefficient
must approach (2/pi)H with final relative Frobenius error below 1e-3 and
strictly decreasing errors across the four cutoffs. Precision reruns
must differ by relative Frobenius norm below 1e-25.
Removing the scalar-projector particular term g_part1=-3S1/2 must fail
the final coefficient at relative error greater than 0.1.

Check the scalar ODE for g and the tensor trace relations independently.
The normalization is read from the operator equation, not adjusted to
the desired flux. A printed general asymptotic claim is not a substitute
for evaluating the full expression at n=3.

## Fourier Domain and Norm Controls

For a plane Fourier mode of wavenumber k>0,

    Fhat(z,k)=pi k^2 z K_2(kz)/4,
    Hzz=F''+F'/z-F/z^2,
    Hzx=i k(F'+F/z),
    Hxx=-k^2 F-F'/z-F/z^2, Hyy=-F'/z-F/z^2.

Verify the scalar equation and asymptotic coefficients. Compare the radial
integral of z sum_ab |H_ab|^2 with its integration-by-parts boundary
expression on [epsilon,4], for k=.5,1,2 and epsilon=.05,.02. Require
relative agreement 1e-20 at 50 digits. The coefficient of the ultraviolet
logarithm is pi^2 k^4/8 per unit Fourier area; check its local integrand
at z=1e-3,1e-4,1e-5 with final relative error below 1e-6.
This is a domain diagnostic, not an entropy counterterm calculation.

## Acceptance and Limits

Keep a failure if any frozen test fails. Preserve the complete primary
PDF/text, hashes, code, tests, independent review and replayable report.
An accepted Euclidean convolution under this stated prescription does
not prove SK folding, interacting composite counterterms, the HW charge,
the selected modular diagram, or a full order-G entropy reconstruction.

## Retained Printed Formula Failure and Prospective Correction

The first literal implementation passed the scalar ODE and the defining
g=2G4-2G3 relation at approximately 1e-60, but failed G2=4G5-3G4 at
order one. Its finest aligned radial-coefficient relative error was
1.05193230698659e10. This is retained as a literal-formula branch.

Before the next comparison, derive G2 algebraically from the paper's
trace constraint (5.18) and its G4,G5 expressions. They imply

    G2=-4(x-1)^2 [x^2 g''/(n(n+1)) + 2x g'/n + g].

The printed (5.48) instead has 2(n+2)x g'/[n(n+1)]. For n=3 the
required coefficient is 2x/3, not 5x/6. This discrepancy is nonzero for
the propagator's nonconstant g; changing source normalization cannot fix
it. The next run will use G2=4G5-3G4, retain the literal branch in its
report, and rerun the ORIGINAL coefficient targets, cutoffs, precision
and thresholds. Independent review must check the PDF and the algebra.
No other G_i or normalization is changed, and this is not a claim that
the paper's physical conclusions are wrong or that we found new physics.

## Prospective Full Kernel Consistency Addendum

After the trace-derived branch passed the original boundary tests, add two
checks before evaluating them. Verify both transversality equations
(5.22),(5.23) at the original four x values with relative tolerance 1e-40.
Verify g_part1=-3/4 (d_r^2-1)^2 G3(r), G3=e^-2r/(4pi sinh r), at
r=.4,1,2 with relative tolerance 1e-40. This independently identifies the
scalar-projector piece; it does not add a new physical scalar particle.
Check the full mixed radial/tangential leg G_ab,z1 at the same observation
points and cutoffs; its norm at the final cutoff must be less than half
its preceding value. This is a numerical check of vanishing tangential
boundary flux, not a proof of the complete global integral bound.
