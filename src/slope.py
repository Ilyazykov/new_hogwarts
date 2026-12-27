# v58: the slope before the fortress, an arcade and two turrets (north frame), the lake camera, woods on the right of the lawn, the house by the road apart, narrow windows
# ---- north: a level field of snow lies before the fortress, as high as the foot of its wall
r(" if(x>400&&x<830)g=lawnH(x,z,g);",""" if(!OLD&&!CR&&z<-200&&z>-620&&x>-210&&x<440){const k=NFK(x,z);if(k>0)g=mix(g,max(NFH(x,z),min(g,NFH(x,z)+26*(1-ss(0,34,sd(x,z,POL2))))),k);g=mix(g,max(g,MDH(x,z)),MDK(x,z))}
 if(x>400&&x<830)g=lawnH(x,z,g);""")
r("function road(x,z){","""// the field: its height and where it lies; towards the road it stays below the carriageway
const NFH=(x,z)=>{const p=nrd(x,z);return min(mix(68,137,ss(-130,105,x))+7*(fbm(x/46+2,z/46)-.45)-7*ss(60,190,sd(x,z,POL2)),p[1]-5+max(0,p[0]-40)*.25)},
 NFK=(x,z)=>{if(z>-200||z<-620||x<-210||x>440)return 0;const D=sd(x,z,POL2),p=nrd(x,z);if(D<0||p[2]>0&&p[0]<1e8)return 0;return ss(0,16,D)*ss(-610,-440,z)*ss(14,44,p[0])*ss(-205,-130,x)*(1-ss(-285,-235,z)*(1-ss(40,75,x)))*ss(13,42,brd(x,z))};
// the rocky mound under the battlemented block behind the Astronomy tower
const MDH=(x,z)=>168-.42*max(0,(x-29)*.7-(z+252)*.71-22)+9*(fbm(x/15,z/15)-.5),
 MDK=(x,z)=>{const a=(x-29)*.71+(z+252)*.7,b=(x-29)*.7-(z+252)*.71;return(1-ss(34,86,abs(a+14)))*(1-ss(40,92,b))*ss(0,12,sd(x,z,POL2))};
function road(x,z){""")
# rocks and snow in a finer mesh over the ground; the zones are given by their places in the north frame (picture 1500 wide)
r("const lampM=new T.MeshBasicMaterial();","""{const q=seed,RZ=[[120,560,190,105],[285,470,90,75],[270,620,110,75],[500,500,95,60],[560,580,75,28],[690,500,60,22],[675,582,34,16],[622,614,24,12],[795,572,20,12],[930,372,130,42],[1090,425,150,34],[1210,440,130,30],[1240,540,130,45],[1210,610,90,34],[1330,330,80,26],[430,480,60,70]],
  C=NC,a=NC[3],p=NC[4],f=750/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)],
  zone=(x,y,z)=>{const X=x-C[0],Y=y-C[1],Z=z-C[2],w=X*d[0]+Y*d[1]+Z*d[2];if(w<10)return 0;const u=750+(X*R[0]+Z*R[2])/w*f,v=346-(X*U1[0]+Y*U1[1]+Z*U1[2])/w*f;let m=0;for(const [cx,cy,rx,ry] of RZ)m=max(m,1-ss(.55,1.15,hypot((u-cx)/rx,(v-cy)/ry)));return m},
  x0=-300,x1=430,z0=-500,z1=-150,st=2.3,nx=floor((x1-x0)/st),nz=floor((z1-z0)/st),P=[],ok=[],rm=[];
 for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const x=x0+i*st,z=z0+j*st,y=H(x,z),e=min(i,nx-i,j,nz-j)*st,D=sd(x,z,POL2),rd=nrd(x,z),far=ss(0,18,e)*ss(6,12,rd[0]-(rd[2]<0?7:0))*ss(1,8,D)*ss(2,9,sd(x,z))*ss(9,16,brd(x,z)),sl=hypot(H(x+3,z)-y,H(x,z+3)-y)/3;
  const m=far*min(1,max(zone(x,y,z),ss(.75,1.25,sl)));
  // beds of rock tilted one way: a ledge, then a steep broken edge
  const s=(x*.94-z*.33)/12+1.5*fbm(x/38,z/38),t=s-floor(s),u=(x*.4+z*.75)/4.3+1.2*fbm(x/17+5,z/17),t2=u-floor(u);
  const h=m*((t<.76?t/.76:(1-t)/.24)*8.5*(.1+1.3*fbm(x/26+8,z/26))+(t2<.7?t2/.7:(1-t2)/.3)*1.6*fbm(x/9,z/9)+.7*(h2(i,j)-.5)-2);
  P.push([x,y+(far>0?.35:-2.5)+h*far+.5*far*(vn(x/7,z/7)-.5),z]);ok.push(far>.02);rm.push(m)}
 const v=[],c=[],W=nx+1;for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const k=j*W+i,T4=[k,k+W,k+1,k+1,k+W,k+W+1];if(!T4.some(t=>ok[t]))continue;for(let n=0;n<2;n++){const b=T4.slice(n*3,n*3+3),r9=(rm[b[0]]+rm[b[1]]+rm[b[2]])/3,s=.8+.35*h2(i*2+n,j);col.set(r9>.3?0x6c6966:0x5d6034).multiplyScalar(s);for(const t of b){v.push(...P[t]);c.push(col.r,col.g,col.b)}}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.computeVertexNormals();const m=new T.Mesh(g,M.ground);m.castShadow=m.receiveShadow=true;m.name='north slope';S.add(m);seed=q}
const lampM=new T.MeshBasicMaterial();""")
# frost, not a white coat, on the trees
r("kind==='tree'?'.0,.55'","kind==='tree'?'.18,.95'")

