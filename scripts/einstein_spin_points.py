"""E115. Add pointwise positivity to the E113–114 moment problem."""
from hashlib import sha256
import json
from flint import arb as R, ctx
from einstein_seed_norm import COUNT
from einstein_spin_cost import TABLE, unpack, weighted_rows, expand, limits, local
from einstein_spin_control import solve, average, PACKETS

POINTS=TABLE.with_name('spin-points.json')
WITNESSES=TABLE.with_name('spin-witness.json')


def observations():
    assert sha256(POINTS.read_bytes()).hexdigest()=='bfe2969cb42f01b17ae30c0706f972423a8fdedea45d055f2f54fa47b34602ea'
    table=unpack(POINTS)
    assert set(table)=={f'{s}/{j}' for s in ('3.01','3.05','3.1','3.25','3.5','4')
                        for j in range(3)}
    # E28 tail with t*u <= 36. The inverse only uses the original band.
    z=16*R.pi()**2*36
    tail=1000*z**225/R(450).fac()/(1-z/(451*452))
    assert tail<R('4e-153')
    assert tail*(1+8*R('1e72'))+8*R('1e28')*R('2e-57')<R('2e-28')
    return table


def verify(rows,points,witness,fixed):
    weights={int(i):v for i,v in witness['weights'].items()}
    factors=[(str(12+i),v) for i,v in enumerate(expand(weights))]
    factors.append(('threshold',R(witness['mult'])))
    for key,v in witness['points'].items():
        assert key in points and R(v)>0
        factors.append((key,R(v)))
    raw,tip,cols,err=weighted_rows(rows|points,factors)
    caps=[]
    band=[R(0),tip.upper()]
    for j,col in enumerate(cols):
        lo,hi=limits(local(col,j,6,9),err,2048)
        caps.append(max(-lo,hi))
        p=local(col,j,R(11)/4,3)
        band.append(limits(p,err,1024)[1])
        if j==0:
            anchor=p(R(-1))+R(0,err)
    value=raw+(COUNT*anchor if fixed else R('1.028e21')*max(band))
    bound=-value/max(caps)
    print('fixed' if fixed else 'free','raw, band max, caps, cost',
          *(x.str(10) for x in [raw,max(band),*caps,bound]))
    assert bound>R('6.54e28' if fixed else '3.34e28')
    return bound


def replay_points(rows,points):
    width=R(1)/10000
    weights=solve(width,rows)[:7]
    result={}
    for key in points:
        raw,_,cols,err=weighted_rows(points,[(key,R(1))])
        base=raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err))
        polys=[local(col,j,6,9) for j,col in enumerate(cols)]
        result[key]=base+10**26*sum(sign*w*(average(polys[j],ix,width)+R(0,err))
                                    for w,(j,ix,sign) in zip(weights,PACKETS))
    for t in ('3.01','3.05','3.1','3.25','3.5','4'):
        print(t,*(result[f'{t}/{j}'].str(8) for j in range(3)))
    assert result['3.05/1'] < -R('5.51e25')
    assert result['3.05/2'] < -R('8.17e25')
    assert result['3.1/0'] < -R('6e21')
    return result


if __name__=='__main__':
    ctx.dps=225
    rows,points=unpack(),observations()
    fixed,free=json.loads(WITNESSES.read_text())
    verify(rows,points,fixed,True)
    verify(rows,points,free,False)
    replay_points(rows,points)
