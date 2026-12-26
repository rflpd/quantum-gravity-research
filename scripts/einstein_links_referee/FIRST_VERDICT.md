# First isolated verdict

**Excluded.** Zero is impossible for the weighted source-minus-image sum.
My outward enclosure for every assignment allowed by the brief is

    [3.26429860220, 3.26429860255] × 10^(-8).

Full PSL2Z invariance would make every edge difference zero. This contradiction
uses exactly the first 299 edges with final coefficient +1, and even permits
arbitrary real, independently perturbed counts within 2 per sign per node.
All low modes and vacuum terms vanish by exact linear algebra. The conclusion
requires the stated high-spin nodes and count bounds to exhaust the high-spin
spectrum. It does not rule out spectra allowing other high-spin contributions.

The central finite response lies within 1e-28 of 3.264298602375963678286e-8.
The finite count perturbation is at most 1.728049e-18. Both omitted regions
together contribute less than 1.42e-32, including count errors.
See proof.md for conventions and bounds. The exploratory 320-bit evaluation
was inconclusive due to cancellation. The decisive run
uses 768 bits for the solve and 480 bits for the finite sum (certify.py).
No project mathematics, outside comparison, delegation or feedback preceded
this verdict.

For replay use the Python interpreter in .venv-bootstrap, respecting the
project quota checks. From this directory run the following with that Python.

    python certify.py > certify.log
    python controls.py > controls.log
    python conclude.py

The last command reads the finite enclosure and imports bounds.py.
