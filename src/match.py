# v60: six views brought nearer to their frames: over the pitch, from the boat, the lawn, the north, the western towers, the grotto
# ---- over the pitch: the camera hangs low by the near goals; one hoop right before it, the near goals themselves aside
r("stad:[[-587.4,72.4,268.9],[-213.0,173.8,329.7],62,-.105]","stad:[[-577.9,62.7,297.5],[-191.2,154.3,344.1],67.6,-.149]")
i=s.index(" for(const k of[-1,1])for(const [d,h] of[[-13,25],[0,34],[13,25]]){")
s=s[:i]+s[i:].replace("for(const k of[-1,1])for(const [d,h]","const gl=[];for(const k of[1,-1]){if(k<0)gl.push(G.stone.length,G.roof.length);for(const [d,h]",1).replace("at(x,Y+h+1.5,z,PI/2-.07))}","at(x,Y+h+1.5,z,PI/2-.07))}}\n {const m=new T.Mesh(mergeGeometries(G.roof.splice(gl[1])),M.roof);m.castShadow=true;m.name='near goals';S.add(m);const n=new T.Group();n.name='near hoop';const [x,z]=[HP[0],HP[2]];cyl(x,HP[1]-19,z,.3,.24,17.4,9,0x8a6f48,'roof');add('roof',new T.TorusGeometry(1.45,.2,8,36),0xd0a24e,at(x,HP[1],z,PI/2-.25));const q=new T.Mesh(mergeGeometries(G.roof.splice(gl[1])),M.roof);n.add(q);S.add(n)}",1)
def ray(C,Tt,hf,ro,X,Y,d):
    import math as m
    sub=[Tt[i]-C[i] for i in range(3)];l=m.sqrt(sum(v*v for v in sub));f=[v/l for v in sub]
    R=[-f[2],0,f[0]];n=m.hypot(R[0],R[2]);R=[v/n for v in R];U=[R[1]*f[2]-R[2]*f[1],R[2]*f[0]-R[0]*f[2],R[0]*f[1]-R[1]*f[0]]
    F=500/m.tan(m.radians(hf)/2);c,k=m.cos(ro),m.sin(ro);x,y=X-500,Y-230
    a,b=x*c+y*k,-x*k+y*c
    return [C[i]+d*(f[i]+R[i]*a/F-U[i]*b/F) for i in range(3)]
