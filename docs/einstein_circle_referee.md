First isolated verdict — verified, conditional on the stated hypotheses. Only the brief, quota instructions, two requested skills and quota telemetry were used. No feedback, solver, project research sources or delegation.

Write Y=Re B, x=1/(2D), l=x+it, r=B-l, y=Y-x. Directly from the circle,
 Y >= b/K ~ D^(1/2)/8,   |B|^2/Y <= bK = D/2+O(D^(1/4)),
since K~2D^(1/4). Thus y is positive and grows uniformly. For |t|<=1/2 let alpha=Re(1/l), beta=Re(1/r). Then
 1/alpha=x+t^2/x <= D/2+x,
 1/beta=|B-l|^2/y <= (|B|^2/Y)(1+O(1/Y)) <= D/2+O(D^(1/2)).
Here |B|>=Y. The Fourier weight costs exp(pjx)=exp(CD/2).

Integrate exp(pjl)F(l,r) dt over [-1/2,1/2]. Absolute majorization by P(x,y) permits projection term by term, including zero levels. The spin lattice selects T_j(B). W has frequencies only 0,+1,-1 along this line, so contributes zero for j>=2. By inversion this is the integral of exp(pjl) times H(l,r)+P(1/l,1/r)/(sqrt(l)sqrt(r)), where H=W(1/l,1/r)/(sqrt(l)sqrt(r)).

For u=min(alpha,1), v=min(beta,1), the absolute value of the transformed P numerator is at most
 P(u,v) <= F(u,v) = F(1/u,1/v)/sqrt(uv)
 <= [exp(C(1/u+1/v))+P(1,1)]/sqrt(uv).
This uses positivity and monotonicity of P and W>=0 on positive reals. The exponent sum 1/u+1/v <= D+O(sqrt D), with all root factors at worst polynomial. Thus the integrated P term costs at most exp(3CD/2+O(sqrt D)).

The whole real t integral of exp(pjl)H(l,r) equals I_j(B). Indeed the Gaussian integral gives
 integral_0^infty L(s)exp(-pws)ds = (exp(C/w)-exp((C-p)/w))/sqrt(2w)
for Re w>0 with principal roots. H is the Fourier transform (kernel exp(-2 pi i t h)) of the density of h=U-V from 2L(U)L(V)exp(-p(xU+(B-x)V))dU dV on the positive quadrant. The density is integrable and continuous at j, since L(s)=O(sqrt s) at zero and grows at most exponentially in sqrt s at infinity, with positive damping x,y. Inversion at j and multiplication by exp(pjx) give precisely the claimed integral, with unit Jacobian.

For either ray |t|>=1/2, Re(1/l)<=4x, Re(1/r)<=1/y. The integral representation of 1-exp(-p/w) bounds its modulus by p/|w|. Hence
 |H| <= p^2 exp(C(4x+1/y)) |t|^(-3/2)y^(-3/2).
This proves Fourier integrability (the middle is continuous) and bounds both discarded rays together by 4 sqrt(2) p^2 exp(pjx+C(4x+1/y)) y^(-3/2), including near t=Im B. Combining the errors gives the uniform estimate for any fixed bound in the O(1) for b.
