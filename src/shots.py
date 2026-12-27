# v61: new places and angles from the trailers
# ---- the passage opposite the gate wall: its size and place are measured in the frame (camera 38.6 m from the door, 0.37 m above the paving)
r("RG(114,-58.6,1,0,56,11.6,11,9,{});","RG(126,-58.6,1,0,32,11.6,11,9,{});")
r(" box(8,-1,24.6,42,7,1.2,CS);for(let i=0;i<28;i++)box(-12+i*1.48,6,24.6,.8,.8,1.2,ST3);",""" for(const [a,b] of[[-13,GX-7],[GX+7,29]]){box((a+b)/2,-1,24.6,b-a,7,1.2,CS);for(let x=a+.8;x<b;x+=1.48)box(x,6,24.6,.8,.8,1.2,ST3)}
 {const D1=0x8d7a60,D2=0x7d6b54,D3=0x9a866a,BR=[0x8a7455,0x7c6749,0x967e5e,0x6f5d45,0x85704f],DW=0x4a3626,rot=a=>new T.Matrix4().makeRotationY(a);
  // front wall with the arch, its mouldings on both sides
  inn(at(0,0,24.1),()=>{slab(GX-7,GX+7,9.4,[pt(GX,-.02,3.36,6.05,1.2)],1,D3);ring(GX,-.02,3.36,6.05,1.2,.13,.02,D1);ring(GX,-.02,3.7,6.25,1.25,.12,.12,D3);ring(GX,-.02,4,6.42,1.3,.1,.2,D1);for(const k of[-1,1]){box(GX+k*1.98,-.1,.2,.5,.85,.55,D1);box(GX+k*1.98,.75,.16,.42,.08,.45,D3)}
   for(let i=0;i<9;i++)for(const k of[-1,1])box(GX+k*(2.95+.02*(i%2)),i*.78,.03,1.35+.3*h2(i,7),.74,.06,[D3,D1,0x93805f][i%3])});
  inn(at(0,0,23.1,PI),()=>{ring(-GX,-.02,3.36,6.05,1.2,.3,.02)});
  // clustered shafts in the corners of the crossing, the piers before it
  for(const k of[-1,1]){for(const [dx,dz,q] of[[3.15,24.35,.15],[3.42,24.5,.2],[3.75,24.75,.15],[4.0,24.4,.3]]){cyl(GX+k*dx,0,dz,q,q,7.4,10,D1);cyl(GX+k*dx,0,dz,q*1.4,q*1.2,.9,10,D3);cyl(GX+k*dx,4.35,dz,q*1.15,q*1.5,.22,10,D3)}
   box(GX+k*3.02,0,28.95,.5,7.4,.6,D3);box(GX+k*3.0,0,28.95,.68,1.05,.8,D1);box(GX+k*3.0,1.05,28.95,.6,.08,.7,D3);box(GX+k*6.9,-1,31.4,.8,10.4,17.4,D2)}
  // right wall: rough stone; left: a pier of brick, then steps up to a door
  const rough=(x,z0,z1,y1,s,n)=>{box(x+s*.2,-.5,(z0+z1)/2,.36,y1+.5,z1-z0,0x5e4d39);let j=0;for(let y=0;y<y1;j++){const h=.13+.1*h2(j,n);for(let z=z0+.02,i=0;z<z1;i++){const l=min(z1-z,.2+.36*h2(i*7+j,n+3));box(x-s*.02*h2(i+j*5,n+5),y,z+l/2,.12,h-.018,l-.02,BR[floor(h2(i*3+j,n+9)*5)]);z+=l}y+=h}};
  rough(GX+3.2,29.3,39.5,6.2,1,11);rough(GX-2.86,29.3,30.5,6.2,-1,31);box(GX+3.4,6.2,34.4,.6,1.4,10.4,D2);box(GX-3.1,6.2,29.9,.6,1.4,1.2,D2);box(GX-3.5,0,30.6,1.4,7.4,.25,D2);box(GX-3.5,-.5,35,.4,8,9.2,0x7b6850);
  for(const [q,w] of[[0,1.6],[1,1.2],[2,.8]])box(GX-3.7+w/2*.62,q*.17,35-q*.25+.2,w*.62,.17,8.6-q*.55,q%2?D3:D1);
  // iron scroll of the door hinge
  {const sp=(y,z,R0,n,s)=>{const P=[];for(let i=0;i<=40;i++){const t=i/40,a=t*n*2*PI,q=R0*(1-.85*t);P.push(new T.Vector3(GX-3.26,y+sin(a)*q*s,z-cos(a)*q))}add('roof',new T.TubeGeometry(new T.CatmullRomCurve3(P),60,.05,6,false),0x1d1a18)};sp(1.5,31.9,.4,2.2,1);sp(1.75,31.05,.16,1.6,1);add('roof',new T.TubeGeometry(new T.CatmullRomCurve3([[1.1,31.9],[1.15,31.5],[1.45,31.25],[1.85,31.15]].map(p=>new T.Vector3(GX-3.26,p[0],p[1]))),14,.07,6,false),0x1d1a18);box(GX-3.29,.5,33.2,.06,3.4,2.2,0x4a3828,0,'roof')}
  // ceiling, back wall with its own arch, roof
  box(GX,7.2,31.6,14.4,.4,17.4,0x54463a);for(const z of[28.95,33,37])box(GX,6.8,z,7,.5,.5,D2);
  inn(at(0,0,40.3),()=>slab(GX-7.2,GX+7.2,9.4,[pt(GX,-.02,3.6,5.6,1.05)],.9,CS));
  {const f=new T.Shape([V2(-7.8,0),V2(7.8,0),V2(0,6.4)]);add('roof',new T.ExtrudeGeometry(f,{depth:17.6,bevelEnabled:false}),SL,at(GX,9.4,23));for(const z of[23.1,40.2])box(GX,9.2,z,15,.3,.6,ST3)}
  // lantern on a bracket
  {const x=GX+2.32,z=30.6;lan(x,2.45,z,1.05);box(GX+2.75,3.3,z,.95,.06,.06,0x26231f,0,'roof');add('roof',new T.TorusGeometry(.2,.03,5,16),0x26231f,at(GX+2.88,3.12,z));box(GX+3.12,2.85,z,.06,.9,.1,0x26231f,0,'roof')}
  // coat rack with scarves and satchels
  box(GX+3.08,1.86,30.45,.06,.24,2.4,DW,0,'roof');for(let i=0;i<9;i++)box(GX+2.98,1.9,29.4+i*.26,.16,.03,.03,0x2a2622,0,'roof');
  for(const [z,h,w,c] of[[29.65,1.05,.12,0x6d2230],[30.55,1.1,.13,0x241d28],[30.78,1.35,.13,0xb08d42],[30.95,.95,.1,0x4a2636]])box(GX+2.98,1.95-h,z,.07,h,w,c,0,'roof');for(const [z,c] of[[29.4,0x9c9a90],[30.2,0xb4b2a8]]){box(GX+2.96,1.35,z,.12,.38,.34,c,0,'roof');box(GX+2.92,1.45,z,.1,.12,.36,0x6e6c66,0,'roof')}
  // carved bench
  {const x=GX+2.78,a=29.75,b=31.35,c=(a+b)/2;box(x,.42,c,.5,.07,b-a,0x6b4a33,0,'roof');box(x+.24,.42,c,.06,.8,b-a,0x5d3f2b,0,'roof');for(let i=0;i<4;i++){box(x+.2,.62,a+.25+i*.37,.04,.42,.28,0x76533a,0,'roof');add('roof',new T.ConeGeometry(.17,.16,4),0x6b4a33,at(x+.22,1.29,a+.25+i*.37))}for(const z of[a+.05,b-.05]){for(const d of[-.2,.2])box(x+d,0,z,.08,.45,.08,0x4f3524,0,'roof');box(x-.2,.42,z,.07,.32,.07,0x5d3f2b,0,'roof');box(x,.72,z,.52,.06,.09,0x6b4a33,0,'roof')}}
  // flagstones
  for(let i=0;i<26;i++)for(let j=0;j<17;j++){const s=[0x83786a,0x776c5e,0x8f8474,0x6d6356][floor(h2(i,j+60)*4)];box(GX-7+(i+.5)*.54+(j%2)*.12,.02+.02*h2(j,i+90),23.3+j*.98+.5,.52,.1,.95,s)}
 }
 // the front above the heads: niches with little gables, a band of tracery and shields; the names over the door
 {box(GX,9.4,-.35,6.5,6.3,.7,CS);box(GX,9.45,.05,6.6,.14,.3,ST3);for(let i=0;i<7;i++){const x=GX+(i-3)*.96;box(x,9.7,.08,.16,2.1,.22,ST3);add('stone',new T.ConeGeometry(.42,1,4).rotateY(PI/4).scale(1,1,.5),ST3,at(x,12.2,.12));box(x,11.62,.12,.5,.14,.34,CS2);if(i<6)box(x+.48,9.75,.02,.6,1.95,.06,CS2)}
  box(GX,12.85,.1,6.7,.18,.45,ST3);for(let i=0;i<3;i++){const x=GX+(i-1)*1.75;box(x,13.15,.06,1.5,1,.12,CS2);add('stone',new T.CylinderGeometry(.32,.32,.12,6).rotateX(PI/2),ST3,at(x,13.65,.15))}box(GX,14.35,.1,6.7,.18,.45,ST3);for(let i=0;i<5;i++)box(GX+(i-2)*1.45,15.7,-.35,.8,.8,.7,ST3);
  for(const [d,w,t] of[[-1.75,1.1,['HELGA','HUFFLEPUFF']],[0,2,['DRACO DORMIENS','NUNQUAM TITILLANDUS']],[1.75,1.1,['GODRIC','GRYFFINDOR']]]){const c=document.createElement('canvas');c.width=w*256;c.height=108;const g=c.getContext('2d');g.fillStyle='#5f767d';g.fillRect(0,0,c.width,108);g.fillStyle='#e2cf9c';g.textAlign='center';g.font='600 40px Georgia,serif';t.forEach((q,i)=>g.fillText(q,c.width/2,44+i*46,c.width-16));const x=new T.CanvasTexture(c);x.colorSpace=T.SRGBColorSpace;x.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(w,.42),new T.MeshStandardMaterial({map:x,roughness:.8}));m.applyMatrix4(cur.clone().multiply(at(GX+d,6.99,.4)));S.add(m)}
  // the leaves of the door are shut in the frame of the passage
  const n0=G.roof.length;for(let i=0;i<12;i++)box(GX+(i-5.5)*.3,-.1,-.75,.28,6.1,.12,i%2?0x55453a:0x4c3d33,0,'roof');for(const y of[1.2,3.4])box(GX,y,-.68,3.5,.12,.05,0x2c2622,0,'roof');const m=new T.Mesh(mergeGeometries(G.roof.splice(n0)),M.roof);m.name='shut door';m.receiveShadow=true;S.add(m)}""")
