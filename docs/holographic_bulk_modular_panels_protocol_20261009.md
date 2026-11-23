# Exact Support Panels for Modular Smearing

October 9, 2026. The frozen original modular-source report passes9/10
gates; source refinement at Y=0,u=6,12 exceeds1e-5. Preserve both failures.
This followup changes the quadrature partition using exact source geometry,
not the threshold, physical source, modular kernel or support definition.

At fixed Y and a=tan(pi/8), levels |z|=r obey
(1-r²)[(1+a²)coshY-(a²-1)cos tau]+2a(1+r²)sin tau=0.
Solve this trigonometric equation for r=exp(-.5-s), and reflect its roots
for the bra. Panels at s=0,.5,1,1.5,2 include the exact annulus boundaries
and fixed interior source levels. Add0,pi,2pi without dropping empty regions.
Require independently reconstructed |z| levels to agree within1e-12.

Keep the same Y=0,.3,.8 and u=0,.5,2,6,12. Use per-panel orders12,20,32.
Require20/32 differences <1e-5 and a separate partition comparison at
order32 with sparse levels0,1,2 to agree within1e-5. Check real/even
symmetry1e-10 and the exact-tail sum rule1e-9. Save differences from the
old global-panel values without rewriting them. No further order increase
in this followup; failure remains failed. Full replay is required.

This qualifies only finite sampled source smearing. No bulk tail estimate,
QES contour removal, interacting state map, physical entropy or full goal
completion follows. The original sign/Fourier/finite-matrix controls are
separate evidence; the new source quadrature does not turn them into a
continuum state equivalence.
