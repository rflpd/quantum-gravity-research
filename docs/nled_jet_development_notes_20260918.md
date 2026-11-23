# Local-jet development notes

Before the first test suite or numerical batch, the initial smoke command
failed with AttributeError: 'mpf' object has no attribute 'item'. NumPy2.5.3
object einsum can return an mpmath scalar directly. Scalar extraction now
uses np.asarray(result).item(), handling both scalar and0D-array returns.
No scientific ledger or accepted result was produced by that command.
No physical equation, frozen threshold or parameter was changed.

After the accepted pilot and exact replay, the expanded448-test run failed
one NEW coordinate-derivative test: the test passed mpmath mpf parameters
to the existing Fraction-based exact-input helper, which accepts strings
or Rational instances. The test now passes the same rational strings used
by the production API. The production evaluator and both numerical ledgers
are unchanged. The failed95.297s test receipt is retained as
`data/verification/discovery_nled_jet_full_tests_20260918.log`.
The subsequent full test run uses a separate repaired-test receipt.
