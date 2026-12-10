from bisect import*
import os
n=os.listdir('/input')[0]
a=[*map(int,open('/input/'+n).read().split())]
o=[];p=1
while p<len(a):
 d=[];c=a[p];p+=1
 for x in a[p:p+c]:
  d[(j:=bisect_left(d,x)):j+1]=x,
 p+=c;o+=str(len(d)),
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
