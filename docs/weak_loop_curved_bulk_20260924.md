# Curved bulk-action versus covariant-current check

Date: 2026-09-24. Previous turn: progress on curved boundary representation
and volume checks, but shared curvature terms were not independently tested.
This batch compares the current with bulk Euler variations obtained from
the scalar action, including its explicit curvature invariants.

## Defined background and variations

Use Euclidean coordinates (t,x,y,z), with fields depending only on x:

    g00=2+x+x^2/3, g11=1+x^2/7, g22=3-x/4+x^2/5, g33=1
    A_y=x+x^3/9; other A components zero
    delta_h g00=u(x)=1+x^2/3+x^3/7
    delta_a A_y=v(x)=2-x+x^3/5.

The one-coordinate restriction allows an independent ordinary-derivative
Euler calculation while retaining nonzero curvature, field gradients,
connection and volume variation. It is not a black-hole solution. Coordinates,
coefficients and field amplitudes are algebraic test inputs, not a heavy-mass
EFT validity prescription or fitted physical parameters.

The scalar action density is the reduced weak-loop bracket

    L=sqrt(g)[-R F^2/72+RicciFF/180+RiemannFF/36-(nabla F)^2/30].

`scripts/weak_loop_curved_bulk.py:density` contracts these invariants directly.
It does not use the Z, K, Theta, or SI/reduced boundary-map helpers. Both
sides still share the coordinate geometry implementation; this is not an
independently implemented geometry engine or external review.

## Bulk and boundary routes

Treat q=(g00,g11,g22,A_y) and their derivative jets as independent arguments
of L(q,q',q''). Holding the other fields fixed, differentiate the scalar
density to obtain the nine mixed coefficients

    C_ij(x)=partial^2 L / [partial(g00^(i)) partial(A_y^(j))], i,j=0,1,2
    B(u,v)=sum_ij C_ij u^(i) v^(j).

Apply the Euler adjoints separately, without taking any derivatives of the
implemented covariant current:

    photon_pairing = v sum_j (-d/dx)^j [sum_i C_ij u^(i)]
    metric_pairing = u sum_i (-d/dx)^i [sum_j C_ij v^(j)].

The other route varies the full covariant potential density on the same
coordinate primitives, including its frame, connection and volume:

    omega^x = delta_a Theta_density^x(h)-delta_h Theta_density^x(a)
    d_x omega^x = photon_pairing-metric_pairing.

All transverse derivatives vanish for this background and these perturbations,
so the full coordinate divergence is d_x omega^x. Off-shell Euler terms are
retained; the nonzero divergence is expected, not a conservation failure.
Analytic polynomial profiles provide consistent higher jets for all nested
derivatives. mpmath differentiation raises working precision internally; it
is not the earlier fixed-step difference of two local current evaluations.

## Verification

Initial encoded contract: x=0.4,45 digits, residual below1e-30, nonzero
divergence and a volume-omission failure above1e-8. The initial check passed.
A subsequent55-digit audit reproduced the reported values. An additional
post-pilot control removes Theta_R while retaining the scalar action; it
must also fail above1e-8. That control is not a preregistered discovery test.

At55 digits, rounded to30 significant figures:

    omega^x = -0.0441640335402964820837901129316
    d_x omega^x = -0.0122832300061596365014052075731
    photon_pairing = 0.0135811327420996738158584726003
    metric_pairing = 0.0258643627482593103172636801734
    residual = 0 at the working precision
    volume-omission residual = -0.0107943214012065107077497752558
    curvature-boundary-omission residual = 0.0389400896363074943714791825288.

R=-0.2340066982147433996048983 and max|nabla F|=0.1552546616998585992651933
in the evaluator's orthonormal frame. Thus this is not a secretly flat or
covariantly constant-field test. Zero numerical residual is not a symbolic
proof or an error bound for arbitrary geometries.

Focused test: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_weak_loop_curved_bulk -v`.
All14 combined focused test methods passed in14.087seconds. Full repository
suite not run.

## Decision

The weak-loop mixed current now passes a curved off-shell bulk-action
comparison in this nontrivial restricted sector. This closes the specific
shared-curvature blind spot of the preceding representation test, not every
four-dimensional perturbation, Lorentzian continuation or physical channel.
It does not establish a black-hole flux, stable dynamics or new physics.

Use this completed calibration to move to the actual retained all-field
kernel: extract its field-dependent P,Q and curvature coefficient, with the
weak results as limits. Do not substitute a growing set of weak-action toy
checks for that work. The corrected background, complete mode Hessian,
constraints, order reduction, EFT remainder and qualified observable still
gate any production reopening. Production remains NO-GO.
No source downloads, installations or ongoing research jobs. Scientific
source ledger unchanged at4,375,978,153bytes; full objective remains active.
