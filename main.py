from os import *
from io import open
from glob import *
e=environ;f=glob(e['MAKEFUN_INPUT_DIR']+'/*')[0]
t=open(f,'rb').read().split();o=[];i=1
for _ in[0]*int(t[0]):
 R,C=map(int,t[i:i+2]);i+=2;r=t[i:i+R];i+=R;W=C+2
 s=b'#'*(W+1)+b'##'.join(r)+b'#'*(W+1)
 q,x={s.index(83)},s.index(69);v={*q};d=0
 while q and x not in q:
  d+=1;q={y for p in q for y in(p-1,p+1,p-W,p+W)if s[y]!=35 and y not in v};v|=q
 o+=str(d)if x in q else'-1',
open(e['MAKEFUN_OUTPUT_DIR']+'/'+path.basename(f)[:-3]+'.out','w').write('\n'.join(o))
