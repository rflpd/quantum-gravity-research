# Relative finite-box DN variation with exact radial propagation

Keep the same box L=3,T=4,Z=2, ell=.16 and qxx=z^2 exp(-z^2)*bump(y/.6).
Use normalized continuous sine modes in x and y and exact harmonic radial
factors, with stable expm1 formulas. Evaluate the fixed-prescription
relative covariance variation -2*pi sum_caps integral J delta a[P f,P f].
Do not evaluate or claim a finite absolute DN trace for incompatible
corner tails. Retain ALL y-mode cross terms from the bump.

Configurations(mx,my,radial order,source order,projection order):
(16,32,64,32,128),(24,48,96,48,192),(32,48,96,48,192),
(24,64,96,48,192),(24,48,128,48,192),(24,48,96,64,192),
(24,48,96,48,256). Use bump quadrature192 throughout.
Require the independent x,y,radial,source,projection changes relative to
the second configuration<1e-3; the jointly coarse run is diagnostic only.
Check exact radial endpoints/ODE and compare one-mode matrix quadratic
form with independent direct z,y quadrature at relative tolerance1e-8.
These are empirical fixed-box convergence gates, not box removal, a
renormalization uniqueness theorem or a gravitational entropy result.
