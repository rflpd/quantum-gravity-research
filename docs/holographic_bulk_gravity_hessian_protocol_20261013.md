# Direct gravitational action protocol

Freeze before production. Euclidean radius-one AdS3, G=1 numerically,
lower wall zeta=.2, upper wall Z=1. Per unit coordinate tangential area,
use ds^2=z^-2[dz^2+exp(2a)dx^2+exp(2b)dy^2]. The upper metric and its
first derivatives remain fixed in every sample. Action is -EH/(16piG),
-GHY/(8piG) at both ends with their outward normals, and +area/(8piG)
at the lower end. No scalar or source is included in this benchmark.

Derive Ricci scalar independently from Christoffels. Check its exact
radial ADM decomposition and the lower area cancellation symbolically.
For a=epsilon*f+eta*h, b=epsilon*g+eta*j, compare direct four-action
centered mixed differences with

    -integral (f'*j'+g'*h')/(8piG*z) dz.

Use mpmath50 digits and steps .001,.0005,.00025. With s=z-.2,
u=(1-s/.8)^3, the frozen profiles (f,g,h,j) are:
trace (s*u,s*u,s^2*u,s^2*u),
tracefree (s*u,-s*u,s^3*u,-s^3*u),
boundary_value (u,.3*s*u,.7*s*u,-.4*s^2*u).
The last case checks actual area variation, not only fixed-wall metrics.

Gates: all symbolic identities; maximum finest relative Hessian error
<1e-6; errors decrease for every case; first variation along the trace
f,g at the finest step has absolute value <1e-8; omission of GHY yields
absolute first variation >1e-3. Also retain the explicit first-variation
omission prediction -(f'(zeta)+g'(zeta))/(8piG*zeta), with error <1e-7.
No fitted coefficients or tolerance changes after production. Save full
inputs, action values, predictions, differences, gates and provenance.

This directly checks the pure-gravity radial action, not physical global
metric selection, arbitrary corner geometries, lapse/shift variation,
scalar renormalization, modular/QES observables or entropy completion.
