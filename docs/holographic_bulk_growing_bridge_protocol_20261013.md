# Full radial-metric growing-piece bridge

Retain the finite-heat fixed-wall solution q=z^2 C2+C0+R with q(w)=0.
For trace probe v=2aI with a0!=0, its radial derivative Hessian gives
Gfull-Graw=a0 trC2/(8pi), or trC2/(8sqrt2 pi^2) in normalized units.
From independently specified wall trace and remainder derivative:
tau=2CE(1-wQ/2+w^2D), R'(w)=CE(-4rtw/Q+2),
trC2=(tau-R')/(2w)=CE[wD-(r-t)^2/(2Q)], C=16pi^2/sqrt2.

Compute this loop contribution directly by polar quadrature, not from
the target difference. Compare I_product-Ggrow to H+C-wB from the old
physical graph calculation, for ell=.08,.16,.3,p=.5,1,2,w=.04.
Use exact product formula plus volume, independent old graph integrals,
and new growing integral. Absolute mismatch<1e-8; angular96/144
growing refinement<1e-8. Symbolic trace/normalization identity must hold.

At w=0, remove the independently known growing divergence
-p^2/(32sqrt(pi)ell), p=1, ell=.1,.05,.025,.0125. Require renormalized
growing limit within1% of3/256 and finest error smaller than first.
This tests the cancellation of the earlier nonlocal raw-remainder gap.
No physical gauge or homogeneous-state selection follows. Internal review
must check the full radial action Hessian's lower-boundary terms before
interpreting the result. Save exclusive report, hashes, replay and tests.
