# Actual Prepared-Leg Boundary Completion

Both strong and weak actual-probe volume quadratures are frozen FAILED.
Do not rerun them with larger grids in this batch. The reviewed exact
constraint inverse remains valid analytically; its full tensor/operator
and physical contour map are not established.

The original Euclidean preparation supplies NONZERO RT Dirichlet data,
unlike the causal probe. Evaluate the actual required Poisson completion
of its scalar initial constraint block. Keep BALL=tan(pi/8) and the exact
source transformation used by holographic_bulk_join.py. At the RT surface,
the global embedding time coordinate is u=alpha coshY with
alpha=(1+BALL^2)/(2BALL), not coshY. With w=u^-2 and ch=cosh(s+.5),

```text
F_RT(Y)=2 integral ds j(s) w^(3/2)(2ch^2+1-w)
                       /[16(ch^2-1+w)^(5/2)],
j(s)=exp(-s-1/s-1/(2-s)), 0<s<2.
```

For X=(z,x) in the right half-space, use
P(X;Y)=-x Q1'(Z)/(pi z), Z=((z^2+x^2)+exp(2Y))/(2z expY),
and E_F(X)=integral P(X;Y)F_RT(Y)dY. The metric scalar completion is
u_edge/G=(-3/sqrt2) E_F, retaining the preparation sign. This is an actual
boundary contribution, not a new physical entropy term or the independently
computed volume remainder F-E_F. It solves L E_F=0 in the wedge and is
generally nonzero because both factors in its integral are positive.

Check normalization independently: with h=x/z=sinh eta,
integral P dY=1-h atan(1/h), tending to1 near RT. Check F_RT atY=-1,0,1
against the independent frozen plane-source integral. Use the original
fold observations(1.8,.4),(1.95,.5),(2.1,.6). Quadrature/source/range
configurations(64,48,8),(96,64,8),(128,96,8),(192,96,8),(192,96,10).
Require separate source, quadrature and range differences below1e-7;
plane/source agreement1e-7; positive nonzero completion at each point.
For a genuine source-only refinement also run(128,64,8). Retain truncation
qualification: numerical range variation is not an outward-rounded bound.
This does not justify imposing zero RT data on the prepared leg, nor
identifying the reduced scalar inverse with the paper's TT propagator.
