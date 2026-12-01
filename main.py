import os,json,urllib.request as U
URL=os.environ["MAKEFUN_ENV_URL"]
ST=[]
for i in range(32):
 p=i&3;r=i>>2
 if r%2==0:s=[i+3 if p>0 else-1,i+4,i-5 if p>0 else-1,i-4]
 else:s=[i+4,i+5 if p<3 else-1,i-4,i-3 if p<3 else-1]
 if r==7:s[0]=s[1]=-1
 if r==0:s[2]=s[3]=-1
 ST.append(s)
LD=[[ST[s[d]][d] if s[d]>=0 else-1 for d in range(4)] for s in ST]
NM=[chr(97+2*(i&3)+((i>>2)&1))+str((i>>2)+1) for i in range(32)]
PS=[6*(i>>2)+3*max(0,(i>>2)-4)+(4 if 8<=i<24 else 0) for i in range(32)]
INF=999999;MT=100000;ND=LIM=0;KL={}
Z=Exception
def bt(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def ch(B,W,K,sd,sq,kg,ph,cm,out):
 E=W if sd==0 else B;O=B|W
 ds=(0,1,2,3) if kg else (0,1) if sd==0 else (2,3)
 ex=0
 for d in ds:
  n=ST[sq][d];l=LD[sq][d]
  if n<0 or l<0 or not (E>>n)&1 or (O>>l)&1:continue
  ex=1;nb=1<<n;lb=1<<l
  if sd==0:B2,W2=B^(1<<sq)|lb,W&~nb
  else:B2,W2=B&~nb,W^(1<<sq)|lb
  K2=K&~nb
  if kg:K2=K2^(1<<sq)|lb
  if not kg and (l>27 if sd==0 else l<4):out.append((ph[0],ph+(l,),cm|nb,1))
  else:ch(B2,W2,K2,sd,l,kg,ph+(l,),cm|nb,out)
 if not ex and cm:out.append((ph[0],ph,cm,0))
def gn(B,W,K,sd):
 M=B if sd==0 else W;O=B|W;cp=[];qu=[]
 for sq in bt(M):
  kg=(K>>sq)&1
  ch(B,W,K,sd,sq,kg,(sq,),0,cp)
  ds=(0,1,2,3) if kg else (0,1) if sd==0 else (2,3)
  for d in ds:
   n=ST[sq][d]
   if n>=0 and not (O>>n)&1:qu.append((sq,(sq,n),0,1 if not kg and (n>27 if sd==0 else n<4) else 0))
 return cp if cp else qu
def ap(B,W,K,sd,m):
 f,p,cm,pr=m;t=p[-1]
 if sd==0:B,W=B^(1<<f)|(1<<t),W&~cm
 else:B,W=B&~cm,W^(1<<f)|(1<<t)
 if (K>>f)&1:K=K^(1<<f)|(1<<t)
 K&=~cm
 if pr:K|=1<<t
 return B,W,K
def ev(B,W,K):
 s=0;m=0;t=0;x=B
 while x:
  b=x&-x;i=b.bit_length()-1;x^=b;t+=1
  if (K>>i)&1:s+=265;m+=265
  else:s+=100+PS[i];m+=100
 x=W
 while x:
  b=x&-x;i=b.bit_length()-1;x^=b;t+=1
  if (K>>i)&1:s-=265;m-=265
  else:s-=100+PS[31-i];m-=100
 if m:s+=abs(m)*(24-t)//32*(1 if m>0 else -1)
 return s
def cv(cm,K):
 v=0
 for i in bt(cm):v+=265 if (K>>i)&1 else 100
 return v
def qs(B,W,K,sd,a,b,ply,mv):
 global ND;ND+=1
 if ND>LIM:raise Z
 if not mv:return -MT+ply
 if not mv[0][2]:return ev(B,W,K) if sd==0 else -ev(B,W,K)
 bs=-INF
 mv.sort(key=lambda m:-cv(m[2],K))
 for m in mv:
  B2,W2,K2=ap(B,W,K,sd,m)
  sc=-qs(B2,W2,K2,1-sd,-b,-a,ply+1,gn(B2,W2,K2,1-sd))
  if sc>bs:bs=sc
  if sc>a:a=sc
  if a>=b:break
 return bs
def sr(B,W,K,sd,dp,a,b,nc,ply):
 global ND;ND+=1
 if ND>LIM:raise Z
 if nc>=40:return 0
 mv=gn(B,W,K,sd)
 if not mv:return -MT+ply
 if dp<=0:return qs(B,W,K,sd,a,b,ply,mv)
 kl=KL.get(ply)
 mv.sort(key=lambda m:(0,-cv(m[2],K)) if m[2] else (1,0) if (m[0],m[1])==kl else (2,0))
 bs=-INF
 for m in mv:
  B2,W2,K2=ap(B,W,K,sd,m)
  if m[2]:sc=-sr(B2,W2,K2,1-sd,dp-1,-b,-a,0,ply+1)
  elif nc+1>=40:sc=0
  else:sc=-sr(B2,W2,K2,1-sd,dp-1,-b,-a,nc+1,ply+1)
  if sc>bs:bs=sc
  if sc>a:a=sc
  if a>=b:
   if not m[2]:KL[ply]=(m[0],m[1])
   break
 return bs
def pick(B,W,K,sd,nc,pl,used):
 mv=gn(B,W,K,sd)
 if len(mv)==1:return mv[0],0
 bd=14000 if pl<=240 else 9000
 if used>2000000:bd=7000
 if used>3000000:bd=3500
 global ND,LIM;LIM=bd
 bm=mv[0];dp=1
 while dp<60:
  ND=0
  mv.sort(key=lambda m:(m!=bm,-cv(m[2],K)))
  a=-INF;bs=-INF;cb=None
  try:
   for m in mv:
    B2,W2,K2=ap(B,W,K,sd,m)
    if m[2]:sc=-sr(B2,W2,K2,1-sd,dp-1,-INF,-a,0,1)
    elif nc+1>=40:sc=0
    else:sc=-sr(B2,W2,K2,1-sd,dp-1,-INF,-a,nc+1,1)
    if sc>bs:bs=sc;cb=m
    if sc>a:a=sc
  except Z:break
  if cb:bm=cb
  if ND>bd:break
  dp+=1
 return bm,ND
def post(p,d):
 q=U.Request(URL+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return json.loads(U.urlopen(q).read())
def parse(s):
 b,sd,nc=s.split();B=W=K=0
 for i,c in enumerate(b):
  if c in"bB":B|=1<<i
  if c in"wW":W|=1<<i
  if c in"BW":K|=1<<i
 return B,W,K,0 if sd=="b" else 1,int(nc)
if __name__=="__main__":
 T=0;g=post("/game",{})
 while g.get("status")!="done":
  if g["status"]=="your_move":
   B,W,K,sd,nc=parse(g["position"])
   m,u=pick(B,W,K,sd,nc,g["plies"],T)
   T+=u
   g=post("/move",{"game":g["game"],"move":"".join(NM[x] for x in m[1])})
  else:g=post("/game",{})
