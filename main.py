import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
LIM=30000
D=((1,1),(1,-1),(-1,1),(-1,-1))
def ix(x,y):return x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1
A=[];J=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 A.append([ix(r+d,f+e) for d,e in D])
 J.append([ix(r+2*d,f+2*e) for d,e in D])
TT={};KI=[None]*64;HI=[0]*1024;ND=[0]
class X(Exception):pass
def cr(x,l):return abs(x)==1 and (l>>2)==(7 if x>0 else 0)
def fl(i):return (i&3)*2+((i>>2)&1)
def mst(m):return ''.join(chr(97+fl(i))+str(i//4+1) for i in m[0])
def pmv(m):
 p=[]
 for k in range(0,len(m),2):
  r=int(m[k+1])-1;f=ord(m[k])-97;p.append(r*4+(f-(r&1))//2)
 c=[]
 for a,b in zip(p,p[1:]):
  if abs((a>>2)-(b>>2))==2:
   r=((a>>2)+(b>>2))//2;f=(fl(a)+fl(b))//2;c.append(r*4+(f-(r&1))//2)
 return (tuple(p),tuple(c))
def parse(p):
 t=p.split()
 return [{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in t[0]],1 if t[1]=='b' else -1
def jp(b,s,i,pa,ca,out):
 p=b[i];ds=range(4) if abs(p)==2 else((0,1),(2,3))[s<0];a=0
 for d in ds:
  m=A[i][d];l=J[i][d]
  if m>=0 and b[m]*s<0 and l>=0 and b[l]==0:
   a=1;z=b[m];b[m]=0;b[i]=0
   if cr(p,l):
    b[l]=p*2;out.append((pa+(l,),ca+(m,)));b[l]=0
   else:
    b[l]=p;jp(b,s,l,pa+(l,),ca+(m,),out);b[l]=0
   b[i]=p;b[m]=z
 if not a and len(pa)>1:out.append((pa,ca))
def gen(b,s):
 c=[];u=[]
 for i,p in enumerate(b):
  if p*s>0:
   j=[];jp(b,s,i,(i,),(),j)
   if j:c+=j
   else:
    for d in (range(4) if abs(p)==2 else((0,1),(2,3))[s<0]):
     t=A[i][d]
     if t>=0 and b[t]==0:u.append(((i,t),()))
 return c or u
def ev(b,s):
 t=0;n=0;k=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;c=7-abs(2*fl(i)-7)
   if abs(p)==1:
    n+=1;v=100+c+(6*r if p>0 else 6*(7-r))
   else:
    v=260+2*c;k+=c if p>0 else -c
   t+=v if p>0 else -v
 if not n and t:t+=8*k*(1 if t>0 else -1)
 return t*s
def ap(b,m):
 p=m[0];c=m[1];x=b[p[0]];b[p[0]]=0
 for n in c:b[n]=0
 l=p[-1]
 if cr(x,l):x*=2
 b[l]=x
def ok(b,s,pl,tm):
 def k(m):
  f=m[0][0];l=m[0][-1];v=(100000 if m==tm else 0)+sum(260 if abs(b[n])==2 else 100 for n in m[1])*10
  if cr(b[f],l):v+=5000
  if pl<64 and KI[pl]==(f,l):v+=900
  return -(v+HI[f*32+l])
 return k
def qs(b,s,a,be,qd):
 ND[0]+=1
 if ND[0]>LIM:raise X
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 if qd>10:return a
 g=gen(b,s)
 if not g:return -99990
 ms=[m for m in g if m[1]]
 if not ms:return a
 for m in sorted(ms,key=ok(b,s,0,None)):
  c=list(b);ap(c,m)
  v=-qs(c,-s,-be,-a,qd+1)
  if v>a:a=v
  if a>=be:return be
 return a
def ab(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise X
 if d<=0:return qs(b,s,a,be,0)
 key=(tuple(b),s);e=TT.get(key);tm=None
 if e and e[0]>=d:
  tm=e[3]
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 ms=gen(b,s)
 if not ms:return -99999+pl
 a0=a;best=-10**9;bm=None
 for m in sorted(ms,key=ok(b,s,pl,tm)):
  c=list(b);ap(c,m)
  v=-ab(c,-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if best>a:a=best
  if a>=be:
   if not m[1]:
    KI[pl]=(m[0][0],m[0][-1]);HI[m[0][0]*32+m[0][-1]]+=d*d
   break
 TT[key]=(d,2 if best<=a0 else 1 if best>=be else 0,best,bm)
 return best
def choose(pos,legal):
 b,s=parse(pos)
 ms=[pmv(m) for m in legal]
 if len(ms)==1:return legal[0]
 ND[0]=0;best=ms[0]
 ms.sort(key=ok(b,s,0,None))
 for d in range(1,17):
  try:
   cur=None;ba=-10**9
   for m in ms:
    c=list(b);ap(c,m)
    v=-ab(c,-s,d-1,-10**9,10**9,1)
    if v>ba:ba=v;cur=m
   best=cur;ms.remove(cur);ms.insert(0,cur)
  except X:break
 return mst(best)
def post(p,dy):
 r=q.Request(U+p,data=json.dumps(dy).encode())
 try:
  with q.urlopen(r) as x:return json.load(x)
 except Exception as e:return {"_e":getattr(e,"code",0)}
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   mv=choose(g["position"],g["legal_moves"])
   for m in [mv]+g["legal_moves"]:
    h=post("/move",{"game":g["game"],"move":m})
    if "_e" not in h:break
   else:h=post("/resign",{"game":g["game"]})
   g=h
 print("done",g["wins"],g["draws"],g["losses"])
