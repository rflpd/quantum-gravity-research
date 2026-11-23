# Independent graph-solve refinement and symmetry follow-up

The frozen main report6/6 is retained. Review found its named resolution
gate checks analytic Fourier coefficients, and its symmetry gate checks
the analytic derivative. Neither certifies the nonlinear graph operator.
The coefficient difference is a Euclidean norm, not RMS as the original
protocol called it; this stricter normalization mismatch does not turn a
failure into a pass but must be stated.

Before this separate production: grids9,13,17; same graph, wall and probe.
At steps1e-3,5e-4 compute actual graph finite-difference derivative matrices
in Fourier space and project to the fixed band |kx|,|ky|<=2. Save actual
probe-action Fourier amplitudes for |kx|,|ky|<=3. Also evaluate the nonlinear
graph operator at epsilon=.1 in that projected band.

Gates: fine-step actual-action13/17 relative refinement<1e-8; projected
numerical derivative Hermiticity<1e-8; finite-epsilon projected operator
Hermiticity on grid17<1e-10; finite-epsilon projected matrix13/17 refinement
<1e-8. Include solver residuals. No claims of unprojected high-mode alias
control, arbitrary graph accuracy or actual-source quantum trace. Save
exclusive report and fresh replay with original report and script hashes.
