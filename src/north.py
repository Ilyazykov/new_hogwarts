# the road that leaves the castle by its north-east corner, from three frames (north, broom, high):
# along the crest of the ridge, a bend, lanterns, a low wall on the outer side
r("function road(x,z){","""const NR=[[263,-88,148],[264,-126,143],[269,-169,144],[281,-204,147],[296,-233,152],[312,-255,156],[327,-274,159],[348,-287,156],[374,-304,146],[398,-334,128],[418,-384,102],[434,-450,70],[446,-540,44]],
 // distance to the road, its height, and the side: inner (away from the valley) > 0
 nrd=(x,z)=>{let b=[1e9,0,1];if(x<90||x>470||z>-60||z<-640)return b;for(let i=1;i<NR.length;i++){const p=NR[i-1],q=NR[i],ex=q[0]-p[0],ey=q[1]-p[1],t=clamp(((x-p[0])*ex+(z-p[1])*ey)/(ex*ex+ey*ey)),dx=x-p[0]-ex*t,dz=z-p[1]-ey*t,d=hypot(dx,dz);if(d<b[0])b=[d,mix(p[2],q[2],t),dx*-ey+dz*ex>0?1:-1]}return b};
function road(x,z){""")
r("const p=road(x,z);if(p[0]<70&&x>165)","const p=OLD||CR?road(x,z):[99];if(p[0]<70&&x>165)")
r(" if(x>400&&x<830)g=lawnH(x,z,g);",""" if(!OLD&&!CR&&x>90&&x<470&&z<-60&&z>-640){const p=nrd(x,z),d=p[0];if(d<80){const n=fbm(x/19+4,z/19)-.45,q9=0;
   const w=p[2]<0?15:9,h=p[1]-.6+(p[2]<0?ss(w,w+13,d)*16*n-max(0,d-w)*.8:ss(12,24,d)*12*n-max(0,d-20)*1.6),k=p[2]<0?ss(45,80,d):ss(26,60,d);
   g=p[2]<0?mix(h,mix(max(g,h),g,k),ss(9,15,d)):mix(mix(h,max(g,h),ss(9,15,d)*(1-ss(-1,5,sd(x,z)))),g,k)}
  const X=x-LG[0],Z=z-LG[1],a=X*.97-Z*.243,b=X*.243+Z*.97;if(b>0&&b<230&&d>17)g=min(g,mix(LG[2]+max(0,-a-min(12+b*.8,42))*2.9+max(0,a-30)*.9,400,ss(170,230,b)))}
 if(x>400&&x<830)g=lawnH(x,z,g);""")
