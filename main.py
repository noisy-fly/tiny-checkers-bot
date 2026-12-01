import json,os,urllib.request as R,urllib.error as E
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except E.HTTPError:exit(p)
S=[-1]*128;J=[-1]*128;NM=[""]*32;M=[ord(c)-49 for c in "09591110266358847;;8<??;@AAA1110"];G=[ord(c)-54 for c in "06936<936<?9<B?99?B<9?<639<63960"]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);NM[q]=chr(97+f)+str(r+1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
T=10**5;n=0;X=False;TT={};KL=[0]*256;H=[0]*2048;L=0;DZ=[(0,1),(2,3),(0,3),(0,3)]
def V(B,W,K,s):
 a=p=0
 for P,sg in ((B,1),(W,-1)):
  b=P
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;qq=q if sg>0 else 31-q
   if (K>>q)&1:a+=sg*150;p+=sg*G[qq]
   else:a+=sg*100;p+=sg*M[qq]
 c=(B|W).bit_count();v=a+p+a*(24-c)//96
 return v if s==0 else -v
def j(sq,kg,oc,th,tk,pa,ou,s):
 aj=False;a,z=DZ[kg*2+s]
 for d in range(a,z+1):
  ld=J[sq*4+d]
  if ld<0 or (oc>>ld)&1:continue
  md=S[sq*4+d]
  if not (th>>md)&1:continue
  aj=True;t=tk|(1<<md);pa.append(ld)
  if (not kg) and (ld>=28 if s==0 else ld<4):ou.append((tuple(pa),t,True))
  else:j(ld,kg,oc&~(1<<md),th&~(1<<md),t,pa,ou,s)
  pa.pop()
 if not aj and tk:ou.append((tuple(pa),tk,False))
def g(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cp=[]
 p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=(K>>q)&1;a,z=DZ[kg*2+s]
  for d in range(a,z+1):
   ld=J[q*4+d]
   if ld>=0 and not (oc>>ld)&1 and (th>>S[q*4+d])&1:j(q,kg,oc&~(1<<q),th,0,[q],cp,s);break
 if cp:return cp
 ou=[];p=us
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l
  kg=(K>>q)&1;a,z=DZ[kg*2+s]
  for d in range(a,z+1):
   t=S[q*4+d]
   if t<0 or (oc>>t)&1:continue
   cr=(not kg) and (t>=28 if s==0 else t<4)
   ou.append(((q,t),0,cr))
 return ou
def mk(B,W,K,s,m):
 pa,cp,cr=m;f=pa[0];t=pa[-1];K2=K&~(1<<f)&~cp
 if (K>>f)&1 or cr:K2|=(1<<t)
 if s==0:return (B&~(1<<f)&~cp)|(1<<t),W&~cp,K2,1
 return B&~cp,(W&~(1<<f)&~cp)|(1<<t),K2,0
def sr(B,W,K,s,d,al,be,pl,qu):
 global n,X
 n+=1
 if X:return 0
 if qu>=40:return -V(B,W,K,s)//8
 if L and n>=L:X=True;return 0
 mv=g(B,W,K,s)
 if not mv:return -T+pl
 if d<=0 and not mv[0][1]:return V(B,W,K,s)
 k=(B,W,K,s);e=TT.get(k);tm=None
 if e and e[1]>=d:
  v,f,tm=e[0],e[2],e[3]
  if f==0 or (f==1 and v>=be) or (f==2 and v<=al):return v
 sc=[]
 for m in mv:
  pa,cp,cr=m;cd=pa[0]*32+pa[-1];v=0
  if tm and pa[0]==tm[0] and pa[-1]==tm[1]:v=1000000
  elif cp:v=10000+cp.bit_count()*100+(500 if cr else 0)
  elif pl<128 and cd==KL[pl*2]:v=9000
  elif pl<128 and cd==KL[pl*2+1]:v=8000
  else:v=H[s*1024+cd]
  sc.append((v,m))
 sc.sort(key=lambda x:-x[0]);bs=-T-1;bm=mv[0];a0=al
 for _,m in sc:
  B2,W2,K2,ns=mk(B,W,K,s,m)
  v=-sr(B2,W2,K2,ns,d-1,-be,-al,pl+1,0 if m[1] else qu+1)
  if X:return 0
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m[1] and not m[2] and pl<128:
    cd=m[0][0]*32+m[0][-1]
    if KL[pl*2]!=cd:KL[pl*2+1]=KL[pl*2];KL[pl*2]=cd
    H[s*1024+cd]+=d*d+1
   break
 TT[k]=(bs,d,2 if bs<=a0 else (1 if bs>=be else 0),bm)
 return bs
def rt(B,W,K,s,qu,md):
 global n,X,L
 mv=g(B,W,K,s)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda m:-m[1].bit_count())
 bs=mv[0];n=0
 for d in range(1,md+1):
  X=False;L=20000;al=-T-1;sd=[]
  for m in mv:
   B2,W2,K2,ns=mk(B,W,K,s,m)
   v=-sr(B2,W2,K2,ns,d-1,-T-1,-al,1,0 if m[1] else qu+1)
   if X:break
   sd.append((v,m))
   if v>al:al=v
  if X:break
  sd.sort(key=lambda x:-x[0]);mv=[m for _,m in sd];bs=mv[0]
  if sd[0][0]>=T-128:break
 return bs
def ps(po):
 a,b,c=po.split();B=0;W=0;K=0
 for i,ch in enumerate(a):
  if ch!='.':
   if ch in 'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
 return B,W,K,0 if b=='b' else 1,int(c)
while True:
 y=P("/game",{})
 if y["status"]=="done":break
 while y["status"]=="your_move":
  B,W,K,s,qu=ps(y["position"])
  m=rt(B,W,K,s,qu,64)
  y=P("/move",{"game":y["game"],"move":''.join(NM[x] for x in m[0])})
