# Actual Quantum Contraction With a Radial Regulator

## Result and evidence

The actual capped source has been contracted with a positive radially
regulated scalar covariance before removing its contact. In the controlled
uniform boundary-Weyl direction, the explicit source, scalar covariance,
and contact-reference variations combine consistently. This is not the
general nonuniform boundary-force tensor or a selected gravitational metric.

Fine responses after identity-contact subtraction, at ell=.16:

| Radial width | Response |
| --- | ---: |
| .08 | 5.305913404582647 |
| .04 | 6.856694112708532 |
| .02 | 8.035472774486834 |
| Analytic radial-limit integrand | 9.721126994984937 |

At width.02, the explicit source variation is96.71966931494663,
the physical covariance variation is-45.99522387249048, and the contact
reference variation is62.08832002021521. With the W1 sign and1/sqrt(2),
these give the displayed response. Dropping the covariance term produces
relative error4.04749, not a small correction.

Five gates pass: positive spectral representation, resolution, full-family
metric derivative, split recombination and covariance-omission control.
Maximum resolution change1.641e-10; maximum full-family finite-difference
discrepancy1.110e-8 relative; split residual<9e-15. These do not bound
all momentum-cutoff errors. The largest radial width is not close to the
radial limit, despite passing its own numerical consistency tests.

Report: `data/derived/holographic-bulk-radial-source-contraction-v1/report.json`.
SHA256: e2d8577d12e6afacdcceaa35c9d5f6c31a7de8cb830c361c160194ff798e4160.
Full replay matches all five provenance hashes and numerical values, exit0,
and three focused tests pass. The initial launch failed on JSON NumPy-bool
serialization before creating a report. Native gate booleans fixed
the output type; a serialization regression test was added. No physical
formula, threshold or successful report was changed.

The earlier independent FFT/interpolation Weyl result at ell=.16 was
9.721124076987051 (`holographic-bulk-cap-weyl-v1/report.json`). The new
radial-limit quadrature differs by about3.002e-7 relative. This is a
cross-method consistency observation, not a frozen gate or proof of
either method's total error. The old report is unchanged.

## Radial covariance and endpoint

Use w_e(s)=exp(-s/e)/e on s>0 in the Dirichlet scalar half-line.
For O=sqrt(2pi)partial_s psi, the spectrally defined covariance is

    C_e(k)=4 integral_0^infinity dp p^2/[(p^2+k^2)(1+e^2p^2)^2]
          =pi/[e(1+ek)^2] >0.
    contact=2pi integral w_e^2=pi/e.
    C_e,fp=-pi k(2+ek)/(1+ek)^2 -> -2pi k.

The covariance also follows by smearing the original delta plus direct and
image exponentials. Cosine-transform Parseval gives
0<=C[w;k]<=2pi||w||_2^2. Thus smooth smears vanishing near the endpoint
converge to the exponential smear in this quadratic form. There is no
additional endpoint-evaluation atom in the spectrally defined covariance;
adding one would break that continuity. This explicit regulator is not
silently being identified with every earlier compact-support radial smear.
Positivity belongs to the full covariance, not its contact-subtracted part.

## Uniform metric bookkeeping

For gamma=e^(2sigma)delta with radial coordinate and e fixed, the
half-density covariance is C_e(e^-sigma k); its scalar-coordinate kernel
has an additional e^-2sigma. Let T=Tr(S C_e) and heat=-ell partial_ell T
with C_e fixed. Then

    explicit_source=heat+2T,
    covariance_response=Tr S[-k C_e'-2C_e],
    total=heat+Tr S[-k C_e'],
    -k C_e'=2pi k/(1+ek)^3.

The endpoint2T cancels against the scalar-coordinate covariance transport,
not against the heat variation. The covariant identity-contact subtraction
r_contact=(pi/e)Tr S has derivative(pi/e)*heat_identity. It is not a
subtraction following the complete nonlocal covariance. Consequently

    delta W1_sub=-(heat_Cfp+Tr S[2pi k/(1+ek)^3])/sqrt(2).

The independently differenced full uniform family agrees with this split.
No additional local UV finite-part subtraction is applied in the report.
The bound |C_e,fp|<=2pi k and0<=-kC_e'<=2pi k justifies the radial limit
under the heat-smoothed trace assumptions, including differentiated heat
legs. It recovers sqrt(2)pi(V-F) in the older notation. This is an ordered
radial limit at fixed positive heat width, not a simultaneous regulator limit.

## Review and next physical step

Internal reviewer Bohr independently checked the radial contraction,
positive spectral derivation, absence of an extra endpoint atom, uniform
metric transport, contact subtraction and dominated-limit argument.
This is internal AI review, not external validation or novelty evidence.

The computation contracts the actual source in one exact uniform metric
family. It does not assemble arbitrary normal/embedding variations or
decide the physical finite reference scheme. NEXT use this same regulated
covariance for a nonuniform source-overlapping metric probe in the general
explicit tensor, keeping endpoint and heat terms separately. Then assemble
the normal/reference/counterterm partners before the Euclidean gravitational
boundary solve. Do not promote the uniform total derivative to an isolated
boundary stress or reuse it as a second canonical bulk insertion.

Reproduction:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_radial_source_contraction.py --verify
    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_radial_source_contraction.py'