# the lower fortress stands closer to the castle and smaller than the first, wrong camera made it: FT carries the old plan to the true place
r("LOW=105,","LOW=105,FK=0.7600,FA=0.8350,FT=(x,z)=>{const a=x-96,b=z+351;return[209.6+FK*(a*Math.cos(FA)-b*Math.sin(FA)),-246.1+FK*(a*Math.sin(FA)+b*Math.cos(FA))]},POL2=poly2.map(p=>FT(...p)),LOWN=156,")
r("const D=sd(x,z,poly2),q=clamp(D/95);if(q<1)g=max(g,mix(LOW*","const nw=!OLD&&!CR,D=sd(x,z,nw?POL2:poly2),q=clamp(D/(nw?112:95));if(q<1)g=max(g,mix((nw?LOWN:LOW)*")
r("sd(x,z,poly2)<-4))col","sd(x,z,POL2)<-4))col")
r("inn(at(0,LOW-TOP,0),()=>{RG(36,-268","inn(new T.Matrix4().makeTranslation(209.6,LOWN,-246.1).multiply(new T.Matrix4().makeRotationY(-FA)).multiply(new T.Matrix4().makeScale(FK,FK*.7,FK)).multiply(new T.Matrix4().makeTranslation(-96,-TOP,351)),()=>{RG(36,-268")
# corner tower and the two gate turrets
r("tower(194,-238,9,26,{roof:'cone',rh:20,deep:90,ring:1})","tower(253,-188,5.4,50,{roof:'cone',rh:28,deep:60,ring:1})")
r("RG(165,-210,-16,-145,64,34,38,21,{chim:1,butt:1,deep:70});","RG(230,-184,.12,1,38,20,27,15,{butt:1,deep:60});RG(186,-172,1,.05,50,22,27,16,{chim:1,deep:60});")
# bridge
r("const BR=[[-153,-374,45],[-215,-366,60],[-284,-381,60]]","const BRO=[[-153,-374,45],[-215,-366,60],[-284,-381,60]],BR=[[-27,-260,84],[-95,-255,91],[-149,-284,91]]")
r("const a=(x+246)+(z+374)*.25,rv=Math.exp(-a*a/380)*ss(-470,-420,z)*(1-ss(-335,-305,z));","const nw=!OLD&&!CR,a=nw?(x+118)-(z+268)*.3:(x+246)+(z+374)*.25,rv=Math.exp(-a*a/(nw?260:380))*(nw?ss(-390,-330,z)*(1-ss(-236,-215,z)):ss(-470,-420,z)*(1-ss(-335,-305,z)));")
r("of[[-141,-376,44,24],[-304,-385,59,28]])","of nw?[[-15,-262,83,20],[-165,-291,90,24]]:[[-141,-376,44,24],[-304,-385,59,28]])")
r("if(z<-150&&road(x,z)[0]<8&&x>165)col.set(0x9a917f)","if(z<-150&&nrd(x,z)[0]<8)col.set(0x9a917f)")
# lanterns along the new road
r("const k=i/8*(PATH.length-2),j=min(PATH.length-2,floor(k)),t=k-j,p=PATH[j],q=PATH[j+1]","const k=.35+i*.9,j=floor(k),t=k-j,p=NR[j],q=NR[j+1]")
r("const NST=(x,z)=>","const NST=(x,z)=>nrd(x,z)[0]<15||")
# trees: the ridge is open snow; a few firs stand on its far shoulder
r(" for(const A of L)for(const t of A){const [x,y,z,k]=t;if(x<225",""" {const C=NC,a=NC[3],p=NC[4],f=500/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)],free=[];
  for(const A of L)for(const t of A){const [x,y,z,k]=t;if(x<90||x>430||z>-90||z<-640)continue;const v=[x-C[0],y-C[1],z-C[2]],w=v[0]*d[0]+v[1]*d[1]+v[2]*d[2];const e=nrd(x,z)[0];if(e<9+5*k){t[3]=0;if(A===L[0])free.push(t);continue}if(w<20||w>720)continue;const X=500+(v[0]*R[0]+v[2]*R[2])/w*f,Y=231-(v[0]*U1[0]+v[1]*U1[1]+v[2]*U1[2])/w*f;if(X>-20&&X<232&&Y>195&&Y<470&&e<120){if(h2(x,z)<.86){t[3]=0;if(A===L[0])free.push(t)}else t[3]=k*.5}}
  for(let i=0;i<34&&i<free.length;i++){const u=h2(i,41),x=306+u*50+6*h2(i,5),z=-330+26*h2(i,7)-u*40,t=free[i];if(nrd(x,z)[0]<17)continue;t[0]=x;t[2]=z;t[1]=H(x,z)-1;t[3]=.8+.7*h2(i,9)}}
 for(const A of L)for(const t of A){const [x,y,z,k]=t;if(x<225""")
# the carriageway and the low wall
r(" // curved wall with stone balls, small pavilion above it",""" {const c=new T.CatmullRomCurve3(NR.map(p=>new T.Vector3(p[0],p[2],p[1])),false,'centripetal'),n=260,P=c.getSpacedPoints(n),v=[],ix=[],m=6;for(let i=0;i<=n;i++){const a=P[max(0,i-1)],b=P[min(n,i+1)],l=hypot(b.x-a.x,b.z-a.z),nx=-(b.z-a.z)/l,nz=(b.x-a.x)/l;for(let j=0;j<=m;j++){const o=(j/m*2-1)*(6.2+.8*fbm(i/9,j>m/2?3:8)),x=P[i].x+nx*o,z=P[i].z+nz*o;v.push(x,max(H(x,z),nrd(x,z)[1])+.35,z);if(i<n&&j<m){const q=i*(m+1)+j;ix.push(q,q+1,q+m+1,q+1,q+m+2,q+m+1)}}
   if(i>34&&i<215&&i%2){const x=P[i].x-nx*10.4,z=P[i].z-nz*10.4,h=max(H(x,z),nrd(x,z)[1]-1.5),L=hypot(P[min(n,i+2)].x-P[i].x,P[min(n,i+2)].z-P[i].z)+1.1,an=-atan2(b.z-a.z,b.x-a.x);box(x,h-5,z,L,7.4,1.6,0x857d70,an);box(x,h+2.4,z,L,.45,2.1,ST3,an)}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();RDM=new T.MeshStandardMaterial({color:0x9a8a6c,roughness:1,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});const w=new T.Mesh(g,RDM);w.receiveShadow=true;S.add(w)}
 // curved wall with stone balls, small pavilion above it""")