hp=ray([-577.9,62.7,297.5],[-191.2,154.3,344.1],67.6,-.149,544,335,20.5)
r("// ---- the quidditch stadium by its two frames","const HP=[%.2f,%.2f,%.2f];\n// ---- the quidditch stadium by its two frames"%tuple(hp))
# the gallery: seats stand on trestles above the pitch, their back wall is higher
r("box(0,49,.2,L,16,.4,0x9b9386,0,'roof');for(const x of[-L/2,0])box(x,48,.7,.55,18,.6,WD2,0,'roof');for(const q of[48.6,56.6,64.6])","box(0,49,.2,L,19.5,.4,0x9b9386,0,'roof');for(const x of[-L/2,0])box(x,48,.7,.55,21,.6,WD2,0,'roof');for(const q of[48.6,56.6,64.6,68])")
r("for(let j=0;j<6;j++){const z=-11+j*1.75,y=50.4+j*1.75;box(0,y-1.7,z,L,1.75,1.85,","for(const x of[-L/2,-L/4,0,L/4]){box(x,46,-12.8,.5,11,.5,WD2,0,'roof');box(x,46,-8.5,.45,13,.45,WD2,0,'roof')}brace(-L/4,47,-12.8,L/2,9.4,0);box(0,56.6,-12.9,L,.8,.4,WD,0,'roof');for(let j=0;j<8;j++){const z=-12+j*1.55,y=56.6+j*1.55;box(0,y-.5,z,L,.5,1.75,j%2?WD:WD3,0,'roof');box(0,y-1.7,z+.8,L,1.3,.2,")
r("box(0,48.2,-12.4,L,.3,.3,WD2,0,'roof');for(const x of[-L/2,0]){box(x,48,-12.4,.35,4,.35,WD2,0,'roof')}box(0,52,-12.4,","for(const x of[-L/2,-L/4,0,L/4])box(x,57,-13,.3,3,.3,WD2,0,'roof');box(0,58.4,-13,L,.2,.2,WD2,0,'roof');box(0,59.8,-13,")
r("box(x+a*2,38,z+q,.6,27,.6,","box(x+a*2,38,z+q,.6,34,.6,")
r("box(x+a,Y+2,z+b,.6,14,.6,WD2,.2,'roof');box(x,Y+15.6,","box(x+a,Y+2,z+b,.6,22,.6,WD2,.2,'roof');box(x,Y+23.6,");r("at(x,Y+17+q*2.2,z,.2)","at(x,Y+25+q*2.2,z,.2)")
r("box(c,Y+11,d,24,8.5,8,","box(c,Y+19,d,24,8.5,8,");r("box(c,Y+19.5,d,26,","box(c,Y+27.5,d,26,");r("box(c-9+i*4.5,Y+13,d-4.1,","box(c-9+i*4.5,Y+21,d-4.1,")
r("jet(x,Y+17,z,.8+.09*i)","jet(x,Y+23,z,.8+.09*i)")
r("HOUSE.visible=view!=='broom';","HOUSE.visible=view!=='broom';for(const o of S.children){if(o.name==='near goals')o.visible=view!=='stad';if(o.name==='near hoop'||o.name==='posts2')o.visible=view==='stad';if(o.name==='posts1'||o.name==='crowd')o.visible=view!=='stad';if(o.name==='lawn wood')o.visible=view==='lawn'&&k!=='winter';if(o.name==='frost')o.visible=k==='winter'}near5.visible=view==='boat';")

# the watch post and the cabin change places for the low view: there the cabin is the nearer one
i=s.index(" {const [x,z]=uv(-30,SE(-30)-6);");j=s.index(" // seats cut in the rock",i);old=s[i:j]
s=s[:i]+" for(const [nm,A1,A2] of[['posts1',-30,52],['posts2',78,-22]]){const g1=G.roof.length;"+old.strip().replace("uv(-30,SE(-30)-6)","uv(A1,SE(A1)-6)").replace("uv(52,SE(52)-5)","uv(A2,SE(A2)-3)")+"const m=new T.Mesh(mergeGeometries(G.roof.splice(g1)),M.roof);m.castShadow=m.receiveShadow=true;m.name=nm;S.add(m)}\n"+s[j:]
r("m.setColorAt(i,col.set(P[floor(rnd()*P.length)]))});m.castShadow=true;m.frustumCulled=false;S.add(m)}\n // ---- conservatory","m.setColorAt(i,col.set(P[floor(rnd()*P.length)]))});m.castShadow=true;m.frustumCulled=false;m.name='crowd';S.add(m)}\n // ---- conservatory")

r("o.intensity=k==='night'?420:","o.intensity=k==='night'?view==='boat'?4:420:");r("if(o.name==='cave')","if(o.name==='cave lamp')o.visible=view!=='boat';if(o.name==='cave')")
r("l.position.set((i%2?1:-1)*(6+rnd()*5),5+rnd()*8,-5-i*2.4);","l.position.set((i%2?1:-1)*(6+rnd()*5),5+rnd()*8,-5-i*2.4);l.name='cave lamp';")
# broken walls on the slope of the north frame, by their places in the picture 1000 wide
r(" // terraces under the block",""" {const C=[NC[0],NC[1],NC[2]],a=NC[3],p=NC[4],F=500/Math.tan(NC[5]/2),d=[sin(a)*cos(p),sin(p),cos(a)*cos(p)],R=[-cos(a),0,sin(a)],U1=[-sin(a)*sin(p),cos(p),-cos(a)*sin(p)],on=([X,Y])=>{const v=[0,1,2].map(i=>d[i]+R[i]*(X-500)/F-U1[i]*(Y-230)/F);for(let t=60;t<700;t+=1.5)if(C[1]+v[1]*t<H(C[0]+v[0]*t,C[2]+v[2]*t))return[C[0]+v[0]*t,C[2]+v[2]*t];return null};
  for(const [P,h] of[[[[508,262],[528,272],[552,276]],9],[[[560,292],[590,300],[622,296]],8],[[[640,300],[668,292],[700,296]],8],[[[575,316],[612,322]],6],[[[690,272],[716,278],[738,270]],9],[[[720,300],[752,306]],7],[[[752,250],[775,262]],9],[[[655,322],[700,318]],5]]){const q=P.map(on);if(q.every(e=>e)&&q.every((e,i)=>!i||hypot(e[0]-q[i-1][0],e[1]-q[i-1][1])<60))ruin(q,0,h,2.6)}}
 // terraces under the block""")

