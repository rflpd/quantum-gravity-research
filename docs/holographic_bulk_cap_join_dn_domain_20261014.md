# Fixed-Box Weighted Form Domain

This argument addresses the declared DN relative variation only. It does
not define an absolute DN trace or another finite-part prescription.

Let bottom data f be expanded in orthonormal sine modes on
(-L,L) x (-T,T). Put E_mn=sqrt(kx_m^2+ky_n^2),
Emin=sqrt((pi/(2L))^2+(pi/(2T))^2)>0 and
Dmin=1-exp(-2 Emin Z)>0. Start with finite sine sums.
The harmonic extension has radial factor

    P_E(z) = [exp(-Ez)-exp(-E(2Z-z))]/[1-exp(-2EZ)].

For 0<=z<=Z,

    |P_E| <= exp(-Ez)/Dmin,
    |P'_E| <= 2 E exp(-Ez)/Dmin.

Parseval and orthogonality of tangential derivatives therefore give

    integral z^2 |grad P f|^2 <= sum |f_mn|^2 5/(4 E_mn Dmin^2),
    integral |P f|^2 <= sum |f_mn|^2 /(2 E_mn Dmin^2).

The first bound uses integral_0^infinity z^2 exp(-2Ez) dz=1/(4E^3).
For eta=bump(y/.6), |eta|<=1, the actual form is

    a(psi,psi) = integral eta [z^2 exp(-z^2)/2
                   * (psi_z^2+psi_y^2-psi_x^2)
                   - (1-z^2) exp(-z^2)/2 * psi^2].

Since |1-z^2| exp(-z^2)<=1, Cauchy-Schwarz in the combined weighted
gradient/value space proves

    |a(Pf,Pg)| <= Cbox ||f||_2 ||g||_2,
    Cbox = 7/(8 Emin Dmin^2).

Extend by completion from finite sums to bottom L2. The harmonic
extension has trace f in L2 as z decreases to zero; unweighted H1 is
not required. Both compactly supported smooth bottom approximations
and sine projections converge to the same continuous weighted form.
For approximants f_n:

    |a(Pf_n,Pf_n)-a(Pf,Pf)|
      <= Cbox ||f_n-f||_2 (||f_n||_2+||f||_2).

For the actual sources, 0<=chi<=1 and Gaussian width ell imply
||f_b||_2^2 <= 1/(4*pi*ell^2), uniformly in source center. Finite source
mass then permits dominated convergence of the source-integrated
weighted response (and its reflected cap). This proves existence for
the declared finite-box form, not a certified quadrature error.

Uniqueness means continuous extension of THIS form, not uniqueness
among arbitrary renormalization or corner prescriptions. Cbox grows
as Emin approaches zero; this is not a box-removal estimate.

Independent review: Darwin checked the constant, Parseval estimates,
bilinear extension and trace/domain qualifications. Supplement tests
test_holographic_bulk_cap_join_dn_domain.py check changed-box sine
normalization and radial weighted inequalities. Tests support but do
not replace the argument. No infinite-AdS or entropy claim follows.
