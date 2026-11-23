# Finite Coherence-Error CP Bound

Keep the fixed unitary/initial state from the exact baseline. Assume a CP,
trace-preserving map that preserves every basis projector EXACTLY. Its channel
is Schur multiplication by C>=0, diag(C)=1. Remove the known unitary phases
to obtain correlation matrix D. Suppose every single-bit-flip edge obeys
|D_ij-1|<=epsilon (complex error, not visibility alone), simultaneously.

For opposite vertices i,j choose common neighbor k. Unit Gram vectors give

    D_ij-1 = (D_ik-1)+(D_kj-1)+<v_i-v_k,v_j-v_k>.

Both difference-vector norms are at most sqrt(2epsilon), so
|D_ij-1|<=4epsilon, also bounded by2. With initial |++>, the difference from
the ideal output has eight directed edge entries and four directed opposite
entries, each divided by4. Its Frobenius norm, unchanged by partial transpose,
is at most B=sqrt((8epsilon^2+4min(2,4epsilon)^2)/16).
Weyl's inequality and operator norm<=Frobenius norm imply

    lambda_min(actual partial transpose) <= -N_ideal+B.

Strict negativity certifies output entanglement under these assumptions. For
epsilon<=.5, B=3epsilon/sqrt(2); certification needs epsilon<N_ideal*sqrt(2)/3.
This is an elementary sufficient bound, not an optimal threshold or new theorem.

Test fixed dephasing mixtures C=(1-p)uu^dagger+pI with p=[0,.0005,.03,.05,1]
and real planar Gram vectors at angles[0,t,t,2t], t=[.001,.03,.1,.5]. Verify
CP/normalization, the opposite-entry bound, output Frobenius bound and eigenvalue
bound to1e-12; verify mixture eigenvalue -(1-p)N_ideal+p/4. The p=1control must
not certify entanglement. Larger p failing the sufficient bound must NOT be
classified as separable unless its actual state shows that.

Amplitude bound a and phase bound b<=pi imply complex edge error <=a+2sin(b/2)
for relative factor mu*exp(i*delta), 0<=mu<=1, 1-mu<=a, |delta|<=b.
Require simultaneous calibrated intervals before substituting real measurements.
Exact population preservation, input preparation, fixed phases and transfer
assumptions remain unverified experimentally. No solver/data inference.
