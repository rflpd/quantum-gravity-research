# Gluing a compact fold pairing to the regular exterior

2026-10-30. Parent candidate for independent challenge. The proposed
application is the ORIGINAL n=2 full Euclidean source K, not a new source.
This conditional theorem separates the compact and exterior obligations.

## G1. Hypotheses and exact decomposition

On complete H3 use P0=-Box_tensor-2+2g tr and
D=4kappa P0^(-1)S^(-1), S^(-1)=I-g tr. These are the admitted full
operators, not separately regulated trace/tensor pieces. Let C be the
entire compact critical image. Suppose:

1. Every compact cutoff of K has the coherent full local pairing, including
   all overlapping-patch and mixed terms; compact singular pieces lie in
   H^(-s) for some1<s<2, and K is locally H^-1 outside C.
2. For a smooth compact chi=1 on a neighborhood of C, the EXACT
   R=(1-chi)K lies in global H^-1. Distributional multiplication retains
   every derivative of chi if the source is expanded into divergences.

Set S=chi K. Select open U containing C on which chi=1, and zeta=1
near C with compact support strictly inside U. Then
A=zeta S and B=(1-zeta)S give S=A+B. Here B is compact H^-1, A is
compact H^-s, and dist(supp A,supp R)>0. This SECOND cutoff is essential:
supp S and supp R can overlap in the first transition annulus.

The fold coefficient rho is locally L3/2; divergence maps it into
H^-3/2 by H3/2 embedding into W1,3. The P4 remainders are H^-1.
Thus s=7/4 is a permissible cushion for the actual compact pieces,
provided the full compact-atlas hypotheses are established.

## G2. The separated cross term has a genuine global bound

The accepted inverse L2->H2 bound, duality and interpolation give
D:H^-s->H^(2-s),0<=s<=2, on complete H3. The parallel S^-1 commutes
with P0 and is bounded on these spaces. Hence u=D A is globally L2.
Outside supp A it solves P0 u=0 distributionally. With bounded-geometry
cutoffs separated from supp A, local elliptic estimates on a compact
transition annulus and global elliptic regularity give

 ||eta D A||_H2 <= C ||A||_H^-s,

where eta=0 on a neighborhood of supp A and eta=1 on supp R. Indeed
P0(eta u)=[P0,eta]u is supported in the regular annulus and is L2;
u and all required annular derivatives are bounded by its global L2
norm and the positive support separation. No decay assumption beyond
the actual complete-space resolvent domain is inserted.

Consequently define

 Q(S,R)=<R,D B>+<R,eta D A>.

Both terms are ordinary H^-1/H1 dualities. This is not the invalid rule
that an arbitrary overlapping H^-1 remainder may pair with the singular
source: the A term is separated, and B is itself H^-1. It retains the
whole original exterior, including the bottom and infinity.

## G3. Global finite form and independence of auxiliary partitions

Set Q(K,K)=Q(S,S)+2Q(S,R)+<R,D R>. The first term is supplied by the
actual compact theorem; the last is continuous on H^-1. Differences
between two choices of chi or zeta are compact regular H^-1 sources
away from C. On these overlaps the local form agrees with the ordinary
resolvent pairing, so expansion and cancellation prove partition
independence. All cutoff derivative terms remain in the distributional
products throughout; there is no boundary or RT counterterm adjustment.

Choose smooth compact approximations to A in its coherent fold topology
and H^-s, with supports in a fixed compact subset of U. Approximate B,R
in H^-1 with supports retaining the same positive separation for A,R.
The G2 estimate makes the mixed pairing continuous in these norms.
Together with the compact theorem this supplies a unique extension in
that approximation class. It does not assert positivity of Q.

## G4. Common heat cutoff, conditional on the compact theorem

For D_e=4kappa integral_(e^2)^infinity exp(-tP0)dt S^-1, the R,R and
R,B terms converge by strong semigroup convergence on the H^-1/H1
scale. For separated A,R, use

 D-D_e=4kappa integral_0^(e^2) exp(-tP0)dt S^-1.

The complete-H3 Laplace-type heat kernel has short-time Gaussian bounds
with any fixed finite number of geometric derivatives. For compact
distributional A of H^-s order and positive distance to supp R, they
bound ||eta(D-D_e)A||_H1 by C_N e^N||A||_H^-s for any fixed N>0
at sufficiently small e. Volume growth at large distance is dominated
by the Gaussian. Thus the separated mixed term has the same limit.
Combined with the compact theorem's heat convergence, this extends the
SAME full heat regulator globally. No independent sector cutoffs are used.

## G5. Scope and inputs

This candidate is CONDITIONAL on the actual compact theorem and the
exterior H^-1 bound. Neither scalar covariance alone nor the old n=1
weighted H2 proof supplies the second hypothesis for n=2. Those are
separate independent review tasks in this batch. A verified Euclidean
pairing would still not identify a physical cut, quantum state, RT/surface
term, noninteger replica derivative, missing matter or entropy coefficient.

Read in full or relevant displayed sections:
- Full local P1--P7 review SHA256:
  9b8ad7737e73d0b216ad01a3077d401ffcf3421a3330cdc6de10daf44ac548eb.
- Actual tangential T1--T7 review SHA256:
  66b7d8a7ec4063f07028d3e0cd8227bebb06191c326325c7b01f035b7688a95d.
- Harmonic resolvent R1--R8 and complete domain SHA256:
  0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39.
- n=1 prepared source D1--D11, NOT assumed for n=2, SHA256:
  8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377.

No literature acquisition, source integration or new physical parameter.
