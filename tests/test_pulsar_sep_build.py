import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'.tools/pulsar-reconstruction-v1/tempo2'


class BuildPilot(unittest.TestCase):
    def test_artifacts_and_logs(self):
        receipt = json.loads((ROOT/'data/derived/pulsar-sep-build-headers-v1/checks.json').read_text())
        self.assertEqual(receipt['status'], 'LIBRARIES_BUILT')
        for path, digest in receipt['artifacts'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), digest)
        for row in receipt['records']:
            self.assertEqual(row['returncode'], 0)
            self.assertEqual(hashlib.sha256((ROOT/row['log']).read_bytes()).hexdigest(), row['log_sha256'])

    def test_precision_interface(self):
        code = b'''#include <type_traits>
#include <cfloat>
#include "tempo2.h"
static_assert(std::is_same<longdouble, long double>::value, "ABI type");
static_assert(LDBL_MANT_DIG >= 64, "Precision");
'''
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(['g++', '-std=c++11', '-I'+str(SOURCE), '-x', 'c++',
                                     '-c', '-', '-o', str(Path(tmp)/'probe.o')],
                                    input=code, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr.decode())


if __name__ == '__main__':
    unittest.main()
