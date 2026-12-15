from bisect import*
import os
for f in os.listdir('/input'):
 d=map(int,open('/input/'+f).read().split());next(d);o=[]
 for n in d:
  t=[]
  for _ in range(n):
   x=next(d);j=bisect_left(t,x)
   if j==len(t):t+=x,
   else:t[j]=x
  o+=len(t),
 open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,o)))
