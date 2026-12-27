import subprocess,json,re
l=[x for x in subprocess.run(['node','tr2.mjs'],capture_output=True,text=True).stdout.split('\n') if x.startswith('SITE')][0].split()
o=json.loads(l[1]);u=float(l[2])
r("let OLD=0;","let OLD=0,CR=0;const LG=%s,HC=(x,z)=>{CR=1;const y=H(x,z);CR=0;return y},LV=(x,z,h)=>{const X=x-LG[0],Z=z-LG[1],a=X*.97-Z*.243,b=X*.243+Z*.97;return a>-60&&a<36&&b>=14&&b<330&&H(x,z)+h>LG[2]+8};"%json.dumps([o[0],o[2],o[1],0.245,u]))
r("if(x>220&&z<-90){const e=hypot(x-360,z+126)/64;","if((OLD||CR)&&x>220&&z<-90){const e=hypot(x-360,z+126)/64;")
r(" // no ground lying level with the water: it flickers from afar\n"," // the level ground of the house by the road\n if(!OLD&&!CR&&hypot(x-LG[0],z-LG[1])<190){const X=x-LG[0],Z=z-LG[1],a=(X*.97-Z*.243+14)/62,b=(X*.243+Z*.97+12)/42;g=mix(LG[2],g,ss(1,1.9,hypot(a,b)))}\n // no ground lying level with the water: it flickers from afar\n")
r("const y=H(x,z);if(y<16||fbm(x/24+40,z/24)<.43)continue;L.push([x,y-1,z,","const y=HC(x,z);if(y<16||fbm(x/24+40,z/24)<.43)continue;L.push([x,H(x,z)-1,z,")
r("const y=H(x,z);if(y<17||abs(fbm(x/19+9,z/19+y/14)-.47)>.055)continue;k++;L.push([x,y-.6,z,","const y=HC(x,z);if(y<17||abs(fbm(x/19+9,z/19+y/14)-.47)>.055)continue;k++;L.push([x,H(x,z)-.6,z,")
r("z=-300+rnd()*450,y=H(x,z);","z=-300+rnd()*450,y=HC(x,z);")
r("L[rnd()<.12?0:1].push([x,y-1.5,z,1.5+rnd()*1.1])}","L[rnd()<.12?0:1].push([x,H(x,z)-1.5,z,1.5+rnd()*1.1]);if(LV(x,z,24))for(const q of L)if(q.length&&q[q.length-1][0]===x)q.pop()}")
r(" if(x>400&&x<830)g=lawnH(x,z,g);"," if(!OLD&&!CR){const X=x-LG[0],Z=z-LG[1],a=X*.97-Z*.243,b=X*.243+Z*.97;if(b>0&&b<300)g=min(g,mix(LG[2]+max(0,-a-46)*.9+max(0,a-30)*.9,400,ss(230,300,b)))}\n if(x>400&&x<830)g=lawnH(x,z,g);")
r("L[kd].push([x,H(x,z)-1,z,s])};","{const X=x-LG[0],Z=z-LG[1],a=X*.97-Z*.243,b=X*.243+Z*.97;if(a>-78&&a<46&&b>-46&&b<14)return;if(LV(x,z,15*s))return}L[kd].push([x,H(x,z)-1,z,s])};")
i=s.index("tower(358,-122,7.5,32,");j=s.index("\n",i)
old=s[i:j]
r(old,"drop(()=>{"+old+"});\n"+r"""// the house by the road, right edge of the lake frame: px of that frame at three times its size, G(px,py) from its foot
{const q0=seed,u=LG[4],w=u*.8,PX=v=>(v-577)*w,PY=v=>LG[2]+(850-v)*u,dn=30;inn(at(LG[0],0,LG[1],LG[3]),()=>{
 const bx=(x0,x1,y0,y1,z,d,c=ST)=>box(PX((x0+x1)/2),PY(y1),z,(x1-x0)*w,PY(y0)-PY(y1),d,c),mer=(x0,x1,y,z)=>{const n=floor((x1-x0)/17);for(let i=0;i<n;i++)box(PX(x0+(i+.5)*(x1-x0)/n),PY(y),z,8*w,10*u,1.3,ST3)},wi=(x,y,z,W,h,l=1)=>window_(PX(x),PY(y),z,0,W*w,h*u,l),
  gab=(xc,z,len,wid,a,e,rg,o={})=>inn(at(PX(xc),PY(e)-22-TOP,z,a),()=>range(0,0,len,wid,0,22,(e-rg)*u,{deep:70,...o}));
 // slim round tower
 cyl(0,LG[2]-dn,4,47*w,44*w,PY(240)-LG[2]+dn,20,ST);cyl(0,PY(262),4,46*w,52*w,22*u,20,ST3);cone(0,PY(240),4,50*w,130*u,20);for(const y of[382,445,503])wi(577,y,4+45.5*w,20,30);
 // square battlemented tower beside it
 bx(438,532,900,430,-2,15);bx(431,537,430,335,-2,17.5,ST);bx(431,537,438,428,-2,18.4,ST3);mer(431,537,335,6.2);mer(431,537,335,-10);for(const x of[467,500])wi(x,362,6.9,13,22);wi(514,478,5.7,11,20);
 // main block to the right, its big roof with the gable to the lake
 bx(600,900,900,322,-9,20);bx(597,903,330,322,-9,21.4,ST3);mer(600,900,322,1);for(const [x,y] of[[665,348],[718,348],[710,460],[790,348],[790,460],[850,400]])wi(x,y,1.3,15,22,.9);gab(780,-26,34,250*w,PI/2,270,160,{});
 // low wing, its gate, a post at the corner, a farther wing
 gab(290,-3,250*w,13,0,690,615,{bay:12});gab(200,-30,400*w,13,0,480,440,{bay:14});
 bx(415,532,900,670,8,17);add('roof',new T.ConeGeometry(1,1,4,1,true).rotateY(PI/4),SL,at(PX(473),PY(652),8).scale(new T.Vector3(88*w,37*u,14)));wi(467,828,16.7,30,58);wi(518,740,16.7,13,20,.4);wi(475,735,16.7,13,20,.4);
 bx(141,161,900,600,4,20*w,ST2);cone(PX(151),PY(600),4,13*w,24*u,8)});seed=q0}""")

