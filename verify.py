"""Exact diagonal support sums and an independent raw-board bijection check."""
from itertools import product,combinations
from math import comb
from collections import Counter
H=frozenset(range(3))
def subs(A):
    for k in range(len(A)+1):
        yield from map(frozenset,combinations(sorted(A),k))
def diag():
    even=Counter();odd=Counter()
    for t in H:
        for E0 in subs(H-{t}):
            E=E0|{t}
            for O in subs(H):
                if not O:continue
                be=sum(all(p+b-t in H for p in E) and all(p-b+t in H for p in O) for b in H)
                bo=sum(all(b+t-p in H for p in E) and all(2-p-b-t in H for p in O) for b in H)
                if not bo:continue
                for i in range(1,len(E)+1):
                    for j in range(1,len(O)+1):
                        weight=(-1)**(len(E)+len(O)-i-j)*comb(len(E)-1,i-1)*comb(len(O),j)
                        u,v=i*be,j*bo
                        even[u*v]+=weight*v
                        odd[u*v]+=weight*u*v
    return {z:(even[z],odd[z]) for z in sorted(even) if even[z] or odd[z]}
def raw(M,h,w):
    out=set()
    for a in product(range(M+1),repeat=h*w):
        if all(abs(a[i*w+j]+a[(i+1)*w+j+1]-a[(i+1)*w+j]-a[i*w+j+1])==2*M-2 for i in range(h-1) for j in range(w-1)):
            out.add(a)
    return out
if __name__=='__main__':
    d=diag()
    assert d=={1:(6,6),2:(-32,-48),3:(12,24),4:(24,52)}
    for M in (3,4):
        direct=raw(M,2,3)
        mapped=set()
        for y in product(range(3),repeat=6):
            if all(y[j]+y[j+1]+y[3+j]+y[4+j]==2 for j in (0,1)):
                for side in (0,1):
                    mapped.add(tuple(M-z if (i//3+i%3)%2==side else z for i,z in enumerate(y)))
        assert len(direct)==40 and mapped==direct
    print('Diagonal coefficient table:',d,'; raw 2 x 3 sets agree for M=3,4.')
