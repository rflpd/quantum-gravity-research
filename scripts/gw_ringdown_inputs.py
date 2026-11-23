"""Strict, gap-aware input helpers shared by ringdown fitting and tests."""

import hashlib
import io
import tarfile

import h5py
import numpy as np


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def archive_member(path, name, maximum_bytes=10_000_000):
    with tarfile.open(path, "r:gz") as archive:
        item = archive.getmember(name)
        if not item.isfile() or item.size > maximum_bytes:
            raise ValueError("Expected bounded regular reference member")
        return archive.extractfile(item).read()


def reference_sample(path, name):
    payload = archive_member(path, name)
    values = np.genfromtxt(io.BytesIO(payload), names=True)
    if values.shape != ():
        raise ValueError("Expected exactly one published reference sample")
    return {key: float(values[key]) for key in values.dtype.names}, hashlib.sha256(payload).hexdigest()


def mask_window(group, mask_name, names_name, start, stop):
    mask = group[mask_name]
    origin, spacing = float(mask.attrs["Xstart"]), float(mask.attrs["Xspacing"])
    if not np.isfinite([start, stop, origin, spacing]).all() or stop <= start or spacing <= 0:
        raise ValueError("Invalid quality interval")
    left = int(np.floor((start - origin) / spacing))
    right = int(np.ceil((stop - origin) / spacing))
    if left < 0 or right > len(mask) or left >= right:
        raise ValueError("Requested quality interval outside coverage")
    values = mask[left:right]
    names = [value.decode() if isinstance(value, bytes) else str(value) for value in group[names_name][:]]
    return {name: bool(np.all(values & (1 << i))) for i, name in enumerate(names)}


def read_strain_window(path, start, stop, expected_fs):
    with h5py.File(path, "r") as file:
        strain = file["strain/Strain"]
        origin, spacing = float(strain.attrs["Xstart"]), float(strain.attrs["Xspacing"])
        if spacing != 1 / expected_fs or stop <= start:
            raise ValueError("Invalid strain window or sampling rate")
        left = int(np.ceil((start - origin) / spacing))
        right = int(np.ceil((stop - origin) / spacing))
        if left < 0 or right > len(strain) or left >= right:
            raise ValueError("Strain window outside coverage")
        values = strain[left:right]
        if not np.isfinite(values).all():
            raise ValueError("Nonfinite data inside requested strain window")
        time = origin + np.arange(left, right) * spacing
        quality = mask_window(file["quality/simple"], "DQmask", "DQShortnames", start, stop)
        if not all(quality.get(key, False) for key in ("DATA", "CBC_CAT1", "CBC_CAT2", "CBC_CAT3")):
            raise ValueError("Requested strain window fails required CBC quality flags")
        injections = mask_window(file["quality/injections"], "Injmask", "InjShortnames", start, stop)
    return time, values, {"requested_gps_seconds": [start, stop], "sample_indices": [left, right],
                          "quality": quality, "injections": injections, "samples": len(values)}
