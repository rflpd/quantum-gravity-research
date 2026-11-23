import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'.tools/pulsar-reconstruction-serial-v1/tempo2'
OUT = ROOT/'data/derived/pulsar-sep-build-serial-v1'


class SerialLibrary(unittest.TestCase):
    def test_receipt_and_symbols(self):
        receipt = json.loads((OUT/'checks.json').read_text())
        self.assertEqual(receipt['status'], 'LIBRARIES_BUILT')
        self.assertTrue(receipt['serial_checks']['no_openmp_symbols'])
        for path, digest in receipt['artifacts'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        for record in receipt['records']:
            self.assertEqual(record['returncode'], 0)
            self.assertEqual(hashlib.sha256((ROOT/record['log']).read_bytes()).hexdigest(), record['log_sha256'])
        symbols = subprocess.run(['nm', '-u', str(SOURCE/'.libs/libtempo2.a')], capture_output=True, check=True).stdout.decode()
        self.assertNotIn('GOMP_', symbols)
        self.assertNotIn(' U omp_', symbols)

    def test_link_interface_without_evaluating(self):
        code = b'''#include <type_traits>
#include <cfloat>
#include "tempo2.h"
static_assert(std::is_same<longdouble, long double>::value, "ABI type");
static_assert(LDBL_MANT_DIG >= 64, "Precision");
void (*volatile timing_entry)(pulsar*, int) = &formBatsAll;
int main() { return timing_entry == nullptr; }
'''
        with tempfile.TemporaryDirectory() as tmp:
            executable = str(Path(tmp)/'probe')
            command = ['g++', '-std=c++11', '-I'+str(SOURCE), '-x', 'c++', '-',
                       '-x', 'none', str(SOURCE/'.libs/libtempo2.a'),
                       str(SOURCE/'sofa/.libs/libsofa.a'), '-llapack', '-lblas',
                       '-lgfortran', '-lm', '-ldl', '-o', executable]
            result = subprocess.run(command, input=code, capture_output=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr.decode())
            result = subprocess.run([executable], capture_output=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == '__main__':
    unittest.main()
