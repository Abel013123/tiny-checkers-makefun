import json as j,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def p(a,b):
 return j.load(u.urlopen(u.Request(E+a,j.dumps(b).encode())))
R=[s>>2 for s in range(32)];F=[(s&3)*2+((s>>2)&1) for s in range(32)]
D=(1,1,-1,-1);G=(-1,1,-1,1);A=[0]*32;I=[0]*32
S=[[-1]*4 for _ in range(32)];P=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=R[s],F[s]
 for d in range(4):
  a=r+D[d];b=f+G[d]
  if 0<=a<8 and 0<=b<8:S[s][d]=a*4+(b>>1)
  a+=D[d];b+=G[d]
  if 0<=a<8 and 0<=b<8:P[s][d]=a*4+(b>>1)
 m=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=[0,0,8,0,4,0,8,0][f]
 A[s]=m;I[s]=3*(min(f,7-f)+min(r,7-r))-6
N=0;L=0;B=0;T={};H=[0.]*2048
def J(a,s,k,f,l,o,t,c,C,v):
 n=0
 for d in range(f,l+1):
  e=P[s][d]
  if e<0 or(o>>e)&1:continue
  h=S[s][d]
  if not(t>>h)&1:continue
  n=1;q=c|(1<<h)
  if not k and(C>>e)&1:v.append((a|e<<5|1024,q))
  else:J(a,e,k,f,l,o&~(1<<h),t&~(1<<h),q,C,v)
 if not n and c:v.append((a|s<<5,c))
def g(B,W,K,s):
 v=[];o=B|W;U=B if s==0 else W;T_=W if s==0 else B;C=0xF0000000 if s==0 else 15;f=0 if s==0 else 2;w=[]
 m=U
 while m:
  q=m&-m;x=q.bit_length()-1;m^=q;k=(K>>x)&1;w.append((x,k));J(x,x,k,0 if k else f,3 if k else f+1,o&~(1<<x),T_,0,C,v)
 if v:return v,1
 for x,k in w:
  for d in range(0 if k else f,4 if k else f+2):
   y=S[x][d]
   if y>=0 and not(o>>y)&1:v.append((x|y<<5|(1024 if not k and(C>>y)&1 else 0),0))
 return v,0
def V(B,W,K,s):
 a=b=0
 for M,g_ in((B,1),(W,-1)):
  m=M
  while m:
   q=m&-m;x=q.bit_length()-1;m^=q;y=x if g_>0 else 31-x
   if(K>>x)&1:a+=300*g_;b+=I[y]*g_
   else:a+=100*g_;b+=A[y]*g_
 c=B.bit_count()+W.bit_count()
 d=a+int(a*(24-c)/96)+b
 return d if s==0 else-d
def U(z,m,c):
 B,W,K,s,q=z;f=1<<(m&31);t=1<<((m>>5)&31);w=(K&f)!=0
 if s==0:B^=f|t;W&=~c
 else:W^=f|t;B&=~c
 K&=~c
 if w:K^=f|t
 elif m&1024:K|=t
 return B,W,K,s^1,0 if c else q+1
def n(z,d,a,b,y,l):
 global N,B
 N+=1
 if N>=L:B=1;return 0
 W,X,K,s,q=z
 if q>=40:return 0
 v,c=g(W,X,K,s)
 if not v:return-100000+y
 if l<=0:return 0
 if d<=0 and not c:return V(W,X,K,s)
 if d<0:d=0
 e=(W,X,K,s,q,min(l,128));t=T.get(e);h=t[3] if t else-1
 if t and t[0]>=d:
  o=t[2];o=o-y if o>99800 else o+y if o<-99800 else o
  if t[1]==1 or t[1]==2 and o>=b or t[1]==3 and o<=a:return o
 def k(mc):
  m,c=mc
  if m==h:return 1<<30
  if c:return(1<<29)+100*c.bit_count()+200*(c&K).bit_count()
  if m&1024:return 1<<28
  return min(H[s*1024+(m&1023)],(1<<27)-1)
 v.sort(key=k,reverse=True);A0=a;S_=-100001;M=v[0][0];C=v[0][1]
 for i,(m,c) in enumerate(v):
  z2=U(z,m,c)
  if i==0:o=-n(z2,d-1,-b,-a,y+1,l-1)
  else:
   o=-n(z2,d-1,-a-1,-a,y+1,l-1)
   if a<o<b:o=-n(z2,d-1,-b,-a,y+1,l-1)
  if B:return 0
  if o>S_:S_,M,C=o,m,c
  if o>a:a=o
  if a>=b:
   if not c and not m&1024:H[s*1024+(m&1023)]+=d*d+1
   break
 f=3 if S_<=A0 else 2 if S_>=b else 1
 o=S_+y if S_>99800 else S_-y if S_<-99800 else S_
 T[e]=(d,f,o,M,C)
 return S_
def r(z,l):
 global N,L,B,T,H
 T={};H=[0.]*2048
 v,c=g(*z[:4])
 if not v:return None
 if len(v)==1:return v[0]
 o=v;bs=0
 for d in range(1,33):
  N=0;L=1e9 if d==1 else 7000;B=0;a=-100001;s=[]
  for m,c in o:
   x=-n(U(z,m,c),d-1,-100001,-a,1,l-1)
   if B:break
   s.append((x,m,c))
   if x>a:a=x
  if B:break
  s.sort(key=lambda t:-t[0]);o=[(m,c)for x,m,c in s];bs=s[0][0]
  if bs>=99800:break
 return o[0]
def Q(t):
 return(int(t[1])-1)*4+((ord(t[0])-97)>>1)
def C(t):
 s=[Q(t[i:i+2])for i in range(0,len(t),2)];c=0
 for a,b in zip(s,s[1:]):
  if abs(R[a]-R[b])==2:c|=1<<((R[a]+R[b])//2*4+((F[a]+F[b])//2>>1))
 return c
def X(g):
 t=g["position"].split();B=W=K=0
 for i,h in enumerate(t[0]):
  if h in"bB":B|=1<<i
  if h in"wW":W|=1<<i
  if h in"BW":K|=1<<i
 z=(B,W,K,0 if t[1]=="b" else 1,int(t[2]));v=r(z,400-g["plies"])
 if v is None:return None
 m,c=v;f=m&31;o=(m>>5)&31
 for x in g["legal_moves"]:
  if Q(x[:2])==f and Q(x[-2:])==o and C(x)==c:return x
 return g["legal_moves"][0]
while 1:
 h=p("/game",{})
 if h["status"]=="done":break
 while h["status"]=="your_move":
  m=X(h)
  h=p("/move",{"game":h["game"],"move":m})
