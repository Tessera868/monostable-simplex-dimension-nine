#!/usr/bin/env python3
"""Independent standard-library checker for 9D simplex nonexistence certificates.
No floating point, LP solver, or imported search code."""
from fractions import Fraction
from collections import Counter
import hashlib, json, sys
if not __debug__:
 raise RuntimeError("exact verification requires assertions; do not run with -O")

def canonical(t):
 return tuple(sorted(t))

def leaf_extensions(t):
 """Add one unlabeled leaf to every vertex; canonicalize independently."""
 result={canonical(t+((),))}
 for i,child in enumerate(t):
  for extension in leaf_extensions(child):
   result.add(canonical(t[:i]+(extension,)+t[i+1:]))
 return result

def all_rooted(n):
 family={()}
 counts=[len(family)]
 for _ in range(n-1):
  family={u for t in family for u in leaf_extensions(t)}
  counts.append(len(family))
 return family,counts

def canonical_parent(p):
 assert len(p)>0 and p[0]==-1
 kids=[[] for _ in p]
 for i,par in enumerate(p[1:],1):
  assert 0<=par<i # topological numbering implies rooted tree
  kids[par].append(i)
 def go(i):return tuple(sorted(go(j) for j in kids[i]))
 return go(0)

def matrix_b(p,w):
 """Integer B^T(2M)B, basis B_i = e_i-e_0 (i>0)."""
 n=len(p)
 assert len(w)==n-1 and all(type(v) is int and v>=0 for v in w) and sum(w)>0
 m=[[0]*n for _ in range(n)]
 for i,(parent,v) in enumerate(zip(p[1:],w),1):
  m[i][i]+=2*v
  m[i][parent]-=v
  m[parent][i]-=v
 return [[m[i][j]-m[i][0]-m[0][j]+m[0][0] for j in range(1,n)] for i in range(1,n)]

def certify_posdef(M):
 """Exact LDL elimination via symmetric Schur complements. All pivots > 0."""
 a=[[Fraction(x) for x in row] for row in M]
 piv=[]
 for k in range(len(a)):
  p=a[k][k]
  assert p>0,('nonpositive pivot',k,p)
  piv.append(p)
  for i in range(k+1,len(a)):
   for j in range(i,len(a)):
    a[i][j]-=a[i][k]*a[j][k]/p
    a[j][i]=a[i][j]
 return piv

def det_bareiss(M):
 """Independent fraction-free integer determinant; PD gives nonzero pivots."""
 a=[row[:] for row in M]; n=len(a); prev=1
 for k in range(n-1):
  p=a[k][k]
  assert p>0
  for i in range(k+1,n):
   for j in range(k+1,n):
    value=a[i][j]*p-a[i][k]*a[k][j]
    q,r=divmod(value,prev)
    assert r==0
    a[i][j]=q
  prev=p
 return a[-1][-1]

def verify(path,n=10):
 certs=[json.loads(l) for l in open(path) if l.strip()]
 expected,counts=all_rooted(n)
 covered=set()
 all_det=[]; all_pivot=[]
 for r in certs:
  assert r['status']=='certificate'
  p=r['p'];w=r['w'];assert len(p)==n
  tree=canonical_parent(p)
  assert tree in expected and tree not in covered;covered.add(tree)
  B=matrix_b(p,w)
  piv=certify_posdef(B)
  d=[]
  # Sylvester from an independently coded determinant routine.
  for k in range(1,n):
   determinant=det_bareiss([row[:k] for row in B[:k]])
   assert determinant>0
   d.append(determinant)
   assert determinant==(d[-2] if k>1 else 1)*piv[k-1]
  all_pivot.extend(piv);all_det.extend(d)
 assert covered==expected,(len(covered),len(expected),expected-covered)
 print('rooted-tree counts for orders 1..n =',counts)
 print('verified distinct exhaustively generated rooted trees =',len(covered))
 print('positive exact LDL pivots =',len(all_pivot))
 print('positive Sylvester leading principal determinants =',len(all_det))
 print('minimum exact scaled pivot =',min(all_pivot))
 print('minimum exact scaled leading principal determinant =',min(all_det))
 print('certificate SHA256 =',hashlib.sha256(open(path,'rb').read()).hexdigest())
 print('PASS: all certificates strictly positive definite on H')
if __name__=='__main__':verify(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 10)
