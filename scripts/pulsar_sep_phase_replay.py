#!/usr/bin/env python3
"""Native control then 80/120-digit phase replay of exact hexadecimal inputs."""
from decimal import Decimal, localcontext
import json
from pathlib import Path
import subprocess
from pulsar_sep_stage import ROOT,digest

CAPTURE=ROOT/'data/derived/pulsar-sep-phase-v2'
OUT=ROOT/'data/derived/pulsar-sep-phase-replay-v1'


def hexdecimal(text):
    sign=-1 if text.startswith('-') else 1
    mantissa,exponent=text.lstrip('+-').lower().split('p')
    whole,_,fraction=mantissa.removeprefix('0x').partition('.')
    return Decimal(sign*int(whole+fraction,16))*Decimal(2)**(int(exponent)-4*len(fraction))


def replay(path,precision):
    with localcontext() as ctx:
        ctx.prec=precision
        lines=path.read_text().splitlines()
        header=lines[0].split(); fractional,n=int(header[0]),int(header[1])
        if fractional!=0 or n!=12474 or len(lines)!=2*n+1:
            raise ValueError('Unexpected capture')
        tref,f,f1,dop,dphase,period=map(hexdecimal,header[2:8])
        remove_mean=int(header[8]); rows=[]; expected=[]
        for i,line in enumerate(lines[1:n+1]):
            p=line.split()
            if int(p[0])!=i:
                raise ValueError('Order')
            rows.append((hexdecimal(p[1]),int(p[2]),hexdecimal(p[3]),hexdecimal(p[4])))
        for i,line in enumerate(lines[n+1:]):
            p=line.split()
            if p[:2]!=['R',str(i)]:
                raise ValueError('Residual order')
            expected.append(hexdecimal(p[2]))
        p0=rows[0][0]-tref
        p0=f/dop*p0+Decimal('0.5')*f1/dop*dop*p0**2+dphase
        calculated=[]
        for toe,turn,weight,error in rows:
            t=toe-tref
            phase=f/dop*t+Decimal('0.5')*f1/dop**2*t**2
            calculated.append((phase-p0-turn)*period)
        mean=sum(r*row[2] for r,row in zip(calculated,rows))
        if remove_mean:
            calculated=[r-mean for r in calculated]
        delta=[a-b for a,b in zip(calculated,expected)]
        norm=sum((d/row[3])**2 for d,row in zip(delta,rows)).sqrt()
        return calculated,dict(precision_digits=precision,
            max_phase_only_difference_ns=str(max(map(abs,delta))*1000),
            whitened_phase_only_difference_norm=str(norm),
            actual_weight_sum=str(sum(row[2] for row in rows)),
            input_rounding_undone=False)


def main():
    if OUT.exists():
        raise FileExistsError('Preserve replay')
    receipt=json.loads((CAPTURE/'checks.json').read_text())
    if receipt['status']!='CAPTURED_IDENTICAL':
        raise ValueError('Invalid instrumentation')
    for name,sha in receipt['outputs'].items():
        if digest(CAPTURE/name)!=sha:
            raise ValueError('Capture changed')
    OUT.mkdir()
    source=ROOT/'scripts/pulsar_sep_phase_native.cpp'; path=CAPTURE/'phase-2.tsv'
    result=dict(status='STARTED',hashes={str(p.relative_to(ROOT)):digest(p) for p in (source,path,Path(__file__))})
    try:
        command=['g++','-std=gnu++11','-O2',str(source),'-o',str(OUT/'native')]
        compile_result=subprocess.run(command,capture_output=True,text=True,timeout=60)
        (OUT/'compile.log').write_text(compile_result.stdout+compile_result.stderr)
        compile_result.check_returncode()
        proc=subprocess.run([str(OUT/'native'),str(path)],capture_output=True,text=True,timeout=30)
        (OUT/'native.log').write_text(proc.stdout+proc.stderr)
        result['native_returncode']=proc.returncode
        proc.check_returncode()
        result['native']=json.loads(proc.stdout)
        a,first=replay(path,80); b,second=replay(path,120)
        result.update(replay80=first,replay120=second,
                      max_precision_crosscheck_us=str(max(abs(x-y) for x,y in zip(a,b))),
                      status='REPLAYED_NO_MODEL_REFIT')
    except Exception as exc:
        result.update(status='FAILED',error=repr(exc));raise
    finally:
        with (OUT/'checks.json').open('x') as stream:
            json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
