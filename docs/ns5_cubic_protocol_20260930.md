# NS5 Cubic Response and Canonical Boundary Protocol

Frozen before execution, September 30, 2026. Compute the first nonlinear
tensor response through constraint-induced geometry, using the complete
four-real-profile input basis from the symplectic batch. Also derive the
nonlinear input symplectic form: canonical at zero amplitude is not enough
to interpret a third derivative. No quantum state or correlator is assumed.

## Derivation

Use derivative convention F_i=partial_i q, X_ij=partial_i partial_j X,
Y_ij=partial_i partial_j Y and T_ijk=partial_i partial_j partial_k q at zero.
Derive the hierarchy from the full polynomial field equations, checking all
factors including repeated indices. X,Y start at second order; q is odd.
Compute all 10 symmetric geometry pairs and 20 symmetric tensor triples.
Boundary focusing requires z_ij''=-P_i' P_j', z_ij(0)=z_ij'(0)=0,
X_ij=X0*z_ij, Y_ij=z_ij/2, with z=log X. Raw T has zero initial data.

Pull back the full current to each affine initial leg, where Y=z/2 and
q=c_i P_i. Derive its quadratic correction K(c) to the unit two-form.
Each leg is independent and two dimensional in this selected input family.
Test the radial coordinate convention c=d*(1-K(d)/4), which must remove
the quadratic correction. This convention is not unique or a state choice.
Retain C as the overall action coefficient; all forms below are divided by C.

## Frozen Computation

Use N128,256,512 on the prior half-unit diamond; exact vacuum and prior
normalized profiles. Integrate geometry boundary variations with DOP853,
rtol1e-12, atol1e-14, maxstep0.005. Solve the forced linear cubic equations
with midpoint diamond integration. Store endpoints and compact diagnostics.
Use 64 and128 Gauss nodes on each of [0,.1],[.1,.4],[.4,.5] for the boundary
form, with analytic profile derivatives and dense boundary ODE output.

Challenge four fixed directions: (1,0,0,0), (1,0,1,0), (1,0,-1,0),
(1,.5,1,-.5). Full nonlinear raw-coordinate evolution uses amplitudes
h=.02,.01,.005 at all three grids. At N256 and512 also evolve the corrected
canonical inputs c(h*d). Extract the directional third derivative as
8*[q(h*d)-2q(h*d/2)]/h^3, which cancels the linear response. The corrected
target includes 6*F dot the cubic coordinate correction. Include a global
q parity control at N128. Up to32 processes, one BLAS/OpenMP thread each;
no full-grid archives, no old-script/report modifications, no grid beyond512.

## Acceptance and Scope

All symbolic hierarchy, boundary-current and radial-coordinate residuals
must vanish. Gauss64/128 quadratic-form coefficients agree within1e-7.
Canonical input form error at h=.005 is below1e-5 and smaller than at h=.02.
Each N512 cubic coefficient agrees with N256 within max(1e-5,.01*abs(value)).
Fine full nonlinear extractions at h=.01 agree with their raw/corrected
hierarchies within max(1e-5,.01*abs(target)). Amplitude halving should not
increase discrepancy beyond a1e-5 allowance for the common grid error.
Parity error below1e-11; all nonlinear X positive. Retain failed evidence
without relaxing thresholds; revise only for a documented implementation
defect, with the failed report preserved.

Read and archive 2211.09140v2, especially its definition of fully retarded
correlators and source/state prescription. That AdS scalar model is not our
NS5 tensor model. It supplies a boundary on interpretation, not numerical
input. Initial-data derivatives are not automatically action-source
derivatives or quantum four-point functions. Full boundary/gauge treatment,
state, physical normalization and string derivative control remain open.
