import io
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest

import h5py
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from gw_ringdown_inputs import archive_member, read_strain_window


class RingdownInputTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "strain.h5"
        with h5py.File(self.path, "w") as file:
            strain = file.create_dataset("strain/Strain", data=np.arange(32, dtype=float))
            strain.attrs.update(Xstart=100., Xspacing=.25)
            for group, mask, names, labels, value in (
                ("quality/simple", "DQmask", "DQShortnames", ["DATA", "CBC_CAT1", "CBC_CAT2", "CBC_CAT3"], 15),
                ("quality/injections", "Injmask", "InjShortnames", ["NO_CBC_HW_INJ", "NO_CW_HW_INJ"], 1)):
                data = file.create_dataset(f"{group}/{mask}", data=np.full(8, value, dtype=np.uint32))
                data.attrs.update(Xstart=100., Xspacing=1.)
                file.create_dataset(f"{group}/{names}", data=np.array(labels, dtype="S20"))

    def test_half_open_sample_window_and_injection_disclosure(self):
        times, data, flags = read_strain_window(self.path, 101.1, 103., 4)
        np.testing.assert_array_equal(times, np.arange(101.25, 103, .25))
        np.testing.assert_array_equal(data, np.arange(5, 12))
        self.assertFalse(flags["injections"]["NO_CW_HW_INJ"])

    def test_gap_inside_window_rejected(self):
        with h5py.File(self.path, "r+") as file:
            file["strain/Strain"][8] = np.nan
        with self.assertRaisesRegex(ValueError, "Nonfinite"):
            read_strain_window(self.path, 101, 104, 4)

    def test_gap_outside_window_is_not_zero_filled(self):
        with h5py.File(self.path, "r+") as file:
            file["strain/Strain"][31] = np.nan
        _, data, _ = read_strain_window(self.path, 101, 104, 4)
        self.assertEqual(len(data), 12)

    def test_partial_second_bad_quality_rejected(self):
        with h5py.File(self.path, "r+") as file:
            file["quality/simple/DQmask"][3] = 1
        with self.assertRaisesRegex(ValueError, "quality"):
            read_strain_window(self.path, 101, 103.1, 4)

    def test_outside_coverage_and_wrong_rate_rejected(self):
        for start, stop, rate in ((99, 103, 4), (101, 109, 4), (101, 104, 8)):
            with self.subTest(start=start, stop=stop, rate=rate), self.assertRaises(ValueError):
                read_strain_window(self.path, start, stop, rate)

    def test_archive_regular_member_only(self):
        path = Path(self.directory.name) / "reference.tar.gz"
        with tarfile.open(path, "w:gz") as archive:
            regular = tarfile.TarInfo("reference.txt")
            regular.size = 3
            archive.addfile(regular, io.BytesIO(b"123"))
            link = tarfile.TarInfo("link.txt")
            link.type = tarfile.SYMTYPE
            link.linkname = "reference.txt"
            archive.addfile(link)
        self.assertEqual(archive_member(path, "reference.txt"), b"123")
        with self.assertRaises(ValueError):
            archive_member(path, "link.txt")
        with self.assertRaises(ValueError):
            archive_member(path, "reference.txt", maximum_bytes=2)


if __name__ == "__main__":
    unittest.main()
