# External Quartic Coefficient Corroboration

## Result

Our calculated axial quartic response agrees with a separately supplied
pyRing coefficient payload at its six-decimal tabulated precision. Its
zero-spin 220 coefficient is `-0.079381-0.057608i`. The older source action
has canonical alpha1=-b1, so our derivative must change sign for this
comparison; no factor was fitted.

All six retained refined numerical derivatives pass the componentwise
rounding tolerance 5e-7. Table 2 of
[2307.07431v2](https://arxiv.org/html/2307.07431v2) also reports the compatible
coarser value `-0.079-0.058i` for this entry. Its described calculation uses
a perturbed Teukolsky/Leaver method with a shooting crosscheck. This provides
external support for our coefficient, not an independent observation.

The earlier `(0.22,-0.64)` fractional comparison is still not reproduced
at printed precision. Its cause has not been determined, and no
author-confirmed error or correction is claimed. External corroboration
allows that particular old comparison to be retained as a limitation rather
than treated as a reason to keep refining the same local coefficient.

## Payload Provenance

The previous archive contained only an LFS pointer, not the numerical file.
The actual payload was obtained from the public raw path at the pinned
pyRing commit `a4b1cc7c1a2d8fbec0e88730081eddfac8c05b81`:
`pyRing/data/NR_data/EFT_coefficients_quartic_1_minus.txt`.
Its 967 bytes match the archived pointer's object identity exactly:
`595040fc50a87b31b766105c84856600c36fa1f6ec3ce2130efe46e5c18f96ab`.
The original pointer is preserved. URL, final URL, retrieval time, size and
hash are recorded beside the new payload under
`data/raw/quartic-external-table-control-v1/`.

Archived waveform source lines 75-79 and 525-539 show how the spin polynomial
is used: its zeroth coefficient is the zero-spin frequency response, and
the imaginary column has the opposite sign when used for inverse lifetime.
The comparison uses the raw complex-frequency column, not that transformed
inverse-lifetime coefficient. Downloaded source code was not executed.

The paper-linked author-files web page returned 403, a pinned GitHub README
lookup failed, and an initial incorrectly constructed raw path returned 404.
The correct raw path was then read from the existing receipt and succeeded.
Those failures are not evidence that the data is unavailable.

## Reproduction And Remaining Work

```
python3 scripts/quartic_external_table_control.py --fetch
python3 scripts/quartic_external_table_control.py
python3 -m unittest discover -s tests -p 'test_quartic_external_table_control.py' -v
```

The default rerun is offline. Three tests pass, including rejection of an
LFS pointer as a payload and the wrong-sign comparison. Upstream code and
report hashes are checked. Report:
`data/derived/quartic-external-table-control-v1/report.json`.
The full test suite was not rerun.

This table contains polynomial fits, not exact eigenvalues or precision
guarantees. Only the zero-spin 220 axial entry was compared, not other spins,
modes or excitation amplitudes. The full massive-scalar m^-4 matching is
still missing; external agreement for a canonical quartic response does not
supply omitted derivative/contact operators. No discovery is claimed.