r("eye(cam.position.x,cam.position.z,6),4);","eye(cam.position.x,cam.position.z,6),view==='boat'?1:4);")
# ---- from the boat: low over the water and farther to the right, the Astronomy tower stands clear of the wall; five boats where the frame has them
r("boat:[[505,5,560],[-78,137,195],74.8]","boat:[[600,1.1,600],[106.3,109.7,262.4],67,.014]")
r("H(p.x,p.z)+eye(p.x,p.z,12),4.5)","H(p.x,p.z)+eye(p.x,p.z,12),4.5);if(k==='boat')p.y=1.1")
r("b.visible=i%2===0||view==='boat';","b.visible=i%2===0&&view!=='boat';")
r("// ---- small lights in the wood on the crag","""// the boats of the boat frame: [place in the picture, distance, heading, size]
const near5=new T.Group();{const q0=seed,hm=new T.MeshStandardMaterial({color:0x5a3a22,roughness:.8,side:T.DoubleSide}),dk=new T.MeshStandardMaterial({color:0x14110f,roughness:1}),C=[600,600],yw=atan2(106.3-600,262.4-600),F=500/Math.tan(67*PI/360);
 const hg=new T.SphereGeometry(1,20,8,0,2*PI,PI/2,PI/2),p=hg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),e=abs(x);p.setXYZ(i,x*4.2,max(y,-.62)*1.15+.62+.42*e*e*e,p.getZ(i)*1.15*(1-.25*e*e))}hg.computeVertexNormals();
 for(const [X,d,h,k,l] of[[868,27,.12,1,-1],[-78,20,.35,1,1],[402,72,-.2,1.05,0],[517,74,.15,1,0],[596,66,.05,1.15,0]]){const b=new T.Group(),a=yw-Math.atan((X-500)/F);b.position.set(C[0]+sin(a)*d,0,C[1]+cos(a)*d);b.rotation.y=yw+PI+h;b.scale.setScalar(k);b.add(new T.Mesh(hg,hm));
  const rim=new T.Mesh(new T.TorusGeometry(1,.05,5,40).rotateX(PI/2),hm),t=rim.geometry.attributes.position;for(let i=0;i<t.count;i++){const x=t.getX(i),e=min(1,abs(x));t.setXYZ(i,x*4.2,t.getY(i)+.64+.42*e*e*e,t.getZ(i)*1.15*(1-.25*e*e))}b.add(rim);
  for(const [x,z,w] of[[-1.6,.3,1],[-.4,-.35,1.05],[.9,.3,.95],[2.1,-.2,1.15]]){const c=new T.Mesh(new T.CapsuleGeometry(.33*w,.5*w,4,12),dk);c.position.set(x*(l||1),.95,z);c.scale.z=1.25;const o=new T.Mesh(new T.SphereGeometry(.2*w,12,9),dk);o.position.set(x*(l||1),1.0+.72*w,z);b.add(c,o)}
  for(const e of l?[[l*4.5,1.35],[l*3.4,1.35]]:[[-4.4,1.3],[4.4,1.3]]){const g=new T.Mesh(new T.BoxGeometry(.24,.3,.24),lamp),f=new T.Mesh(new T.ConeGeometry(.24,.2,4).rotateY(PI/4),dk),c=new T.Mesh(new T.BoxGeometry(.3,.06,.3),dk);g.position.set(e[0],e[1],0);f.position.set(e[0],e[1]+.26,0);c.position.set(e[0],e[1]-.18,0);b.add(g,f,c)}
  if(l){const g=new T.PointLight(0xff9a40,14,14,1.6);g.position.set(l*3.9,1.7,0);b.add(g)}near5.add(b)}S.add(near5);seed=q0}
// ---- small lights in the wood on the crag""")

