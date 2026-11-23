# Radial contact on a deformed AdS cutoff: frozen protocol

Previous turn PROGRESS: actual physical nonuniform finite-part trace and
unfitted geometric/log UV terms. Now specify the normal regulator before
combining those terms. Use Euclidean inward normal distance t in the
flattened scalar domain, a normalized w_delta(t), fixed width under shape
variation, and the boundary prefactor of O_zeta frozen along each normal.
The same boundary half-density and reference zeta are retained.

At first shape order, H=div(n_out)=Delta h and q_t/q0=1-t*H. Proposed
contact after normal smearing is2*pi*a^2*(c_delta+H*m1), a^2=Z/zeta,
c_delta=int w_delta^2, m1=int t*w_delta^2. Subtracting only c_delta can
leave a finite H*m1 residue. Compare exponential and gamma2 smears:
w_delta=exp(-t/delta)/delta and t*exp(-t/delta)/delta^2, with
(c_delta,m1)=(1/(2delta),1/4),(1/(4delta),3/8). Their tails may be
truncated within a fixed normal tube; this changes small-delta asymptotics
beyond all powers. These are chosen regulator profiles, not physical states.

Independent exact geometry control: exterior Euclidean sphere of radius R,
l=0, H=-2/R. Its flattened Green function is min(t,s)/[(1+t/R)(1+s/R)].
The smeared covariance is C=I_contact-(1/R)*I_leg^2, with
I_contact=int w^2/(1+t/R)^2 and I_leg=int w/(1+t/R)^2.
For R=1,2 and delta=.04,.02,.01,.005,.0025,.00125,.000625 require:
- Exact-contact-subtracted and first-order-contact-subtracted answers
  approach -1/R with decreasing absolute error; finest relative error<.01.
- The curvature contact difference (I_contact-c_delta)/(H*m1) approaches1;
  finest relative error<.005.
- The wrong subtraction's limiting residue H*m1 is nonzero for both profiles.
  This is known analytically; no extrapolation coefficient fit.

Actual cap source, omega=cos(x), zeta=.04, ell=.16,.08,.04:
W=Tr(S*omega), Tdot=Tr(deltaS). Delta contact/(2*pi) is
c_delta*(Tdot-W)+m1*zeta*W. Calculate Tdot with both heat legs using
the existing divided-difference reduction but without D. Compute normal
profile integrals directly in real y with intervals split at filter edges.
Fine quadrature96 vs64, position513 vs257, source128/256 vs96/192:
each component [Tdot,W] relative refinement<1e-6,1e-5,1e-6 respectively.
For uniform omega, compare Tdot to -ell derivative of TrS using central
steps1e-4,5e-5; fine error<1e-5. Counterterm cancellation is algebraic,
not an independent Ward-identity gate. Save coefficients for both smears.

Save exclusive report, immediate hashes and full fresh replay; keep all
failed gates. This is first shape/source order at fixed tangential heat
cutoff and ordered radial removal, not arbitrary simultaneous limits,
nonlinear contact transport or a complete gravitational variational principle.
