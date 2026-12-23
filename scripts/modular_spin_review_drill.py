"""Lead only. Prepare two anonymized controls. Keep the key out of the packets."""
from decimal import Decimal,localcontext
from pathlib import Path
from modular_spin_review_case import prepare
import sys,json

def build(data):
    with localcontext() as context:
        context.prec=550
        original=[Decimal(v) for v in data['coeff']]
        altered=original.copy()
        altered[0]+=Decimal('0.00005')
        packets=[]
        for factor,case in [(7,altered),(3,original)]:
            encoded=[str(factor*v) for v in case]
            packets.append(prepare(dict(P=80,coeff=encoded)))
        return packets

if __name__=='__main__':
    src=Path(__file__).resolve().parents[1]/'data/derived/spin-pilot/band-80-12-dense4.json'
    dest=Path(sys.argv[1])
    for tag,packet in zip(('A','B'),build(json.loads(src.read_text()))):
        (dest/(tag+'.json')).write_text(json.dumps(packet,indent=2)+'\n')
