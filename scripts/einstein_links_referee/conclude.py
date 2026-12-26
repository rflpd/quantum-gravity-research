from pathlib import Path
from flint import arb as R,ctx
import bounds
ctx.prec=256
log=Path(__file__).with_name('certify.log').read_text()
line=log.splitlines()[-1]
v,e=line.split('finite [')[1].rstrip(']').split('] [')
central,err=R(v),R(e)
l1=R(log.split(' l1 [')[1].split(']')[0])
assert 2*l1<R('1e23')
delta=err+bounds.boundJ+bounds.boundM
assert central-delta>R('3.26429860220e-8')
assert central+delta<R('3.26429860255e-8')
print('Full response strictly between 3.26429860220e-8 and 3.26429860255e-8')
