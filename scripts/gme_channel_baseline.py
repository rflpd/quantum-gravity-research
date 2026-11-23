"""Independent exact CP-channel and two-qubit spectrum checks."""
import hashlib
import json
from pathlib import Path
import numpy as np


def unitary_choi(unitary):
    vector = np.asarray(unitary).reshape(-1)
    return np.outer(vector,vector.conj())


def choi_action(choi, rho):
    d = len(rho)
    product = choi@np.kron(np.eye(d),rho.T)
    return np.trace(product.reshape(d,d,d,d),axis1=1,axis2=3)


def partial_transpose(rho):
    return rho.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)


def partial_transpose_loop(rho):
    result = np.empty_like(rho)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    result[2*a+b,2*c+d] = rho[2*c+b,2*a+d]
    return result


def matrix_unit(i,j,d=4):
    result = np.zeros((d,d),dtype=complex)
    result[i,j] = 1
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/raw/gme-channel-sources-v1'
    receipts = json.loads((source/'receipts.json').read_text())['receipts']
    notebook = source/'completely-positive-time-evolution.ipynb'
    expected = next(r['sha256'] for r in receipts if r['name']==notebook.name)
    assert hashlib.sha256(notebook.read_bytes()).hexdigest()==expected
    n = json.loads(notebook.read_text())
    saved = float(n['cells'][22]['outputs'][0]['data']['text/plain'][0])
    paths = [Path(__file__),notebook,source/'receipts.json',root/'docs/gme_channel_baseline_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/gme-channel-baseline-v1'
    out.mkdir(exist_ok=False)
    constants = dict(G=6.674e-11,hbar=1.055e-34,mass=1e-14,d=.00045,dx=.00025,time=2.5)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,constants=constants),indent=2)+'\n')
    g,h,m,d,dx,t = [constants[k] for k in ('G','hbar','mass','d','dx','time')]
    distances = np.array([d,d+dx,d-dx,d])
    phases = g*m*m*t/(h*distances)
    unitary = np.diag(np.exp(1j*phases))
    choi = unitary_choi(unitary)
    rho = np.ones((4,4))/4
    final = choi_action(choi,rho)
    direct = unitary@rho@unitary.conj().T
    population_errors = []
    single_errors = []
    all_errors = []
    contraction_errors = []
    for i in range(4):
        for j in range(4):
            e = matrix_unit(i,j)
            actual = choi_action(choi,e)
            target = unitary@e@unitary.conj().T
            error = float(np.max(np.abs(actual-target)))
            all_errors.append(error)
            contraction_errors.append(float(np.max(np.abs(actual-np.einsum('aibj,ij->ab',choi.reshape(4,4,4,4),e)))))
            if i==j:
                population_errors.append(error)
            if (i^j) in (1,2):
                single_errors.append(error)
    pt = partial_transpose(final)
    spectrum = np.linalg.eigvalsh(pt)
    reduced = np.trace(final.reshape(2,2,2,2),axis1=1,axis2=3)
    schmidt = np.linalg.eigvalsh(reduced)
    negativity = abs(np.sin((phases[0]+phases[3]-phases[1]-phases[2])/2))/2
    predicted = np.sort(np.array([schmidt[0],schmidt[1],-np.sqrt(np.prod(schmidt)),np.sqrt(np.prod(schmidt))]))
    bad_e = matrix_unit(0,1)
    bad_product = choi@np.kron(np.eye(4),bad_e)
    bad_action = np.trace(bad_product.reshape(4,4,4,4),axis1=1,axis2=3)
    dephasing = sum(unitary_choi(matrix_unit(i,i)) for i in range(4))
    checks = dict(unitarity=float(np.max(np.abs(unitary.conj().T@unitary-np.eye(4)))),
        choi_minimum_eigenvalue=float(np.linalg.eigvalsh(choi).min()),
        trace_preservation=float(np.max(np.abs(np.trace(choi.reshape(4,4,4,4),axis1=0,axis2=2)-np.eye(4)))),
        choi_trace_error=float(abs(np.trace(choi)-4)),
        population_max_error=max(population_errors),single_coherence_max_error=max(single_errors),
        all_matrix_units_max_error=max(all_errors),index_contraction_max_error=max(contraction_errors),
        final_state_error=float(np.max(np.abs(final-direct))),
        partial_transpose_implementation_error=float(np.max(np.abs(pt-partial_transpose_loop(final)))),
        schmidt_spectrum_error=float(np.max(np.abs(predicted-spectrum))),
        analytic_negativity_error=float(abs(spectrum[0]+negativity)),
        saved_objective_difference=float(abs(saved-spectrum[0])),
        missing_transpose_error=float(np.max(np.abs(bad_action-unitary@bad_e@unitary.conj().T))),
        dephasing_population_error=max(float(np.max(np.abs(choi_action(dephasing,matrix_unit(i,i))-matrix_unit(i,i)))) for i in range(4)),
        dephasing_coherence_error=float(np.max(np.abs(choi_action(dephasing,bad_e)-unitary@bad_e@unitary.conj().T))),
        dephased_output_ppt_min=float(np.linalg.eigvalsh(partial_transpose(choi_action(dephasing,rho))).min()))
    precision_keys = ['unitarity','trace_preservation','choi_trace_error','population_max_error',
        'single_coherence_max_error','all_matrix_units_max_error','index_contraction_max_error',
        'final_state_error','partial_transpose_implementation_error','schmidt_spectrum_error',
        'analytic_negativity_error','dephasing_population_error']
    passed = (all(checks[k]<1e-12 for k in precision_keys) and checks['choi_minimum_eigenvalue']>-1e-12
        and checks['saved_objective_difference']<1e-6 and checks['missing_transpose_error']>.5
        and checks['dephasing_coherence_error']>.5 and checks['dephased_output_ppt_min']>=-1e-12)
    path = out/'matrices.npz'
    np.savez_compressed(path,unitary=unitary,choi=choi,initial=rho,final=final,partial_transpose=pt,
        ppt_spectrum=spectrum,schmidt_probabilities=schmidt,dephasing_choi=dephasing)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    results = dict(passed=bool(passed),checks=checks,phases=phases.tolist(),ppt_spectrum=spectrum.tolist(),
        analytic_negativity=float(negativity),saved_notebook_objective=saved,
        population_constraints=len(population_errors),single_coherence_constraints=len(single_errors),
        archive_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    (out/'checks.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
    print(json.dumps(results))


if __name__=='__main__':
    main()