# ---- western towers and the broom frame: a slim tower with a parapet and a steep spire
i=s.index("tower(-323,83,9.2,76,{n:8,roof:'luc'");j=s.index(";",i)+1
old=s[i:j];s=s[:i]+"{let q1;drop(()=>{"+old+"q1=seed});tower(-323,83,7.7,70,{n:8,roof:'crenel',deep:44,step:400});cyl(-323,TOP+70,83,5.9,5.9,5,8,ST);for(let i=0;i<8;i++){const a=(i+.5)/8*2*PI;window_(-323+sin(a)*5.6,TOP+71.2,83+cos(a)*5.6,a,1.6,2.8,1)}cone(-323,TOP+75,83,7,20,8);seed=q1}"+s[j:]

# ---- woods: tall trees of many crowns for the lawn and the grotto, frosted shrubs and broken walls for the north
r("  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(","""  {const rayTo=(C,A,hf,X,Y,far=1200,n0=20)=>{const f=A.map((v,i)=>v-C[i]),l=hypot(...f);for(let i=0;i<3;i++)f[i]/=l;const n=hypot(f[0],f[2]),R=[-f[2]/n,0,f[0]/n],U1=[-R[2]*f[1],R[2]*f[0]-R[0]*f[2],R[0]*f[1]],F=500/Math.tan(hf*PI/360),v=[0,1,2].map(i=>f[i]+R[i]*(X-500)/F-U1[i]*(Y-230)/F);for(let t=n0;t<far;t+=1.5){const x=C[0]+v[0]*t,z=C[2]+v[2]*t,y=H(x,z);if(C[1]+v[1]*t<y)return[x,y,z,t/F]}};
   const B=[],F2=[],tall=(x,y,z,h,i,lo=.42)=>{B.push([x,y-1,z,h/17,i]);const R=h*.27;for(let j=0;j<17;j++){const t=lo+(1-lo)*h2(i,j+200),w=R*Math.sqrt(max(.04,1-pow((t-.2-lo)/(1.04-lo-.2),2)))*(.45+.55*h2(i,j+230)),a=j*2.4+h2(i,j)*.8,k=clamp(h*.026*(.8+.5*h2(i,j+260)),.45,1.7);B.push([x+cos(a)*w,y+h*t-15.3*k,z+sin(a)*w,k,i+floor(h2(i,j+290)*1.4)])}};
   // the lawn: the wood on the right closes the slope and the towers above it
   {const C=[703.1,32,-84],A=[323.7,76.2,34.9],P=[[742,150],[775,95],[800,75],[830,85],[858,60],[885,45],[912,52],[940,20],[965,8],[990,0],[1015,-10],[1040,-10]];P.forEach(([X,top],i)=>{const q=rayTo(C,A,71.7,X,352-(i%3)*9);if(!q||onLawn(q[0],q[2],6))return;tall(q[0],q[1],q[2],min(62,(352-(i%3)*9-top)*q[3]),i+300)})}
   // the grotto: two rows on the far shore, the taller behind, rising to the right
   {const C=[1469.7,4.5,642.8],A=[1105.1,37.3,481.5],tp=x=>x<410?mix(290,250,ss(255,410,x)):x<590?mix(250,196,(x-410)/180):mix(196,132,ss(590,700,x));for(let i=0;i<30;i++){const X=430+i*14+5*h2(i,301),q=rayTo(C,A,56.3,X,296,1200,60);if(q)tall(q[0],q[1],q[2],max(9,(296-tp(X)-26*h2(i,303))*q[3]),i+340,.2)}for(let i=0;i<34;i++){const X=250+i*17+7*h2(i,305),q=rayTo(C,A,56.3,X,309,1200,60);if(q)tall(q[0],q[1],q[2],max(6,(X<400?22:46+18*h2(i,307))*q[3]),i+380,.14)}}
   const om=new T.InstancedMesh(oak,M.tree,B.length),o=new T.Object3D();B.forEach((t,i)=>{o.position.set(t[0],t[1],t[2]);o.rotation.y=i*2.4;o.scale.setScalar(t[3]);o.updateMatrix();om.setMatrixAt(i,o.matrix);om.setColorAt(i,col.set(cs[1][floor(h2(t[4],3)*cs[1].length)]).multiplyScalar(.85+.35*h2(i,9)))});om.castShadow=om.receiveShadow=true;om.frustumCulled=false;om.name='oak';S.add(om);
   {const L0=B.length,C=[703.1,32,-84],A=[323.7,76.2,34.9];[[768,70],[790,62],[812,72],[834,48],[852,18],[872,-8],[893,-16],[915,-10],[934,14],[955,28],[975,26],[996,18]].forEach(([X,top],i)=>{const q=rayTo(C,A,71.7,X,232-(i%3)*12);if(q)tall(q[0],q[1],q[2],(232-(i%3)*12-top)*q[3],i+420,.12)});const T1=B.slice(L0),m=new T.InstancedMesh(oak,M.tree,T1.length);T1.forEach((t,i)=>{o.position.set(t[0],t[1],t[2]);o.rotation.y=i*2.4;o.scale.setScalar(t[3]);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,col.set(cs[1][floor(h2(t[4],3)*cs[1].length)]).multiplyScalar(.8+.3*h2(i,9)))});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;m.name='lawn wood';S.add(m)}
   // the north: shrubs and leafy trees under frost [centre, half size, how many, height] in the picture 1000 wide
   {const C=[NC[0],NC[1],NC[2]],A=[C[0]+400*sin(NC[3])*cos(NC[4]),C[1]+400*sin(NC[4]),C[2]+400*cos(NC[3])*cos(NC[4])];let n=0;for(const [cx,cy,rx,ry,m,h] of[[245,300,28,45,26,34],[345,320,38,22,24,26],[440,345,40,18,14,22],[535,300,34,18,22,28],[620,320,38,16,16,26],[590,250,40,16,18,16],[690,255,50,20,24,18],[760,205,45,24,26,26],[815,215,30,20,14,24],[900,340,60,45,24,32],[970,300,30,60,16,34],[720,330,60,22,20,20],[560,225,30,14,10,14]])for(let i=0;i<m;i++,n++){const X=cx+rx*(2*h2(n,401)-1),Y=cy+ry*(2*h2(n,403)-1),q=rayTo(C,A,70,X,Y,900,40);if(q)F2.push([q[0],q[1],q[2],max(.12,h*(.55+.6*h2(n,407))*q[3]/13)])}
    const fg=new T.InstancedMesh(oak,M.tree,F2.length);F2.forEach((t,i)=>{o.position.set(t[0],t[1]-5*t[3],t[2]);o.rotation.y=i*2.4;o.scale.set(t[3],t[3]*1.05,t[3]);o.updateMatrix();fg.setMatrixAt(i,o.matrix);fg.setColorAt(i,col.set([0x59666c,0x6b777c,0x4c5a5e,0x7a8486][i%4]))});fg.castShadow=fg.receiveShadow=true;fg.frustumCulled=false;fg.name='frost';S.add(fg)}}
  [[fir,0,'fir'],[oak,1,'oak'],[bare,1,'bare']].forEach(""")
r("['map','grot','green','fly','hut'].includes(k)","['map','grot','green','fly','hut','stad','boat'].includes(k)")
