"""Check the two suffixes and the distance-50 component bound. Python 3."""
from itertools import product
from pathlib import Path
from Verify545 import verify

if not __debug__:
    raise RuntimeError("Checks require Python without -O")

path = Path(__file__).with_name("S6-545.txt")
verify(path.read_bytes())
w = path.read_text().strip()

C, I = range(6), range(1, 540)
F = [{i for i in I if int(w[i-1]) == c} for c in C]
def blocked(A):
    return ({a+b for a in A for b in A} | {a-b for a in A for b in A}
            | {a//2 for a in A if a % 2 == 0})

# Delete all sites not forced by the current classes simultaneously.
while True:
    B = [blocked(A) for A in F]
    D = {i: {c for c in C if i not in B[c]} for i in I}
    G = [{i for i in A if len(D[i]) == 1} for A in F]
    print("core", sum(map(len,F)), list(map(len,F)))
    if G == F:
        break
    F = G
for suffix in ("304010", "304015"):
    for z, b in enumerate(suffix, 540):
        D[z] = {int(b)}
        assert all(not (D[x] & D[z-x] & D[z]) for x in range(1, z//2+1))
    print("suffix", suffix, "OK")

# Chosen left endpoints in the six classes, as in the manuscript.
Q = [[61], [34,38], [18,54,48,16,98], [93,272,175,226], [163,97,145,57], [133]]

def edges(t, A):
    """Blockers in the destination colour for the proposed edit at t."""
    return [(a,b) for a in A for b in (t-a,t+a) if a <= b and b in A]

def packing(lists):
    """Size of the lexicographically greedy disjoint family, including loops."""
    used, count = set(), 0
    for a,b in sorted(e for L in lists for e in L):
        if a not in used and b not in used:
            used.update((a,b))
            count += 1
    return count

for c,A in enumerate(F):
    P = {x for x in A if x <= 273 and 546-x in A}
    assert set(Q[c]) <= P
    cases = [[edges(t,F[d]) for t in (x,546-x) for d in C if d != c] for x in Q[c]]
    m = min(map(packing, product(*cases)))
    print("color",c,"pairs",len(P),"extra",m,"total",len(P)+m)
    assert len(P) == [42,35,29,33,32,43][c]
    assert m == [16,17,21,17,18,19][c]
    assert len(P)+m >= 50