# ---- the house by the road is a detail of its own: the broom frame has no house there
r("{const q0=seed,u=LG[4],w=u*.8,","const HB={g:[G.stone.length,G.roof.length],w:[win.lit.length,win.dark.length]};\n{const q0=seed,u=LG[4],w=u*.8,")
r("bx(141,161,900,600,4,20*w,ST2);cone(PX(151),PY(600),4,13*w,24*u,8)});seed=q0}","bx(141,161,900,600,4,20*w,ST2);cone(PX(151),PY(600),4,13*w,24*u,8)});seed=q0}\nHB.g=[G.stone.splice(HB.g[0]),G.roof.splice(HB.g[1])];HB.w=[win.lit.splice(HB.w[0]),win.dark.splice(HB.w[1])];const HOUSE=new T.Group();HOUSE.name='house by the road';")
i=s.index("const wg=new T.ShapeGeometry(wsh,5)");j=s.index("\n",i)
s=s[:j+1]+"""{const put=(to,g,w)=>{['stone','roof'].forEach((k,i)=>{if(!g[i].length)return;const m=new T.Mesh(mergeGeometries(g[i]),M[k]);m.castShadow=m.receiveShadow=true;to.add(m)});['lit','dark'].forEach((k,i)=>{const a=w[i],m=new T.InstancedMesh(wg,wm[k],a.length);if(!a.length)return;a.forEach((x,j)=>{m.setMatrixAt(j,x);if(k==='lit')m.setColorAt(j,col.setHSL(.07+.03*h2(j,2),.9,.55+.3*h2(j,5)))});m.frustumCulled=false;to.add(m)})};
 put(HOUSE,HB.g,HB.w);S.add(HOUSE);
 // north frame: the long range with a tall arcade between the Astronomy tower and the battlemented block, and two pale turrets where the road begins
 for(let i=0;i<2*(HB.w[0].length+HB.w[1].length);i++)rnd();const q=seed,o=[G.stone,G.roof,win.lit,win.dark],n=o.map(a=>a.length);
 {const a=[60,-206],b=[37,-250],L=hypot(b[0]-a[0],b[1]-a[1]),an=-atan2(b[1]-a[1],b[0]-a[0]),t=TOP+88,wd=15;inn(at((a[0]+b[0])/2,0,(a[1]+b[1])/2,an),()=>{box(0,TOP-70,0,L,158,wd,ST2);box(0,t-1,0,L,1.8,wd+2,ST3);add('roof',new T.CylinderGeometry(.5,1,1,4,1).rotateY(PI/4).scale(L/1.414,7,(wd+1)/1.414),SL,at(0,t+4,0));
  for(const s of[-1,1]){for(let i=0;i<11;i++){const x=(i-5)*L/11;box(x,t+.6,s*(wd/2+.4),L/11*.5,2.4,1.1,ST3)}
   const N=6;for(let i=0;i<=N;i++){const x=(i/N-.5)*L;box(x,TOP-70,s*(wd/2+1.2),1.7,132,2.6,ST3);box(x,TOP+62,s*(wd/2+.9),1.4,18,1.6,ST3);if(i<N){const c=x+L/N/2;window_(c,TOP+28,s*(wd/2+.35),s>0?0:PI,L/N*.5,30,.12);for(const e of[-1.5,1.5])window_(c+e,TOP+69,s*(wd/2+.35),s>0?0:PI,1.5,8,.45)}}
   box(0,TOP+63,s*(wd/2+.5),L,1.6,2.4,ST3)}})}
 // terraces under the block: two broken retaining walls with buttresses and arches
 inn(at(29,0,-252,-.78),()=>{for(const [x,f,w,t] of[[0,-19,50,206],[-6,-28,66,184]]){const n=floor(w/4),d=-12-f;box(x,70,f+d/2,w,t-70,d,0x7d766a);for(let i=0;i<n;i++){const k=h2(i,t);if(k>.3)box(x+(i+.5-n/2)*w/n,t,f+.8,w/n*(k>.6?1:.6),1+7*k*k,1.6,0x857d70)}
  for(let i=0;i<=6;i++)box(x+(i/6-.5)*w,70,f-1,2.4,t-76-8*h2(i,t+1),3,0x857d70);for(let i=0;i<6;i++)window_(x+((i+.5)/6-.5)*w,t-19,f-.35,PI,4.2,11,h2(i,t+2)<.4?1:0)}});
 for(const [x,z,h] of[[258,-60,44],[250,-56,42]])tower(x,z,4,h-5,{roof:'cone',rh:17,deep:10,c:0xc2b8a2,n:12,step:15});
 const e=o.map((a,i)=>a.splice(n[i]));put(S,[e[0],e[1]],[e[2],e[3]]);seed=q}
"""+s[j+1:]
r("dawn.visible=k==='day'&&view==='hut';","HOUSE.visible=view!=='broom';dawn.visible=k==='day'&&view==='hut';")