r("const NR=[[263","let RDM=null;const NR=[[263")
r("U.snow.value=k==='winter'||fw","if(RDM)RDM.color.set(k==='winter'||fw?0x9fabb8:0x9a8a6c);U.snow.value=k==='winter'||fw")

r("{const C=[29.4,213.3,-619.5],D=[-73.4,-112.8,376.7],n=hypot(...D),a=atan2(D[0],D[2]),p=Math.asin(D[1]/n),f=1288/Math.tan(94.9*PI/360)","{const C=NC,a=NC[3],p=NC[4],f=1288/Math.tan(NC[5]/2)")
r("let OLD=0,CR=0;","let OLD=0,CR=0;const NC=[285,261.8,-570,-.4998,-.2445,1.2217];")
import math as _m
_y,_p=-.4998,-.2445
r("north:[[29.4,213.3,-619.5],[-44,100.5,-242.8],94.9,-.005]","north:[[285,261.8,-570],[%.1f,%.1f,%.1f],70,.001]"%(285+400*_m.sin(_y)*_m.cos(_p),261.8+400*_m.sin(_p),-570+400*_m.cos(_y)*_m.cos(_p)))

i=s.index("tower(-253,-131,8,97,");j=s.index(";",i);k=s.index(")",i)+1
# the slim tower and the battlemented block stand right behind the Astronomy tower: the north frame gives their direction, the broom and lake frames show no such block farther off
s=s[:i]+"inn(new T.Matrix4().makeTranslation(6.4,262,-237.5).multiply(new T.Matrix4().makeScale(.5,.56,.5)).multiply(new T.Matrix4().makeTranslation(0,-TOP-97,0)),()=>{tower(0,0,8,97,"+s[i+len("tower(-253,-131,8,97,"):k]+"})"+s[k:]
i=s.index("blk(-216,-128,82,38,76,-.1,90);");j=s.index("RG(-99,-170,",i);s=s[:i]+"inn(new T.Matrix4().makeTranslation(29,244.5,-217).multiply(new T.Matrix4().makeRotationY(-.78)).multiply(new T.Matrix4().makeScale(.52,.6,.56)).multiply(new T.Matrix4().makeTranslation(0,-TOP-76,0)),()=>{blk(0,0,68,46,76,0,200);for(const [x,h,q] of[[-26,12,6],[-15,7,5],[-2,9,7],[12,10,6],[21,14,5]])box(x,TOP+76,6,q,h,q,ST2)});"+s[j:]

