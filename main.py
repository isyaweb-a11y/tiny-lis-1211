import os
from bisect import*
f=os.listdir('/input')[0][:-3]
a=map(int,open('/input/'+f+'.in').read().split())
o=[]
for _ in range(next(a)):
 b=[]
 for x in[next(a)for _ in range(next(a))]:
  j=bisect_left(b,x);b[j:j+1]=[x]
 o+=[str(len(b))]
open('/output/'+f+'.out','w').write('\n'.join(o)+'\n')
