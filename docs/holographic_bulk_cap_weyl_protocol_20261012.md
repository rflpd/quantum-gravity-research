# Actual cap-source uniform boundary-metric response

Previous turn PROGRESS: actual-source moments verified at three finite
cutoffs. This batch evaluates a quantum boundary derivative, not another
moment refinement. It is restricted to g0=e^(2*sigma)*delta, wall fixed,
minimal scalar mass=-3/4, fixed scalar source/filter profiles and fixed
physical heat length ell in g0 units. Geometry remains pure AdS in scaled
boundary coordinates. It does not provide arbitrary boundary variations.

Half-density operators: D_sigma=e^-sigma D0, H_sigma=H_(ell*e^-sigma),
S_sigma=sum chi H_sigma J H_sigma chi. Finite-part momentum covariance
is -2*pi*D_sigma; the separate radial delta is not silently pulled back.
For g_source=2*sqrt(2)*pi*lambda, the first source derivative of the formal
relative determinant -.5*Tr log(I-g_source*S_sigma*D_sigma) is
sqrt(2)*pi*e^-sigma*F(ell*e^-sigma), F=Tr S_ell D0=actual integrated A1.

Evaluate V=-ell*dF/dell analytically at the profile level. In source-
centered coordinate u, qdot=(1-u^2/ell^2)*q. With transverse S,Y from
the prior report, -ell*dS/dell=2*S-Y. Thus
V_profile=sum weights[2 Re(conj(qhat)*qdot_hat)*S+|qhat|^2*(2*S-Y)].
Use source128/256, profile513 nodes, period64/grid32768, ell=.16,.08,.04.

Pre-production gates:
1. Bare metric derivative sqrt(2)*pi*(V-F) versus central differences of
   sqrt(2)*pi*exp(-sigma)*F(ell*exp(-sigma)), at steps1e-4,5e-5:
   fine relative error<1e-5; decreases or both errors<1e-6.
2. Table257 versus513 for [F,V] <1e-5 componentwise.
3. Source96/192 versus128/256 for [F,V] <1e-6 componentwise.
4. V_profile at by=-.3,ell=.16 versus independent profile F finite
   differences in sigma with step1e-5, relative error<1e-6.
5. Two explicit reference continuations agree with their analytic
   derivatives to relative1e-5: fixed total subtraction r0 yields bare
   derivative; fixed scalar bilocal reference transported into half-density
   form has r_sigma=-2*pi*exp(2*sigma)*F(ell*exp(-sigma)), and total
   derivative -3*sqrt(2)*pi*F. A reference following full covariance
   cancels identically and is recorded as a control, not adopted.

Save exclusive report, immediate provenance and full fresh replay.
Do not treat the reference comparison as fixing a physical renormalization
scheme. This only resolves how explicitly declared schemes differ in one
metric direction. Full normal/contact/replica responses remain separate.
