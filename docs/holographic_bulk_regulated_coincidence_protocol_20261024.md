# Prospective polarized regulated-source checks

Freeze before evaluating new output. Use the original capped heat source,
ell=.16, radial width.04 and compact radius.4, both original compact caps,
canonical minimal scalar and the declared fixed-g0 geodesic normal operator.
Use the continuous Fourier quadrature, not a periodic extension of fields.
The finite quadrature is a representation of the same source; no global
continuum amplitude/error certificate is inferred from point checks.

Evaluate at (z,x,y)=(.06,.1,.4),(.25,-.2,.5),(.6,.2,.35).
Use two independent settings: source order8/Fourier panel order6/tail24,
and source order12/Fourier panel order8/tail36. Keep momentum cutoffs and
panel structure from ContinuumPreparation, normal radial order36, and
cap-transition order64. Do not fit tolerances to amplitude refinement.

1. At split a=0 compare the new polarized bulk/preparation tensors and
   S with the existing unpolarized continuous implementation at the same
   quadrature. Require relative discrepancy <1e-10 on the combined tensor
   and S; keep bulk and preparation components separately in output.
2. For horizontal center splits a=.04,.02,.01,.005,.001, compute the
   polarized total tensor and scalar product. Construct the prospective
   a^2 coefficient independently from center derivatives, multiplying
   Fourier factors by -ik and -k^2 and differentiating the Gaussian
   centers while holding the cap mask fixed. Require the finest
   ||(T_a-T_0)/a^2-T_(2)||/||T_(2)|| <5e-4 and the same for S, using a
   1e-20 norm floor. Require the last two errors decrease. Preserve
   all coarser residuals and every source component.
3. Check symmetry under a -> -a at a=.02 to1e-12. Compare exact spatial
   heat/cap source factors with their continuous Fourier reconstruction,
   normalized by the heat peak, to1e-5. Record between-setting amplitude
   differences without calling them a certified continuum error or
   changing the above same-grid comparison requirements.
4. Use at most6independent workers, one numerical-library thread each.
   Save exclusive outputs in holographic-bulk-regulated-coincidence-v1,
   all input hashes and physical-scope flags. Preserve any failure and
   correct separately. Obtain an analytic review before using the global
   response/gauge conclusions. No tensor inverse or entropy production.
