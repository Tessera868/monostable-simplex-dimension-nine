#!/usr/bin/env python3
"""Optional: compress found weights to smaller positive integers, exact verified."""
import json
from math import gcd
from functools import reduce
from verify import matrix_b, certify_posdef
raw=[json.loads(l) for l in open('trees10.jsonl')]
out=[]
for r in raw:
 p,w=r['p'],r['w'];s=sum(w)
 for scale in [10,25,50,100,200,500,1000,2000,5000,10000,20000,50000,100000,200000,500000,1000000,2000000,5000000,10000000,100000000,1000000000]:
  # Integer-only nearest rounding; never need a float.
  x=[(2*scale*v+s)//(2*s) for v in w]
  if sum(x)==0:continue
  g=reduce(gcd,x); x=[v//g for v in x]
  try:certify_posdef(matrix_b(p,x)); break
  except AssertionError: pass
 else:raise RuntimeError('no compact scaling passed')
 out.append({'status':'certificate','p':p,'w':x})
with open('certificates.jsonl','w') as f:
 for r in out:f.write(json.dumps(r,separators=(',',':'))+'\n')
print('compact records',len(out),'max coefficient',max(v for r in out for v in r['w']),'max coefficient sum',max(sum(r['w']) for r in out))
