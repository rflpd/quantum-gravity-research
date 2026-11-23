# Gapped finite-wall gravitational constraints: protocol

Frozen before production. This is a necessary-boundary-data experiment,
not construction of the metric, an entropy calculation, or new physics.
Use the existing minimal scalar, source sign, reflected preparation and
Dirichlet-wall reference. Provisionally hold the gravitational induced
metric fixed. This prescription has not been shown globally solvable or
identified with the physical entropy prescription.

At y=0 the actual source is separated from all observation points. Define
I6(x)=integral J(b)/|x-b|^6 d2b, including both reflected supports.
The exact wall kernel has k=0, tangential derivatives zero and
k_z=sqrt(zeta)/(sqrt(2*pi)*|x-b|^3). Thus the source tangent has
T_nn=-zeta^3 I6/(2*pi*sqrt(2)), T_ni=0.
Gauss and Codazzi require flat trace B=zeta I6/(2*pi*sqrt(2))
and flat divergence B=0 for fixed induced metric. These do not determine
the tensor B, and in particular do not imply B is isotropic.

Compare the old asymptotic-source particular metric, which has different
forcing and does not obey this induced-metric condition. Its leading
normal stress and flat boundary trace have three times these coefficients.
Both unscaled answers vanish on wall removal: no physical anomaly follows.

Production points x=0,.2,.5; walls .04,.02,.01; source grids 64/128 and
96/192. Approach each wall at fixed zeta using s/zeta=.001,.0005,.00025.
Use stable analytic kernel derivatives, including s=0, and canonical stress.
Gates: exact symbolic identities; joint quadrature relative error <1e-7;
direct wall stress agreement <1e-12; collar stress error decreases and
finest <.001; asymptotic-source normal stress and BY trace ratios approach
three monotonically with finest absolute ratio error <.05.
Reflection flux tested absolutely relative to normal-stress scale, not by
dividing by a zero expected flux. Joint quadrature is not independent-axis
certification. No source-support coincident products are evaluated.

Save exclusive-create JSON with provenance, preserve failed gates, and
fresh-recompute with --verify. Internal reviewer Ramanujan independently
confirmed the analytic signs, inverse-metric trace scaling and factor three
before production; this is not external review. Its qualifications above
are part of this protocol.