r("kid(x,z,1+rnd()*.1,-PI/2)}","kid(x,z,1+rnd()*.1,-PI/2);\n  {const m=new T.Mesh(mergeGeometries(G.ppl.splice(0)),new T.MeshStandardMaterial({vertexColors:true,roughness:.9}));m.castShadow=m.receiveShadow=true;m.name='yard kids';S.add(m)}\n  for(const [x,k,a] of[[-1.74,1.05,1],[-.92,.93,-1],[.03,1.04,-1],[1.32,.85,-1],[1.55,.86,-1],[2.5,1.02,1],[2.95,1.06,-1]])kid(GX-.17+x,27+(x>2.6?.4:0),k,a*PI/2)}")
r("const VIEWS={yard:","const VIEWS={gate:[[98.15,150.52,-45.96],[98.15,166.72,-145.96],53.5],yard:")
r("eye=(x,z,k)=>","eye=(x,z,k)=>x>88&&x<109&&z>-66&&z<-42?.5:")
r("near5.visible=view==='boat';","near5.visible=view==='boat';for(const o of S.children){if(o.name==='yard kids')o.visible=view!=='gate';if(o.name==='shut door')o.visible=view==='gate'}")
r("view==='yard'||view==='clo'","view==='yard'||view==='gate'||view==='clo'",2)
r("const VMODE={","const VMODE={gate:'day',")
# ---- the way out to the pitch: a timber gate under the hillside stand, facing the cabin over the gallery; the third post of the gallery
r("box(x,Y-2,z+.6,8.1,7.2,2.2,0x857c6c,an);","if(i!==17)box(x,Y-2,z+.6,8.1,7.2,2.2,0x857c6c,an);")
r("  if(rnd()<.62){const [a,b]=uv(u,F(u)+3.1);box(a,Y+1.8,b,1.7,5,","  if(rnd()<.62){const [a,b]=uv(u,F(u)+3.1);if(i!==17)box(a,Y+1.8,b,1.7,5,")
r("for(const q of[-4,0])box(x+q,Y+4,z+1.2,.35,4.8,.35,WD2,an,'roof');","for(const q of[-4,0])if(i!==17||q)box(x+q,Y+4,z+1.2,.35,4.8,.35,WD2,an,'roof');")
r("if(d<64)q=mix(92,q,ss(21,64,d+n*14));return q};","if(d<64)q=mix(92,q,ss(21,64,d+n*14));const k=ss(24,15,abs(u-54))*ss(-84,-77,v)*ss(-44,-56,v);return k?mix(q,min(q,48.2),k):q};")
r(" // seats cut in the rock left of the near goals",""" {const q0=seed,g1=G.roof.length,[x,z]=uv(88,SE(88)-3);for(const a of[-3.6,3.6])for(const b of[-3.6,3.6])box(x+a,Y+2,z+b,.6,22,.6,WD2,.2,'roof');box(x,Y+23.6,z,9,.5,9,WD,.2,'roof');for(let q=0;q<4;q++)add('roof',new T.CylinderGeometry(7.6-q*1.85-1.85,7.6-q*1.85+.5,.7,4,1,true).rotateY(PI/4),0x8f8468,at(x,Y+24.3+q*.65,z,.2));const m=new T.Mesh(mergeGeometries(G.roof.splice(g1)),M.roof);m.castShadow=m.receiveShadow=true;m.name='posts3';S.add(m);seed=q0}
 {const q0=seed,[x,z]=uv(EXU,EXV),P=[0x9a9284,0x8b8375,0xa8a092,0x7f7769];inn(at(x,Y+1.5,z,EXR),()=>{
  box(0,-1.6,-3,11,1.62,16,0x6f6248);for(const k of[-1,1]){
   // posts, the side walls of planks with a doorway in each, braces
   box(k*2.15,0,-7.3,.34,5.4,.34,P[1],0,'roof');for(let i=0;i<13;i++){const w=.17,q=-7.1+i*w;if(i>3&&i<9)box(k*2.2,2.75,q,.07,2.65,w-.015,P[i%4],0,'roof');else box(k*2.2,0,q,.07,5.4,w-.015,P[i%4],0,'roof')}box(k*2.16,2.68,-6.2,.16,.16,1.2,P[2],0,'roof');for(const q of[-6.68,-5.55])box(k*2.16,0,q,.16,2.7,.14,P[3],0,'roof');
   for(let i=0;i<14;i++)box(k*(2.45+i*.3),0,-7.35,.28,5.4,.08,P[(i*3)%4],0,'roof');
   {const g=new T.BoxGeometry(.2,2,.2);g.rotateZ(k*-.7);add('roof',g,P[0],at(k*1.5,4.1,-7.3))}
   // rock at the sides, grass at its foot, a red hanging
   for(let i=0;i<34;i++){const y=h2(i,501+k)*4.6,q=-5+h2(i,503+k)*5.5;add('stone',new T.IcosahedronGeometry(.45+h2(i,505)*.4,0),[0x7c7365,0x8d8474,0x6b6254][i%3],at(k*(2.55+.35*h2(i,507)),y,q,i))}
   for(let i=0;i<260;i++)HL.push([new T.Vector3(k*(1.55+h2(i,511+k)*.8),h2(i,513)*.45,-6.9+h2(i,515+k)*4.4).applyMatrix4(cur),h2(i,517)<.5?2:8,.5]);
   for(let i=0;i<6;i++)box(k*(2.12-.06*(i%2)),1.9,-4.4+i*.15,.05,3.4,.16,i%2?0x7d1f24:0x932a2e,0,'roof')}
  box(0,4.7,-7.3,4.8,.4,.4,P[1],0,'roof');box(0,5.5,-3.6,5.4,.3,8.4,P[3],0,'roof');
  // two players in their robes with brooms
  for(const [X,d,h,c] of[[-.27,6,1.82,0x5e1620],[.73,6.2,1.52,0x651823]]){const k=h/1.6;cyl(X,.12,-d,.44*k,.2*k,1.2*k,12,c,'roof');for(const s of[-1,1]){cyl(X+s*.1,0,-d,.07,.07,.3,6,0x17120f,'roof')}add('roof',new T.SphereGeometry(.27*k,10,8).scale(1.05,.55,.8),c,at(X,1.28*k,-d));cyl(X,1.36*k,-d,.13*k,.13*k,.06,10,0xb08a3a,'roof');add('roof',new T.SphereGeometry(.13*k,10,8).scale(.95,1.2,1),0x2a1d15,at(X,1.51*k,-d));const s=X<0?-1:1,g=new T.CylinderGeometry(.02,.02,1.3,5);g.rotateZ(-s*.12*(s>0?2:.4));add('roof',g,0x5a3a26,at(X+s*.3,1.5*k,-d-.15));const q=new T.ConeGeometry(.09,.55,7);q.rotateZ(PI-s*.12*(s>0?2:.4));add('roof',q,0x4a3020,at(X+s*(s>0?.42:.33),2.05*k,-d-.15))}});seed=q0}
 // seats cut in the rock left of the near goals""")
