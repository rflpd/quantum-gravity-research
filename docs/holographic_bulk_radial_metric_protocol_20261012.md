# Actual-source local radial metric: protocol

Goal resumed October 12. Previous goal turn made verified progress: the
finite-wall boundary experiment passed and was saved before a requested
reboot pause. No old calculation is restarted here.

Construct a local, not globally selected, finite-wall metric on a boundary
patch separated from the actual source. Set AdS radius and G to one in
numerics. Use fixed induced metric and radial gauge:
g=z^-2[dz^2+(delta_ij+q_ij) dx_i dx_j], q(zeta)=0.
Derive the entire linearized Einstein operator directly from Christoffel
and Ricci variation. Check the proposed radial evolution and constraints,
not a transverse-traceless projection. Scalar stress is the frozen minimal
canonical stress tangent, including its trace and both reflected supports.

Let p=q'(zeta), I4(w)=integral J(b)/|w-b|^4 d2b. Choose the particular
p=Hess chi, chi=zeta^2 I4/(2*sqrt(2)). On the open source-free patch
Delta I4=16 I6, so this satisfies the wall trace and momentum constraints.
This is a choice of local data, not a proof of global uniqueness or of
physical boundary conditions. Integrate q''-q'/z=S with
S=16*pi*(delta tr_tangent T-T_tangent):
q=(z^2-zeta^2)p/(2*zeta)+integral_zeta^z (z^2-u^2)S(u)/(2*u) du.

Predeclared tests:
- Exact symbolic agreement of six independent Einstein components.
- Exact background Bianchi identities for a generic symmetric tensor.
- Symbolic Hessian/Poisson identities for the wall data and radial kernel.
- At wall .04, points (.08,.2,.03),(.2,-.15,.06), source quadrature
  64/128 versus 96/192, radial Gauss orders 16 versus 24, each separately
  differing by <1e-7 in combined q,q',q'' relative norm.
- Full Einstein residual using independent fourth-order spatial stencils
  at steps .001 and .0005; fine relative Frobenius error <1e-6 and reduced
  error or both errors <1e-8 (roundoff allowance).
- Omitting the initial p term must give residual >1e-3 at both points.
- Wall q vanishes and tr p matches actual stress to relative 1e-11.

Save exclusive-create report, hash immediate dependencies, fresh replay.
Do not change thresholds after production. Test source-support singularities,
global regularity, homogeneous freedom, quantum reference/metric variation
and physical state mapping separately before entropy use. This experiment
does not justify discarding growing coordinate components at the horizon.
