from flint import arb as R,ctx
ctx.prec=192
A=2*R.pi()*R('10.5').sqrt()
t=2*R.pi()*115/500
assert A<R('20.4') and t>R('1.445')
assert t-A/40>R('.93') and 2*t-A/40>R('2.38')
# j>=420: maximize -2.38*s^2 +21.4*s over all s, then subtract s>=m.
assert R('21.4')**2/(4*R('2.38'))<49
# m>=20: -2.38*s^2+20.4*s <= -544-(m-20)
assert -238*400+2040*20 == -54400
assert (-R('.93')).exp()<R(1)/2
# sum_{r,u>=0} 2^(-r-u) (j0+r+(m0+u)^2)
def moment(j0,m0):
    return 4*(j0+1+m0*m0+2*m0+3)
boundJ=48*R('1e23')*moment(420,0)*(204-R('.93')*420+49).exp()
boundM=48*R('1e23')*moment(23,20)*(204-R('.93')*23-544).exp()
print('J tail',boundJ.str(12),'M tail',boundM.str(12))
assert boundJ+boundM<R('1e-30')