# domed tower between Ravenclaw and the belfry: by the lake, greenhouse and near frames; the fat round tower lower and slimmer
r("big(157,0,.5,.5,astro,.53)","big(161,-3.5,.5,.52,astro,.58)")
r("tower(237,107,10.5,41,{roof:'crenel',deep:72,ring:1});","cyl(234,TOP-72,110,9.9,9.4,105,24,ST);cyl(234,TOP+30,110,9.5,10.1,3,24,ST3);merlons(234,TOP+33,110,9.4,11,2.2);")
# stadium at night: floodlights under the arches, lamps on the gallery and along the water; a light under the house
r("[118,-138,3.2,.02]]","[118,-138,3.2,.02],[...SW(70,SE(70)+16),-144,.5],[...SW(136,SE(136)+12),-144,.5],[LG[0]+2,LG[1]+16,LG[2]-142,.25]].map(p=>p.length>4?[p[0],p[1],p[2],p[3]]:p)")
r("// ---- boats\n","""// ---- lamps of the stadium, night only
const stl=new T.Group();{const g=new T.SphereGeometry(.75,8,8),m=new T.MeshBasicMaterial();m.color.setRGB(1.9,1.5,1);const put=(x,y,z)=>{const l=new T.Mesh(g,m);l.position.set(x,y,z);stl.add(l)};for(let i=0;i<9;i++){const u=10+i*14.5,p=SW(u,SE(u));put(p[0],67.5,p[1])}for(let i=0;i<7;i++){const u=-92-i*13,p=SW(u,86);put(p[0],max(H(p[0],p[1]),1)+4,p[1])}S.add(stl)}
// ---- boats
""")
r("ff.visible=k==='night';","ff.visible=k==='night';stl.visible=k==='night'&&!fw;")

# big trees right of the lawn: their tops follow the outline in the lawn frame
r(" for(let i=0;i<900;i++){const x=960+rnd()*400,",""" {const q=seed,T0=[[1900,330],[1990,225],[2080,175],[2150,115],[2250,130],[2330,60],[2420,5],[2580,-20]];for(let i=0;i<70;i++){const p=1900+rnd()*680,d=100+rnd()*70,t=(p-1288)/1288*.7227,x=703-d*(.954+.299*t),z=-84+d*(.299-.954*t),g=H(x,z);if(onLawn(x,z)||onLawn(x+5,z+5)||onLawn(x-5,z+6)||road(x,z)[0]<12)continue;const h=32+d*((539-lerpP(T0,p))/1288*.7227+.111)-g;L[1].push([x,g-1.5,z,clamp(h*(.62+.38*rnd())/14,1,2.6)])}seed=q}
 for(let i=0;i<900;i++){const x=960+rnd()*400,""")
