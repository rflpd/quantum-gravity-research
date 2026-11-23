# Post-review radial derivative control

This separate postproduction check responds to internal review. The frozen
main report retains its original six gates. Its tangential Einstein entries
use q''=q'/z+S by construction; only the constraints use independent spatial
stencils. Here differentiate q values themselves at five radial positions.
Use fourth-order central first and second differences at h=.001,.0005,
both original production points, original fine source/radial quadrature.
Compare E_ij to canonical 8*pi*T_ij without using stored q' or q''.
Declare fine Frobenius relative error <1e-6 and decreasing error or both
errors <1e-8. Save all sampled q values and source targets, exclusive-create
report and full replay. No global, novelty or physical-state claim.
