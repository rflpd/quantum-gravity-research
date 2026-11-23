# Trace and general tensor endpoint ledger

All responses are divided by sqrt(2)*pi, with G=1 and loop measure
d2u/(2pi)^2. Keep wall w>0 FIXED while removing the heat or radial
regulator. Put s=z-w, Q=r+t, r=|u+P/2|, t=|u-P/2|, d=k.l.
The letter t here denotes a momentum norm, not the radial coordinate.

## Trace action and separate endpoints

For v=2a(s)I, a=s exp(-beta*s), the decaying radial tail is

    tr R=C E exp(-Qs)[4rt*z/Q^2+4rt/Q^3-2/Q], C=16pi^2/sqrt(2),
    tr R'=C E exp(-Qs)[-4rt*z/Q+2].

The trace action has the sign G=-integral a' trR'/(16pi*z). Thus

    Gbar=integral_loop E integral exp(-Qs)*a'*(2rt/Q-1/z)ds,
    DN=integral_loop E integral exp(-Qs)*(2rt*a-a'/z)ds.

At finite heat width and lower radial endpoint zero they agree. Without
heat, integrate over s>=epsilon. If B is the canonical stress pairing,

    B=integral_loop integral a exp(-Qs)[2rt-Q/z-1/z^2]ds,
    DN_radial=B+Hs, Gbar_raw=B-Hg,
    Htr=DN_radial-Gbar_raw=Hg+Hs,
    Htr=epsilon integral_loop (2rt/Q)exp[-(Q+beta)epsilon],
    Hs=epsilon/(w+epsilon) integral_loop exp[-(Q+beta)epsilon].

The separate zero-momentum endpoints are

    Htr(0)=exp(-beta*epsilon)/(8pi*epsilon^2),
    Hs(0)=exp(-beta*epsilon)/(8pi*epsilon*(w+epsilon)).

Their divergences must not be silently removed by comparing only p>0.
For the nonuniform differences, angular averaging at large u gives

    <(2rt/Q)exp[-epsilon*(Q-2u)]>
       =u-p^2/(16u)-epsilon*p^2/8+remainder,
    Htr(p)-Htr(0) -> -p^2/(32pi),
    Hs(p)-Hs(0) -> 0 at fixed w>0.

Both displayed UV corrections contribute -p^2/(64pi). The regulator's
angular dependence is needed to get their sum right. With L=log2+gamma/2,
the trace-minus-uniform heat/raw conversion is (-1-2L)*p^2/(64pi).
Restoring Htr gives the saved scalar conversion (1-2L)*p^2/(64pi).
Omitting the heat prefactor on the uniform response instead introduces
the separately tested error +p^2/(32pi).

## Exact-source endpoint extension

Let deltaH=Htr(p)-Htr(0). For u<=p, the actual term is bounded by
C*epsilon*p^3*exp(-epsilon*p)<=C*p^2. The subtracted reference term
is bounded using epsilon*integral_0^p u^2 exp(-2epsilon*u)du
=p^2*y*integral_0^1 t^2 exp(-2y*t)dt, y=epsilon*p, uniformly in y.
For u>=p, rt-u^2=O(p^2) and 0<=Q-2u<=p^2/(4u), so the subtracted
integrand is bounded by C*p^2*exp(-2epsilon*u)*(1/u+epsilon).
After multiplying by epsilon*u and integrating, |deltaH|<=C*p^2.

For the exact smooth compact source J, polynomially weighted Fourier
dominated convergence gives all finite C^k/H^k endpoint limits:

    deltaH J -> Delta J/(32pi),
    gravity normalization -> sqrt(2)*Delta J/32.

The divergent Htr(0)J remains separate. This proof does not replace exact
Jhat with a fixed finite quadrature approximation, and it establishes
only endpoint convergence, not the full renormalized metric response.

## General symmetric probe and three distinct finite parts

Take v_ij=2A_ij(s,P), symmetric A(0)=0, with smooth radial dependence and
uniform Schwartz control of its tangential transform near the wall.
Compact tangential support and radial compact support suffice. Define

    F[A]=tr A*(rt+d)-2k_i A_ij l_j,
    DN integrand=exp(-Qs)[F[A]-tr A'/(2z)],
    Gbar_raw integrand=exp(-Qs)[F[A']/Q-tr A'/(2z)].

The shared derivative term cancels in their difference. Therefore

    Hnet=DN_radial-Gbar_raw
        =integral_loop exp(-Q*epsilon)*F[A(epsilon)]/Q,
    Hs=tr A(epsilon)/(2(w+epsilon))*integral_loop exp(-Q*epsilon),
    Hg=B-Gbar_raw=Hnet-Hs.

Use Tj=tr A^(j)(0), L1=P_i P_j A'_ij(0). The uniform endpoint is
tr A(epsilon)/(16pi*epsilon^3). Decomposing A into trace and trace-free
parts gives the finite nonuniform coefficient
(6L1-5p^2*T1)/(128pi). Consequently the Laurent/finite ledger is:

    Hnet divergences = T1/(16pi*epsilon^2)+T2/(32pi*epsilon),
    Knet = T3/(96pi)+(6L1-5p^2*T1)/(128pi),
    Hs divergence = T1/(16pi*w*epsilon),
    Ks = T2/(32pi*w)-T1/(16pi*w^2),
    Hg divergences = T1/(16pi*epsilon^2)
                    +[T2/(32pi)-T1/(16pi*w)]/epsilon,
    Kg = T3/(96pi)-T2/(32pi*w)+T1/(16pi*w^2)
         +(6L1-5p^2*T1)/(128pi).

The trace of I is TWO; the third Taylor term contains 1/6. Both factors
are independently tested. The tensor bound follows from trace/trace-free
bounds applied to A(epsilon,P)/epsilon. Uniform Schwartz control and
Taylor expansion in those seminorms justify these endpoint limits for
exact sources and smooth probes, not singular or regulator-dependent QES
probes. No wall/cutoff interchange is made.

## Avoid double counting the scalar endpoint

The existing Bjet in `holographic_bulk_normal_finite_argument_20261013.md`
is heat DN MINUS canonical bulk-stress finite part P_FP. It is not heat
DN minus radial DN. With the nonuniform BP from the corresponding ledger,

    DN_heat^ren-P_FP = Bjet+BP,
    P_FP-Gbar_raw^ren = Kg,
    DN_heat^ren-Gbar_raw^ren = Bjet+BP+Kg.

Equivalently use (Bjet+BP-Ks)+Knet. Adding Knet directly to the saved B
overcounts by Ks. Expressed entirely in boundary jets, the combined
heat-to-raw-remainder conversion is

    (2L-3)*T3/(64pi)+(1-L)*T2/(16pi*w)+(L-1)*T1/(16pi*w^2)
    +(-3-10L)*p^2*T1/(256pi)+(6L+1)*L1/(128pi).

This combines already specified extensions; it does not declare a unique
physical off-shell source/reference functional. The canonical and raw
logarithms have the same coefficient because the endpoint has no log.

The uniform raw derivative kernel is independently integrable:

    Gbar_raw=integral_epsilon^infinity a'(s)/(8pi)*
               [1/s^3-1/((w+s)*s^2)]ds.

Its divergences are a1/(16pi*epsilon^2)+(a2-a1/w)/(8pi*epsilon)
+c2*log(1/epsilon)/(2pi), c2=a3/8-a2/(4w)+a1/(4w^2).
The supplement directly integrates four profiles a=s^n exp(-3s), n1..4,
subtracts these terms, and checks P_FP-Kg, including a zero-jet/nonzero
bulk profile. This is a uniform numerical check of the synthesized ledger,
not numerical verification of all symmetric probes.

## Scope and next gate

The truncated remainder is not the full action at a newly imposed
Dirichlet wall; growing polynomial and gauge pieces can have endpoint
terms there. Intrinsic curvature drops only from the integrated unweighted
gravity action with the stipulated tangential support, not from an extra
source-weighted local functional.

Next assemble this endpoint-restored finite-wall weak functional with
the exact regulated metric and the declared preparation reference. Audit
which extension and probe domain is required by the published modular
current before applying it to a QES. The physical state dictionary,
interacting preparation, actual modular/QES term and complete entropy
sum are still requirements, not consequences of this local ledger.

Internal reviewer Goodall checked trace signs, finite constants and the
trace endpoint bound; Nash checked the general tensor formula and the
DN-versus-stress distinction. Both were read-only analytic AI reviews,
not external validation or independent numerical reruns.
