# Bilocal-state review, corrected scope and completed analytic argument

Date: 2026-10-24. Separately prompted model reviewer Faraday,
thread01a16ceb-3966-7521-a18a-ead28a0cb3d7, returned a read-only analytic
review and was closed. This is internal adversarial scrutiny, not human
peer review or a novelty assessment. The numerical controls were developed
separately and are not a proof of analytic continuation.

Read this supplement together with the immutable
[prospective argument](holographic_bilocal_state_argument_20261024.md).
The latter's provisional analytic steps are completed here; its one
overbroad sentence is corrected explicitly below without changing its
pre-run receipt.

## Review verdict and exact scope

The reviewer found the stronger no-go defensible at first order about the
vacuum for the fixed free scalar on global AdS3 with standard reflecting
quantization. It covers a smooth compact complex symmetric bilocal source
with BOTH Euclidean legs at tau<=-delta<0, producing a pure ket with a
reflected conjugate bra. Sign changes and complex phases do not evade it.
The target is the affine vacuum/global-primary mixture. Equality means
all local field and momentum smearings in a nonempty open bulk region.

This does not exclude approximate matching, nonanalytic purifications,
singular source limits or mixed preparations across the cut. It does not
establish a finite-amplitude source exponential, boundary algebra matching,
order-G corrections or an entropy result.

## Kernel analyticity

Up to a fixed normalization the global Euclidean mixed kernel is

```text
W(chi,phi;tau,theta)
  = C [cos(chi)/(cosh(tau)-sin(chi)cos(phi-theta))]^Delta.
```

For our normalization one can absorb the extra2^(-Delta) into C. At
chi=0 its Euclidean-time expansion agrees with the primary/descendant
normalization in the old source protocol. The denominator is at least
cosh(delta)-1>0. In regular disk coordinates
u=sin(chi)cos(phi), v=sin(chi)sin(phi), its denominator is
cosh(tau)-u cos(theta)-v sin(theta), and its numerator is
sqrt(1-u^2-v^2). Both admit uniformly controlled analytic branches on
each compact interior complex neighborhood. No claim of analyticity
THROUGH the conformal boundary is needed or appropriate.

The source is integrable and compact. Uniform local holomorphic bounds
therefore permit integrating the product W(X;b1)W(Y;b2) against J to obtain
a jointly real-analytic F(X,Y). Source smoothness alone is not the reason:
the separated analytic kernels supply the property.

The reviewer cited the global kernel in the Holographic Geometry of
Conformal Blocks literature and the global mode expansion in HKLL. The
parent checked the basis and boundary coefficient against our already
derived [source protocol](holographic_bulk_source_protocol_20261001.md).
[Belin and Withers](https://arxiv.org/abs/2007.10344) provide related
initial-data context, but their coherent-state result is not being cited
as a proof of this pair-covariance theorem.

## Mode-domain control and uniqueness

The correct spatial Hilbert measure is

```text
dmu = N^(-1) dSigma = tan(chi) dchi dphi,
e_a = sqrt(2 omega_a) f_a,
integral dmu e_a e_b = delta_ab.
```

Real sine/cosine angular harmonics with real radial Jacobi modes give a
real basis. Standard reflecting quantization gives
omega=Delta+2n+ell. For Delta3/2 the boundary coefficients have at most
polynomial growth, while the time gap supplies

```text
|K_ab| <= C ||J||_1 sqrt(1+omega_a) sqrt(1+omega_b)
          exp[-delta(omega_a+omega_b)].
```

The bound's constant includes the fixed normalization and real-basis
conversion. The parent can make its polynomial part elementary using the
existing p,q basis: set A_n=(3/2)_n/n!=(2n+1) binom(2n,n)/4^n.
The central binomial bound gives A_n<=2sqrt(n+1), hence
c_pq^2=A_p A_q<=2(p+q+2). The real-basis change introduces only a fixed
factor. The number of modes at each energy grows polynomially.

It follows that K and every polynomial frequency weighting of it are
Hilbert-Schmidt. In particular,

```text
||F||_(H tensor H)^2 = sum_ab |K_ab|^2/(4 omega_a omega_b) < infinity.
```

This is enough for coefficient uniqueness and the two-time-derivative
expansion. Boundary-supported distributions are outside this representation;
none is added as an unexamined contact term.

## The contradiction

All local field covariance smearings agreeing with the affine target imply
distributional equality on R x R. Both sides are analytic interior kernels,
so identity on that open product extends throughout the connected interior:

```text
Re F = f0 tensor f0,
Re K_ab = delta_a0 delta_b0.
```

The pure two-particle tangent then has momentum kernel
-2 Delta^2 f0 tensor f0, whereas the affine primary has
+2 Delta^2 f0 tensor f0. A nonnegative nonzero local momentum smearing
separates them. Imaginary K does not affect this real momentum-momentum
kernel. Normal-momentum lapse factors preserve the contradiction.
Bounded Weyl operators recover the same distinction at first order, so
no continuum tensor-product factorization is assumed.

The theorem concerns equality on an open region, not a finite list of
sampled measurements. Analytic continuation can be ill-conditioned;
this proof supplies no lower bound on approximate matching error at
fixed source cost.

## Schmidt formula verification and the wording correction

The reviewer independently verified the full right reduced-tangent identity
Cdot=sqrt(rho) B/2 and its expansion in the two Schmidt-vacuum annihilators.
For pair-matrix convention (1/2) sum_ij K_ij b_i^dagger b_j^dagger,

```text
K_RR = alpha beta* sqrt(q),
K_LL = alpha* beta/sqrt(q),
K_RL = K_LR = (|alpha|^2/sqrt(q)+|beta|^2 sqrt(q))/2.
```

The cross term and complex conjugations in the prospective argument are
correct. For fixed0<q<1 this is a finite-norm tangent; no uniform continuum
bound follows.

**Correction to the frozen argument's sanity-check wording:** its sentence
that a finite collection of oscillators has no connected spatial analyticity
property is too broad. A finite GLOBAL normal-mode truncation retains
analytic spatial mode functions. The successful Schmidt example matches
an OSCILLATOR SUBSYSTEM, not every spatial smearing in an open continuum
region. This distinction resolves the apparent counterexample without
altering any numerical result or the continuum theorem's assumptions.

## Accepted research consequence

Do not pursue exact affine/source tangent identification by tuning smooth
compact time-gapped pure bilocal sources in this model. Retain the published
pure-source contribution as its own benchmark. A mixed source across the
cut or a controlled approximation is a different construction and needs
its own state, normalization, regulator and order-G analysis. No scalar
entropy coefficient is fitted or inferred by subtraction from a target.
