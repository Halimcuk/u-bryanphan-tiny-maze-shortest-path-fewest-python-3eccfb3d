import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split();i=1;o=''
while t[i:]:
 R,C=map(int,t[i:i+2]);i+=2;g='#'.join(['#'*C]+t[i:i+R]+['#'*C]);i+=R
 s=v={g.index('S')};e=g.index('E');d=0
 while s and e not in s:
  s={y for x in s for y in(x-1,x+1,x-C-1,x+C+1)if g[y]!='#'}-v;v|=s;d+=1
 o+=str(d*(e in s)or-1)+'\n'
open('/output/'+f[:-2]+'out','w').write(o)