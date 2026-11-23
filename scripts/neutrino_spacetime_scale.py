"""Conditional Eq66/68 upper envelope, not a validated quantum-gravity model."""
import hashlib
import json
from pathlib import Path


def main():
    source=Path('data/raw/neutrino-identifiability-v1/spacetime2026v3.pdf')
    expected='f75711c15691cf2e78104af488564eceb4d315d1337642185807a7b127670967'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==expected
    a=1e-28  # Paper's representative deformation length, eV^-1.
    tp=1e-28  # Paper's rounded Planck time in eV^-1.
    dm2=2.517e-3
    length=12742e3/1.973269804e-7  # Full Earth diameter in eV^-1.
    rows=[]
    for energy in [1e9,3e9,1e10,1e11]:
        # |s*a*E|<1 and chi=(s+1)^2 imply this generous boundary envelope.
        chi_max=(1+1/(a*energy))**2
        gamma=chi_max*tp*a*a*dm2**4/(16*energy**4)
        exponent=gamma*length
        assert exponent>0 and exponent<1e-70
        rows.append(dict(energy_ev=energy,chi_upper_envelope=chi_max,
                         gamma_ev=gamma,damping_exponent_upper=exponent,
                         minimum_enhancement_for_0_01_exponent=.01/exponent))
    report=dict(scope='Conditional evaluation of printed Eqs66,68; no data limit or model validation',
        source_sha256=expected,assumptions=dict(a_ev_inverse=a,tp_ev_inverse=tp,
        dm2_ev_squared=dm2,baseline_m=12742e3,perturbative_boundary='|s*a*E|=1; generous envelope, not controlled expansion point'),
        rows=rows,runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out=Path('data/derived/neutrino-spacetime-scale-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
