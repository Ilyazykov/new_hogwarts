import re
gar=open('gar.js').read()
a=s.index(" const A=[229,180],B=[237,108],C=[204,54];"); b=s.index(" // ruined tower: broken top, no roof")
s=s[:a]+""" // upper court, its wall, the square tower by the steps, the gate: from the frame with the Great Hall
 const Y=157,fl=(P,y,h,c,k='stone')=>add(k,new T.ExtrudeGeometry(new T.Shape(P.map(p=>new T.Vector2(p[0],-p[1]))),{depth:h,bevelEnabled:false}).rotateX(-PI/2),c,at(0,y,0)),
  bal=(P,y,n=3)=>{for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],L=hypot(b[0]-a[0],b[1]-a[1]),an=-atan2(b[1]-a[1],b[0]-a[0]),m=max(2,floor(L/1.3));inn(at((a[0]+b[0])/2,0,(a[1]+b[1])/2,an),()=>{box(0,y+2.1,0,L,.5,.9,ST3);box(0,y,0,L,.4,.8,ST3);for(let k=0;k<m;k++)box((k+.5-m/2)*L/m,y,0,.35,2.2,.35,ST3)});for(const p of i>1?[b]:[a,b]){box(p[0],y,p[1],.9,3.2,.9,ST3);add('stone',new T.IcosahedronGeometry(.55,1),ST3,at(p[0],y+3.6,p[1]))}}},
  W=[[220,199],[231,183],[238.5,164],[240.5,138],[237,108]],C=[204,54];
 fl([[158,158],[160,181],[189,182],[213,190],[222,198],[233,181],[239,163],[240,138],[236,108],[212,97],[186,97],[170,120]],138,Y-138,0x8f8676);
 fl([[204,158],[216,164],[226,150],[214,140]],Y,.35,0x5a6a36,'roof');fl([[203,130],[218,130],[222,112],[206,108]],Y,.35,0x5a6a36,'roof');fl([[184,172],[190,176],[196,170],[190,165]],Y,.3,0x7d7568);
 for(let i=1;i<W.length;i++)N(W[i-1],W[i],171,90,3.4,(L,d)=>{const n=max(2,Math.round(L/7));for(let k=0;k<n;k++){window_((k+.5-n/2)*L/n,162,-d-.3,PI,1.6,3.4,.75);if(k%2)window_((k+.5-n/2)*L/n,150,-d-.3,PI,1.5,4,.4);else box((k+1-n/2)*L/n,90,-d-1,2.2,62,2.4,ST)}});
 bal([[213,192],[223,178],[230,161],[232,138],[229,116]],165);fl([[213,192],[223,178],[230,161],[232,138],[229,116],[236,112],[240,138],[238,163],[230,182],[220,198]],Y,8,ST2);
 N(W[4],C,175,92,7,(L,d)=>{for(let i=0;i<6;i++)window_((i-2.5)*7,164,-d-.3,PI,1.7,4.4,.5);for(const u of[-14,2,17]){box(u,92,-d-1.5,3,68,4,ST);box(u,92,-d-4.5,3,54,4,ST2);box(u,92,-d-7.5,3,36,4,ST2)}});
 tower(237,107,10.5,41,{roof:'crenel',deep:72,ring:1});
 inn(at(200.5,0,189,.1),()=>{const q=11.2;box(0,84,0,q*2,87,q*2,ST);box(0,170,0,q*2+1.4,1.2,q*2+1.4,ST3);for(let e=0;e<4;e++){const a=e*PI/2;box(sin(a)*(q-.8),171,cos(a)*(q-.8),q*2,1.6,1.6,ST,a);for(let i=0;i<4;i++)box(sin(a)*(q-.8)+cos(a)*(i-1.5)*6.2,172.6,cos(a)*(q-.8)-sin(a)*(i-1.5)*6.2,3.4,2.8,1.6,ST3,a);for(const y of[158,140])window_(sin(a)*(q+.2)-cos(a)*2.5,y,cos(a)*(q+.2)+sin(a)*2.5,a,1.7,4,.4)}
  {const s=new T.Shape();s.moveTo(-1.7,4);s.lineTo(1.7,4);s.lineTo(1.7,1.2);s.lineTo(0,-1.4);s.lineTo(-1.7,1.2);add('roof',new T.ExtrudeGeometry(s,{depth:.3,bevelEnabled:false}),0x5a7f9c,at(0,167,q+.1));add('roof',new T.CircleGeometry(.9,12),0xa5443a,at(0,169.4,q+.55))}});
 // wide steps down, the planted pit beside them
 for(let i=0;i<11;i++)box(180.5+i*.12,136,182.6+i*1.25,14.6,21-i*.66,1.4,ST3,-.04);box(172.8,140,189,.9,14.5,14.5,ST2);
 bal([[161,183.4],[172,183.6]],Y);bal([[172.8,183.6],[173.4,196]],153.6);
 // the gate between the entrance tower and two slender turrets
 inn(at(189.5,Y,158.5,.12),()=>{for(const k of[-1,1])box(k*4.9,0,0,3.4,17,7,ST);{const s=new T.Shape();s.moveTo(-3.4,0);s.lineTo(-3.4,8);s.absarc(0,8,3.4,PI,0,true);s.lineTo(3.4,17);s.lineTo(-3.4,17);const g=new T.Shape([[-3.4,17],[-3.4,8]].map(p=>new T.Vector2(...p)));g.absarc(0,8,3.4,PI,0,true);g.lineTo(3.4,17);add('stone',new T.ExtrudeGeometry(g,{depth:7,bevelEnabled:false,curveSegments:10}),ST,at(0,0,-3.5))}
  box(0,17,0,13.4,1,8,ST3);for(let i=0;i<6;i++)for(const k of[-1,1])box((i-2.5)*2.2,18,k*3.5,1.3,1.9,.9,ST3);add('roof',new T.CylinderGeometry(.2,4,2.4,4,1).rotateY(PI/4).scale(1.9,1,.9),SL,at(0,19,0));
  for(const [x,z,h] of[[7.4,3.4,25],[7.6,-3.6,29]]){cyl(x,-4,z,1.7,1.7,h,8,ST);cyl(x,h-4,z,2,2,1,8,ST3);merlons(x,h-3,z,1.6,6,1)}});
 // garden wall with an arch, a glass-roofed turret on it
 {const a=[197,99],b=[231,104],an=-atan2(b[1]-a[1],b[0]-a[0]),L=hypot(b[0]-a[0],b[1]-a[1]);inn(at((a[0]+b[0])/2,Y,(a[1]+b[1])/2,an),()=>{const s=new T.Shape(),x=6;s.moveTo(-L/2,0);s.lineTo(x-4,0);s.lineTo(x-4,5);s.absarc(x,5,4,PI,0,true);s.lineTo(x+4,0);s.lineTo(L/2,0);s.lineTo(L/2,12);s.lineTo(-L/2,12);add('stone',new T.ExtrudeGeometry(s,{depth:2.6,bevelEnabled:false,curveSegments:12}),ST,at(0,0,-1.3));box(0,12,0,L,.8,3.4,ST3);for(let i=0;i<10;i++)box((i-4.5)*L/10,12.8,0,1.8,1.7,1.2,ST3);cyl(-3,0,1.6,2,2,13,8,ST);add('roof',new T.ConeGeometry(2.6,5,8),0xa9b7b4,at(-3,15.5,1.6))})}
 for(const [x,z,r,c] of[[174,166,2.2,0x7c7a2e],[170,168,2.6,0x8a842f],[206,113,3,0x7d7a30],[212,110,2,0x3f4f2c],[222,154,2.6,0x7c7a2e],[203,150,1.6,0x4f5c30],[176,163,1.5,0x8c5a78]])for(let i=0;i<4;i++)add('roof',new T.IcosahedronGeometry(r*(.6+rnd()*.4),1),c,at(x+(rnd()-.5)*r*1.4,Y+r*.6+rnd()*r*.5,z+(rnd()-.5)*r*1.4));
 cyl(178.2,Y,163.6,.3,.25,5,5,0x4a3c30,'roof');for(let i=0;i<9;i++)add('roof',new T.IcosahedronGeometry(1.7,1),[0xa85a30,0x6f7a34,0x8a6a30][i%3],at(178.2+(rnd()-.5)*4,Y+6+rnd()*2.6,163.6+(rnd()-.5)*3));
 // the great trees behind the entrance
 for(let i=0;i<34;i++){const x=196+rnd()*30,z=62+rnd()*30;add('roof',new T.IcosahedronGeometry(5+rnd()*4,1),[0x55622f,0x626b36,0x4a5a2c][i%3],at(x,158+rnd()*22,z,rnd()*3))}
 // sloping walk from the corner of the Great Hall
 {"""+gar.split('\n')[6]+"""for(let i=1;i<3;i++){const a=RP[i-1],b=RP[i],n=10;for(let k=0;k<n;k++){const t=(k+.5)/n,x=mix(a[0],b[0],t)+12,z=mix(a[1],b[1],t),y=mix(a[2],b[2],t),l=hypot(b[0]-a[0],b[1]-a[1])/n,an=-atan2(b[1]-a[1],b[0]-a[0]);box(x,146,z,l+.1,y-146,4,ST2,an);for(const q of[-1.8,1.8])box(x-sin(an)*q*-1,y,z+cos(an)*q,l+.1,1.5,.5,ST3,an)}}}
 // round terrace with a balustrade under the end of the Great Hall
 {const P=[[212,201],[214,212],[210,228],[202,244],[191,258],[176,269],[158,277]];for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],L=hypot(b[0]-a[0],b[1]-a[1]),an=-atan2(b[1]-a[1],b[0]-a[0]);inn(at((a[0]+b[0])/2,0,(a[1]+b[1])/2,an),()=>box(0,112,0,L+1.2,39,3.4,ST))}bal(P,151)}
 // ---- the garden west of the Great Hall: clipped bushes, a hedge with a tunnel, low walls, paving; every outline taken from the frame
 {"""+'\n'.join(gar.split('\n')[:6]+[gar.split('\n')[7]])+"""
  const g=[0x5b6430,0x4f5a2b,0x68703a],low=(P,y,h,w,c=ST2)=>{for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],L=hypot(b[0]-a[0],b[1]-a[1]);inn(at((a[0]+b[0])/2,0,(a[1]+b[1])/2,-atan2(b[1]-a[1],b[0]-a[0])),()=>{box(0,y,0,L+w,h,w,c);box(0,y+h,0,L+w,.4,w+.5,ST3)})}};
  BU.forEach(([x,z,w,h],i)=>{add('roof',new T.IcosahedronGeometry(1,2).scale(w,h*.6,w),g[i%3],at(x,TOP+h*.55,z));if(i%3===0)add('roof',new T.IcosahedronGeometry(1,2).scale(w*.65,h*.4,w*.65),g[i%3],at(x,TOP+h*1.15,z))});
  for(let i=1;i<HD.length;i++){const a=HD[i-1],b=HD[i],n=5;for(let k=0;k<n;k++){const t=k/n;add('roof',new T.IcosahedronGeometry(1,2).scale(4,3.4,4.2),g[k%3],at(mix(a[0],b[0],t),TOP+2.4,mix(a[1],b[1],t)))}}
  WL.forEach((l,i)=>low(l,TOP-2,i===5?7:5,i===5?2:1.3));PV.forEach(p=>{const c=T.ShapeUtils.area(p.map(e=>new T.Vector2(...e)));fl(c>0?p:p.slice().reverse(),TOP-.2,.35,0x8d8778)});
  TR.forEach(([x,z],i)=>{cyl(x,TOP,z,.6,.45,6,5,0x4a3c30,'roof');for(let k=0;k<7;k++)add('roof',new T.IcosahedronGeometry(3+rnd()*2,1),[0x5e6a3a,0x4d5a2e,0x6d7240][k%3],at(x+(rnd()-.5)*7,TOP+6+rnd()*5,z+(rnd()-.5)*7))});
  // covered walk on the outer wall
  low(WO,112,TOP-107,2,ST);low(WI,TOP-20,27,1.8,ST);for(let i=1;i<3;i++){const p=[WO[i-1],WO[i],WI[i],WI[i-1]];fl(p,TOP+2,.5,0x3c3d3c,'roof')}for(const P of[WO,WI])for(let i=1;i<3;i++){const a=P[i-1],b=P[i],n=7;for(let k=0;k<n;k++){const t=(k+.5)/n;box(mix(a[0],b[0],t),TOP+(P===WO?5:7),mix(a[1],b[1],t),2.4,1.6,1.4,ST3,-atan2(b[1]-a[1],b[0]-a[0]))}}
  // long gallery behind the garden
  {const [a,b]=GL,L=hypot(b[0]-a[0],b[1]-a[1]);inn(at((a[0]+b[0])/2+12,0,(a[1]+b[1])/2,-atan2(b[1]-a[1],b[0]-a[0])),()=>{const l=L+24;box(0,TOP-30,-3,l,48,8,ST2);box(0,TOP+17.6,1.4,l,1,1.2,ST3);for(let i=0;i<l/3.4;i++)box((i+.5)*3.4-l/2,TOP+18.6,1.4,2,1.8,1,ST3);const r=new T.BoxGeometry(l,.6,8);r.rotateX(-.3);add('roof',r,SL,at(0,TOP+20,-3.5));for(let i=0;i<l/8;i++)window_((i+.5)*8-l/2,TOP+6,1.2,0,2.6,6,.6)})}}
"""+s[b:]
# old blocks that the frame shows open
L=[l for l in s.split('\n') if l.startswith("wall([[-23,180],[31,187],[114,197]],32,4);")]; assert len(L)==1
r(L[0],"drop(()=>{"+L[0]+"});")
r("front(186,84,62,26,42,3);","drop(()=>front(186,84,62,26,42,3));")
# entrance hall: up against the Great Hall, taller
r("big(184,139,PI/2,1.05,()=>{const b=50;","big(171.6,134,PI/2,.95,()=>{const b=50;")
i=s.index("big(171.6,134"); j=s.index("\n});" if False else "const front=(x,z,L,D,h,rows)",i); t=s[i:j].rstrip(); assert t.endswith("});"); s=s[:i]+t[:-3]+"},1.12);\n"+s[j:]
# topiary east of x=-24 comes from the frame now
r("B=(x,z,a,b,c,h=0,ry=0)=>add('roof',new T.IcosahedronGeometry(1,2).scale(a,b,c),g[floor(rnd()*3)],at(x,y+h+b*.5,z,ry));","B=(x,z,a,b,c,h=0,ry=0)=>{const q=g[floor(rnd()*3)];if(x<-60||(z>248&&x<-30))add('roof',new T.IcosahedronGeometry(1,2).scale(a,b,c),q,at(x,y+h+b*.5,z,ry))};")
r("[-70,258],[0,276],[18,278],[66,275]],8,6)","[-70,258],[-8,262],[3,265]],8,6)"); r("tower(75,268,9.5,9,{roof:'crenel',ring:1,deep:80});wall([[84,266],[98,262]],5,4);","tower(75.6,263,9.5,8,{roof:'crenel',ring:1,deep:80});wall([[85,263],[98,262]],5,4);")
# buttress pinnacles and the lean-tos of the hall front sit higher
r("cyl(c+k*35.5,88,268.5,2.7,2.7,84,8,ST3);cyl(c+k*35.5,172,268.5","cyl(c+k*35.5,88,268.5,2.7,2.7,89,8,ST3);cyl(c+k*35.5,177,268.5"); r("171,268.5+cos(a)*2.5,.45,13)","176,268.5+cos(a)*2.5,.45,13)"); r("at(c+k*35.5,188,268.5)","at(c+k*35.5,193,268.5)")
r("box(c+k*24,88,274,22,48,8,ST)","box(c+k*24,88,274,22,55,8,ST)"); r("at(c+k*24,138,273.6)","at(c+k*24,145,273.6)"); r("arch(c+k*24+(i-1.5)*5,124,278.1","arch(c+k*24+(i-1.5)*5,131,278.1"); r("cyl(c+k*35.5,88,277.6,1.6,1.6,50,6,ST3);pin(c+k*35.5,138,277.6,1.2,8)","cyl(c+k*35.5,88,277.6,1.6,1.6,57,6,ST3);pin(c+k*35.5,145,277.6,1.2,8)")
r("hall:[[298.4,261.2,446.2],[228.5,223.8,343.2],54.5,-.03]","hall:[[277.8,277.1,436.2],[199.5,232.9,316.1],46.8,-.006]")
r("RG(-5.5,134,237,64,92,36,34,20,{chim:1});","RG(-9,121,237,64,92,26,25,14,{chim:1});")
# warm low sun for this frame
r("const DM={green:'haven',","MODES.gild={...MODES.day,sun:[-300,330,430],scol:0xffdfb4,si:4.1,sky:0xd8d6c8,gnd:0xa8987c,hi:2.1,ex:.84};\nconst DM={hall:'gild',green:'haven',")
# creeper on the entrance wall and on the front of the hall
r(" // the great trees behind the entrance",""" {const vine=(n,f,k,sc)=>{for(let i=0;i<n;i++){const p=f(rnd(),rnd());if(p&&fbm(p[0]*.22+p[2]*.22+5,p[1]*.16)>.47)HL.push([new T.Vector3(...p),rnd()<k[2]?k[1]:k[0],sc])}};
  vine(2600,(a,b)=>[161+a*15,163+b*40,160.6+rnd()*.5],[0,2,.25],2);vine(1300,(a,b)=>{const w=33-b*12;return[135+(12+a*(w-12))*.785,150+b*34,263.2+rnd()*.4]},[0,2,.12],1.9);
  for(const z of[217,202])vine(700,(a,b)=>[162.8+rnd()*.5,148+b*38,z+(a-.5)*3.6],[0,2,.5],1.9);vine(500,(a,b)=>[198+a*9,136+b*24,200.6+rnd()*.4],[2,2,0],2)}
 // the great trees behind the entrance""")
r("if(inGdn(x,z,4)||(GF(","if((x>140&&x<245&&z>198&&z<330&&H(x,z)+14*s>138)||inGdn(x,z,4)||(GF(")
