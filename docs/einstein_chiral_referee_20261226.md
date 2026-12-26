# First isolated verdict

Both conditional upper bounds pass. For each sign separately, the number
of nonvacuum primary copies with sign*J >= K and t <= T is at most

    (K,T)=(20,22)  54625085515793858909463944472269981844057447399988
    (K,T)=(84,86)  10463036179470465396891564737209147008708159343981006455393834389194188562826331736559539847

These are floors of upper bounds, with no claim of saturation or existence.
Inputs were limited to the neutral brief, quota rules and scripts, and
certificate review skill. No other review, result, or solver was consulted.

Run python -I scripts/einstein_chiral_referee.py from the repository root.
The script encloses pi by alternating rational sums in
Machin's identity and expands Decimal endpoints by one representable
step after each rounded operation. Both endpoints of each final quotient
have the same integer part. The intermediate lines marked ~ are for orientation.

## Normalization and continuation

Take J=h-hbar, q=exp(-2*pi*x), qbar=exp(-2*pi*y). Thus x,y are the
imaginary modular parameters in units where self-duality is at 1.
Multiplying the trace by eta(i*x) eta(i*y) cancels the two descendant
products and shifts each exponent from h-64/24 to h-63/24, and likewise
on the right. The chiral exponents are (t+J)/2 and (t-J)/2. Write

    w(x,y;t,J) = exp[-pi (x(t+J)+y(t-J))]
    V(x,y) = exp[pi (21/4)(x+y)] (1-exp(-2*pi*x)) (1-exp(-2*pi*y))
    P(x,y) = sum n(t,J) w(x,y;t,J)
    F = V+P.

The vacuum's two missing level-one descendants give the signs +,-,-,+
at (t,J)=(i+j-21/4,i-j), i,j=0,1. The check also uses the product.
The coefficient n is the physical number of copies, with no Boltzmann
factor absorbed.

At fixed b>0 set x=b-iu and y=b+iu. Real u gives the physical torus.
The trace is holomorphic in u for |Im u|<b by compact uniform absolute
convergence, using thermal convergence at a positive lower bound on
Re x and Re y and nonnegative shifted chiral energies of nonvacua.
The vacuum is separate. The same argument applies after S because
1/x and 1/y still have positive real parts. Thus S extends by the
identity theorem to u=i(x-y)/2 at b=(x+y)/2 for all real x,y>0.
The eta transformation eta(i/x)=sqrt(x) eta(ix) gives

    F(x,y) = F(1/x,1/y)/sqrt(x*y).

## Uniform bounds

Set s=1/r, g=11/4, d=exp[-2*pi*(r-s)*g]. For all nonvacua the
ratio of diagonal weights at r and s is <= d. Hence

    P(s,s) = r (V(r,r)+P(r,r))-V(s,s)
           <= r V(r,r) + r d P(s,s) - V(s,s)
    B = (r V(r,r)-V(s,s))/(1-r d) >= P(s,s).

The code verifies 1-r d > 0 for both choices. Since 1/l >= s and
t+J >= 0, P(1/l,s) <= P(s,s). This includes t=-J with equality
of the two weights. S now gives

    P(l,r) <= U = (V(1/l,s)+B)/sqrt(l*r)-V(l,r).

When t <= T and J >= K the exponent cost (l+r)t+(l-r)J is at
most (l+r)T+(l-r)K, as l<r. Every counted copy thus contributes
at least w(l,r;T,K). Positivity yields the integer bound floor(U/w).
The costs at the corners are 181/10 and 137/4 respectively.
All estimates are termwise on the entire allowed domain, including
endpoints and the infinite tail. Exchanging l and r uses t-J >= 0
for the dual estimate and replaces J by -J in the weight. V and the
prefactor are symmetric. This does not require P itself to be symmetric.
