# Full angular curvature matrix contract

Use the preceding even-quartic angular argument and its directional validation.
At r2,eta.5,mu1000,chi_h1,e.3,t_proper=.7,u12,60digits compute all561 symmetric
quotient Hessian entries at EACH x=0 and x=sqrt(3/5).1122 tasks,32 single-native-
thread workers,4MiB derived budget,100GiB free reserve. Keep predicted zeros.
No reuse of single-angle sparsity or other frozen-file changes.

Node matrices are derivatives of coordinate density divided bysin(theta).
Integrate as2*pi*[(8/9)M0+(10/9)M1]; store the full33x33 matrix and every node
entry. Coordinates and canonical reconstruction are z=S Q x and
H_x=Q^T S^T H_z S Q with the preceding unit conventions.

For each of the three previously fixed original52-slot directions, require
node contractions to match the independently differentiated saved nodes and
the integrated contraction to match the saved Gauss5 integral within1e-25
relative (reference floors1e-60). Global imaginary matrix norm<1e-30 relative.
Omitting the metric/EM block must change at least one integrated probe>1e-4.
These are directional tests, not independent entrywise proof of all561
angular functions. Mirrored symmetry is not a separate check.

Freeze input hashes and checkpoint every completed entry. Refuse overwrite
and preserve failures. No proper-time/radial grid, installations, downloads
or deletion. This yields an angularly integrated local coefficient matrix,
not a corrected radial evolution operator, background, constraints, physical
flux or discovery. The production NO-GO and broad goal remain unchanged.
