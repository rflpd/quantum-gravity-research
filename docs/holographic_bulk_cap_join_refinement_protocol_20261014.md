# Separate cutoff refinement of the nonuniform scalar response

Freeze the physical box, metric probe and boundary source definition from
cap_join_variation. Exploit the exact x-independence of the probe with an
orthonormal discrete sine transform. Verify the reduced sum reproduces
the frozen3D response before using it for larger grids. Do not discard
the source's off-diagonal x blocks without noting that the varied inverse
is exactly x-block-diagonal in this special geometry.

Configurations(nz,nx,ny,source order):
(3,5,79,24),(7,5,79,24),(15,5,79,24),(31,5,79,24),
(31,11,79,24),(31,23,79,24),(31,23,159,24),(63,23,159,24),
(31,23,159,48). Keep transition quadrature24 and ell=.16 unchanged.
Require coarse-anchor relative agreement<1e-10. Require separate last
radial, x and y response changes<1%; source24->48 change<1e-3.
These are finite-box empirical discretization gates, NOT a full physical
continuum or renormalization proof. Keep all failed gates and values.
No counterterm fitting or extrapolated entropy coefficient is permitted.
