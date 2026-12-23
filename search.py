#!/usr/bin/env python3
"""Scout exact rational dual certificates of nonexistence of monostable d-simplices."""
import functools, itertools, json, pathlib, sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import helmert

@functools.lru_cache(None)
def trees(n):
 if n==1: return ('()',)
 allsub=[]
 for k in range(1,n):
  allsub += [(k,t) for t in trees(k)]
 results=[]
 def gen(rem,start,x):
  if rem==0: results.append('('+''.join(x)+')'); return
  for j in range(start,len(allsub)):
   k,t=allsub[j]
   if k>rem:break
   gen(rem-k,j,x+[t])
 gen(n-1,0,[])
 return tuple(results)

def parse(t):
 p=[];s=[]
 for c in t:
  if c=='(': p.append(s[-1] if s else -1);s.append(len(p)-1)
  else:s.pop()
 return p

def certificate(p,iterations=200):
 n=len(p); d=n-1; H=helmert(n,full=False).T # n×d basis for sum-zero vectors
 A=np.empty((d,d,d)); 
 for i,parent in enumerate(p[1:],1):
  A[i-1]=np.outer(H[i],H[i])-(np.outer(H[i],H[parent])+np.outer(H[parent],H[i]))/2
 def row(x):return np.einsum('ijk,j,k->i',A,x,x)
 def evaluate(w): return np.linalg.eigh(np.einsum('i,ijk->jk',w,A))
 rows=[row(x) for x in np.eye(d)]
 for i in range(d):
  for j in range(i):
   rows.extend([row((np.eye(d)[i]+sgn*np.eye(d)[j])/np.sqrt(2)) for sgn in [1,-1]])
 if d>1:
  rng=np.random.default_rng(49)
  for x in rng.normal(size=(20,d)): rows.append(row(x/np.linalg.norm(x)))
 c=np.zeros(d+1);c[-1]=-1
 eq=np.array([[1]*d+[0]],float)
 for iteration in range(iterations):
  lp=linprog(c,A_ub=np.column_stack((-np.array(rows),np.ones(len(rows)))),b_ub=np.zeros(len(rows)),A_eq=eq,b_eq=[1],bounds=[(0,1)]*d+[(-1,1)],method='highs')
  if not lp.success: return {'status':'LP_fail','message':lp.message}
  w=lp.x[:-1]; vals,vecs=evaluate(w)
  if vals[0]>1e-7:
   # scaling to easy integer coefficients and exact verify later
   w_int=np.rint(w*1000000000).astype(int).tolist()
   return {'status':'certificate','w':w_int,'eigenvalue':float(vals[0]),'upper':float(lp.x[-1]),'iteration':iteration}
  if lp.x[-1]<-1e-8:
   # Candidate primal feasible: construct from dual multipliers of eigenvector cuts later.
   return {'status':'possibly_feasible','w':w.tolist(),'min_eig':float(vals[0]),'upper':float(lp.x[-1]),'iteration':iteration}
  # Add cuts for multiple low eigenvalues
  for k in range(min(d,4)):
   if vals[k]<lp.x[-1]+1e-8:rows.append(row(vecs[:,k]))
  if iteration>100 and abs(vals[0]-lp.x[-1])<1e-9:break
 return {'status':'undecided','w':w.tolist(),'min_eig':float(vals[0]),'upper':float(lp.x[-1]),'iteration':iteration}

if __name__=='__main__':
 n=int(sys.argv[1]); out=pathlib.Path(f'trees{n}.jsonl'); existing={}
 if out.exists():
  for l in out.read_text().splitlines():
   try:d=json.loads(l);existing[d['tree']]=d
   except Exception: pass
 ts=trees(n); print('rooted unordered',n,len(ts),'already',len(existing),flush=True)
 with out.open('a') as f:
  for idx,t in enumerate(ts):
   if t in existing: continue
   p=parse(t); r=certificate(p);r.update(tree=t,p=p)
   f.write(json.dumps(r)+'\n');f.flush()
   if r['status']!='certificate' or idx%20==0: print(idx,r,flush=True)
