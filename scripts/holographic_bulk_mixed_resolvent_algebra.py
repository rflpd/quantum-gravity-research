#!/usr/bin/env python3
"""Exact cyclic-word check of a mixed resolvent derivative."""
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'data/derived/holographic-bulk-ordered-replica-20261025/mixed-resolvent-v1.json'
NOTE='docs/holographic_bulk_mixed_resolvent_response_20261025.md'


def canonical(word):
    return min(word[i:]+word[:i] for i in range(len(word)))


def collect(terms):
    result=defaultdict(int)
    for coefficient,word in terms:
        result[canonical(word)]+=coefficient
    return {key:value for key,value in result.items() if value}


def derivative(terms,direction):
    result=[]
    for coefficient,word in terms:
        for i,symbol in enumerate(word):
            if symbol=='R':
                sign,replacement=-1,('R','rho'+direction,'R')
            elif symbol.startswith('rho') or symbol.startswith('X'):
                prefix='rho' if symbol.startswith('rho') else 'X'
                suffix=symbol[len(prefix):]
                sign,replacement=1,(prefix+''.join(sorted(suffix+direction)),)
            else:
                raise ValueError(symbol)
            result.append((coefficient*sign,word[:i]+replacement+word[i+1:]))
    return result


def main():
    if DEST.exists():
        raise SystemExit('Frozen receipt exists; do not overwrite.')
    original=[(1,('X','R','X','R'))]
    direct=collect(derivative(derivative(original,'A'),'B'))
    reverse=collect(derivative(derivative(original,'B'),'A'))
    # Independent candidate MR1, expanded from its normalized trace words.
    rows=[(2,('XAB','X')),(2,('XA','XB')),
          (-2,('XA','rhoB','X')),(-2,('XA','X','rhoB')),
          (-2,('XB','rhoA','X')),(-2,('XB','X','rhoA')),
          (-2,('rhoAB','X','X')),
          (2,('rhoA','rhoB','X','X')),
          (2,('rhoB','rhoA','X','X')),
          (2,('rhoA','X','rhoB','X'))]
    expanded=[(c,tuple(v for symbol in word for v in (symbol,'R')))
              for c,word in rows]
    candidate=collect(expanded)
    checks={'mixed_derivative_matches_MR1':direct==candidate,
            'independent_derivative_order_agrees':direct==reverse,
            'adverse_omit_interleaved_density_term':direct!=collect(expanded[:-1]),
            'adverse_omit_mixed_state_response':direct!=collect(expanded[:6]+expanded[7:])}
    inputs=[NOTE,str(Path(__file__).resolve().relative_to(ROOT))]
    data={'created_utc':datetime.now(timezone.utc).isoformat(),
          'all_pass':all(checks.values()),'checks':checks,
          'cyclic_terms':{' '.join(k):v for k,v in sorted(direct.items())},
          'input_hashes':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs},
          'scope':'Exact noncommutative trace-word differentiation only. No continuum estimate, source value or gravitational channel is certified.',
          'numerical_source_campaign':False}
    if not data['all_pass']:
        print(json.dumps(data,indent=2))
        return 1
    DEST.parent.mkdir(parents=True,exist_ok=True)
    DEST.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'all_pass':data['all_pass'],'checks':checks,'cyclic_terms':len(direct)},indent=2))
    return 0


if __name__=='__main__':
    raise SystemExit(main())
