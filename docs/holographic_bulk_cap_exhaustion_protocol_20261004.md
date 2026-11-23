# Actual-Source Cap Spatial Exhaustion Protocol

October 4, 2026. Previous goal turn: PROGRESS, finite double-fold identity,
replay and548tests, plus the compact Rindler graph lemma. Goal unchanged.
The next step is the actual prepared cap, not a substitution of arbitrary
compact real-time probes for its source.

## Support and Analytic Question

The frozen source uses zc=exp(-s-.5+i phi),0<s<2, w=i(zc-1)/(zc+1),
J_cyl=exp(-s-1/s-1/(2-s))/(2pi), and its reflected bra. With
a=tan(pi/8), the original interval Rindler boundary map is
q=(a+w)/(a-w)=exp(Y+i tau), w=a tanh((Y+i tau)/2).

The image of |zc|<=exp(-.5) is a disk with center
`c=(a^2-1)/(a^2+1)-i[2a/(1+a^2)]coth(.5)` and radius
`R=[2a/(1+a^2)]csch(.5)`. Since |c|^2-R^2=1, source support obeys
`|Y|<=asinh(R)` and `arg(q) in arg(c)+[-atan(R),atan(R)]` on the ket
bank; reflect for the bra. Verify the disk/map/source weights, including
the Weyl factor `Omega_R=a/(coshY+cos tau)` and J_R=J_plane/Omega_R.
Sampling supports these analytic bounds but cannot prove them.

At fixed cap width eta=.35 and fixed compact interior Lorentz observation,
establish or refute spatial exhaustion of the actual cap boundary terms.
The radial face should reproduce H[F] if the actual source support lies
inside this cap. Horizon and transverse faces need bounds, not omission.
Retain the exact complex-time join J_eta. An independent analytic sidecar
must specify admissible cutoff order, sheet and corner requirements.

## Numerical Checks

First use observation(T,r,Y)=(.6,2.4,.35), outside the earlier pre-boundary
time domain. Evaluate complete corrected TT components and actual source
gradients at t_cap=-i tau. No canonical32piG, source minus or unit-primary
factor is included. Use extended-precision geometry and contraction;
cross-check against arbitrary precision before interpreting small tails.

Test outer r=4,8,16,32, horizon r=1+delta with delta=.04,.01,.0025,
and transverse Y=+/-L with L=2,3,4. Keep cap tau [.35,2pi-.35].
Use initial source64 and quadrature48, then independently source128/256
and quadrature72/96 as needed. Cap-time panels include pi and source-support
endpoints; transverse/radial integrals use smooth coordinate panels.
Require1e-4 relative tensor quadrature refinement,1e-7 trace diagnostic
and1e-10 separated complete-tensor local comparison. Cutoff differences
from the target are NOT integration errors. Do not fit an extrapolation.

Preserve coarse failures. Check outer radial flux against the independently
differentiated actual-source H[F] target; display each other spatial face
and the exact join separately if evaluated. Numerical trends do not prove
joint endpoint uniformity. No fullcap/fold, surface, orderG or novelty claim
without the corresponding analytic and same-order ledger requirements.

## Initial Runs and Retained Failures

The first exploratory radius8/order24/source64 result differed from the
target by .13153 with a small trace residual. Production48/source128
gives target differences .27312,.13153,.07411,.03782 at radii4,8,16,32.
These are cutoff trends only. At radius32, changing source128 to256
and/or quadrature48 to72 shows that the coarse rules do NOT qualify
the1e-4 refinement gate. Keep them; add source512 and quadrature96,
varying each independently. Do not fit the limiting target or relax gates.

The first arbitrary-precision tensor control aborted because a scalar
mpmath object was passed to a helper expecting a batch array. Wrapping
the exact same geometry in a length-one batch fixes that representation
issue, without changing the frozen helper or kernel. The initial aborted
control yields no scientific evidence. Subsequent full flux checks use
50-digit independently differentiated geometry, scalar generating function
and the actual finite-quadrature source gradient.

The source support bounds evaluate to |Y|<=1.11270981588 and
tau in[1.06797495239,2.93938718443] for the bra, with the reflected ket
in[3.34379812274,5.21521035479]. The analytic disk construction proves
the bound; point sampling and conformal-derivative checks are separate
controls. Thus the chosen .35 cap gap excludes no source support.

## Factored Source-Gradient Optimization

The frozen source helper is unchanged. In this new module its identical
gradient is evaluated using d^3 sqrt(d), retaining the same principal
square root, instead of repeated complex powers2.5/3.5. Integer powers
do not alter that branch. Compare both implementations across both cap
banks and radii before using the faster version. A local256-point,
source256 benchmark at radius32,tau2.2 found relative gradient difference
4.30e-19 and about2.07x speedup (.198s versus.096s). This is a local
benchmark, not a promised end-to-end speedup. Already running older
exploratory integrations were allowed to finish; they were not restarted
on an observation timeout.