# ---- lake: the camera stands farther back and to the right, so the Astronomy tower comes out from behind Ravenclaw; six boats in the places of the frame
r("lake:[[586,62,754],[44,52,311],76.2]","lake:[[700.8,61.6,811.3],[140.4,45.5,392.1],68.9,-.026]")
r("[[640,700],[560,615],[470,566],[385,532],[326,502],","[[535,640],[486,612],[428,578],[372,533],[326,502],")
r("b.scale.setScalar(.8);b.userData","b.visible=i%2===0;b.scale.setScalar(.8);b.userData")
r("boats.children.forEach(b=>{const d=b.userData,","boats.children.forEach((b,i)=>{b.visible=i%2===0||view==='boat';const d=b.userData,")
# trees before the front of the Great Hall
r("  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(","""  for(let i=0;i<24;i++){const x=72+i*4.9+3*h2(i,81),z=(x<112?292:297)+7*h2(i,83),y=H(x,z),top=158+13*h2(i,87);if(top-y>6)W[i%5===2?0:1].push([x,y-1.5,z,min(2.3,(top-y)/14)])}
  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(""")
# ---- lawn and high: a closed wood on the slope to the right, thinning towards the meadow
r("for(let i=0;i<7000;i++){const x=262+h2(i,61)*190,z=-88-h2(i,67)*290,p=nrd(x,z),k=.45+.55*h2(i,71);if(p[2]<0||p[0]<10+4*k||p[0]>92||hypot(x-LG[0],z-LG[1])<26||L[0].concat(L[1]).some(t=>t[3]>0&&abs(t[0]-x)<5&&abs(t[2]-z)<5))continue;",
"const near=L[0].concat(L[1]).filter(t=>t[3]>0&&t[0]>250&&t[0]<580&&t[2]<-80&&t[2]>-480);for(let i=0;i<16000;i++){const x=262+h2(i,61)*300,z=-88-h2(i,67)*380,p=nrd(x,z),k=.7+.95*h2(i,71);if(p[2]<0||p[0]<10+4*k||p[0]>190||p[0]>105&&(h2(i,77)<.55||fbm(x/40+3,z/40)<.45)||hypot(x-LG[0],z-LG[1])<26||onLawn(x,z,8)||near.some(t=>abs(t[0]-x)<4.4&&abs(t[2]-z)<4.4))continue;")
r("<4.4*k+1))continue;W[h2(i,73)","<3.5*k+1))continue;W[h2(i,73)")
r("L[1].push([x,g-1.5,z,clamp(h*(.62+.38*rnd())/14,1,2.6)])","L[1].push([x,g-1.5,z,clamp(h*(.62+.38*rnd())/14,1,2.6)])")

