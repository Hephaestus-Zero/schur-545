"""Check the correspondence between the paper's digit string, Lean and graph6."""
from pathlib import Path
import re
from Verify545 import verify

ROOT = Path(__file__).resolve().parent
word = (ROOT / "S6-545.txt").read_bytes().rstrip(b"\r\n")
if verify(word) != "71267cc6cd7dc2faa3fb641ea6339fa4936ad3c8876781df8dbe5e9586da4725":
    raise ValueError("Unexpected certificate digest")
colors = [v - ord('0') for v in word]
masks = [sum(1 << i for i, a in enumerate(colors, 1) if a == k) for k in range(6)]
for name in ("Schur545.lean", "Nine.lean"):
    code = (ROOT / name).read_text(encoding="utf-8")
    matches = re.findall(r"^def certM([0-5]) : Nat := (\d+)$", code, re.M)
    if [(int(k), int(v)) for k, v in matches] != list(enumerate(masks)):
        raise ValueError("Mismatched Lean bit masks in " + name)
print("Both Lean files encode the 545 digits. Run Lean separately to check the proofs.")

# Three graph6 length characters after '~' encode 546 as 0,8,34 in base 64.
graphs = (ROOT / "K546-six-colors.g6").read_bytes().strip().split(b",")
n = 546
edges = n*(n-1)//2
if len(graphs) != 6:
    raise ValueError("Expected six graphs")
for k, graph in enumerate(graphs):
    if not graph.startswith(b"~?Ga") or len(graph) != 4 + (edges+5)//6:
        raise ValueError("Wrong graph6 header or size")
    # graph6 lists pairs with increasing larger endpoint first.
    bits = [int(colors[j-i-1] == k) for j in range(1,n) for i in range(j)]
    bits.extend([0] * (-len(bits) % 6))
    payload = bytes(63 + sum(bits[i+t] << (5-t) for t in range(6))
                    for i in range(0,len(bits),6))
    if graph[4:] != payload:
        raise ValueError("Mismatched graph for color " + str(k))
print(f"Six graph6 graphs match the difference coloring on all {edges} edges.")
