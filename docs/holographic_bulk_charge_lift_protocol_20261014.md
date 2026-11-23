# Audit of the coupled-action charge inference

Do not infer metric-only Brown-York charge from a stationary-envelope
identity until its boundary lift and all faces are accounted for.

Test the exact quadratic action I0(q,b)=k*q^2/2+c*q*b+d*b^2/2 with
V(q,b)=v*q+r*b. At fixed physical boundary coordinate b the stationary
q1=-v/k induces metric-sector charge B1=-c*v/k. Reparameterize interior
variables by q=X+l*b. Require the envelope component R=I0,bX*X1 to
equal -(k*l+c)*v/k, not B1 alone. The total R+V_b remains invariant.
Choose l=-c/k as a negative control: R=0 while B1 can be nonzero.

Independently test the source-free homogeneous linear Einstein direction
q_tt=q_xx=B*z^2 in Lorentzian radial gauge on a finite radial annulus.
Require linearized Ric+2g=0, Qdensity=B/(8*pi*G) on both faces, and
their difference zero. This is not an admissible full vacuum-prepared
mode: its unbounded large-z relative metric is the point of the control.

Derive the radial/time support of a cutoff uniform-lapse vector
xi=chi(z)*v(y)*partial_y with v'=f supported in the cap gap. Retain
k_yy=2*chi*f/z^2 and k_zy=chi'*v/z^2. Radial cutoff does not remove
all temporal-end terms when v tends to different nonzero constants.
No numerical entropy target is involved and no state is selected here.
