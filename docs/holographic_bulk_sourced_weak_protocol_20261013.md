# Sourced trace-free weak pairing protocol

G=1, finite wall zeta>0, Fourier P=(p,0). Use the declared canonical
minimal scalar heat source and radial tail R, with loop measure d2u/(2pi)^2.
Probe v=2a(s)diag(1,-1), a=s*exp(-beta*s), s=z-zeta. It is Dirichlet
at the wall and decays at infinity. Report gravity divided by sqrt(2)*pi;
source Fourier weight Jhat multiplies both sides. This normalization must
be derived from the independent action, not fitted to the scalar trace.

Check R'_LL-R'_TT by finite differences of the saved analytic tail at two
walls and several loop points. Integrate the metric-derivative action
radially with Gauss-Laguerre quadrature and compare to the scalar kernel.
Require relative error <1e-6 for finite differences and <1e-10 for radial
quadrature. Retain a missing-endpoint control, not just equality at heat>0.

For ell>0 use heat damping; for the independent canonical comparison use
ell=0 and radial lower limit s=epsilon. Compute the raw gravitational
radial pairing directly from its derivative-action kernel, the scalar
radial pairing from the existing independent scalar script, and the
gravitational Green endpoint separately. Subtract the common logarithm
3*p^2*log(1/cutoff)/(64*pi). Predict endpoint ->3*p^2/(64*pi),
heat-minus-raw-radial -> B_TF+3*p^2/(64*pi), and
heat-minus-endpoint-restored-radial -> B_TF, where
B_TF=(6*(log(2)+EulerGamma/2)-5)*p^2/(128*pi).

Before production, freeze (p,beta)=(0.5,1),(1,3),(2,5), cutoffs
1e-4,1e-5,1e-6,3e-7 and angular order96 (64 refinement).
Require endpoint and both finite-part predictions at finest cutoff to
absolute error/p^2 <1e-6, each Green identity error/p^2 <1e-8,
angular refinement/p^2 <1e-8, and heat/scalar agreement/p^2 <1e-8.
Last-step changes/p^2 <1e-6. No asymptotic coefficient is fitted.

Check actual preparation Fourier weights at (0.5,0),(1,0),(2,0) with
64x128 and96x192 source grids, relative agreement <1e-6. These weights
are an actual-source mode check, not a complete inverse transform or
proof of distributional convergence for every probe. Keep failed reports.
General trace/lapse/shift contacts, regulator-order interchange, physical
boundary-state selection, source-reference action and modular/QES remain
outside this trace-free test. Internal review is not external validation.