r("// ---- the quidditch stadium by its two frames: pitch","const EXU=52,EXV=-68.8,EXR=Math.atan2(.07,-.9976);\n// ---- the quidditch stadium by its two frames: pitch")
import math as _m
_uv=lambda u,v:(-465+u*.9976-v*.07,294+u*.07+v*.9976)
_c=_uv(52,-68.8);_t=_uv(52,31.2)
r("const VIEWS={gate:","const VIEWS={exit:[[%.2f,51.1,%.2f],[%.2f,50.6,%.2f],50],stand:[[%.1f,73.5,%.1f],[%.1f,58,%.1f],60],topi:[[45,157.4,80],[145,129.5,80],45],lawns:[[960,470,-260],[573,30,-181.6],56,.06],stat:[[-700,%.2f,730],[-800,%.2f,723.2],45],gate:"%(_c[0],_c[1],_t[0],_t[1],*_uv(127,62.5),*_uv(30,84),16.1,16.1))
r("eye=(x,z,k)=>","eye=(x,z,k)=>hypot(x+407,z-229)<14||hypot(x+745,z-730)<60?1.4:")
r("o.name==='posts1'||o.name==='crowd'","o.name==='posts1'||o.name==='posts3'||o.name==='crowd'")

# ---- the walled garden of clipped beasts in the inner court. In metres, scale 1.4; the camera of the frame stands at the origin, 5.3 m up, and looks along -z
r("const VIEWS={exit:",r"""{const q0=seed;for(const k in G)G[k].length=0;const g=[0x5b6834,0x4f5c2e,0x687540],K=1.4,W1=0x9a7f68,W2=0x87705c,W3=0xa89078,
 bl=(x,y,z,a,b,c,i=0)=>{const e=new T.IcosahedronGeometry(1,7),p=e.attributes.position;for(let n=0;n<p.count;n++){const X=p.getX(n),Y=p.getY(n),Z=p.getZ(n),k=.93+.15*h2(Math.round((X+2)*60)+i*31,Math.round((Y+2)*60)*7+Math.round((Z+2)*60)*13);p.setXYZ(n,X*k,Y*k,Z*k)}e.computeVertexNormals();add('roof',e.scale(a,b,c),g[i%3],at(x,y,z))},
 rough=(x,y,z,r,n,s=1,j0=0)=>{for(let i=0;i<n;i++){const a=i*2.4,v=1-2*(i+.5)/n,q=Math.sqrt(1-v*v);bl(x+cos(a)*q*r*.62,max(.25,y+v*r*.5*s),z+sin(a)*q*r*.62,r*.48,r*.42*s,r*.48,i+j0)}};
 inn(new T.Matrix4().makeRotationY(-PI/2).scale(new T.Vector3(K,K,K)).setPosition(45,TOP,80),()=>{
 // walls: brick, the tall one behind with a door, a round tower in the corner, the left wall sweeping down with balls on its piers
 box(5.6,-1,-26,11.4,10,1,W1);box(5.6,9,-26,11.8,.4,1.4,ST3);for(let i=0;i<8;i++)box(.8+i*1.45,9.4,-26,.8,.8,1,ST3);for(const y of[3.4,6])box(5.6,y,-25.4,11.4,.16,.3,ST3);
 for(const x of[2.4,5.6,8.8]){box(x,6.3,-25.42,1.3,2.1,.1,0x20262c,0,'roof');box(x,6.2,-25.35,1.7,.16,.5,ST3)}
 for(const k of[-1,1])box(2.2+k*.68,-.2,-25.4,.24,2.4,.3,ST3);box(2.2,-.2,-25.42,1.15,2.1,.1,0x2c231c,0,'roof');add('stone',new T.TorusGeometry(.68,.13,6,14,PI),ST3,at(2.2,2.1,-25.4));add('roof',new T.CircleGeometry(.6,14,0,PI),0x2c231c,at(2.2,1.9,-25.36));
 cyl(-1.3,-1,-25.8,1.55,1.45,11,18,0x7f7c78);cyl(-1.3,10,-25.8,1.75,1.7,.5,18,ST3);cone(-1.3,10.5,-25.8,1.9,3.4,18);
 {const P=[[-2.6,-25.4,4.6],[-3.6,-24.8,3.2],[-4.6,-24.2,2.35],[-5.6,-23.6,2.1],[-6.6,-22.7,2.1],[-7.2,-21.2,2.7],[-7.4,-19.6,2.1],[-7.5,-17.5,1.7],[-7.6,-15,1.6],[-7.7,-12,1.6],[-7.8,-8,1.6],[-7.8,-2,1.6]];for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],n=4;for(let k=0;k<n;k++){const t=(k+.5)/n,l=hypot(b[0]-a[0],b[1]-a[1])/n,an=-atan2(b[1]-a[1],b[0]-a[0]),x=mix(a[0],b[0],t),z=mix(a[1],b[1],t),h=mix(a[2],b[2],t);box(x,-1,z,l+.06,h+1,.5,W2,an);box(x,h,z,l+.08,.16,.72,ST3,an)}}
  for(const [x,z,h] of[[-5.2,-23.9,2.3],[-7.45,-18.4,2.2],[-7.7,-11,1.9]]){box(x,-1,z,.7,h+1.1,.7,W2);box(x,h+.1,z,.9,.18,.9,ST3);add('stone',new T.SphereGeometry(.34,14,10),ST3,at(x,h+.68,z))}}
 box(10.4,-1,-15,.8,9,24,W1);for(let i=0;i<6;i++){box(9.9,3.4,-24+i*3.6,.2,2.2,1.3,0x20262c,0,'roof');box(9.85,3.25,-24+i*3.6,.5,.16,1.7,ST3)}box(1.4,-1,2.6,19,3,.8,W2);
 // the slate roofs beyond the left wall
 box(-12.6,-1,-28,6,4.2,7,W2);{const s=new T.Shape([[-3.4,0],[3.4,0],[0,3.6]].map(p=>new T.Vector2(...p)));add('roof',new T.ExtrudeGeometry(s,{depth:7.6,bevelEnabled:false}),SL,at(-12.6,3.2,-31.8))}cyl(-9.4,-1,-29.5,1,1,5.4,10,W1);cone(-9.4,4.4,-29.5,1.25,3,10);
 // the beasts: an elephant, a bear before its long bush, a rearing griffin, clouds of box
 {const e=at(-3.55,0,-13.6,-.25);inn(e,()=>{bl(0,1.55,-.35,.85,.8,1.05);bl(0,1.95,-.1,.68,.55,.75,1);for(const x of[-.48,.48])for(const z of[.35,-.95]){cyl(x,0,z,.27,.32,1.2,9,g[1],'roof')}bl(0,1.95,.75,.5,.55,.45,2);for(const k of[-1,1])bl(k*.55,1.95,.6,.34,.46,.12,1);[[0,1.6,1.15],[-.05,1.2,1.35],[-.12,.8,1.42],[-.3,.5,1.5],[-.55,.55,1.55],[-.7,.8,1.55]].forEach(([x,y,z],i)=>bl(x,y,z,.2-i*.012,.25,.2,i))})}
 bl(-1.15,.75,-17.3,1.25,.95,1.1);bl(-.5,.6,-17,1,.75,.9,1);bl(-1.9,.45,-16.9,.75,.6,.7,2);bl(-.4,.35,-15.9,.75,.5,.6,1);bl(-2.6,.3,-15.6,.6,.45,.5,2);
 inn(at(1.25,0,-11,-.5),()=>{bl(0,.7,0,.62,.8,.6);bl(0,1.25,.1,.5,.55,.45,1);bl(-.1,1.85,.2,.42,.38,.4,2);bl(-.32,1.75,.5,.2,.17,.24,1);for(const k of[-1,1]){bl(k*.3,2.16,.1,.13,.15,.09,1);bl(k*.42,1.05,.55,.17,.4,.2,2);bl(k*.42,.3,.55,.26,.3,.42,1)}});
 for(const [x,z,a,h,i] of[[2.6,-12.6,1.2,.95,0],[3.9,-12.9,1.35,1.05,1],[5,-13,1,.8,2],[3.4,-11.4,1.3,.6,1],[4.8,-11.6,1.2,.55,0]])bl(x,h*.55,z,a,h*.8,.95,i);
 rough(5.7,1.25,-16.6,1.75,16,.9);rough(7.4,1.1,-14.8,1.5,12,1,1);rough(8,1.5,-18.5,1.7,12,1,2);
 inn(at(4.9,0,-23.4,-.4),()=>{bl(0,.45,0,1.5,.5,.8);bl(.1,1.1,0,.6,.75,.55,1);bl(-.15,1.8,.1,.45,.6,.42,2);bl(-.5,2.45,.25,.36,.36,.34);bl(-.9,2.4,.35,.26,.16,.18,1);bl(-.8,1.75,.4,.42,.15,.16,2);bl(.75,2.1,-.1,.65,.8,.16,1);bl(1.2,2.75,-.15,.4,.5,.12,2)});
 for(const [x,z] of[[.2,-24.3],[-2.9,-22.6]]){cyl(x,0,z,.05,.04,1.7,6,0x3a3a38,'roof');add('roof',new T.SphereGeometry(.13,8,6),0xb9b6a6,at(x,1.8,z))}
 // pupils with snowballs
 const kid=(x,z,k,a,c,hr)=>{const h=1.32*k;inn(at(x,0,z,a),()=>{for(const s of[-1,1]){cyl(s*.09,0,s*.12,.07,.07,.45,6,0x1b1b1f,'roof');add('roof',new T.CylinderGeometry(.06,.09,.5,6).rotateX(s*.6),c,at(s*.24,h*.66,s*.1))}add('roof',new T.CylinderGeometry(.16,.37,h*.72,10),c,at(0,.3+h*.36,0));add('roof',new T.SphereGeometry(.24,8,6).scale(1,.55,.75),c,at(0,.28+h*.7,.03));add('roof',new T.IcosahedronGeometry(.13,1).scale(.9,1.15,1),0xc99f84,at(0,h+.2,.05));add('roof',new T.IcosahedronGeometry(.15,1),hr,at(0,h+.26,0))})};
 kid(-2.05,-11.4,1.02,PI,0x1b1b20,0x2a211c);kid(-.52,-11.9,1,PI+.4,0x1f2026,0x8e2a26);kid(-1.95,-15.3,.9,1.2,0x2b3f73,0x2c4a86);kid(1.75,-21.6,1,.4,0x22242b,0x3a2a20);kid(2.3,-21.2,.75,-.8,0x26262c,0x4a3a2a);kid(-5.4,-14.6,1,1.4,0x1c1c22,0x2a211c);kid(5.9,-13.1,1.05,-.6,0x1a1b20,0x2a211c);
 G.gnd=[];add('gnd',new T.PlaneGeometry(18.6,30,1,1).rotateX(-PI/2),0x7a7a4a,at(1.4,.12,-11.5))});
 for(const k of['stone','roof','gnd']){const m=new T.Mesh(mergeGeometries(G[k]),k==='gnd'?patch(new T.MeshStandardMaterial({vertexColors:true,roughness:.96}),'ground'):M[k]);m.castShadow=k!=='gnd';m.receiveShadow=true;S.add(m)}delete G.gnd;for(const k in G)G[k].length=0;seed=q0}
const VIEWS={exit:""")
r("eye=(x,z,k)=>","eye=(x,z,k)=>x>34&&x<84&&z>64&&z<96?3:")

