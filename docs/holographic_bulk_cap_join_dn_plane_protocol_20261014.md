# Coupled Full-Plane Fourier Pilot

Use x momentum k>=0, time momenta q,q' over (-Q,Q), radial decay
exp(-sqrt(k^2+q^2)z), and the existing physical source/probe.
For h_b(q)=integral chi_minus(y)G_ell(y-by)exp(-iqy)dy,
W(q,q')=2 Re sum_b sw_b h_b(q)conj(h_b(q')). This includes the
reflected bra cap because the datum is real. It does not diagonalize q.

Let A(q,q')=integral eta(y)cos((q-q')y)dy; eta is real and even.
The form matrix is A times
[(E E'+q q'-k^2)*integral z^2 exp(-z^2)exp(-(E+E')z)/2 dz
 - integral (1-z^2)exp(-z^2)exp(-(E+E')z)/2 dz].
Contract W with dq dq'/(2*pi)^2 and integrate -2 dk exp(-ell^2 k^2).

Base(q half-order,Q,korder,radial,source,projection)=(128,48,96,192,64,768).
Use paired Gauss nodes on(-Q,0),(0,Q). Independently raise half-order160,
korder128, radial256, source80, projection1024; also Q64 with half-order192.
The latter changes cutoff AND resolution and is not a tail measurement.
Use K48,R10 and bottom integration from-8 to-GAP/2, split at-GAP.
Require numerical relative changes<0.001. No claim of accepted full-plane
response until new q-tail, low-energy and source-window controls exist.
Retain failures. Existing k and radial analytic tails do not bound q tails.

Check the coupled form against direct z,y field integration for arbitrary
complex coefficients and mixed-sign q, with no source averaging. This
tests the q*q' gradient sign. Source and Fourier measures are separate.
