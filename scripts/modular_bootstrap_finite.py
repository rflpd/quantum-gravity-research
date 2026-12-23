"""Certify a finite bound from the pre-existing P=200 continuation."""
import hashlib
import json
from modular_bootstrap_certificate import certify
from modular_bootstrap_fast import ROOT

def run():
    data = (ROOT/'tail-320.json').read_bytes()
    source = json.loads(data)
    row = source['adjacent'][-1]
    if (source['c'],row['P'])!=(64,200):
        raise ValueError('wrong source case')
    result = certify(64,row,10*row['P'])
    result['source_sha256'] = hashlib.sha256(data).hexdigest()
    # External benchmark appears only in the comparison after certification.
    result['implies_table_1_ceiling'] = (
        int(result['upper_numerator'])*10**9 <= 8087718997*result['denominator'])
    print(result,flush=True)
    (ROOT/'strict-p200.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    run()
