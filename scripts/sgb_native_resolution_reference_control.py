"""Small layout/diagnostic control; not a fitted solution or boundary test."""
import json
import mpmath as mp
import numpy as np
import sgb_native_resolution_benchmark as benchmark
from sgb_factored_infinity import layout, size


def main():
    source = json.loads(benchmark.FIELD.read_text())['parameters']
    benchmark.TARGET = source
    benchmark.FN = benchmark.physics.metric_function()
    benchmark.MAPPING = benchmark.physics.local_maps()[0]
    for n, lmax in ((22,26), (30,34)):
        parameters, offset = [source[0]], 1
        for (nr,na), (tr,ta) in zip(layout(26,30), layout(n,lmax)):
            block = np.array(source[offset:offset+nr*na], dtype=object).reshape(nr,na)
            target = np.full((tr,ta), '0', dtype=object)
            rows, columns = min(nr,tr), min(na,ta)
            assert all(mp.mpf(v) == 0 for v in block[rows:,:].flat)
            assert all(mp.mpf(v) == 0 for v in block[:rows,columns:].flat)
            target[:rows,:columns] = block[:rows,:columns]
            parameters.extend(target.ravel().tolist())
            offset += nr*na
        assert offset == len(source) and len(parameters) == size(n,lmax)
        benchmark.N, benchmark.LMAX = n, lmax
        benchmark.PARAMETERS = {'raw-0':parameters}
        for point in (('.137','.731'), ('.99983','.9917')):
            result = benchmark.evaluate(point)
            assert result['passed']
            assert all(mp.mpf(v) == 0 for values in result['pairs'].values()
                       for candidate in values.values() for group in candidate.values() for v in group)
        print(f'PASS: unchanged reference gives zero raw jet/equation errors at n={n}, L={lmax}; two points, 100/120 digits', flush=True)
    for level in ('low', 'high'):
        transform = np.load(benchmark.qr.build.maps.OUT/level/'transform.npz')['rounded']
        solution = np.zeros(transform.shape[1])
        solution[-1] = 1.
        columns = np.ones(transform.shape[1], dtype=np.longdouble)
        columns[-1] = np.longdouble(3)/8
        benchmark.initialize_recovery(level, solution, columns)
        for index in (0, transform.shape[0]//2, transform.shape[0]-1):
            result = benchmark.recovery.recover(index)
            with mp.workdps(120):
                expected = mp.nstr(mp.mpf(float(transform[index,-1]))*8/3,70)
            assert result['passed'] and result['parameter'] == expected
        print(f'PASS: level-specific map and exact-ratio unscaling at {level}, shape {transform.shape}', flush=True)


if __name__ == '__main__':
    main()
