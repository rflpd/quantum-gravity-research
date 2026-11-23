# Nominal ORCA Spectrum Convergence Protocol

Recorded while v2 grids are computing, before inspecting spectrum outputs.
Compare (100pathpoints,4energy nodes), (100,8), (200,8) at fixed physical
parameters. This separates one energy-order step from one path-resolution
step. Gauss-Legendre average is uniform in true energy; the exact published
averaging measure remains to be qualified. Flux remains at the bin centre.

Fixed normal-ordering parameters: theta12=33.44deg, theta13=8.57deg,
theta23=45.57299599919429deg, deltaCP=197deg, dm21=7.42e-5eV^2,
dm31=2.18e-3eV^2. Last two atmospheric choices are a declared diagnostic
point, not a new fit. Nominal nuisance values only. Three active flavors,
separate neutrinos/antineutrinos, reference library PREM/depth2km/Ye0.5.
No added atmospheric segment; no claim identical to original fit geometry.

Record class totals and three comparisons over the430selected bins:
maximum absolute bin difference, L1difference/total, and sum(delta^2/prediction).
The final quantity measures numerical changes in approximate Poisson units,
NOT a likelihood statistic against data and NOT a confidence level.

Provisional numerical gate: both refinements must have fractionalL1<1e-3,
maximum bin difference<0.1event, and Poisson-scaled squared difference<0.01.
Passing one adjacent comparison does not prove asymptotic convergence. If
either fails, retain outputs, refine the corresponding axis and/or use layer
boundaries, and do not characterize numerical residuals as newphysics.
No nuisance fit, look-elsewhere scan, discovery significance or decoherence
constraint in this batch. v1failed on driver syntax before computation;
failed driver/log preserved, v2corrects div syntax only.
