# Preparation-slice fidelity of the heat regulator

Previous turn: verified reference-support progress. This batch tests a new
possible obstruction in the actual heat prescription, not the earlier
normalization examples. Original preparation is a ket cap and its reflected
bra, with source gap d=tanh(.25). Whole-plane heat smoothing has tails across
y=0. A=H J H can therefore have nonzero ket/bra cross blocks even for gapped J.

In a positive-energy one-mode test with vacuum transition matrix element one,
define f_-(b)=integral_(u<0) H_ell(b-u) exp(Eu) du and f_+(b) its reflected
positive-half counterpart. Their product is positive at every finite ell.
The cross term in +lambda Q gives orthogonal one-particle density tangent
-sqrt(2) integral J f_- f_+. It cannot be canceled by vacuum normalization
or the same-cap terms. This violates the tangent condition for a pure
prepared-state family; at positive lambda it also fails positivity in this
one-mode diagnostic. Do not claim a completed continuum OS proof from a mode.

Before production fix E=.5,1,2 and ell=.16,.08,.04. Use actual reflected
source grids96/192 and128/256. Compute positive cross integrals in logarithmic
form. Require log-relative quadrature difference<1e-6 and finite negative
projected coefficients. Smallness is not exact preparation fidelity.

Test the smallest support-preserving alternative: chi_-(u)=1 for u<=-d,
0 for u>=-d/2, smooth exp-bump transition between, chi_+=reflection. Use
A_cap=sum_sigma chi_sigma H J_sigma H chi_sigma, where J_sigma contains
only that cap's source. Cross blocks vanish exactly and the original gap
is replaced by a strict d/2 gap. This is a new regulator, not a patch to the
old frozen heat report; its stress and metric variations must be recomputed.

Compute ket two-particle coefficient in the same one-mode channel:
integral J_ket (integral chi_- H exp(Eu) du)^2. Transition quadrature64/96
and source96/192 vs128/256 must each refine to relative1e-7. At ell=.04 the
coefficient must agree with its unsmoothed value integral J_ket exp(2Eb)
within1%, and improve over ell=.08. This is a sampled channel control, not
a uniform interacting state, stress or modular-contour convergence proof.

Unit tests independently integrate half-line Gaussian legs, check reflection,
strict cap supports and projected oscillator tangent sign. Exclusive-create
report, full fresh replay, preserve failures and review limitations.
