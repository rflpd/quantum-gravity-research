# Noncoincident Trace Kernel for the Remaining Einstein Source

The trace amplitude alone does not give the tensor subtraction needed for
the TT remainder. This supplement supplies its noncoincident Hessian;
no full TT convolution or interior coincidence treatment is claimed.

Let u=cosh d(X,Y), v=sqrt(u^2-1), K=4pi G3=1/[(u+v)^2 v].
Writing primes for u derivatives,

    K'/K=-2/v-u/v^2 = q
    K''/K=q^2+2u/v^3+(u^2+1)/v^4.

For H3, Hess_ab u=u g_ab. Thus

    H_ab[K]=(Hess_ab-g_ab)K
           =K'' partial_a u partial_b u+(u K'-K)g_ab.

In coordinates(z,x,y), with source(s,bx,by) and rho^2=(x-bx)^2+(y-by)^2,

    partial_z u=(z^2-s^2-rho^2)/(2s z^2)
    partial_x u=(x-bx)/(zs), partial_y u=(y-by)/(zs).

Away from the source, Box K=3K, so H[K] is traceless and conserved.
At an observation outside the collar, psi_extra/G=-integral K F dvol,
and the Einstein response of this conformal term is

    E[2 psi_extra g]/G=-H[psi_extra]/G=integral H[K] F dvol.

Subtract that response divided by8pi G from the full stress when assembling
the TT remainder. A scalar-homogeneous trace solution outside the source
does not imply zero tensor Einstein response there. The independent
-pi G S part of the physical trace must still be included as well.

Implementation: scripts/holographic_bulk_trace_green_hessian.py.
Test: compare every component to direct coordinate finite differences
of the scalar Green function, including Christoffel terms; trace agrees
to roundoff. The test is noncoincident and uses a fixed regular observation.

The pointwise Hessian formula has NO distributional contact completion.
It must not be integrated through source coincidence as though it were
an ordinary absolutely integrable kernel. Current exterior-to-collar
observations avoid that issue. A complete metric/TT calculation still
needs the appropriate distributional and global-domain treatment.
