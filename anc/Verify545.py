"""Run 'python Verify545.py' in any directory. Python standard library only.

The default file contains one digit (0 through 5) per number. A different
file with the same convention can be provided as the first argument.
"""
from hashlib import sha256
from pathlib import Path
import sys


def verify(raw):
    word = raw.rstrip(b'\r\n')
    if len(word) != 545 or set(word) != set(b"012345"):
        raise ValueError("expected 545 digits using exactly the six colors 0..5")
    f = b' ' + word
    total = doubles = 0
    for z in range(2,546):
        for x in range(1,z//2+1):
            y = z-x
            total += 1
            doubles += int(x==y)
            if f[x]==f[y]==f[z]:
                raise ValueError(f"{x}+{y}={z} has color {chr(f[x])}")
    if (total,doubles) != (74256,272):
        raise ValueError("incomplete traversal")
    return sha256(word).hexdigest()


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('S6-545.txt')
    print("PASS S(6) >= 545, 74256 pairs including 272 doubles, SHA-256",verify(path.read_bytes()))
