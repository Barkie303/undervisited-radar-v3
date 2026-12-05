# Radar v3: breakout odds ranking.
import json,math,os
from statistics import median as med
lg,ex=math.log,math.exp
W=[1/math.log2(i+2)for i in range(10)];D=[0]+[sum(W[:k])for k in range(1,11)]
C=[float(v)for v in".276 -.285 -.620 1.529 -.192 -.107 .662 -.093 .359 -.218 -.036 -.140 .185 .235 .251 .366 .207 -.076 -1.350 .098 .039 .893 -.183 -.157 1.118 -.100 -.100 .230 -.220 .314 -.164".split()]
def drift(gs):
 r=[]
 for g in gs:
  if g["visits"]>=25000:
   dv=g["daily_visits"];h=len(dv)//2;a=sum(dv[:h]);b=sum(dv[h:])
   if a>200:r.append(b/a)
 return med(r)if r else 1
def prob(g,dr):
 d=g["daily_visits"];age=min(g["days_since_release"],14);s=d[-age:]if age<14 else d
 a=[];raw=[]
 for t,x in enumerate(s):
  raw.append(float(x))
  if age>=6 and t>=3:
   b=med(a[max(0,t-5):t])
   if b>0:x=min(x,1.8*b+5)
  a.append(float(x))
 n=len(a);fav=g["favorites"]/(g["visits"]+150);ses=g["avg_session_min"]
 if n>=3:
  ys=[lg(x+1)for x in a];ws=[1+.05*t for t in range(n)];sw=sum(ws)
  mx=sum(w*t for w,t in zip(ws,range(n)))/sw;my=sum(w*y for w,y in zip(ws,ys))/sw
  dn=sum(w*(t-mx)**2 for w,t in zip(ws,range(n)))
  sl=sum(w*(t-mx)*(y-my)for w,t,y in zip(ws,range(n),ys))/dn if dn else 0
  L=ex(my+sl*(n-1-mx))-1;rs=(sum(w*(y-my-sl*(t-mx))**2 for w,t,y in zip(ws,range(n),ys))/sw)**.5
 elif n==2:L=sum(a)/2;sl=lg((a[1]+1)/(a[0]+1));rs=.3
 else:L=a[0];sl=0;rs=.3
 L=max(L,1);yg=age<=5
 if yg:sl=(n*sl+6*(.05+.6*(dr-1)))/(n+6);L=max(L,.9*sum(a)/n)
 else:sl*=n/(n+2)
 m=min(n,6)
 if m>=3:
  ys=[lg(x+1)for x in a[-m:]];mx=(m-1)/2;my=sum(ys)/m;dn=sum((t-mx)**2 for t in range(m))
  sr=sum((t-mx)*(y-my)for t,y in enumerate(ys))/dn if dn else 0
 else:sr=sl
 l3=sum(a[-3:])/min(n,3);pk=max(a);pp=a.index(pk)
 fd=lg((l3+1)/(pk+1));fr=lg((sum(raw[-3:])/min(n,3)+1)/(max(raw)+1))
 sp=lg((pk+1)/(med(a)+1));up=sum(1 for i in range(1,n)if a[i]>a[i-1])/max(n-1,1)
 g3=lg((sum(a[-3:])/3+1)/(sum(a[:3])/3+1))/(n-3)if n>=6 else sl
 gg=max(min(sl+.3*(sr-sl),.5),-.2)+.175*(dr-1)
 st=10.812*fav+.987*ses/10;h=ex(1.975+st);nd=100000-g["visits"]
 x=lg(sum(L*ex(gg*h*(1-ex(-t/h)))for t in range(1,31))/nd)
 go=.18+.175*(dr-1);xo=lg(sum(L*ex(go*h*(1-ex(-max(t-8,0)/h)))for t in range(1,31))/nd)
 lL=lg(L);rq=lg(L/(nd/30));fl=max(0,1-abs(sl)*6);dd=dr-1;se=ses/10
 f=[x,sr,fd,fav,se,st,sl*st,lL,rq,yg,yg*lL,yg*fav*10,yg*se,dd,dd*x,lg(max(age,1)),st*fl,fd*st,yg*dd,yg*st,yg*x,rs,sp,up,g3,(n-1-pp)/max(n-1,1),sr*st,fr,sr-sl,xo,xo*fl]
 z=-.526+sum(c*v for c,v in zip(C,f));v=2.423*z-.216+.986*dd-.620*z*dd-.3
 if dr<.885:v+=40*(dr-.885)
 return 1/(1+ex(-max(min(v,30),-30)))
def pick_k(ps):
 bv,bk=-1,0
 for k in range(11):
  mu=sum(ps[k:]);pmf=[ex(-mu)*mu**u/math.factorial(u)for u in range(13)];pmf[12]+=1-sum(pmf)
  dist={(0.0,0):1.0}
  for i,p in enumerate(ps[:k]):
   nd={}
   for(s,c),pr in dist.items():
    nd[(s,c)]=nd.get((s,c),0)+pr*(1-p);key=(round(s+W[i],6),c+1);nd[key]=nd.get(key,0)+pr*p
   dist=nd
  ev=0
  for(s,c),pr in dist.items():
   for u,pu in enumerate(pmf):
    T=c+u
    if T==0:ev+=pr*pu*(5.0 if k==0 else 0)
    else:
     sc=s/D[max(k,min(T,10))];ev+=pr*pu*2*((sc>=.2)+(sc>=.4)+(sc>=.6))
  if ev>bv:bv,bk=ev,k
 return bk
os.makedirs("/output",exist_ok=True)
for name in sorted(os.listdir("/input")):
 if name.endswith(".in"):
  gs=json.load(open("/input/"+name,encoding="utf-8-sig"))["games"];dr=drift(gs)
  rows=sorted(((prob(g,dr),g["id"])for g in gs if g["visits"]<25000),reverse=True)
  out=[gid for _,gid in rows[:pick_k([p for p,_ in rows])]]
  open("/output/"+name[:-3]+".out","w").write(json.dumps({"ranked":out})+"\n")
