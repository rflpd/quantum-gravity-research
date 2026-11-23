# Actual-source decaying metric protocol

Freeze before production. Same minimal scalar, actual compact preparation
with both reflected supports, positive-action source tangent, G=1.
Use finite wall=.04 and heat width=.08. Heat each scalar leg by a normalized
two-dimensional Gaussian of variance ell^2. Evaluate the interior kernel
and its three derivatives by product Gauss-Hermite expectation before
forming the canonical quadratic stress and integrating the source.

For S=16pi*(I tr_tangent T-T_tangent), evaluate directly in position space

    R(z,x)=1/2 integral_z^infinity (t-z^2/t) S(t,x)dt
          =z^2/2 integral_0^1 (v^-3-v^-1) S(z/v,x)dv.

This has the decaying rather than initial-value radial prescription. The
asymptotic prediction for x=z*w is

    z^3 R(z,z*w)/Jtotal -> Q(w),
    Q(w)=1/2 integral_0^1 (v^2-v^4) S_unit(1,v*w)dv,

where S_unit is the unsmoothed zero-wall single-source shape. At w=0,
Q=2sqrt(2)*I/5 exactly. The asymptotic prediction is not fitted to data.

Test z=16,32,64 and w=(0,0),(.5,0),(0,.5),(1,0). Fine source96x192,
radial24 and heat6x6; separate refinements source64x128, radial16,
heat4x4. Twelve independent rows run with12 process workers and one BLAS
thread each. Each row uses the same realspace source rather than four
Fourier samples. Extra control z=32,w=(.5,0),wall=.08,ell=.16.

Frozen gates: maximum relative source, radial, heat refinement each <1e-7;
all ray errors decrease with z; finest ray relative error <.05; changed
regulator control relative error <.05; exact-axis leading value within1e-12.
Symbolic tests check radial evolution from the tail integral, constraint
propagation with decaying residuals, and point-source axis normalization;
numerical tests check Gaussian normalization and the zero-width interior
kernel. Save all matrices, refinements, source mass, gates and provenance.

The numerical ray tests do not establish all global ends, an H1 theorem,
uniform regulator removal, metric uniqueness, the complete source boundary
action, modular/QES terms or entropy. Those require separate arguments.
