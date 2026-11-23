# Actual Nonuniform Boundary Contraction

## Explicit preparation tensor

The actual cap source is now contracted against a nonuniform lapse probe
F(y)=exp(-y^2/(2*.5^2)), g_yy=exp(2sigma F), g_xx=1. The probe overlaps
the source, so the endpoint measure term survives. Heat width is.16 and
exponential radial width.04. The x momentum is integrated before the y
operator action; it has not been omitted. Reflection doubles the ket
result without introducing opposite-cap products.

Base explicit finite-part quadratic response:

    heat = -0.2561986812429013,
    endpoint = -0.1933355216867529,
    sum = -0.4495342029296542.

Source, spacing, box, and time/k refinements give changes at most1.651e-5
relative, below the preregistered1e-3 threshold. The separate finite-metric
matrix-exponential control agrees within1.397e-9 relative. Four gates,
two focused tests, and full replay with six provenance inputs pass.
The identity-contact ledger cancels to1.12e-16: covariance transport
cancels the endpoint and the declared contact reference cancels the heat
term. This algebraic ledger alone is not a physical covariance calculation.

Report: `data/derived/holographic-bulk-nonuniform-source-contraction-v1/report.json`.
SHA256: 628e8f6181966f84f991463bb47f35e438a76f3e64701f7e63062fa56e45e3f0.

## Known covariance for this particular family

This time-only boundary metric is flat, not a generic curved boundary
geometry. Its exact flattening coordinate is

    Y_sigma(y)=integral_0^y exp(sigma F(s)) ds,
    Y_sigma=y+sigma v(y)+O(sigma^2),
    v(y)=.5 sqrt(pi/2) erf(y/(sqrt(2)*.5)).

The product-AdS pullback leaves z and the radial smear unchanged. In
this declared extension, the scalar covariance is C(Y(y)-Y(y')). Its
first variation, paired with a real profile f, is

    <f,delta C f>=-2<v f'+Ff,Cf>.

Equivalently the transported half-density variation is
[v partial_y+F/2,C]. This is not a choice of sqrt(-Delta_gamma) for an
arbitrary curved product extension. It is an actual known coordinate
family, with J and chi held fixed in the original coordinates.

The independent source-coordinate computation changes J by -v J' and
chi by -v chi'. After integration by parts in the source center, its
two-cap response is

    2 sum_b w_b [F(b)<f_b,Cf_b>+2v(b)<partial_b f_b,Cf_b>
                              -2<v chi' G_b,Cf_b>].

The filter term cannot be omitted because heat reaches its transition
even when the source centers lie on the plateau. This expression is
compared against the explicit preparation plus covariance response.

## Combined result and numerical limitation

Finest(source24,size1077,length14) quadratic response:

    preparation = -0.4495316485200518,
    covariance = +0.2646577587095790,
    combined = -0.1848738898104728,
    source-coordinate transport = -0.1848758593516217,
    delta W1 = +0.1307255811493199.

Relative balance residuals are4.815e-5,1.143e-5,1.066e-5 across the
three configurations; total-response refinements also pass1e-3. These
residuals are retained, not rounded to exact agreement. The covariance
implementation uses the FFT derivative of the filtered profile, whereas
the source-transport expression uses the analytic filter derivative.
The nonperiodic v also means this is a plane approximation, not an exact
fixed-circumference torus diffeomorphism. No certified tail or total error
bound is claimed. Two supplementary primitive/filter tests pass.

Report: `data/derived/holographic-bulk-lapse-pullback-contraction-v1/report.json`.
SHA256: 8527b2f0ed79f88f6c64e117f9b28136b71942d628bba75447e94a34edf6bf2c.
Two gates pass; seven provenance inputs are recorded.
Full replay matches all numerical values and seven input hashes, exit0.

Internal reviewer Fermat independently checked the tensor contraction,
flat-coordinate map, covariance commutator, contact cancellation, source
and mask transport, and the ket/bra factors. The review's exploratory
near-machine-zero balance is not substituted for the production residuals.
This is internal AI review, not external validation or a novelty result.
The reviewer subsequently reproduced the production residual using the
FFT derivative and confirmed that its earlier exact-looking agreement
used the analytic product rule. The discrepancy is therefore a retained
finite spectral product-rule effect, not a reason to replace the saved data.

## Scope and next gate

These computations establish the contracted source term and, for one
known flat family, its finite covariance completion. No additional local
UV or finite reference subtraction was introduced. They do not determine
the generic metric boundary forcing, normal-displacement response, chosen
interacting source scheme or state-selected graviton.

NEXT move to a genuinely curved boundary metric with covariance derived
from the declared regular AdS filling. Do not substitute the square root
of a curved boundary Laplacian without proving that extension. Keep the
radial contact, source heat, reference and normal-transport terms explicit.
Only after their combination is specified can the accepted TT inverse and
trace reduction be used for the actual boundary-forced gravitational solve.
The selected modular surface and missing matter entropy remain open.

A conditional route for the next gate is the primary separated-point
Weyl law at Delta=3/2. In two boundary dimensions it would imply
Cbar_sigma=exp(-sigma/2) C0 exp(-sigma/2) on half-densities, and thus
delta Cbar=-{sigma,C0}/2. Derive this from the extrapolated normal field
in the chosen regular filling before adoption. Its distributional local
terms and finite reference are not fixed by separated points. A boundary
Weyl bulk diffeomorphism also transports the radial coordinate, normal,
and finite exponential smear; the separated law does not determine those
finite-regulator variations. Fermat independently confirmed this conditional
route and its limits. No such curved-family calculation is yet completed.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_nonuniform_source_contraction.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_lapse_pullback_contraction.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_nonuniform_source_contraction.py'
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_lapse_pullback_contraction.py'
