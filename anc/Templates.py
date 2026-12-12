"""Assemble the 545 consequences with byte strings and standard Python.
Each output contains exactly one symbol per number, followed by one LF.
The digest always excludes that LF. The final symbols after 9 are a,b,c,d.
The checker in Convolution.py is deliberately independent of this code.
"""
from hashlib import sha256
from pathlib import Path
import argparse,lzma
ROOT=Path(__file__).resolve().parent
DIGITS=b'0123456789abcdefghijklmnopqrstuvwxyz'
def canonical(w):
    return bool(w) and set(w)==set(DIGITS[:len(set(w))])
def strict(w):
    if not canonical(w):return False
    sets={c:0 for c in set(w)}
    for i,c in enumerate(w,1):sets[c]|=1<<i
    return all(((sets[c]<<i)&sets[c])==0 for i,c in enumerate(w,1))
def template(w,b):
    # A single test for ordinary templates (b=0) and the weak templates
    # used here (b>0, special label absent from the tail).
    if not canonical(w) or not 0<=2*b<len(w):return False
    top=max(w)
    if top in w[:b]:return False
    L=len(w);q=L-b
    for x,c in enumerate(w,1):
        for y in range(x+(x<=b),L+1):
            if w[y-1]!=c:continue
            s=x+y
            if s<=L:
                if w[s-1]==c:return False
            elif c!=top:
                if w[b+(s-b-1)%q]==c:return False
            elif s>L+q and w[s-q-q-1]==c:return False
    return True
def repeat(w,table,b):
    top=max(table)
    labels=DIGITS[len(set(table))-1:len(set(table))-1+len(set(w))]
    blocks={c:table[b:].replace(bytes([top]),bytes([d])) for c,d in zip(DIGITS,labels)}
    return table[:b]+b''.join(blocks[c]for c in w)+table[b:table.index(top)]
def inputs():
    base=(ROOT/'S6-545.txt').read_bytes().strip()
    assert sha256(base).hexdigest()=='71267cc6cd7dc2faa3fb641ea6339fa4936ad3c8876781df8dbe5e9586da4725'
    table={q:((ROOT/f't{q}.txt').read_bytes().strip(),b)
           for q,b in [(4,2),(140,35),(380,0),(1242,0),(4095,0)]}
    return base,table
def words():
    if not __debug__:raise RuntimeError('Enable assertions')
    base,t=inputs()
    assert strict(base)
    assert all(len(w)==q+b and template(w,b)for q,(w,b)in t.items())
    yield 'S6',base
    for q,k in [(4,7),(140,10)]:yield 'WS'+str(k),repeat(base,*t[q])
    for q,k in [(380,11),(1242,12),(4095,13)]:
        w=repeat(base,*t[q])
        yield f'S{k}',w
        yield f'WS{k+1}',repeat(w,*t[4])
def read(p):
    a=p.read_bytes()
    if p.suffix=='.xz':a=lzma.decompress(a)
    assert a[-1:]==b'\n'
    return a[:-1]
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--write',action='store_true')
    args=a.parse_args()
    for key,w in words():
        k=int(key.lstrip('WS'))
        assert canonical(w) and len(set(w))==k
        z=key!='S6'
        p=ROOT/f'{key}-{len(w)}.txt'
        if z:p=p.with_suffix('.txt.xz')
        if args.write and z:p.write_bytes(lzma.compress(w+b'\n',preset=3))
        assert read(p)==w
        print(p.name,len(w),sha256(w).hexdigest(),flush=True)
if __name__=='__main__':main()
