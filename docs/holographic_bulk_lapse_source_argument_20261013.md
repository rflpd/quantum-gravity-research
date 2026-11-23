# Lapse insertion: explicit heat response is reference dependent

## Actual lapse operator

For the Euclidean boundary metric g=diag(1,exp(2*epsilon*F)), the
half-density map is U=exp(epsilon*F/2). Vary U Delta_g U^-1 at zero:

    delta L=-2*partial_y(F partial_y)-.5*(Delta F).

The probe F is supported strictly inside the y gap but localized in x
by a Gaussian. It is not a conformal variation. Both scalar source J
and cap profiles are fixed. Since F and all its derivatives vanish on
their relevant endpoint supports, direct local measure and endpoint
half-density factors vanish there. The global heat variation does not.

With H=exp(a L), a=ell^2/2, the ket profile f_b=chi H delta_b has

    delta <f_b,D f_b>
      =2 integral_0^a du <H_(a-u) chi D f_b, delta L H_u delta_b>,
    D=sqrt(-Delta) at the FLAT base geometry.

Only H is varied in this explicit preparation term. The derivative of
the physical covariance is a different term; defining D at the base
does NOT assume a curved product-cylinder covariance. Two heat legs
give factor2. Both reflected caps give another factor2 for the even
lapse probe, not a ket-bra cross term. The finite-part contribution to
delta W1 is sqrt(2)*pi*delta Tr(S D), since C_fp=-2*pi*D.

The numerical implementation uses a periodic FFT for D and the adjoint
heat evolution, continuous Gaussian point-source kernels, and full
source quadrature. It is a box approximation, not an exact torus source
or a certified whole-plane integral. Source, spacing, box and heat-time
refinements are separately required by the protocol. No analytic tail
or complete gravitational charge follows from their passing.

## Reference comparison before drawing a physical conclusion

Let C be the regulated BASE scalar covariance, including the specified
radial contact if it has not yet been removed. At first source order,

    delta W1=-Tr[(delta S)C+S delta C]/sqrt(2)+delta r/sqrt(2).

The reference value at the base is fixed to normalize the state, but
that does not fix its extension away from the base geometry.

For a fixed SCALAR bilocal reference C_ref equal to C at the base, its
half-density representative transports as U C_ref U, not by conjugation.
Writing W=delta U=tr(h)/4=F/2 gives

    delta r=Tr[(delta S)C+S(W C+C W)].

Since S=chi H J H chi and W chi=chi W=0 for this probe, cyclicity gives
Tr[S(WC+CW)]=0 at the finite regulators. Therefore the explicit heat
piece cancels exactly against this particular reference derivative:

    delta W1|fixed_scalar_bilocal=-Tr(S delta C)/sqrt(2).

This is NOT a geometry-following reference that cancels the physical
covariance derivative. That derivative survives. Nor does the identity
justify replacing the prior local UV subtraction by this bilocal
reference for dynamical gravity. Equal base normalized matter states
can define different geometry-dependent gravitational actions.

For a total reference held constant, delta r=0. For the previously
tested local UV identity subtraction proportional to integral sqrt(g)J,
delta r also vanishes for the gap-supported probe, because J has no
support there. A constant base-normalization addition changes neither.
Both therefore retain the explicit finite-part heat response. We do not
select a scheme because it yields a desired charge or entropy value.

At fixed radial-smear norm c_e, C_contact=2*pi*c_e*I contributes
-2*pi*c_e*Tr(delta S)/sqrt(2). The previously declared covariant identity
contact subtraction r_contact=2*pi*c_e*Tr S cancels this piece exactly.
This does not remove C_fp or justify discarding normal-embedding or
replica variations that could change c_e or the contact prescription.

## Consequence for the state/charge calculation

The fixed-background state and its canonical stress measurement must be
distinguished from the total metric derivative of its preparation. We
now have an explicit insertion identity for the gap-supported lapse
direction, rather than an assumed zero heat derivative. In the fixed
scalar bilocal reference it reduces to the covariance response; in the
local UV prescription the explicit heat response remains separately.
No total energy or inner gravitational charge has yet been selected.

Next compute the remaining physical covariance/lapse insertion with the
same source, reference and radial prescription. Its bulk extension must
come from the actual regular Einstein/cap problem, not an arbitrary
product metric. Reference and contact differences must be carried as
explicit insertions; neither a scheme change nor a homogeneous metric
mode may be fitted to the frozen entropy coefficient.
