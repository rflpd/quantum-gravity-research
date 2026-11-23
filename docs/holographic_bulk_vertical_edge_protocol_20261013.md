# Particular vertical-contour edge protocol

Target the negative vertical contour on the affine right horizon m=0,
not the complete spacelike slice or physical mixed propagator. For
F=(A-p)^-3, A=2cosh(Y-Yb), h_pp=-C*d_p^2F, C=3/sqrt(2),
q=rho exp(i theta), b=exp(i tau), W=qb/(qb-1)^2, define the scalar
contour -integral dtheta W F(p/q). For rho<1 and p>0 away from A*rho,
its residue is f(p)*1_(p<A*rho), f=-6pi*b*p/(A-bp)^4.

Declare the tensor extension as -C times the distributional second p
derivative of that scalar locally integrable function on the OPEN right
wedge. Include its moving-edge delta and delta-prime, but do not extend
by zero across p=0 before differentiating. Smearing against a smooth
right-half-line probe phi gives

    C*f'(0)*phi(0)-C*integral_0^(A*rho) f(p)*phi''(p)dp.

Predict limit -6pi*C*b/A^4 times the right-endpoint delta. This equals
the known horizon functional -2pi*integral h_pp for the source phase b.
This is a declared extension test, not proof it is selected by the full
physical Wightman/i0 prescription or by a folded graviton inverse.

Before production: direct theta quadrature 512 vs256 at rho=.1,.03,
p/(A*rho)=.4,1.8, tau=.7,2.,5.2 and A=2.4; compare both scalar and
ordinary tensor contour to residues, relative to max(1,|value|), <1e-8.
Symbolically verify residue and derivative formulas.
Actual-source tests use the existing reflected compact preparation,
Y=0,.5,1., phi=exp(-alpha*p), alpha=.7,1.3; rho=.1,.05,.025,.0125.
Source grids96x192 vs64x128 and radial24 vs16; relative errors<1e-8.
Independent smooth-integral-plus-edge and twice-integrated scalar routes
must agree to1e-9 relative. Finest full limit error<.01 with at least a
factor2 decrease per rho halving, except below1e-12. Omitting edge terms
must leave >.5 relative error at finest. Require nonzero source target
|target|>1e-8 so symmetry cannot make the control vacuous.

No claim of finite modular Witten diagram, QES charge, interacting state
equivalence, or entropy follows. Test actual-source weights, not the old
compact Lorentzian bump. Preserve reports and failed gates; replay and
hash all immediate computational inputs. A prescription review must
precede any claim about the paper's physical contour distribution.
