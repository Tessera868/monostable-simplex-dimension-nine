#!/usr/bin/env python3
"""Independent exact (no LDL/LP) audit of the side-10 rooted tree certificates.

Enumerate all plane rooted trees using Dyck words, canonically forget child
order. Reconstruct the weighted quadratic form by polarization in a sum-zero
basis, then certify positive definiteness by all-positive coefficients of
det(t I + M). A symmetric real matrix has real eigenvalues, and this polynomial
 cannot have a nonnegative root when every coefficient is positive.
"""
from pathlib import Path
from hashlib import sha256
from sys import argv
import json

def words(k,p=0,q=0):
    if p==q==k:
        yield ''
        return
    if p<k:
        for s in words(k,p+1,q): yield '('+s
    if q<p:
        for s in words(k,p,q+1): yield ')'+s

def from_plane(word):
    st=[[]]
    for c in word:
        if c=='(':
            st.append([])
        else:
            assert c==')' and len(st)>=2
            child=tuple(sorted(st.pop()))
            st[-1].append(child)
    assert len(st)==1
    return tuple(sorted(st[0]))

def from_parents(p):
    assert len(p)==10 and p[0]==-1
    assert all(type(q) is int and 0<=q<i for i,q in enumerate(p[1:],1))
    sub=[[] for _ in p]
    for i in reversed(range(1,10)):
        sub[p[i]].append(tuple(sorted(sub[i])))
    return tuple(sorted(sub[0]))

def twice_quadratic(y,p,w):
    x=[-sum(y)]+list(y)
    assert sum(x)==0
    return 2*sum(a*x[i]*(x[i]-x[j]) for i,(a,j) in enumerate(zip(w,p[1:]),1))

def gram(p,w):
    # Polarization is independent of the matrix assembly in the other checkers.
    b=[[int(i==j) for i in range(9)] for j in range(9)]
    diag=[twice_quadratic(v,p,w) for v in b]
    A=[[0]*9 for _ in range(9)]
    for i in range(9):
        A[i][i]=diag[i]
        for j in range(i):
            t=twice_quadratic([x+y for x,y in zip(b[i],b[j])],p,w)-diag[i]-diag[j]
            assert t%2==0
            A[i][j]=A[j][i]=t//2
    assert A==[list(r) for r in zip(*A)]
    return A

def matmul(A,B):
    C=list(zip(*B))
    return [[sum(x*y for x,y in zip(row,col)) for col in C] for row in A]

def check_poly(A):
    # Newton identities from traces of powers recover all coefficients exactly.
    # det(tI+A)=sum e[k] t^(9-k).
    T=A
    power_trace=[0]
    for i in range(1,10):
        power_trace.append(sum(T[j][j] for j in range(9)))
        if i<9: T=matmul(T,A)
    es=[1]
    for k in range(1,10):
        z=sum((-1 if i%2==0 else 1)*es[k-i]*power_trace[i] for i in range(1,k+1))
        e,rem=divmod(z,k)
        assert rem==0 and e>0, (k,e,rem)
        es.append(e)
    return es

def main():
    fn=Path(argv[1] if len(argv)>1 else 'certificates.jsonl')
    d=fn.read_bytes()
    rows=[json.loads(s) for s in d.splitlines() if s.strip()]
    counts=[];planes=None
    for n in range(1,11):
        ws=list(words(n-1))
        planes=set(map(from_plane,ws))
        counts.append((len(ws),len(planes)))
    assert counts==[(1,1),(1,1),(2,2),(5,4),(14,9),(42,20),(132,48),(429,115),(1430,286),(4862,719)]
    done=set();coeffs=0;minima=None
    for row in rows:
        p,w=row['p'],row['w']; assert row.get('status','certificate')=='certificate'
        assert len(w)==9 and all(type(a) is int and a>=0 for a in w)
        t=from_parents(p)
        assert t in planes and t not in done
        done.add(t)
        e=check_poly(gram(p,w))
        coeffs+=len(e)-1
        minima=e if minima is None else [min(x,y) for x,y in zip(e,minima)]
    assert done==planes
    print('plane/unordered tree counts:',counts)
    print('Certified trees:',len(done),'positive exact non-leading polynomial coefficients:',coeffs)
    print('Coefficient minima:',minima)
    print('SHA256:',sha256(d).hexdigest())
    print('PASS: exact positive definiteness on sum-zero subspace for all rooted trees.')
if __name__=='__main__':main()
