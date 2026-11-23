# Matched Nonzero Boundary Modes

Use the same ell=.16, epsilon=.005 exponential comparator, fixed scalar
source and mask, both reflected caps and identity subtraction. Retain
candidate curvature-reference alternative, not a physical scheme choice.
Evaluate modes (Q,0),(0,Q),(Q,Q), Q=2pi/10. Zero mode excluded.

Mixed representation uses continuous transverse momentum with shifted
heat factors exp[-a(k^2+(k-Qx)^2)], and periodic y. Covariance trace has
the extra +Qx*k*J multiplier after x-gradient contraction. Heat multipliers
at time t carry exp[-(2a-t)k^2-t(k-Qx)^2] times C, and a second factor
k^2+(k-Qx)^2. Independently tested against discrete shifted contractions.

For Fourier convention exp(-iQ.x), reflection symmetry makes trace real
and force imaginary. Source IBP yields

    Fx/i=Qx sum w cos(Qx bx)cos(Qy by)W_J
    Fy/i=sum w cos(Qx bx)[Qy cos(Qy by)W_J+sin(Qy by)W_J']
          +sqrt(2)sum w cos(Qx bx)int sin(Qy y)chi' G Ceff_Qx(chi G).

These already include both caps. The periodic mask boundary term is
absent for these y-vector Fourier probes at L10 and20 because sin(Qy y)
vanishes at the boundary. Covariance and source domain transport remain
declared assumptions, not derived bulk gravity data.

Use configurations(source,size,length,time,k): baseline(16,1537,10,16,96),
source(24,1537,10,16,96), spatial(16,769,10,16,96),
domain(16,3075,20,16,96), quadrature(16,1537,10,24,144).
Compare trace relative errors and force vector relative norm against
baseline, threshold1e-3. Denominators floor at1e-12 for declared zero
components; never divide by individual symmetry-zero force entries.
Check reference/tensor refinement separately in results, not via fitting.
Save failed outputs and thresholds unchanged. Three process workers,
BLAS/OMP threads1. No extrapolation or entropy-target fitting.

Reconstruct nonzero-mode tensors from trace and divergence only as a
conditional algebraic consequence. Trace/divergence recovery is NOT an
independent physical test. No full field, zero/infrared/gauge data,
regular bulk inverse, state match or full entropy result is claimed.