r('if(LV(x,z,14*k)&&y<62||y+13*k>p[1]+3&&z<-150||','let kk=k;if(LV(x,z,14*k)&&y<62){kk=.28+.22*h2(i,79);if(LV(x,z,14*kk-5))continue}if(z<-150&&y+13*kk>p[1]+3){kk=(p[1]+3-y)/13;if(kk<.22)continue}if(')
r('.push([x,y-1.5,z,k])}\n  // trees below','.push([x,y-(kk<k?.6:1.5),z,kk])}\n  // trees below')
# the field is open: the scattered trees and boulders leave it, only those placed by the frame stay
r(" {const C=NC,a=NC[3],p=NC[4],f=1288/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)];\n  for(const [px,py,h,k] of[[505"," for(const A of L)for(const t of A)if(NFK(t[0],t[2])>.2&&h2(t[0],t[2])<(t[0]>-20?.97:.6))t[3]=0;\n {const C=NC,a=NC[3],p=NC[4],f=1288/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)];\n  for(const [px,py,h,k] of[[505")
r("const NST=(x,z)=>nrd(x,z)[0]<15||","const NST=(x,z)=>nrd(x,z)[0]<30||NFK(x,z)>.2||")
# grass, not bare rock, under the wood on the valley side of the road
r("if(z<-150&&nrd(x,z)[0]<8)col.set(0x9a917f)","if(inner&&z<-90&&x>262){const p=nrd(x,z);if(p[2]>0&&p[0]<260)col.lerp(sa.set(0x59653a).multiplyScalar(.8+.4*fbm(x/22,z/22)),.8*ss(9,20,p[0])*(1-ss(190,260,p[0]))),sa.set(0x5d5646)}if(z<-150&&nrd(x,z)[0]<8)col.set(0x9a917f)")
r("  for(let i=0;i<24;i++){const x=72+","  for(let i=0;i<150;i++){const p=1960+h2(i,91)*640,d=165+h2(i,93)*190,t=(p-1288)/1288*.7227,x=703-d*(.954+.299*t),z=-84+d*(.299-.954*t),k=1.5+1.1*h2(i,95);if(onLawn(x,z,10)||nrd(x,z)[0]<30||LV(x,z,14*k)||W[1].some(t=>t[3]>1.4&&hypot(t[0]-x,t[2]-z)<9))continue;W[i%6?1:0].push([x,H(x,z)-1.5,z,k])}\n  for(let i=0;i<260;i++){const x=118+h2(i,101)*150,z=286+h2(i,103)*70,y=H(x,z),k=.2+.5*h2(i,107)*h2(i,109);if(y<95||sd(x,z)<3||y+14*k>149||abs(cvu(x,z))<16&&cvv(x,z)>-70)continue;W[1].push([x,y-1.5,z,k])}\n  for(let i=0;i<24;i++){const x=72+")
# ---- narrow tall windows: these cameras stand close to something, so they must not step back
r("(k==='map'?1:1.45)","(['map','grot','green','fly','hut'].includes(k)?1:1.45)")
# ---- broom frame: behind Ravenclaw the long roofs are low, and trees stand between them and the lake
def low(a,k):
    global s
    assert s.count(a)==1,(s.count(a),a)
    i=s.index(a);j=s.index(";",i)
    s=s[:i]+"inn(new T.Matrix4().makeTranslation(0,TOP*%.2f,0).multiply(new T.Matrix4().makeScale(1,%.2f,1)),()=>"%(1-k,k)+s[i:j]+")"+s[j:]
low("RG(-37,-80,-86,-236,",.52);low("RG(-50,-148,240,-220,",.6);low("RG(-199,-41,43,156,",.45)
r("  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(","""  for(let i=0;i<26;i++){const x=-122-34*h2(i,91),z=-50-i*4.9-4*h2(i,93),y=H(x,z),top=182+15*h2(i,97);W[h2(i,99)<.2?0:1].push([x,y-1.5,z,min(3,(top-y)/14)])}
  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(""")
