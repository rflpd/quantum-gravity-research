# Cap-source constrained radial metric protocol

Construct W(P,u)=integral_caps J(b) fhat_b(k) fhat_b(-l),
k=u+P/2,l=u-P/2, for actual Gaussian cap-filtered boundary legs.
The legs are defined at z=0, so their radial product is exp(-Q*z),
not exp(-Q*(z-wall)). Retain the full symmetric LL/LT/TT tensor.
Use actual source64x128 and transition Gauss128, refining independently
to source96x192 and transition80. Analytically integrate the plateau
Gaussian using complex normal CDF; integrate only the finite transition.

At P=(1,.7), u in the P-adapted frame (.3,.6),(.8,-.4),(1.1,.9),
ell=.16 and wall=.08, derive Pi from both canonical stress constraints.
Compare q(z)=z^2*C2+C0+R(z) to direct radial integration at z=.2,.6,1.4.
Require relative radial discrepancies <1e-8, wall value <1e-10 on the
coefficient norm, and C2_LT,C2_TT <1e-10 on that norm. Require cap-weight
refinements <1e-6. Check ell=0 equals the actual source Fourier transform.
Record u_T-reflection asymmetry; do not assume it integrates to zero.

This verifies a constrained finite-wall mode solver for the cap source,
not a full inverse Fourier transform, zero-mode prescription, outer-end
regularity, physical inverse, or the selected modular/QES contribution.
