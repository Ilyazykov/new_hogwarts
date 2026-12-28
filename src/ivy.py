# v64: the tower with the red creeper is the end tower of the long range that runs up to Gryffindor tower: the frames «Плющ», «Гриффиндор» and «Башни» show one building.
# Its place is where the sight lines of both night frames cross the bearings of the belfry and Ravenclaw in the frame with the creeper
import math
IT=(-140,62);IS=1.25;IY=2;IA=-.2286;IW=-.154   # place, scale, lift, turn of the tower with the roofs behind it, turn of the range
def ivm(x,y,z,a=IA):
    c,q=math.cos(a),math.sin(a);dx,dz=(x+60)*IS,(z-111)*IS
    return (IT[0]+dx*c+dz*q,150+IY+(y-150)*IS,IT[1]-dx*q+dz*c)
# the old curved gallery and its tower go, the random numbers run on as before
r("{const c=new T.SplineCurve([[-150,126],","drop(()=>{const c=new T.SplineCurve([[-150,126],")
i=s.index("const c=new T.SplineCurve([[-150,126],");j=s.index("\ninst(()=>tower(-72,38",i);assert s[j-1]=='}';s=s[:j]+");"+s[j:]
i=s.index("()=>{tower(-73,39,11.6,81");j=s.index("cone(-73,TOP+99,39,5.4,24,8)});",i);s=s[:i]+"()=>{});"+s[j+len("cone(-73,TOP+99,39,5.4,24,8)});"):]
# one building
r("{const TX=-60,TZ=111,A0=-1.63,","const IVM=a=>at(%s,TOP+%s,%s,a).scale(new T.Vector3(%s,%s,%s)).multiply(at(60,-TOP,-111));\n{const TX=-60,TZ=111,A0=-1.63,"%(IT[0],IY,IT[1],IS,IS,IS))
r(" // tower\n const L=TOP+38.9,"," const o0=cur;cur=o0.clone().multiply(IVM(%s));\n // tower\n const L=TOP+38.9,"%IA)
r("merlons(TX,top+.5,TZ,R1*1.03,16,1.8);\n // wall\n","""merlons(TX,top+.5,TZ,R1*1.03,16,1.8);
 // its roof with a lantern
 add('roof',new T.CylinderGeometry(3.4,8.4,11,8,1,true),SL,at(TX,top+6.6,TZ));cyl(TX,top+11.6,TZ,3.5,3.4,5.6,8,ST3);for(let i=0;i<8;i++){const a=(i+.5)/8*2*PI;window_(TX+sin(a)*3.45,top+12.3,TZ+cos(a)*3.45,a,1.6,3.7,1)}cone(TX,top+17.2,TZ,4.3,19,8);
""" )
# the range is bent: in both night frames the merlons and arches crowd together to the right and the ledges sink, so from the tower it turns towards the viewer, some 50 degrees up to Gryffindor tower
i=s.index(" inn(at(-48.9,0,123.3,-1.277),()=>{const W=34,f=7;");j=s.index(" // creepers on the tower",i)
s=s[:i]+""" cur=o0.clone().multiply(IVM(%s));
 // the range: two storeys of arches over tall open ones, bent (KB) round to Gryffindor tower; Q(x,f) builds at x along its front
 inn(at(-48.9,0,123.3,-1.277),()=>{const f=7,KB=.0171,X0=-15,X1=49,Q=(x,g)=>{const a=(x-X0)*KB;inn(at(X0+sin(a)/KB,0,f+(1-cos(a))/KB,-a).multiply(at(0,0,-f)),g)},n=22,l=(X1-X0+1)/n,lb=l*1.26;
  for(let i=0;i<n;i++)Q(X0-1+(i+.5)*l,()=>{box(0,TOP+27,0,lb,28.4,14,ST);box(0,TOP-40,0,lb,40,14,ST2);box(0,TOP+12.6,0,lb,.9,14.6,ST3);
   for(const [y,h,d] of[[55,.5,.5],[51,.6,1.1],[47.9,.5,1],[39,.5,1],[30.3,.5,1],[26.6,.6,1]])box(0,TOP+y,0,lb,h,14+d,ST3);
   for(const k of[-1,1]){const g=new T.BoxGeometry(lb,.3,7.9);g.rotateX(k*.78);add('roof',g,SL,at(0,TOP+57.6,k*2.75-.2))}});
  Q(X0-1,()=>{for(const d of[-3.3,3.3])for(const y of[39.6,30.9])window_(-.15,TOP+y,d,-PI/2,2.4,6,.3);const g=new T.Shape([[-5.6,0],[5.2,0],[-.2,5.4]].map(p=>new T.Vector2(...p)));add('stone',new T.ExtrudeGeometry(g,{depth:.6,bevelEnabled:false}).rotateY(PI/2),ST,at(-.2,TOP+55.4,0))});
  {const N=5,b=(X1-X0)/N,q=b*.38,sh=k=>{const w=b*k,s=new T.Shape([[-w/2,0],[w/2,0],[w/2,27.1],[-w/2,27.1]].map(p=>new T.Vector2(...p)));for(const [y,h] of[[.01,11.5],[14,11.4]]){const o=new T.Path();o.moveTo(-q,y);o.lineTo(-q,y+h-q);o.absarc(0,y+h-q,q,PI,0,true);o.lineTo(q,y);o.lineTo(-q,y);s.holes.push(o)}return s},S1=sh(1.02),S2=sh(1.25);
   for(let i=0;i<N;i++)Q(X0+(i+.5)*b,()=>{add('stone',new T.ExtrudeGeometry(S1,{depth:3,bevelEnabled:false,curveSegments:9}),ST,at(0,TOP,4));add('stone',new T.ExtrudeGeometry(S2,{depth:3,bevelEnabled:false,curveSegments:9}),ST,at(0,TOP,-7))});
   for(let i=0;i<=N;i++)Q(X0+i*b,()=>{for(const z of[-7,7])box(0,TOP,z,1.6,27,1.4,ST3)})}
  for(let i=0;i<17;i++)Q(-14+i*3.9,()=>{for(const [z,k] of[[f-.5,1],[.5-f,1.22]]){box(0,TOP+55.4,z,2*k,1.7,1.2,ST3);box(0,TOP+57,z,2.3*k,.3,1.6,ST2)}});
  for(let i=0;i<64;i++)Q(-15.5+i,()=>box(0,TOP+49.8,f+.25,.42,1.3,.7,ST3));
  for(let i=0;i<10;i++){const x=-10.8+i*6.45,g=1-i%%2;for(const y of[39.6,30.9]){Q(x,()=>{aw(0,TOP+y,f,0,g?4.9:4.7,6.8,g?5:0,!g);if(g)box(0,TOP+y+4.3,f+.15,4.9,.18,.2,ST3);box(0,TOP+y+6.9,f+.4,.75,.95,.9,ST3);window_(0,TOP+y,-f-.12,PI,2.8,6,.3)});if(i<9)for(const k of[-.18,.18])Q(x+3.22+k,()=>cyl(0,TOP+y,f+.35,.13,.13,4.4,6,ST3))}}
  // the creeper: thick by the tower, thinning along the ledges
  for(let i=0;i<60000&&leaf.length<13000;i++){const x=-15.5+rnd()*33,y=27.5+rnd()*29.5,e=min(abs(y-48.2),abs(y-39.2),abs(y-30.6)),n=fbm(x*.23+3,y*.23,3)+.26*ss(-5,-15,x)+.17*ss(2.6,0,e)-.12*ss(38,24,y)-.1*ss(4,17,x);const g=((x+10.8)/6.45),j=floor(g+.5);if(j%%2===0&&abs(g-j)<.38&&[39.6,30.9].some(q=>y>q&&y<q+6.2))continue;if(n<.5)continue;Q(x,()=>leaf.push([new T.Vector3(0,TOP+y,f+.25+rnd()*.5).applyMatrix4(cur),rnd()<.8?0:1,%s]))}});cur=o0.clone().multiply(IVM(%s));
"""%(IW,IS,IA)+s[j:]
r("TZ+cos(b)*(R1+.1+rnd()*.4)),rnd()<.85?0:1])","TZ+cos(b)*(R1+.1+rnd()*.4)).applyMatrix4(cur),rnd()<.85?0:1,%s])"%IS)
r("TZ+cos(b)*(q+.1+rnd()*.4)),rnd()<.16?3:2])","TZ+cos(b)*(q+.1+rnd()*.4)).applyMatrix4(cur),rnd()<.16?3:2,%s])"%IS)
r("chimney(-39,TOP+37,42,2)}\n","chimney(-39,TOP+37,42,2);cur=o0}\n")
r("m.position.set(-39+f*3,TOP+44+f*13,88.6-f*7.5-sin(f*7)*.7);m.scale.setScalar(1.3+f*5)","m.position.set(-39+f*3,TOP+44+f*13,88.6-f*7.5-sin(f*7)*.7).applyMatrix4(IVM(%s));m.scale.setScalar((1.3+f*5)*%s)"%(IA,IS))
# the back of the range and the walls of the low houses: windows, battlements
r("box(0,TOP-30,0,len,h+30,wid-1.6,ST);const s=","box(0,TOP-30,0,len,h+30,wid-1.6,ST);for(const y of[4,12,20])if(y<h-9)for(const k of[-1,1])for(let i=0,n=floor(len/6);i<n;i++)window_((i+.5-n/2)*6,TOP+y,k*(wid/2-.72),k>0?0:PI,1.7,4,.4);const s=")
# lamps and the view
r("rg(-72,234,38,16,6,6)","rg(%s,232,%s,11,6,5)"%IT);r("[-128,168,100,9],[-108,168,80,9]","[-146,176,92,9],[-149,176,107,9]")
a=ivm(-100.1,193.3,108.5);b=ivm(-.2,196.55,103.05)
r("wall:[[-100.1,193.3,108.5],[-0.2,196.55,103.05],63.6]","wall:[[%.1f,%.1f,%.1f],[%.1f,%.1f,%.1f],63.6]"%(a+b))