r("g=mix(LG[2],g,ss(1,1.9,hypot(a,b)))","const p=CR?[99,1,1]:nrd(x,z);g=mix(LG[2],g,max(ss(1,1.9,hypot(a,b)),p[2]<0&&p[0]<300?1:1-ss(20,40,p[0])))")
s=s.replace("0x9fabb8:0x9a8a6c","0xbcc5cf:0x9a8a6c").replace("(j/m*2-1)*(6.2+.8*","(j/m*2-1)*(5+.8*")
# ruins: the same places of the frame, seen by the true camera
i=s.index("ruin([[-58,-236]");j=s.index("for(const [x,z,q,h] of[[-136,-272,6,30]")
old=s[i:j];k=s.index("\n",j)
s=s[:i]+"""const nmap=(()=>{const fr=(c,a,p,h)=>({c,d:[sin(a)*cos(p),sin(p),cos(a)*cos(p)],r:[-cos(a),0,sin(a)],u:[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)],f:1/Math.tan(h/2)}),dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],A=fr([29.4,213.3,-619.5],-.1924,-.2852,1.6563),B=fr(NC,NC[3],NC[4],NC[5]);
 return([x,z])=>{const v=[x-A.c[0],Hx(x,z)-A.c[1],z-A.c[2]],w=dt(v,A.d),X=dt(v,A.r)/w*A.f/B.f,Y=dt(v,A.u)/w*A.f/B.f,q=[0,1,2].map(i=>B.d[i]+B.r[i]*X+B.u[i]*Y);for(let t=60;t<600;t+=1.5){const a=B.c[0]+q[0]*t,b=B.c[2]+q[2]*t;if(B.c[1]+q[1]*t<H(a,b))return[a,b]}return[x,z]}})();
{const o=ruin;drop(()=>{"""+old+"""});const q=seed;const ruin2=(p,y,h,w)=>o(p.map(nmap),y,h*.8,w);"""+old.replace("ruin(","ruin2(")+"seed=q}\n"+s[j:k].replace("{const y=H(x,z);tower(x,z,q,h,{y:y+2","{const [a,b]=nmap([x,z]),y=H(a,b);tower(a,b,q*.8,h*.8,{y:y+2")+s[k:]
# woods on the outer slope under the road, as in the lawn and broom frames
r(";m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.name=['fir','oak','bare'][gi];S.add(m)})}",""";m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.name=['fir','oak','bare'][gi];S.add(m)});
 {const W=[[],[]],q=seed;for(let i=0;i<7000;i++){const x=262+h2(i,61)*190,z=-88-h2(i,67)*290,p=nrd(x,z),k=.45+.55*h2(i,71);if(p[2]<0||p[0]<10+4*k||p[0]>92||hypot(x-LG[0],z-LG[1])<26||L[0].concat(L[1]).some(t=>t[3]>0&&abs(t[0]-x)<5&&abs(t[2]-z)<5))continue;const y=H(x,z);if(LV(x,z,14*k)&&y<62||y+13*k>p[1]+3&&z<-150||W[0].concat(W[1]).some(t=>hypot(t[0]-x,t[2]-z)<4.4*k+1))continue;W[h2(i,73)<.3?0:1].push([x,y-1.5,z,k])}
  // trees below the lower fortress, by their places in the north frame
  {const C=NC,a=NC[3],p=NC[4],f=1288/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)],T0=[[640,690,150,1],[600,660,120,1],[700,700,140,1],[565,640,100,1],[660,640,130,1],[625,725,110,1],[640,770,120,1],[680,800,150,1],[620,860,160,1],[690,730,110,1],[655,900,140,0],[600,1000,130,0],[640,960,150,1],[850,860,150,1],[910,850,140,1],[960,880,120,1],[885,900,130,0],[1045,820,130,0],[1010,960,120,1],[1050,980,130,1],[1100,930,140,1],[1250,890,95,0],[1370,910,75,0],[1310,840,130,1],[1390,850,140,1],[1440,960,130,1],[720,1100,130,0],[755,1090,110,0],[510,1170,150,0],[565,1110,100,0],[610,1060,110,0],[1160,880,90,1],[800,900,90,1]];
   for(const [px,py,h,k] of T0){const v=[0,1,2].map(i=>d[i]+(px-1288)/f*R[i]-(py-600)/f*U1[i]);for(let t=40;t<900;t+=1.5){const x=C[0]+v[0]*t,z=C[2]+v[2]*t;if(C[1]+v[1]*t<H(x,z)){W[k].push([x,H(x,z)-1,z,h/f*t/(k?12.5:15.3)]);break}}}}
  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(([g,k,nm])=>{const m=new T.InstancedMesh(g,M.tree,W[k].length),o=new T.Object3D();W[k].forEach((t,i)=>{o.position.set(t[0],t[1],t[2]);o.rotation.y=i*2.4;o.scale.setScalar(t[3]);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,col.set(cs[k][floor(h2(i,3)*cs[k].length)]).multiplyScalar(1.1))});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.name=nm;S.add(m)});seed=q}}""")

# the Astronomy tower is half as thick as I had it: lake, near, greenhouse and north frames agree
r("big(62,-132,-.12,.94,astro,.86)","inn(new T.Matrix4().makeTranslation(62,TOP-TOP*.82,-132).multiply(new T.Matrix4().makeRotationY(-.12)).multiply(new T.Matrix4().makeScale(.54,.82,.54)),astro)")
r("tower(143,-248,7,50,","tower(146,-229,4.8,54,")
i=s.index("winter:{top");j=s.index("fd:.00095",i);s=s[:j]+"fd:.0011"+s[j+9:]

r("RG(-146,-134,1,.12,64,26,58,7,","inn(new T.Matrix4().makeTranslation(0,TOP*.55,0).multiply(new T.Matrix4().makeScale(1,.45,1)),()=>RG(-92,-12,1,.12,56,26,58,7,");i=s.index("()=>RG(-92,-12");j=s.index(";",i);s=s[:j]+")"+s[j:]

r("g=mix(g,min(g,31),rv)","g=mix(g,min(g,nw?62:31),rv)")

# the house by the road slides along the sight line of the lake frame, so that the ridge hides it from the north
r("LG=[321.7, -303.4, 52.9, 0.245, 0.1511]","LG=[340.2, -229.4, 53.5, 0.245, 0.1405]")
