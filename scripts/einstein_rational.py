"""Standard-library replication of the referee's asymmetric thermal bound."""
from fractions import Fraction as F
from math import isqrt

D = 10**40


def rounded(x, up):
    return F(-((-x*D)//1) if up else (x*D)//1,D)


def atan_inv(k,up):
    # Even last power index gives an upper sum, odd gives a lower sum.
    return sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(31 if up else 32))


def pi(up):
    return rounded(16*atan_inv(5,up)-4*atan_inv(239,not up),up)


def exp_pi(mult,up):
    if mult<0:
        return 1/exp_pi(-mult,not up)
    x = mult*pi(up)/512
    if not 0<=x<=1:
        raise ValueError('Taylor range')
    total = term = F(1)
    for i in range(1,41):
        term = term*x/i
        total += term
    if up:
        total += term*x/41*F(42,41)
    total = rounded(total,up)
    for _ in range(9):
        total = rounded(total*total,up)
    return total


def vacuum(l,r,up):
    return (exp_pi(F(21,4)*(l+r),up)*(1-exp_pi(-2*l,not up))
            *(1-exp_pi(-2*r,not up)))


def sqrt(x,up):
    return F(isqrt(int(x*D*D))+int(up),D)


def certificate():
    d = 8*vacuum(8,8,True)
    denom = 1-8*exp_pi(-2*F(63,8)*F(11,4),True)
    if denom<=0:
        raise ArithmeticError('diagonal bound')
    d /= denom
    low = sqrt(F(17,16),False)*vacuum(17,F(1,16),False)-vacuum(F(1,17),16,True)
    bad = exp_pi(-F(2,3),True)*sqrt(F(17,8),True)*(vacuum(17,F(1,8),True)+d)
    tail = exp_pi(-2*(1024-F(21,4))/306,True)*sqrt(F(18,8),True)*(vacuum(18,F(1,8),True)+d)
    answer = low-bad-tail
    if answer<=55489*10**116:
        raise ArithmeticError('bound failed')
    return answer


if __name__=='__main__':
    print('Certified weighted lower bound exceeds',certificate()//1)
