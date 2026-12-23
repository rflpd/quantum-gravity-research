"""Verify conservative interval bounds from E30's directed output and E15 count."""
import sys
from pathlib import Path
from flint import arb as R,ctx


def check(path):
    ctx.dps = 80
    rows = Path(path).read_text().splitlines()[4:]
    if len(rows) != 40:
        raise ValueError("expected five probe blocks")
    if not __debug__:
        raise RuntimeError("enable assertions")
    total = R(1027686414889880877018)  # E15 upper test includes the endpoint.
    fixed = R(238092118394845613385)
    for i, (name, cap, target) in enumerate([
        ('point', '36179', None),
        ('mass [3.050', '58', '-4.5e22'),
        ('first [3.050', '2.5', '-6e20'),
        ('mass [3.080', '272', '-3.9e22'),
        ('first [3.080', '7.44', None)
    ]):
        block = rows[8*i:8*i+8]
        assert block[0].startswith(name)
        assert block[1].startswith('spin 3 at 3 ')
        assert R(block[1].split(' at 3 ')[1]) < R(cap)
        for j, line in enumerate(block[2:5]):
            assert line.startswith(f'spin {j} slope ')
            assert R(line.split('band upper ')[1].split(' high count')[0]) < R(cap)
        assert block[5].startswith('0 [')
        empty = R(block[5][2:])
        assert empty+fixed*R(cap)<0
        if target:
            upper = empty+total*R(cap)
            assert upper < R(target)
            print(name.split()[0], ('3.05' if i<3 else '3.08'), upper.str(12))


if __name__=="__main__":
    check(sys.argv[1])
