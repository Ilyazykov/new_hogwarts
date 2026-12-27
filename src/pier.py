# the pier of the fireworks frame at the place found from the castle in the frame
import json,math,os
q=json.loads(os.environ.get('PQ','[-262,7,706,2.881,0.331,1.647,0]'))
x,y,z,a,b,h,ro=q;y=7;F=1288/math.tan(h/2)
r("const PC=[-750,7,603],PA=2.1686,PP=.2573;","const PC=[%.1f,7,%.1f],PA=%.4f,PP=%.4f;"%(x,z,a,b))
r("PC[2],-.973).multiply(new T.Matrix4().makeScale(1,1,.775))","PC[2],PA-PI).multiply(new T.Matrix4().makeScale(1,1,%.4f))"%(F/2000))
r("F=1550,a=PA","F=%.0f,a=PA"%F)
r("pier:[[-750,7,603],[-430.2,108.8,385.3],79.4]","pier:[[%.1f,7,%.1f],[%.1f,%.1f,%.1f],%.1f]"%(x,z,x+400*math.sin(a)*math.cos(b),7+400*math.sin(b),z+400*math.cos(a)*math.cos(b),math.degrees(h)))
# the tall one: narrower, hood without the spike, a small beard
r("{const x=px(1050,7.4),z=-7.4;cyl(x,0,z,.66,.5,1.75,14,DK,'ppl')","inn(at(px(1050,7.4),0,0).multiply(new T.Matrix4().makeScale(.76,1,1)),()=>{const x=0,z=-7.4;cyl(x,0,z,.66,.5,1.75,14,DK,'ppl')")
r("new T.ConeGeometry(.3,.42,10).rotateX(.3)","new T.ConeGeometry(.3,.26,10).rotateX(.3)")
r("new T.SphereGeometry(.26,8,6).scale(1.2,.8,.8),0x3a2418,at(x+.24,2.42,z-.06)","new T.SphereGeometry(.2,8,6).scale(1.2,.7,.8),0x3a2418,at(x+.27,2.36,z-.06)")
r("cyl(x,1.12,z,.6,.58,.07,14,0x3a3030,'ppl')}","cyl(x,1.12,z,.6,.58,.07,14,0x3a3030,'ppl')});")
# the mountain behind the castle on the right, by the crest in the frame; only with the fireworks
r(" flower(1230,290,150,6"," {const C=[[1130,760],[1230,480],[1340,320],[1480,225],[1600,180],[1720,168],[1860,180],[1990,186],[2110,205],[2220,250],[2330,310],[2450,385],[2576,450],[2720,520]],v=[],k=[],ix=[],n=96;for(let i=0;i<=n;i++)for(let j=0;j<=16;j++){const X=mix(C[0][0],C[C.length-1][0],i/n);let y=C.find((c,q)=>q&&X<=c[0])?0:C[C.length-1][1];for(let q=1;q<C.length;q++)if(X>=C[q-1][0]&&X<=C[q][0])y=mix(C[q-1][1],C[q][1],(X-C[q-1][0])/(C[q][0]-C[q-1][0]));y+=8*(fbm(X/40,3)-.5);const Y=mix(y,930,j/16);v.push(...P(X,Y,1500));col.set(0x4a4478).lerp(new T.Color(0x1c2a4c),ss(1500,2400,X)).multiplyScalar(.2+.55*fbm(X/70+Y/160,Y/45));k.push(col.r,col.g,col.b);if(i<n&&j<16){const a=i*17+j;ix.push(a,a+1,a+17,a+1,a+18,a+17)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('color',new T.Float32BufferAttribute(k,3));g.setIndex(ix);party.add(new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,fog:false,side:T.DoubleSide})))}\n flower(1230,290,150,6")
# near pivot: with the pivot at the castle a one-pixel drag moved the people on the pier by a tenth of the picture
r("cam.position.copy(p);ctl.target.copy(t);ctl.update()}","cam.position.copy(p);ctl.target.copy(t);ctl.update()}",1)
r("function go(k,now){const v=VIEWS[k];rollT=v[3]||0;","const PIV={pier:5.2,green:14};function go(k,now){const v=VIEWS[k];rollT=v[3]||0;ctl.minDistance=PIV[k]?1:60;")
r("p.y=max(p.y,H(p.x,p.z)+eye(p.x,p.z,12),4.5);","p.y=max(p.y,H(p.x,p.z)+eye(p.x,p.z,12),4.5);if(PIV[k])t.sub(p).setLength(PIV[k]).add(p);")
# people and crates catch the light of the fireworks
r("DK=0x17131a,px=","DK=0x4a343a,px=")
r("0x1d1620,at(x,1.85,z)","0x553a40,at(x,1.85,z)")
r("0x1a141c,at(x-.02,2.5,z)","0x4a3238,at(x-.02,2.5,z)")
r("add('ppl',new T.ConeGeometry(.3,.26,10).rotateX(.3),0x1a141c,at(x-.03,2.82,z+.04));","add('ppl',new T.SphereGeometry(.27,10,8).scale(1,.8,1),0x4a3238,at(x-.05,2.66,z+.06));")
r("cyl(x,.12,z,.4,.24,.72,12,0x1a1a2c,'ppl')","cyl(x,.12,z,.4,.24,.72,12,0x34365a,'ppl')")
r("0x1a1a2c,at(x,.84,z)","0x34365a,at(x,.84,z)");r("0x1a1a2c,at(x-.3,.9,z)","0x34365a,at(x-.3,.9,z)");r("0x141422,at(x+.1,1.03,z)","0x2c2c4a,at(x+.1,1.03,z)")
Y=lambda y:y-53
gl="".join("glow(%d,%d,%d,%d,0xffb52e,%s);"%(x,Y(y),w,w*.8,o) for x,y,w,o in [(1240,960,110,.5),(1310,690,60,.6),(1445,770,70,.5),(1700,745,60,.4),(1820,880,120,.5),(1740,810,70,.35),(1690,1030,130,.5),(1800,1050,100,.45),(1590,1010,70,.35),(1960,940,80,.3),(2400,980,90,.6),(2470,950,110,.45),(1240,1060,70,.35)])
r(" flower(1230,290,150,6"," glow(1750,790,1700,620,0x5a4a98,.34);"+gl+"{const l=new T.PointLight(0xff8a60,13,30,2);l.position.set(...P(700,60,1.2));party.add(l);const m=new T.PointLight(0x8a90ff,8,30,2);m.position.set(...P(2300,100,1.5));party.add(m)}\n flower(1230,290,150,6")
r("inn(at(px(1050,7.4),0,0)","inn(at(px(1018,7.4),0,0)")
r("const spin=v=>{ctl.autoRotate=v;","const spin=v=>{if(v&&PIV[view]){ctl.target.set(...VIEWS[view][1]);ctl.minDistance=60}ctl.autoRotate=v;")
