"""Independently audit the exact dual data; no numerical eigensolver/dependency."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json, sys, hashlib
def canon(p):
    children=[[] for _ in p]
    for j,a in enumerate(p[1:],1):
        assert 0<=a<j
        children[a].append(j)
    def code(i):
        return '('+''.join(sorted(code(j) for j in children[i]))+')'
    return code(0)
# Attach one leaf to every vertex of every unique smaller rooted tree.
# Every tree has a non-root leaf, and deleting it yields a smaller rooted tree.
ts={'()':(-1,)}
for n in range(2,11):
    new={}
    for p in ts.values():
        for j in range(n-1):
            q=p+(j,);new.setdefault(canon(q),q)
    ts=new
    print('rooted unordered size',n,'count',len(ts))
rows=[json.loads(x) for x in Path('trees10.jsonl').read_text().splitlines()]
assert len(rows)==719 and len(ts)==719
seen=set();mins=None
def gram_weighted_potential(p,w):
    # 2Q = sum_i 2*w_i(x_i^2-x_i*x_parent). x_0=-sum_{j>0}x_j.
    n=len(p)-1
    X=[[-1]*n]+[[int(i==j) for j in range(n)] for i in range(n)]
    return [[sum(wi*(2*X[i][j]*X[i][k]-X[i][j]*X[pa][k]-X[pa][j]*X[i][k]) for i,(pa,wi) in enumerate(zip(p[1:],w),1)) for k in range(n)] for j in range(n)]
for row in rows:
    p=row['p']; k=canon(p)
    assert k in ts and k not in seen and row['status']=='certificate'
    seen.add(k)
    w=row['w']; assert len(w)==9 and all(type(v)==int and v>=0 for v in w)
    m=gram_weighted_potential(p,w)
    assert m==[list(r) for r in zip(*m)]
    # Exact symmetric elimination; each pivot must be >0 (Sylvester's criterion);
    # equivalently a rational LDL^T factorization with strictly positive diagonal.
    a=[[Fraction(x) for x in r] for r in m]
    for i in range(9):
        pivot=a[i][i]
        assert pivot>0, (p,w,i,pivot)
        mins=pivot if mins is None else min(mins,pivot)
        for j in range(i+1,9):
            for l in range(i+1,9):
                a[j][l]-=a[j][i]*a[i][l]/pivot
assert seen==set(ts)
print('ALL 719 independent canonical trees exactly positively definite on sum-zero space')
print('Minimum exact elimination pivot:',mins)
print('Input SHA256:',hashlib.sha256(Path('trees10.jsonl').read_bytes()).hexdigest())
