"""Verify the exported words using one polynomial square per color.
Requires gmpy2. No template, solver or base coloring is used.
"""
from pathlib import Path
import hashlib,lzma,sys
from gmpy2 import mpz

def audit(w,weak):
    if not w or len(w)>=1<<24 or not set(w)<=set(b'0123456789abcdefghijklmnopqrstuvwxyz'):
        raise ValueError('bad input or too long for 24-bit coefficients')
    # B=2^24 > n. Byte x goes into the coefficient of degree x+1.
    raw=bytearray(3*(len(w)+1))
    for c in sorted(set(w)):
        raw[3::3]=w.translate(bytes(int(i==c)for i in range(256)))
        a=mpz.from_bytes(raw,'little')
        # For weak Schur, coefficient 1 is exactly the equal-addend case.
        # A distinct pair occurs in both orders. Test all bits above bit 0.
        if (a*a)&(a*((1<<24)-1-int(weak))):return False
    return True
def audit_file(p):
    key,n=p.name.split('.')[0].split('-')
    weak=key.startswith('WS')
    k=int(key[2 if weak else 1:])
    data=p.read_bytes()
    if p.suffix=='.xz':data=lzma.decompress(data)
    w=data[:-1]
    if data[-1:]!=b'\n' or int(n)!=len(w) or set(w)!=set(b'0123456789abcdefghijklmnopqrstuvwxyz'[:k]):
        raise ValueError('filename or alphabet mismatch')
    if not audit(w,weak):raise ValueError(f'{p.name} has a monochromatic triangle')
    n=len(w)
    print(p.name,n*n//4-int(weak)*(n//2),0 if weak else n//2,hashlib.sha256(w).hexdigest(),'OK',flush=True)
if __name__=='__main__':
    paths=sorted(map(Path,sys.argv[1:]),key=lambda x:int(x.name.split('-')[1].split('.')[0]))
    if not paths:raise SystemExit('Pass S*.txt* WS*.txt*')
    for p in paths:audit_file(p)
