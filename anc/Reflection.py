"""Recover the two corrections and the precursor independently from the word."""
from pathlib import Path
from Verify545 import verify


def get_conflicts(u):
    return [(x,z-x,z) for z in range(2,546) for x in range(1,z//2+1)
            if u[z] is not None and u[x] == u[z-x] == u[z]]


def reindex(u,k):
    return [None] + [u[k*i % 546] for i in range(1,546)]


def reflect(low):
    return low[:274] + low[272:0:-1]


if not __debug__:
    raise RuntimeError("Checks require Python without -O")
data = Path(__file__).with_name("S6-545.txt").read_bytes()
verify(data)
w = [None] + [int(d) for d in data.strip().decode("ascii")]
r = reflect(w)
assert get_conflicts(r) == [(182,182,364)]
r[364] = 0
assert get_conflicts(r) == [(43,321,364)]
r[321] = 3
assert get_conflicts(r) == []
r[545] = 0
assert r == w
print("Reflection and repairs OK")

# Reverse the five recolourings and the insertion at 182.
lo = w[:274]
for i,a in [(78,5),(92,5),(139,5),(160,5),(170,2),(182,None)]:
    lo[i] = a
p = reindex(reflect(lo),401)
assert 401 * 305 % 546 == 1
assert reindex(p,305) == reflect(lo)
assert [i for i in range(1,546) if p[i] is None] == [182,364]
assert not get_conflicts(p)
f = (5,11,4,43,79)
d = (35,31,22,22,12)
for i in range(1,274):
    allowed = {a for a in range(5) if min(f[a]*i%161, -f[a]*i%161) >= d[a]}
    if i >= 155:
        allowed.add(5)
    if i == 161 or i > 236:
        allowed = {5}
    if abs(3*i - 546) <= 19:
        allowed = set(range(6))
    if i != 182:
        assert p[i] in allowed
print("Partial colouring, lists, inverse and changed sites OK")
