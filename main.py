import json,os
from urllib.request import*
E=os.environ.get("MAKEFUN_ENV_URL")
A=0x0101010101010101;H=0x8080808080808080;M=(1<<64)-1
D=((7,~A),(9,~H),(-7,~H),(-9,~A))
TT={};KL={};N=0;NC=25000;MV=0;bc=int.bit_count
PM=[100+(0,3,6,10,15,21,30,0)[i//8]+(-4,0,2,4,4,2,0,-4)[i&7] for i in range(64)]
class X(Exception):pass
def post(p,b):
 return json.load(urlopen(Request(E+p,data=json.dumps(b).encode())))
def nm(p):i=p.bit_length()-1;return "abcdefgh"[i&7]+str(i//8+1)
def ps(s):
 q=s.split();b=[0,0,0,0]
 for i,c in enumerate(q[0]):
  j="bBwW".find(c)
  if j>=0:b[j]|=1<<((i//4)*8+(i%4)*2+(i//4)%2)
 return b,0 if q[1]=="b" else 1,int(q[2])
def ap(b,s,p,l,m,k):
 n=b[:];n[(1-s)*2]&=~m;n[(1-s)*2+1]&=~m
 if k or(l>>56 if s==0 else l&255):
  n[s*2]&=~p;n[s*2+1]&=~p;n[s*2+1]|=l;return n,1,0 if k else 1
 n[s*2]&=~p;n[s*2]|=l;return n,0,0
def mv(b,s,m):
 a=m[0];return ap(b,s,a[0],a[-1],m[1],bool(b[s*2+1]&a[0]))[0]
def cp(b,s,p,k,pa,tk,out):
 e=b[(1-s)*2]|b[(1-s)*2+1];o=b[0]|b[1]|b[2]|b[3]
 i=p.bit_length()-1;f=i&7;r=i//8;fo=0
 for d,a,c,u,v in((7,2,7,0,5),(9,0,5,0,5),(-7,0,5,2,7),(-9,2,7,2,7)):
  if not k and((s==0 and d<0)or(s==1 and d>0)):continue
  if a<=f<=c and u<=r<=v:
   m=p<<d if d>0 else p>>-d;l=m<<d if d>0 else m>>-d
   if m&e and not l&o:
    fo=1;nb,nk,pr=ap(b,s,p,l,m,k)
    if pr:out.append((pa+(l,),tk|m))
    else:cp(nb,s,l,nk,pa+(l,),tk|m,out)
 if not fo and tk:out.append((pa,tk))
def ca(b,s):
 o=b[0]|b[1]|b[2]|b[3];E=~o&M;e=b[(1-s)*2]|b[(1-s)*2+1];src=0
 for x,ds in((b[s*2],D[:2] if s==0 else D[2:]),(b[s*2+1],D)):
  for d,mk in ds:
   m=((x&mk)<<d if d>0 else (x&mk)>>-d)&e
   l=((m&mk)<<d if d>0 else (m&mk)>>-d)&E
   src|=l>>(2*d) if d>0 else l<<(-2*d)
 out=[]
 while src:
  p=src&-src;src^=p;cp(b,s,p,bool(b[s*2+1]&p),(p,),0,out)
 return out
def qu(b,s):
 o=b[0]|b[1]|b[2]|b[3];E=~o&M;ms=[]
 for x,ds in((b[s*2],D[:2] if s==0 else D[2:]),(b[s*2+1],D)):
  for d,mk in ds:
   t=((x&mk)<<d if d>0 else (x&mk)>>-d)&E
   while t:
    l=t&-t;t^=l;ms.append((((l>>d if d>0 else l<<-d),l),0))
 return ms
def qt(b,s):
 o=b[0]|b[1]|b[2]|b[3];E=~o&M;mn=b[s*2];kg=b[s*2+1]
 k=((kg&~A)<<7|(kg&~H)<<9|(kg&~H)>>7|(kg&~A)>>9)&E
 return(((mn&~A)<<7|(mn&~H)<<9)if s==0 else((mn&~H)>>7|(mn&~A)>>9))&E|k
def sm(x,t,f):
 s=0
 while x:
  p=x&-x;x^=p;s+=t[(p.bit_length()-1)^f]
 return s
def ev(b):
 bm,bk,wm,wk=b;t=bc(bm)+bc(bk)+bc(wm)+bc(wk);kv=265+max(0,12-t)*9
 return sm(bm,PM,0)-sm(wm,PM,56)+kv*(bc(bk)-bc(wk))
def sr(b,s,dep,al,be,pl,nc):
 global N;N+=1
 if N>NC:raise X
 if nc>=40:return 0
 key=(*b,s,nc if nc>=20 else 0);en=TT.get(key);tm=None
 if en:
  tm=en[3]
  if en[0]>=dep:
   if en[2]==0:return en[1]
   if en[2]==1 and en[1]>al:al=en[1]
   elif en[2]==2 and en[1]<be:be=en[1]
   if al>=be:return en[1]
 ms=ca(b,s);cap=bool(ms)
 if dep<=0:
  st=ev(b) if s==0 else -ev(b)
  if not ms:return st if qt(b,s) else -99999+pl
  if st>=be:return be
  if st>al:al=st
 elif not ms:
  ms=qu(b,s)
  if not ms:return -99999+pl
 ek=b[(1-s)*2+1];ms.sort(key=lambda m:(m==tm,bc(m[1])*2+bc(m[1]&ek)*6 if m[1] else 0,m==KL.get(pl)),reverse=True)
 ao=al;best=-99999;bmv=None
 for m in ms:
  v=0 if not cap and nc+1>=40 else -sr(mv(b,s,m),1-s,dep-1,-be,-al,pl+1,0 if cap else nc+1)
  if v>best:best=v;bmv=m
  if v>al:al=v
  if al>=be:
   if not cap:KL[pl]=m
   break
 if dep>0:
  fl=2 if best<=ao else 1 if al>=be else 0
  TT[key]=(dep,best,fl,bmv)
 return best
def ch(b,s,nc,lg):
 global N,NC,MV
 MV+=1;NC=25000*(4-(MV>=300)-(MV>=600))//4
 ms=ca(b,s)
 if not ms:ms=qu(b,s)
 if len(ms)==1:r="".join(nm(x) for x in ms[0][0])
 else:
  best=ms[0];N=0
  try:
   for dep in range(41):
    al=-99999;bv=-99999;bmv=None
    for m in ms:
     v=0 if not m[1] and nc+1>=40 else -sr(mv(b,s,m),1-s,dep-1,-99999,-al,1,0 if m[1] else nc+1)
     if v>bv:bv=v;bmv=m
     if v>al:al=v
    best=bmv;ms.remove(bmv);ms.insert(0,bmv)
  except X:pass
  r="".join(nm(x) for x in best[0])
 return r if r in lg else lg[0]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,nc=ps(g["position"])
  g=post("/move",{"game":g["game"],"move":ch(b,s,nc,g["legal_moves"])})