# ---- the station on the far shore. In metres, scale 1.4; the train stands along -z, its rails 1 m below the platform
r("const VIEWS={exit:",r"""const SG=new T.Group();SG.name='station';
{const q0=seed;for(const k in G)G[k].length=0;const K=1.4,BK=0x17181c,RD=0x5a1c1c,DG=0x23231f,CO1=[0x4c4a48,0x57534e,0x413f3f,0x605a52];
 inn(new T.Matrix4().makeRotationY(PI/2).scale(new T.Vector3(K,K,K)).setPosition(-700,14,730),()=>{
 box(-3,-12,-35,30,10.9,110,0x3b3a2c);box(-3.2,-1.2,-35,9,1.15,96,0x5c564c);for(let z=8,j=0;z>-50;z-=.34,j++)for(let i=0;i<20;i++)if(z>-26||i%2)box(-7.4+(i+.5)*.43+(j%2)*.2,-.06,z,.4,.07+.03*h2(i,j),.31,CO1[floor(h2(j,i+40)*4)],0,'roof');box(1.15,-.1,-35,.5,.16,96,0x77716a);
 for(const x of[2.7,4.1])box(x,-1.05,-35,.08,.14,100,0x8a8f94,0,'roof');for(let z=10;z>-70;z-=.8)box(3.4,-1.12,z,2.4,.1,.26,0x2e261e,0,'roof');
 // the engine: boiler, smoke box with its door, chimney, dome, cab, wheels, buffers
 const bz=(x,y,z,r,l,c,n=22)=>add('roof',new T.CylinderGeometry(r,r,l,n).rotateX(PI/2),c,at(x,y,z)),X=3.4;
 bz(X,1.55,-20.5,.86,9.5,RD);bz(X,1.55,-15.9,.93,1.8,BK);bz(X,1.55,-14.98,.8,.1,0x23242a);bz(X,1.55,-14.9,.1,.16,0x8a8a84,10);for(let i=0;i<4;i++)bz(X,1.55,-17.6-i*2,.885,.07,0xa07a3a);cyl(X,2.35,-15.9,.3,.24,.75,14,BK,'roof');cyl(X,3.08,-15.9,.34,.34,.1,14,0x8a6a34,'roof');add('roof',new T.SphereGeometry(.38,14,10),0xa07a3a,at(X,2.45,-19.6));
 box(X,.42,-20,2.5,.12,12.6,BK,0,'roof');box(X,-.2,-14.4,2.5,.55,.2,0x7a2020,0,'roof');for(const k of[-1,1]){bz(X+k*.85,.05,-14.1,.2,.5,0x33343a,12);bz(X+k*.85,.05,-13.84,.27,.06,0x4a4c52,14);bz(X+k*1.05,0,-16.4,.36,1.5,BK,14);for(const z of[-18.6,-20.7,-22.8])add('roof',new T.CylinderGeometry(.88,.88,.14,20).rotateZ(PI/2),0x4a1a1a,at(X+k*.95,-.1,z));box(X+k*1.07,-.1,-20.7,.08,.14,4.4,0x8a8f94,0,'roof');for(const z of[-15.6,-16.6])add('roof',new T.CylinderGeometry(.46,.46,.12,16).rotateZ(PI/2),0x4a1a1a,at(X+k*.8,-.5,z));box(X+k*1.05,.5,-19.6,.14,.55,4,RD,0,'roof')}
 box(X,.4,-26,2.6,2.6,1.9,RD,0,'roof');box(X,3,-26,2.9,.14,2.5,BK,0,'roof');box(X,-.2,-29.6,2.5,2.1,4.8,RD,0,'roof');box(X,1.8,-29.6,2.2,.35,4.4,0x14130f,0,'roof');
 for(let c=0;c<4;c++){const z=-41-c*18.6;box(X,-.1,z,2.7,2.7,17.8,0x5e1f1f,0,'roof');add('roof',new T.CylinderGeometry(1.42,1.42,17.8,14,1,false,-PI/2,PI).rotateX(-PI/2).scale(1,.42,1),0x2b2624,at(X,2.6,z));for(let i=0;i<9;i++)LW.push([X-1.37,1.55,z-7.6+i*1.9,1.25,.85,-PI/2])}for(const y of[1.05,.95])box(X-.88,y+.35,-20.5,.03,.05,9,0xe0a040,0,'roof');
 // the lamp posts and the shelter with lit panes
 const lampo=(x,z)=>{cyl(x,0,z,.16,.1,.7,8,DG,'roof');cyl(x,.7,z,.07,.05,2.3,8,DG,'roof');box(x,2.7,z,.7,.05,.05,DG,0,'roof');cyl(x,3,z,.12,.24,.62,6,0xffc070,'lit');add('roof',new T.ConeGeometry(.32,.32,6),DG,at(x,3.78,z));cyl(x,3.9,z,.04,.02,.25,5,DG,'roof')};lampo(-3.5,-21.5);lampo(-3.6,-36);lampo(-3.6,-52);
 box(-3.6,0,-33.6,3.6,3,2.6,0x6a4a34,0,'roof');{const s=new T.Shape([[-2.2,0],[2.2,0],[0,1.3]].map(p=>new T.Vector2(...p)));add('roof',new T.ExtrudeGeometry(s,{depth:3.2,bevelEnabled:false}),0x2b2c2e,at(-3.6,3,-35.2))}for(let i=0;i<7;i++)for(let j=0;j<4;j++){const g=new T.PlaneGeometry(.36,.46);g.rotateZ((i+j)%2*.5);add('lit',g,[0xffb050,0xffc878,0xf09838][(i+j)%3],at(-4.95+i*.46,.75+j*.56,-32.27))}for(let i=0;i<=7;i++)box(-5.18+i*.46,.45,-32.25,.05,2.4,.05,0x3a281c,0,'roof');
 for(const x of[-5.3,-2]){box(x,0,-32,.16,2.9,.16,0x3a281c,0,'roof');cyl(x,2.1,-31.8,.1,.13,.35,6,0xffc070,'lit')}
 // fence, benches, luggage, the dark wall of the bank
 for(let i=0;i<26;i++){box(-7.3,0,2-i*1.6,.1,1.1,.1,DG,0,'roof');if(i)for(const y of[.4,.95])box(-7.3,y,2.8-i*1.6,.05,.06,1.6,DG,0,'roof')}for(const z of[-12.6,-17]){box(-6.2,.42,z,.5,.07,1.7,0x3f3226,0,'roof');box(-6.45,.5,z,.06,.5,1.7,0x3f3226,0,'roof');for(const q of[-.7,.7])box(-6.2,0,z+q,.45,.42,.07,DG,0,'roof')}
 for(let i=0;i<9;i++)box(-6.9,0,-26-i*3.4,1.3,3.2+h2(i,5)*1.6,3.3,[0x4f4a42,0x5a5349,0x454039][i%3]);
 // the wood round the line
 for(let i=0;i<150;i++){const s=i%2?1:-1,x=s>0?11+h2(i,601)*15:-13.4-h2(i,603)*13,z=6-h2(i,605)*95,h=8+h2(i,607)*9;cyl(x,-3,z,.24,.14,h*.6,6,0x2e271f,'roof');for(let j=0;j<4;j++)add('roof',new T.ConeGeometry((1-j*.21)*h*.24,h*.36,8),[0x24331f,0x2c3a22,0x1f2c1c][i%3],at(x,h*(.18+j*.2),z,i))}
 });
 for(const k of['stone','roof']){const m=new T.Mesh(mergeGeometries(G[k]),M[k]);m.castShadow=m.receiveShadow=true;S.add(m)}
 {const m=new T.Mesh(mergeGeometries(G.lit),new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide}));S.add(m)}delete G.lit;for(const k in G)G[k].length=0;
 // lights and steam, only for the frame
 const o=at(0,0,0),w=(x,y,z)=>[-700+z*1.4,14+y*1.4,730-x*1.4],c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.35,'rgba(255,255,255,.4)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64);const t=new T.CanvasTexture(c),
 sp=(p,r,k,op,add=true)=>{const m=new T.Sprite(new T.SpriteMaterial({map:t,color:k,opacity:op,transparent:true,depthWrite:false,fog:false,blending:add?T.AdditiveBlending:T.NormalBlending}));m.position.set(...w(...p));m.scale.setScalar(r*1.4);SG.add(m)};
 for(const [x,y,r] of[[3.45,-.15,3.2],[2.5,-.2,1.7],[4.35,-.2,1.7]]){sp([x,y,-13.6],r,0xffa040,.8);sp([x,y,-13.5],r*.35,0xffffff,1)}sp([3.4,.2,-13],8,0xff9030,.16);for(const z of[-21.5,-36,-52])sp([-3.5,3.3,z],2.4,0xff9a40,.6);sp([-3.6,1.7,-31.5],7,0xff8a30,.4);
 for(let i=0;i<30;i++)sp([1.6+3.2*(h2(i,701)-.5)*2-i*.05,4.6+h2(i,703)*2.2,-17-h2(i,705)*9],2.2+h2(i,707)*2.6,0x6f97a8,.22,false);for(let i=0;i<14;i++)sp([1.9+h2(i,711)*3,-.6+h2(i,713)*1,-13-h2(i,715)*4],2.4,0xc08a5a,.12,false);
 for(const [p,k,n,d] of[[[-3.3,3,-20.6],0xffa050,42,24],[[-3.4,1.6,-30.6],0xff9040,60,20],[[2.2,.6,-11.6],0xffb880,26,20]]){const l=new T.PointLight(k,n,d*1.4,1.5);l.position.set(...w(...p));SG.add(l)}
 S.add(SG);seed=q0}
const VIEWS={exit:""")
s=s.replace("LW.push([X-1.37,1.55,z-7.6+i*1.9,1.25,.85,-PI/2])","add('lit',new T.PlaneGeometry(1.25,.85),i%4?0xe8963c:0x8a5520,at(X-1.37,1.55,z-7.6+i*1.9,-PI/2))")
r("{const q0=seed;for(const k in G)G[k].length=0;const K=1.4,BK=","{const q0=seed;for(const k in G)G[k].length=0;G.lit=[];const K=1.4,BK=")
r("near5.visible=view==='boat';","near5.visible=view==='boat';SG.visible=view==='stat';")
r("if((x>140&&x<245&&z>198","if((x<-672&&x>-845&&abs(z-730)<30)||(x>140&&x<245&&z>198")
r("const VMODE={","const VMODE={exit:'day',stand:'winter',topi:'winter',lawns:'day',stat:'night',")
r("const DM={hall:'gild',","MODES.exit={...MODES.day,hi:2.5,si:4.2,ex:1.22,sky:0xdfe4e2,gnd:0x9a917c};MODES.snow={...MODES.winter,hi:3.1,ex:1.05};\nconst DM={exit:'exit',hall:'gild',")
r("m=MODES[k==='day'&&","m=MODES[k==='winter'&&(view==='topi'||view==='stand')?'snow':k==='day'&&")
r("o.scale.set(k,k*1.15,k);","if(x>-880&&x<-655&&z>690&&z<770)o.scale.setScalar(.001);else o.scale.set(k,k*1.15,k);")
# ---- buttons, frames, narrow windows
for a,b in [('yard','<button data-v="gate">Проход</button>'),('hut','<button data-v="topi">Зимний сад</button>'),('high','<button data-v="lawns">Лужайки</button>'),('rink','<button data-v="exit">Выход на поле</button><button data-v="stand">Трибуна</button>'),('pier','<button data-v="stat">Станция</button>')]:
    m=_re.search(r'<button data-v="%s">[^<]*</button>'%a,s); s=s[:m.end()]+b+s[m.end():]
r("'hut','stad','boat'].includes(k)","'hut','stad','boat','gate','exit','stand','topi','stat'].includes(k)")
r("['lawn','lake','boat','near','broom'].includes(k)","['lawn','lake','boat','near','broom','stat','lawns'].includes(k)")
r("function go(k,now){const v=VIEWS[k];","function go(k,now){const v=VIEWS[k];cam.near=k==='gate'?.4:2;cam.updateProjectionMatrix();")
