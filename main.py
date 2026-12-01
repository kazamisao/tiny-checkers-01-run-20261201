import json,os,time,urllib.request as u
def N(q,o):
 r,f=q>>2,(q&3)*2+(q>>2&1)
 return tuple((r+d*o)*4+((f+e*o)>>1)if-1<r+d*o<8 and-1<f+e*o<8 else-1 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)))
S=[N(q,1)for q in range(32)];J=[N(q,2)for q in range(32)]
C=(13,14,17,18);E=(9,10,21,22)+C
P=[(q>>2)*4+(q in C)*2+(q in E)for q in range(32)]
K=[(q in C)*4+(q in E)*2 for q in range(32)]
M=30000;O=[0];B=[0];H={};Q={};W=[0,0];X=Exception
def T(t):
 p=t.split();b=bytearray((1,2,0,255,254)["bB.wW".index(c)]for c in p[0])
 return b,2*(p[1]=="b")-1,int(p[2])
def F(b,q,k,D,p,c,o,s):
 n=False
 for d in D:
  l=J[q][d]
  if l<0 or b[l]:continue
  m=S[q][d];v=b[m]
  if not v or(v<128)==(s>0):continue
  n=True;z=b[q];b[m]=0;b[q]=0
  if not k and(l>>2)==7*(s>0):o.append((p+(l,),c+(m,)))
  else:
   b[l]=z;F(b,l,k,D,p+(l,),c+(m,),o,s);b[l]=0
  b[q]=z;b[m]=v
 if not n and c:o.append((p,c))
def G(b,s):
 o=[];n=[]
 for q in range(32):
  v=b[q]
  if not v or(v<128)!=(s>0):continue
  k=v in(2,254);D=(0,1,2,3)if k else(0,1)if s>0 else(2,3)
  F(b,q,k,D,(q,),(),o,s)
  for d in D:
   t=S[q][d]
   if t>=0 and not b[t]:n.append(((q,t),()))
 return list({(x[0][0],x[0][-1],tuple(sorted(x[1]))):x for x in o}.values())or n
def A(b,m):
 p,c=m;z=b[p[0]];o=z;b[p[0]]=0;t=[(x,b[x])for x in c]
 for x,_ in t:b[x]=0
 if z in(1,255)and(p[-1]>>2)==7*(z==1):z=2 if z==1 else 254
 b[p[-1]]=z
 return(o,t)
def U(b,m,i):
 o,t=i;p,c=m;b[p[-1]]=0
 for x,v in t:b[x]=v
 b[p[0]]=o
def V(b,s,n):
 a=c=0
 for q,v in enumerate(b):
  if v==1:a+=100+P[q]
  elif v==2:a+=165+K[q]
  elif v==255:c+=100+P[31-q]
  elif v==254:c+=165+K[31-q]
 i=a-c
 if b[1]==1==b[3]and b.count(255)>4:i+=6
 if b[28]==255==b[30]and b.count(1)>4:i-=6
 if a+c:i+=int(80*i/(a+c))
 i=i if s>0 else -i
 if i>50:i-=n
 elif i<-50:i+=n//2
 return i+2
def R(m,t,b):
 return sorted(m,key=lambda v:(v!=t,-len(v[1]),-(b[v[0][0]]in(1,255)and(v[0][-1]>>2)in(0,7)),-Q.get(v[0],0),-P[v[0][-1]]))
def Jj(x,p):
 return x+p if x>M-1000 else x-p if x<-M+1000 else x
def Z(b,s,d,a,e,p,n,l):
 if n>=40:return 0
 O[0]+=1
 if O[0]>=B[0]:raise X()
 y,z=a,e;u=None;k=None
 if d>=2:
  k=(bytes(b),s,n);q=H.get(k)
  if q is not None:
   u=q[3]
   if q[0]>=d:
    r=Jj(q[1],-p)
    if q[2]==0:return r
    if q[2]==1 and r>a:a=r
    elif q[2]==2 and r<e:e=r
    if a>=e:return r
 m=G(b,s)
 if not m:return -M+p
 if d<=0:
  if any(x[1]for x in m):return Y(b,s,a,e,p,n,l)
  if n>=38:return 0
  return V(b,s,n)
 m=R(m,u,b);f=-M-1;g=m[0];c=a
 for v in m:
  i=A(b,v);o=0 if v[1]else n+1
  r=-Z(b,-s,d-1,-e,-c,p+1,o,l+1);U(b,v,i)
  if r>f:f=r;g=v
  if f>c:c=f
  if c>=e:Q[v[0]]=Q.get(v[0],0)+d*d;break
 if k is not None and len(H)<9**6:
  H[k]=(d,Jj(f,p),0 if y<f<z else(1 if f>=z else 2),g)
 return f
def Y(b,s,a,e,p,n,l):
 m=[x for x in G(b,s)if x[1]]
 if not m:
  if n>=38:return 0
  return V(b,s,n)
 m.sort(key=lambda v:-len(v[1]));f=-M-1;c=a
 for v in m:
  O[0]+=1
  if O[0]>=B[0]:raise X()
  i=A(b,v);r=-Y(b,-s,-e,-c,p+1,0,l+1);U(b,v,i)
  if r>f:f=r
  if f>c:c=f
  if c>=e:break
 return f
def L(b,s,n,l):
 m=G(b,s)
 if len(m)==1:return m[0]
 if l<W[1]:W[0]=0
 W[1]=l;w=time.time()
 B[0]=(24000,20000,12000,6000)[(l>19)+(l>49)+(l>99)]>>(W[0]>220)
 O[0]=0;H.clear();Q.clear();f=m[0]
 for d in range(1,17):
  try:
   c=-M-1
   for v in R(m,f,b):
    i=A(b,v);o=0 if v[1]else n+1
    r=-Z(b,-s,d-1,-M-1,-c,1,o,l+1);U(b,v,i)
    if r>c:c=r;f=v
  except X:break
 W[0]+=time.time()-w
 return f
def I(t):
 q=[]
 for i in range(0,len(t),2):
  r=int(t[i+1])-1;f=ord(t[i])-97;q.append(r*4+(f-r%2)//2)
 c={S[a][d]for a,b in zip(q,q[1:])if abs(a//4-b//4)==2 for d in range(4)if J[a][d]==b}
 return(q[0],q[-1],frozenset(c))
def CH(t,l,p):
 b,s,n=T(t);m=G(b,s)
 if not m:return l[0]
 y={I(x):x for x in l};v=L(b,s,n,p);k=(v[0][0],v[0][-1],frozenset(v[1]))
 return y.get(k,l[0])
def PS(a,d):
 with u.urlopen(u.Request(os.getenv("MAKEFUN_ENV_URL")+a,data=json.dumps(d).encode()))as r:return json.load(r)
while True:
 g=PS("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=PS("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"],g["plies"])})
