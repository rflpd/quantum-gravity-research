# Spherical electric curvature Hessian pilot

Date: 2026-09-24. Previous batch: progress, physical slot/unit inventory.
Frozen contract: `allfield_electric_pilot_contract_20260924.md`.
All predeclared checks pass. This is one local real Euclidean Hessian entry
in the spherical-mode representation, not a black-hole flux or discovery.

## Calculation and independent route

Use r=2,theta=1,eta=.5,mu1000,chi_h1,e=.3 and the existing Euclidean spherical
primitive. Vary canonical p0,r=a/(e/mu^2), then apply the kernel conversion
to every gauge jet. Thus a is a kernel-normalized coordinate, not an
unrescaled canonical mode amplitude. G,s and all other perturbation slots
are fixed tozero. The full F,D,H vary consistently; curvature is fixed.
At a=0 the orthonormal background F23=.25 is recovered.

Evaluate the full retained curvature/gradient kernel at proper time t=.7,
including sqrt(g), with60digit arithmetic. The spectral/projector route
differentiates twice directly at a=0 using its zero-block series. The other
route uses full matrix exponentials/inverses at nonzero a only. Define

    S(h)=K(h)+K(-h),
    [S(2h)-S(h)]/(3*h^2)=K''(0)+(5/12)*h^2*K''''(0)+O(h^4).

Use h=.001,.0005 and u quadrature12/20. No inverse-matrix evaluation at
singular F is made. This supplies numerical evidence for the same limiting
second derivative along this direction, not a general theorem or a complete
zero-frequency matrix implementation. Both routes share geometry and the
retained action conventions, but not the matrix-function evaluation.

## Weak-field reference and results

The reference is the raw SI weak-field bracket in
[Bastianelli et al.,0812.4849v1, section5](https://arxiv.org/html/0812.4849v1),
as recorded in `weak_loop_boundary_20260924.md`:

    C=-RF^2/72+RicFF/180+RiemFF/36-D^2/180+F box F/36.

Because the metric is fixed and C is quadratic in gauge tensors, its second
variation is2*t^3*sqrt(g)*C(delta F,delta D,delta H;R). This invariant oracle
does not call the full matrix or spectral kernel. Its value is

    H_weak = -9.79918390841331019967300331770e-9.

Repeat the kernel computation with ALL gauge jets scaled bylambda=.001 and
divide the result bylambda^2. Curvature and eta are deliberately held fixed
in this weak-limit control: it is an off-shell coefficient check, not a new
self-consistent RN family or a parameter scan of the physical model.

| Quantity | lambda=1 | lambda=.001, divided bylambda^2 |
| --- | --- | --- |
| Projected Hessian | -9.80757006319511708e-9 | -9.79918391691976775e-9 |
| Relative matrix/direct difference | 2.3618940e-11 | 2.5338616e-17 |
| Relative h change | 7.0856820e-11 | 7.6015848e-17 |
| Relative matrix u change | 7.95e-42 | 4.46e-40 |
| Relative projected u change | 7.95e-42 | 0 |
| Relative departure from weak bracket | 8.5580135e-4 | 8.6807816e-10 |
| Relative change on dropping D,H terms | 1.0043784 | 1.0042698 |

Relative errors use max(abs(H_projected/lambda^2),abs(H_weak),1e-60), NOT1.
The kernel coefficients are tiny, so absolute-only acceptance could have
hidden an incorrect answer. All frozen thresholds pass. Imaginary arithmetic
residuals arezero; that is not evidence about Lorentzian pair production.
The finite-field departure from the weak bracket is predicted by the known
retained all-field action, not an anomaly or a measured quantum-gravity signal.

## Verification and retained limits

12 independent tasks used12 workers and finished in8.376seconds. No extra
tasks were created merely to occupy32 processors. Receipt:
`data/derived/allfield-electric-pilot-v1/checks.json`,12,160bytes. It freezes
source/input hashes and retains the four nonzero-point samples for every
matrix stencil. Full task coverage, sample reconstruction, hashes and final
decision replay pass. Eight focused tests including the preceding mode
inventory pass in0.320seconds; no full repository suite was run.

The equal p0,r=p1,t test confirms delta F=0 at the point but delta D!=0.
It must NOT be used as a complete pure-gauge or Noether-null control. The
missing gauge-potential derivative slots must be restored for such a test.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_electric_pilot tests.test_allfield_mode_inventory -v

Not done: angular/proper-time integration, metric-electric mixed Hessian,
six-field constraints, corrected background, Wick/Fourier continuation,
order reduction, physical action normalization, conserved flux, EFT remainder
or novel observable. The result is in the normalized a coordinate, not the
canonical charge coordinate; corresponding Hessian entries require the
appropriate squared conversion factor before combination with other actions.

Next close the six-field Euclidean primitive/gauge-jet representation needed
by the physical projection, then target the coupled entries and identities.
Do not expand this one-entry numerical grid or launch production scattering.
Existing source/model restrictions and production NO-GO persist. No source
downloads, installs, deletion or ongoing jobs; the ultimate goal remains open.
