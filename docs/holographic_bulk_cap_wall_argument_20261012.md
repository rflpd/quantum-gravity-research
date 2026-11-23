# Nonradial cap wall and gravitational constraints

This is the canonical fixed-background stress tangent for the selected
support-preserving source, not the full metric derivative of a quantum
boundary functional. Use the minimal real scalar, not improved stress.

## Profile and stress

Let f_b(u)=chi_-(u_y)h_ell^(2)(u-b) for a ket source point, with reflected
bra profile. At finite ell and wall zeta>0 this is real Schwartz. Write
D=|partial| and c=sqrt(2*pi*zeta). The scalar leg in the open bulk is
k(z,u)=sqrt(2*pi*z) exp[-(z-zeta)D]f_b(u). Thus its wall data are

```
k=c*f,  k_z=c*(f/(2*zeta)-Df),  k_i=c*partial_i*f.
Tzz=-c^2/sqrt(2)*[(f/(2*zeta)-Df)^2-|grad f|^2+3*f^2/(4*zeta^2)]
t_i=Tzi=-sqrt(2)*c^2*(f/(2*zeta)-Df)*partial_i*f.
```

These are the positive-action-source first derivative, not a classical
positive-energy configuration. The open-bulk canonical stress is conserved
because the individual scalar legs solve the same linear scalar equation.
Taking smooth wall limits does not remove separate radial delta contacts.

## Exact full-plane moments

Use fhat(k)=integral exp(-i*k.u)f(u)d^2u and

```
A0=integral f^2
A1=integral f*Df
Cij=integral k_i*k_j/|k| |fhat|^2 d^2k/(2*pi)^2
N=integral Tzz,  Mij=integral u_i*t_j.
```

Parseval gives integral (Df)^2=integral |grad f|^2 and trace(C)=A1.
Self-adjointness and translation invariance give integral Df*partial_i f=0.
The virial identity is

```
integral u_i*(Df)*partial_j f = (Cij-deltaij*A1)/2.
```

It follows either by integration by parts using [D,u_i] with multiplier
-i*k_i/|k|, or by Fourier differentiation. Consequently,

```
N=-sqrt(2)*pi*(A0/zeta-A1),  integral t_i=0
M=sqrt(2)*c^2*[I*A0/(4*zeta)-I*A1/2+C/2]
trace(M)=-zeta*N.
```

M is symmetric but generally anisotropic. The zero total flux makes M
independent of the origin used in its spatial moment. It does NOT make
M independent of the source's position relative to the fixed cap filter.

In particular,

```
partial_x t_y-partial_y t_x
 =sqrt(2)*c^2*[(partial_x Df)*(partial_y f)
              -(partial_y Df)*(partial_x f)].
```

This need not vanish. The previous radial scalar-potential construction
cannot be transferred to this profile.

## Necessary gravitational boundary data

For q(zeta)=0 and p=q'(zeta), linearized wall constraints are

```
trace(p)=tau=-16*pi*G*zeta*Tzz
partial_i p_ij-partial_j tau=16*pi*G*t_j.
```

Let g=16*pi*G. If p is integrable on the plane, its Fourier transform is
continuous at zero. Since that of t_j is -i*k_i*Mij+o(|k|), the constraints
force

```
tauhat(0)=g*trace(M)
phat(0)=g*[trace(M)*I-M]
       =g*sqrt(2)*c^2*[A0/(4*zeta)*I-C/2].
```

The stress virial identity supplies exactly the first compatibility
condition. For nonzero r=|k|, n=k/r, the symmetric constraint tensor is

```
phat=tauhat*n*n^T + g/(i*r)*[
     n*that^T+that*n^T-(n.that)*I].
```

Its zero limit is the matrix above, even for transverse flux. This is a
Fourier constraint solution and necessary integrable-data compatibility,
not a proof of integrable inverse transform, global bulk regularity,
physical state selection or the full Einstein boundary-value problem.
Dirichlet boundary geometry still does not imply zero total conjugate
boundary momentum.

## Actual source and remaining variation

Superpose stress tangents, T[J]=integral J(b)T[f_b]d^2b including both caps.
Do NOT take T[integral J*f_b]: that adds different cross terms. Integrate
A0,A1,C,N,M with the same source weights when exchanging integrals is
justified. At fixed positive ell the smooth profiles and compact source
give the required moment integrability. Since the filter is fixed while
b_y varies, multiplication of one profile's moments by J_total is wrong.

For tangential variations, a possible explicit prescription is to regard
J and chi as specified scalar background profiles, held fixed along with
ell and the slice in chosen boundary coordinates. Then

```
W=lambda/sqrt(2) sum_caps integral sqrt(g0) J_sigma
                   [H_g0(chi_sigma*O_zeta)]^2 - reference
H_g0=exp(ell^2*Delta_g0/2).
```

Variation includes the measure, both heat legs (Duhamel derivative), and
the variation of O_zeta through normal momentum and the wall geometry.
If filters are instead tied to proper distance, their explicit variation
must also be included. Treating chi as an external scalar does not allow
dropping its source-force term from a diffeomorphism Ward identity.
Normal wall displacement and replica/slice transport are not specified
by this tangential prescription. The local reference/contact scheme,
these transports and actual-source metric variation remain unfinished.

## Independent internal review

Heisenberg (01a13072-2fc6-7870-9a83-a8bfb1333ab9) independently checked
Parseval, the virial commutator sign, tensor moments and Fourier constraint
signs. No algebraic errors found. The reviewer supplied the explicit
nonzero-mode tensor formula and emphasized nonzero curl, source-center
dependence, superposition of stress rather than legs, and the distinction
between necessary zero-mode compatibility and existence. This is internal
analytic review, not external specialist review or a novelty claim.
