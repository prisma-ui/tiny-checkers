import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code}")
F="abcdefgh"
def idx(r,f):return r*4+(f>>1)
def nm(i):return F[(i&3)*2+(i>>2&1)]+str((i>>2)+1)
def mvname(m):return "".join(nm(i) for i in m[0])
S=[];J=[];MR=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  s.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
  a,b=r+2*dr,f+2*df
  j.append((a*4+(b>>1),idx(r+dr,f+df)) if 0<=a<8 and 0<=b<8 else (-1,-1))
 S.append(s);J.append(j);MR.append((7-r)*4+((7-f)>>1))
PM=[0]*32;PK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 PM[i]=r*6+(3 if 2<=f<=5 else 0)+(3 if 3<=f<=4 else 0)+(4 if r==0 else 0)
 PK[i]=(12-abs(2*f-7)-abs(2*r-7))//2
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;a=abs(p)
   v=(100 if a==1 else 160)+(PM[i] if a==1 else PK[i]) if p>0 else (100 if a==1 else 160)+(PM[MR[i]] if a==1 else PK[MR[i]])
   t+=v if p>0 else -v
 if n<24:t+=t*(24-n)//24
 return t if s==1 else -t
def jumps(b,i,p,s):
 r=[]
 for d in range(4):
  if p==1 and d>1:continue
  if p==-1 and d<2:continue
  l,m=J[i][d]
  if l>=0 and b[l]==0 and b[m]*s<0:
   v=b[m];b[l]=p;b[i]=0;b[m]=0
   c=(p==1 and l>>2==7) or (p==-1 and l>>2==0)
   if c:b[l]=p*2
   if c:r.append(((i,l),(m,)))
   else:
    q=jumps(b,l,b[l],s)
    r+=[((i,)+a,(m,)+c) for a,c in q] if q else [((i,l),(m,))]
   b[i]=p;b[l]=0;b[m]=v
 return r
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jumps(b,i,p,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if p==1 and d>1:continue
    if p==-1 and d<2:continue
    t=S[i][d]
    if t>=0 and b[t]==0:m.append(((i,t),()))
 return m
def do(b,mv):
 a,c=mv;p=b[a[0]];v=[b[x] for x in c]
 b[a[-1]]=p;b[a[0]]=0
 for x in c:b[x]=0
 k=(p==1 and a[-1]>>2==7) or (p==-1 and a[-1]>>2==0)
 if k:b[a[-1]]=p*2
 return p,v,k
def undo(b,mv,p,v,k):
 a,c=mv;b[a[0]]=p;b[a[-1]]=0
 for x,y in zip(c,v):b[x]=y
TT={};N=[0];BUD=10000;INF=10**6
class TO(Exception):pass
def qs(b,s,al,be):
 st=ev(b,s)
 if st>=be:return be
 al=max(al,st)
 ms=gen(b,s)
 if not ms:return -99999
 ms.sort(key=lambda mv:-len(mv[1]))
 if not ms[0][1]:return al
 for mv in ms:
  p,v,k=do(b,mv);sc=-qs(b,-s,-be,-al);undo(b,mv,p,v,k)
  if sc>=be:return be
  if sc>al:al=sc
 return al
def sr(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise TO
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 ms=gen(b,s)
 if not ms:return -99999+pl
 if d<=0:return qs(b,s,al,be)
 ms.sort(key=lambda mv:(0 if e and mv==e[3] else 1,-len(mv[1])))
 best=-INF;bm=None;fl=2
 for mv in ms:
  p,v,k=do(b,mv);sc=-sr(b,-s,d-1,-be,-al,pl+1);undo(b,mv,p,v,k)
  if sc>best:best=sc;bm=mv
  if sc>al:al=sc;fl=0
  if al>=be:fl=1;break
 TT[k]=(d,best,fl,bm)
 return best
def choose(pos,legal):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2,'.':0}[ch]
 s=1 if pos.split()[1]=='b' else -1
 ms=gen(b,s)
 if len(ms)==1:return mvname(ms[0])
 best=ms[0]
 for d in range(2,11):
  N[0]=0
  try:
   al=-INF;cur=best
   ms.sort(key=lambda mv:(0 if mv==best else 1,-len(mv[1])))
   for mv in ms:
    p,v,k=do(b,mv);sc=-sr(b,-s,d-1,-INF,-al,1);undo(b,mv,p,v,k)
    if sc>al:al=sc;cur=mv
   best=cur
  except TO:break
 return mvname(best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
