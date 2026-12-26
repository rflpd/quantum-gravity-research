"""E64. Ball checks of the explicit large-spin bounds. See proof for quantifiers."""
from flint import arb as R, ctx


def constants():
    D = R(16000)
    p = 2*R.pi()
    C = p*21/8
    k = R(21)/8
    j = k*D*D
    ratio = k.sqrt()
    alpha, beta = p*R(10.5).sqrt(), p*R(6.5).sqrt()
    slope = (alpha*alpha+beta*beta)/12+alpha/(2*j.sqrt())+1/(2*j)
    b = D/14+60/p
    # Increase in |B|²/Re B when B is shifted to B-d+ix.
    d = 1/(2*D)
    change = (7*b*d+R(7)/2+R(1)/4)/(D/98-d)
    spare = C/2-28*(R(4)/3).log()
    loss = 100*C+100+60*D.log()
    if not (j == 672000000 and slope < 60 and change < 1 and 7*60/p < 67
            and spare > 60/D and spare*D-loss > 100):
        raise ArithmeticError('circle or transfer')

    def floor_rate(s, t):
        # Sturm comparison for degree floor(14D), deleting one direction.
        freq = ((56-1/D-(p/14)*t*t)*(p/14)).sqrt()
        return (t-s-R(1)/500)*freq/(R.pi()*ratio)-2/(ratio*D)

    interior = floor_rate(R(2)/5, R(3)/5)
    near = floor_rate(R(0), 1/R(24).sqrt())
    length = 2*(R(1)/5).asin()
    ceiling = length*(R(2).sqrt()+33/(ratio*D))/R.pi()+1/(ratio*D)
    if not (interior > R('0.194') and near > R('0.198') and ceiling < R('0.182')):
        raise ArithmeticError('spacing')
    return interior, near, ceiling, spare*D-loss


if __name__ == '__main__':
    ctx.dps = 60
    print('interior, threshold, proposed maximum, log margin')
    print(*(x.str(12) for x in constants()))
