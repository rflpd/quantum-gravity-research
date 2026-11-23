# Normal-contact transport in a declared graph prescription

## Regulator, not a new physical state

Keep the graph Z=zeta+epsilon*h, the reference operator normalization
O_zeta and the induced boundary half-density from the physical DN audit.
Use Euclidean inward normal distance t after phi=sqrt(z)*psi. Freeze the
boundary prefactor of O_zeta along each normal and smear the normal
derivative of psi with w_delta(t). The width is held fixed in this
Euclidean coordinate when the graph varies. This is an explicit regulator
transport, not AdS proper-distance smearing or transport of the complete
off-boundary momentum. Those alternatives require translated local terms.

Use scaled profiles w_delta=delta^-1*w(t/delta) with controlled weighted
L2 moments, normalized integral one, and support or negligible tails inside
the normal collar. Normalization/approximate-identity convergence alone
does not control the contact asymptotics. Exponential and gamma2 profiles
used in the check can be truncated inside a fixed collar with errors
smaller than every power in the radial-width limit.

Let H=div(n_out) be Euclidean outward mean curvature. At first graph order
H=epsilon*Delta h, and the volume ratio along inward normals is
J_t=q_t/q0=1-t*H+O(epsilon^2). Set u=J_t^(1/2)*psi. Then

```
partial_t psi=J_t^(-1/2)*(partial_t u+H*u/2)+O(epsilon^2).
```

The densitized Green function begins as min(t,s)*I-t*s*DN_u plus terms
whose additional smeared contributions vanish at fixed positive heat
cutoff. Tangential metric variations contribute to the DN operator and
the vanishing remainder; they do not introduce another surviving contact
at this shape order.

## Singular and regular pieces must not be combined twice

Since partial_t partial_s min(t,s)=delta(t-s), the singular coefficient is
J_t^-1*delta(t-s). Its smear gives

```
c_delta+H*m1, c_delta=integral w_delta^2, m1=integral t*w_delta^2.
```

The cross terms in the two normal derivatives instead give
(H/2)*(partial_t+partial_s)min(t,s)=H/2. The boundary DN maps obey
DN_psi=DN_u-H/2, so the regular result is -DN_u+H/2=-DN_psi.
Subtracting another H/2 would double count this already included term.
The div(h*grad) term in the physical DN shape derivative also remains;
it is not an adjustable radial contact.

With a=sqrt(Z/zeta), boundary half-density transport therefore gives

```
Cbar_delta/(2*pi)
 =a*[(c_delta+H*m1)*I-G_Z,half]*a+o(1).
```

A geometric contact primitive valid before expanding in shape is

```
Cct_delta=2*pi*a^2*[integral w_delta(t)^2*q0/q_t dt]*I.
```

Its first shape derivative at the flat reference is
delta Cct=2*pi*(c_delta*h/zeta+m1*Delta h)*I. The q0/q_t factor is local
along the chosen normals. Heat/filter smearing subsequently makes its
source primitive boundary-supported rather than a finite-jet functional
at fixed heat length.

## Exact curved control

For the exterior Euclidean sphere, radius R, the l=0 Green function is
min(t,s)/[(1+t/R)(1+s/R)]. Here H=-2/R and DN_psi=1/R. Differentiation gives

```
C(t,s)=delta(t-s)/(1+t/R)^2
       -1/[R*(1+t/R)^2*(1+s/R)^2].
```

Thus subtracting only c_delta leaves -1/R+H*m1 in the radial limit.
Subtracting the exact contact, or its c_delta+H*m1 expansion, gives -1/R.
The exponential profile has m1=1/4; gamma2 has m1=3/8. The wrong limits
at R=1 are consequently -1.5 and -1.75 rather than the common -1.
This validates the local mechanism; it is not an AdS hemisphere spectrum
or a solution of the actual-source geometry.

## Actual-source trace and double-counting ledger

For h=-zeta*omega, omega=cos(p*x), let W=Tr(S*omega), Tdot=Tr(deltaS).
Both heat legs are included in Tdot. Then

```
delta Tr(S*Cct)/(2*pi)
 =c_delta*(Tdot-W)+m1*zeta*p^2*W.
```

In the source convention partial_lambda logZ=-Tr(S*Cbar)/sqrt(2)+r/sqrt(2),
choosing r_contact=Tr(S*Cct) cancels the raw radial contact and its metric
variation. This cancellation is an algebraic consequence of the declared
primitive, not an independent Ward test.

The order of operations is essential:

1. At finite normal width and heat length include the full geometric
   radial contact primitive, including its source/measure transport.
2. Remove radial smearing at fixed positive heat cutoff and fixed smooth
   graph. This gives exactly the previously derived DN finite part in the
   source traces and first shape variations under the stated bounds.
3. Apply the power and logarithmic DN heat subtractions already derived.
   They are additional UV terms of the remaining DN trace, not replacements
   for the radial contact, and their coefficients are not shifted by m1.
4. Keep finite local scheme choices explicit. No simultaneous radial,
   heat, wall, replica or gravitational-order limit is established here.

Omitting only H*m1 after otherwise transporting the leading contact leaves
the spurious logZ derivative -sqrt(2)*pi*m1*zeta*p^2*W. Its dependence on
the radial profile diagnoses the regulator error, not an extra physical
curvature response. This resolves that double-counting question at first
source/shape order for this particular regulator, without claiming a
unique nonlinear gravitational counterterm action.
