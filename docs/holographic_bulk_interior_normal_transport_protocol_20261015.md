# Interior Normal-Operator Variation Protocol

Fixed g0 and compact radial support R=.4. Specify a candidate interior
extension by geodesic defining function r and boundary-anchored normal
coordinates X: |dr|_g^2=r^2, grad r.grad X=0, r/z->1, X->x.
O_e[g,phi](X)=sqrt(2pi) integral_0^R dr w_e,R(r) partial_r[r^-1/2 phi(r,X)].
The normalized C2 radial weight is the established compact collar weight.
This is an explicit extension, not proof of uniqueness among possible
finite composite/curvature counterterms agreeing on the AdS background.

With H_MN=z^2 h_MN and h0=0, linearized coordinate variations are

    delta r=z/2 integral_0^z Hzz(s)/s ds
    delta Xi=integral_0^z [Hzi(s)-(z^2-s^2)partial_i Hzz(s)/(4s)] ds.

At fixed scalar field delta psi=-delta r(psi_z+psi/(2z))-delta Xi psi_i.
The operator variation is sqrt(2pi) integral w partial_z delta psi.
Integrate by parts only after checking endpoint terms vanish. Our off-shell
test field and boundary-trivial gauge vector satisfy this explicitly.

Test geodesic displacement on pure gauge and general polynomial Hzz/Hzi;
test the fixed-field operator derivative by a finite pullback with exact
Jacobian/inverse map, and joint metric+scalar covariance. Probe widths
.08,.04,.02,.01, orders40/64 and metric steps1e-4/1e-5; require derivative
relative discrepancy<1e-6 and joint covariance absolute error<1e-11.
No actual-source Wick contraction, conserved metric vertex or gravity
solve is claimed by this operator-level geometry calculation.
