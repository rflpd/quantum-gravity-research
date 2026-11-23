"""Descriptive comparison of all frozen resolutions, not fit qualification."""
import argparse
from decimal import Decimal, localcontext
import hashlib
import io
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-native-resolution-comparison-v1'
LEVELS = ('low','baseline','high')
LABELS = ('raw-0','raw-1','corrected-0','corrected-1')
FIELD = 'data/derived/sgb-manufactured-field-v1/report.json'
PROTOCOL = 'docs/sgb_native_fresh_probe_protocol.json'
HASHES = {}


def digest(path):
    key = str(path.relative_to(ROOT))
    if key not in HASHES:
        with path.open('rb') as stream:
            HASHES[key] = hashlib.file_digest(stream,'sha256').hexdigest()
    return HASHES[key]


def checked(path):
    report = json.loads(path.read_text())
    digest(path)
    for name, value in report.get('hashes',{}).items():
        assert digest(ROOT/name) == value, name
    return report


def peak(values):
    values = [Decimal(v).copy_abs() for v in values]
    assert all(v.is_finite() for v in values)
    return max(values)


def compare_rows(previous, current, label, key):
    assert len(previous) == len(current) and previous
    old = [r['pairs']['120'][label][key] for r in previous]
    new = [r['pairs']['120'][label][key] for r in current]
    assert all(len(a) == len(b) for a,b in zip(old,new))
    before, after = list(map(peak,old)), list(map(peak,new))
    with localcontext() as context:
        context.prec = 100
        difference = max(abs(Decimal(a)-Decimal(b)) for aa,bb in zip(old,new) for a,b in zip(aa,bb))
    return dict(points=len(old), new_smaller=sum(a<b for a,b in zip(after,before)),
                equal=sum(a==b for a,b in zip(after,before)),
                new_larger=sum(a>b for a,b in zip(after,before)),
                previous_max=str(max(before)), new_max=str(max(after)),
                max_component_error_change=str(difference))


