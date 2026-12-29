"""Optional reconstruction from only the selected mesh indices and spins."""
from fractions import Fraction
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_first_integer import derivative
from einstein_first_search import column
from einstein_rectangle80 import DEN, FILE, require


def rebuild(indices):
    """The numerical solve proposes data. The separate interval checks decide validity."""
    blocks = [(m, 55-m) for m in range(0,55,2)]
    a = R(21)/4
    p = 2*R.pi()
    q = (-p).exp()

    def features(t,j):
        return column(t+a,j,blocks,False)

    def solve(matrix, rhs):
        return matrix.mid().solve(rhs.mid(),algorithm='approx').entries()

    vac = M([[x-2*q*y+q*q*z] for x,y,z in zip(
        features(-a,0),features(1-a,1),features(2-a,0),strict=True)])
    points = [(R(e)/24+(R('0.00001') if e == 24*j or e == 66 else 0),j)
              for e,j in indices]
    weights = solve(M([features(*v) for v in points]).transpose(), -vac)
    counts = [2*int((w*(p*(t+a)).exp()/2+R('.5')).mid().floor().unique_fmpz())
              for w,(t,j) in zip(weights,points,strict=True)]
    require(min(counts)>0, 'positive counts')
    for _ in range(3):
        heat = [m*(-p*(t+a)).exp() for m,(t,j) in zip(counts,points,strict=True)]
        residual = vac + M([features(*v) for v in points]).transpose()*M([[h] for h in heat])
        # The public derivative helper appends three extra tests. Omit them.
        jac = M([derivative(t+a,j,blocks)[:-3] for t,j in points]).transpose()
        step = solve(jac,-residual)
        points = [((t+(s/h).mid()).mid(),j)
                  for (t,j),s,h in zip(points,step,heat,strict=True)]
    return sorted((int((t*DEN).mid().ceil().unique_fmpz()),j,m)
                  for (t,j),m in zip(points,counts,strict=True))


if __name__ == '__main__':
    with ctx.workdps(220):
        stored = [(int(e),j,int(m)) for e,j,m in json.loads(FILE.read_text())]
        selected = sorted((round(Fraction(24*e,DEN)),j) for e,j,_ in stored)
        require(len(set(selected)) == len(selected) == 406, 'basis')
        require(rebuild(selected) == stored, 'reconstruction')
        print('Rebuilt all 406 ticks and counts from the selected coarse index pairs.')
