# Exact uniform-lapse covariance response

## Physical extension, not an arbitrary product geometry

Let f(y) be smooth, compactly supported in |y|<d/4 with nonzero integral.
For g0=dx^2+exp(2*epsilon*f(y))*dy^2 define

    Y_epsilon(y)=integral_0^y exp(epsilon*f(s)) ds.

Then g0=dx^2+dY_epsilon^2 exactly. The bulk metric
z^-2(dz^2+dx^2+dY_epsilon^2) is an exact, regular pullback of the same
Poincare AdS vacuum. Unlike a general curved product extension, it
satisfies Ric=-2g. A direct Christoffel/Ricci test verifies this for
arbitrary positive N(y)=exp(epsilon*f(y)). The radial wall, normal,
normal differentiation and fixed radial smearing are unchanged.

Outside the gap Y_epsilon(y)=y+c_+(epsilon) or y+c_-(epsilon). For
even f and the chosen basepoint the constants are opposite; that is
not required for the argument. Both endpoints within either cap have
the SAME translation and unit endpoint Jacobian. Therefore the vacuum
covariance pulled back from the undeformed geometry obeys

    C_epsilon(p1,p2)=C_0(p1,p2), p1,p2 in the same cap.

This includes the covariantly transported contact distribution at fixed
radial smearing. It is not merely a separated-point identity. Cross-cap
covariance changes in general, but the source-linear operator S has no
cross-cap block: its outer filters put both endpoints in one cap.
Consequently Tr(S_0 delta C)=0 at finite heat. Heat nonlocality still
changes S_g and cannot be discarded.

## Which insertion is zero

Using the declared source-linear functional, define its explicit
preparation variation

    P_f=[-Tr((delta_f S)C)+delta_f r]/sqrt(2).

The covariance result gives the exact insertion remainder

    delta_f W1-P_f=-Tr(S delta_f C)/sqrt(2)=0.

P_f must use the ACTUAL reference transport, not a convenient replacement.
For the fixed scalar bilocal reference it cancels by the previously
proved support identity. For the constant/local UV reference it need
not cancel. The localized numerical probe does not compute this uniform
probe's contracted preparation term.

At fixed preparation, uniform lapse through the source-free gap inserts
vacuum-subtracted Euclidean Hamiltonian evolution. With integral f!=0,
gap conservation and the zero connected response give zero canonical
linear energy. This agrees with H_sub|vacuum>=0, but supplies an explicit
regular bulk covariance extension for this direction. It is not a
quadratic energy or entropy result.

## Endpoint and gravitational cautions

The vector v=partial_epsilon Y at zero satisfies
v(+infinity)-v(-infinity)=integral f. It is NOT identity at both temporal
ends. The insertion measures relative elapsed time; calling it pure
gauge and discarding it would miss the Hamiltonian. The argument uses
vacuum end states and consistent vacuum subtraction. Thermal/periodic
time or finite nonvacuum end data require their own endpoint terms.
The periodic FFT lapse pilot is not a proof of this whole-line result.

This solves the same-cap uniform covariance response, not the localized
lapse response. To conclude Q(0)=0 for the prepared gravitational metric
still requires the coupled-action variation identifying its Brown-York
charge with this insertion remainder, including the declared source,
reference and endpoint terms. Subtracting P_f from a functional derivative
does not by itself remove source-induced changes to the metric solution.
Once that identity is established with no remainder, E_full=0 implies
Q(infinity)=Q(0)=0. The full tensor is not needed to close that ONE charge,
but is still needed for the full objective.

## Review and reproduction

Newton (01a13644-b3ef-7e52-a90b-3cec51a4d8d6) independently challenged
this construction read-only. It accepted exact same-cap covariance and
canonical-energy conclusions, while retaining the coupled-action/BY
identity and temporal-end qualifications. It did not run the new tests.
No external review or novelty claim.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_uniform_lapse_covariance.py

Next work is the explicit BY/insertion boundary-variation identity for
this uniform probe. Do not spend another run verifying its analytic zero
or use it as a replacement for the actual modular surface calculation.

Both focused symbolic tests pass. Test SHA256:
bc720b533c8918a7693eff4b479f6ad0806b61adb87cbf49026cd83e0f8f6ea5.
Newton completed and closed. All owned sessions are terminal; goal ACTIVE.