def plot(summary, epsilon):
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9})
    fig, axes = plt.subplots(1,2,figsize=(11,4.5),constrained_layout=True)
    colors = dict(low='#0072B2',baseline='#D55E00',high='#009E73')
    for level in LEVELS:
        for arm in ('raw','corrected'):
            equal = summary[level]['fresh_repeats'][arm]
            for run in ((0,) if equal else (0,1)):
                label = f'{arm}-{run}'
                values = [summary[level]['fresh30'][f'horizon-{e}'][label]['ingoing_error'] for e in epsilon]
                assert all(v > 0 for v in values), 'Zero errors require a separately documented log-plot treatment'
                name = f'{level} {arm} '+('(both runs)' if equal else f'run {run}')
                style = '--' if arm == 'raw' else '-'
                axes[0].plot(list(map(float,epsilon)),values,style,marker='o',color=colors[level],label=name)
                if arm == 'corrected':
                    axes[1].plot(list(map(float,epsilon)),values,'-',marker='o',color=colors[level],label=name)
    axes[0].set_yscale('log')
    axes[0].set_title('Raw and horizon-corrected fits')
    axes[1].set_title('Corrected fits only')
    axes[1].set_ylim(bottom=0)
    axes[1].ticklabel_format(axis='y',style='sci',scilimits=(0,0))
    for ax in axes:
        ax.set_xscale('log')
        ax.invert_xaxis()
        ax.set_xlabel(r'Relative horizon offset $\epsilon = r/r_+ - 1$')
        ax.set_ylabel('Maximum ingoing-component error')
        ax.grid(True,which='major',alpha=.25)
        ax.legend(fontsize=7,loc='best')
    fig.suptitle('Manufactured benchmark: three-resolution comparison',fontsize=12)
    buffer = io.BytesIO()
    fig.savefig(buffer,format='png',dpi=150,metadata={'Software':f'matplotlib {matplotlib.__version__}'})
    plt.close(fig)
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    digest(Path(__file__))
    protocol = checked(ROOT/PROTOCOL)
    resolution = checked(ROOT/'docs/sgb_native_resolution_protocol.json')
    digest(ROOT/FIELD)
    source, summary = {}, {}
    for level in LEVELS:
        base = ROOT/'data/derived'
        if level == 'baseline':
            design = base/'sgb-native-paired-design-v1'
            qr = base/'sgb-native-paired-qr-v1'
            benchmark = base/'sgb-native-paired-benchmark-v1'
            fresh = base/'sgb-native-fresh-probes-v2'
        else:
            design = base/'sgb-native-resolution-design-v1'/level
            qr = base/'sgb-native-resolution-qr-v1'/level
            benchmark = base/'sgb-native-resolution-benchmark-v1'/level
            fresh = base/'sgb-native-resolution-fresh-v1'/level
        receipt = checked(design/'replay.json')
        assert receipt['passed'] and receipt['returncode'] == 0
        assert receipt['array_sha256'] == digest(design/'design.npz')
        assert receipt['final_arrays_compared'] and receipt['report_compared']
        if 'attempt' in receipt:
            path = ROOT/receipt['attempt']
            attempt = checked(path)
            assert digest(path) == receipt['attempt_sha256']
            assert attempt['passed'] and attempt['returncode'] == 0
            assert attempt['input_hashes_before'] == attempt['input_hashes_after']
            for name,value in attempt['input_hashes_before'].items():
                assert digest(ROOT/name) == value
            assert digest(path.parent/'output.log') == attempt['output_sha256']
        audit = checked(qr/'comparison.json')
        inspected, extra = checked(benchmark/'report.json'), checked(fresh/'report.json')
        assert inspected['passed'] and extra['passed']
        if level != 'baseline':
            for result in (inspected,extra):
                assert result['level'] == level
                assert result['n'] == resolution['levels'][level]['n']
                assert result['lmax'] == resolution['levels'][level]['lmax']
        assert inspected['hashes'][FIELD] == extra['hashes'][FIELD] == digest(ROOT/FIELD)
        assert extra['hashes'][PROTOCOL] == digest(ROOT/PROTOCOL)
        assert len(inspected['rows']) == 18 and len(extra['rows']) == 30
        for i,row in enumerate(extra['rows']):
            assert checked(fresh/f'point-{i}.json') == row
        repeats = {arm:all(r['pairs']['120'][f'{arm}-0'] == r['pairs']['120'][f'{arm}-1']
                          for r in extra['rows']) for arm in ('raw','corrected')}
        if 'repeated_fields_equal' in extra:
            assert repeats == extra['repeated_fields_equal']
        fits = {}
        for label in LABELS:
            fit = checked(qr/label/'report.json')
            assert fit == audit['reports'][label]
            assert fit['driver'] == 'gelsy' and fit['cutoff'] == 1e-11
            assert fit['free'] == receipt['columns_compared']
            fits[label] = {k:fit[k] for k in ('rank','free','normalized_max','residual_l2','stationarity_max')}
        summary[level] = dict(degrees=resolution['levels'][level],fits=fits,
                              inspected18=inspected['maxima'],fresh30=extra['maxima'],
                              fresh_repeats=repeats,replay_backend=receipt.get('backend','not recorded in receipt'))
        source[level] = dict(inspected18=inspected['rows'],fresh30=extra['rows'],
                             offgrid18=[r for r in extra['rows'] if r['mode']=='offgrid'],
                             horizon12=[r for r in extra['rows'] if r['mode']=='horizon'])
    comparisons = {}
    for previous,current in zip(LEVELS,LEVELS[1:]):
        groups = {}
        for group in source[previous]:
            old,new = source[previous][group],source[current][group]
            keys = ('x','u') if group == 'inspected18' else ('mode','coordinate','u')
            assert [tuple(r[k] for k in keys) for r in old] == [tuple(r[k] for k in keys) for r in new]
            measures = ('jet_error','equation_error') if group == 'inspected18' else ('jet_error','equation_error','ingoing_error')
            groups[group] = {label:{key:compare_rows(old,new,label,key) for key in measures} for label in LABELS}
        comparisons[f'{previous}-to-{current}'] = groups
    png = plot(summary,protocol['horizon_epsilon_decimal'])
    report = dict(summary=summary,comparisons=comparisons,passed=True,
                  plot_sha256=hashlib.sha256(png).hexdigest(),matplotlib=matplotlib.__version__,
                  hashes=dict(sorted(HASHES.items())),
                  scope='All3resolutions and all4fits retained. Pointwise peak comparisons use saved decimal errors; no winner selection, error extrapolation, general convergence or physical qualification. Plot is coordinate-dependent manufactured error, not observational data.')
    if args.verify:
        assert json.loads((OUT/'report.json').read_text()) == report
        assert (OUT/'horizon-errors.png').read_bytes() == png
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'horizon-errors.png').write_bytes(png)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=True,levels=list(LEVELS),plot_sha256=report['plot_sha256'],
                         corrected18={k:v['inspected18']['corrected-0']['equation'] for k,v in summary.items()}),indent=2),flush=True)


if __name__ == '__main__':
    main()
