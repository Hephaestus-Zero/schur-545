"""Single-square checker. Run 'python Square545.py' beside S6-545.txt.

The six tags have only 0 and 1 in base 3. Thus a+b=2c holds for tags iff
a=b=c. Offsets are at most 20 in each block of 21, coefficients at most
545 in each base-1024 digit. Neither sum can carry into the next field.
"""
from pathlib import Path
import sys

TAGS = (0, 1, 3, 4, 9, 10)


def counts(word):
    """Return the number of forbidden ordered sums at each target 1..n."""
    if not 1 <= len(word) <= 545 or not set(word) <= set('012345'):
        raise ValueError('expected 1 to 545 digits in 0..5')
    items = [(21*i, TAGS[int(c)]) for i, c in enumerate(word, 1)]
    p = sum(1 << (10*(t+a)) for t, a in items)
    square = p*p
    return [(square >> (10*(t+2*a))) & 1023 for t, a in items]


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('S6-545.txt')
    w = path.read_text(encoding='ascii').rstrip('\r\n')
    if len(w) != 545:
        raise SystemExit('expected 545 digits')
    hits = counts(w)
    if any(hits):
        raise SystemExit(f'FAIL ordered violations: {sum(hits)}, first sum: {next(i for i,h in enumerate(hits,1) if h)}')
    print('PASS S(6) >= 545, one square, all 545 target coefficients zero')
