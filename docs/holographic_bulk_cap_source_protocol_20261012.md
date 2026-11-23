# Actual cap-source moments: frozen protocol

Previous turn PROGRESS: nonradial profile stress and tensor constraints
derived/reviewed; original zero-flux failure retained, separate resolution
follow-up passed. Now integrate moments over the actual compact source,
not a representative profile times source mass.

Use exact continuum kx integral for f=h_ell(x-bx)q_by(y),
q_by=chi_-(y)h_ell(y-by). With a=|ky|, t=ell^2*a^2/2,
S=a^2*(kve(0,t)+kve(1,t))/(4*pi), Y=a^2*kve(0,t)/(2*pi).
At a=0 use S=1/(2*pi*ell^2), Y=0. A1=int |qhat|^2 S dky/(2*pi),
Cyy=int |qhat|^2 Y dky/(2*pi), Cxx=A1-Cyy; Cxy=0.
A0=int q^2/(2*sqrt(pi)*ell). Tangential x translations disappear from
these integrated moments. Reflection preserves the diagonal moments.

Before production freeze ell=.16,.08,.04, wall=.04; source grids96/192
and128/256 with both caps included via2*weights. Tabulate by=-distance
over distance in[d,coth(.25)], d=tanh(.25), with513 cosine-spaced nodes.
PCHIP interpolation is internal to this interval with extrapolation
disabled. Compare all513 nodes against the nested257-node table.
Fine y-period64 with32768 points; compare period32/16384 at257 nodes,
and period64/65536 at257 nodes. Work in source-centered y coordinates
so the profile remains inside the large periodic box for every center.
Use real FFT Parseval weights with endpoint multiplicity1 and interior2.

Gates fixed in advance, all componentwise on positive [A0,A1,Cxx,Cyy]:
- Source96/192 versus128/256 relative difference <1e-6.
- Table257 versus513 actual-source integrated difference <1e-5.
- Period32 versus64 at257 nodes integrated difference <1e-4.
- Spacing1/512 versus1/1024 at period64/257 nodes difference <1e-6.
- At ell=.16, by=-.3 compare new fine profile to saved side8/grid4096
  2D FFT [A0,A1,Cxx,Cyy], each relative difference <1e-3. This is a
  cross-method finite-box control, not an exact infinite-plane standard.
- Exact trace compatibility of integrated spectral moments <1e-12;
  explicitly algebraic, not an independent gravitational field solve.
- Nonnegative component moments and all source interpolation nodes in range.

Add independent unit tests of S,Y against adaptive transverse integration,
zero-mode limits, and reflection/position independence assumptions. Freeze
report with provenance, retain failures without threshold changes, and run
full fresh replay. No entropy convergence or physical metric selection is
inferred from actual-source moment convergence.
