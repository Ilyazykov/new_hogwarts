import json,math,subprocess
L=dict(json.loads([l for l in open('fin.txt') if l.startswith('[[')][0]))
open('g1.mjs','w').write("import {fit} from './fam.mjs';const [q,c]=fit('green',505,368,[50,1.5],1.25,Math.atan2(-345,-230));console.log(JSON.stringify(q))")
if not __import__('os').path.exists('g1.json'):open('g1.json','w').write(subprocess.run(['node','g1.mjs'],capture_output=True,text=True).stdout)
L['green']=json.load(open('g1.json'))
def cam(k,dist):
    x,y,z,a,b,h,ro=L[k];F=(math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b))
    return "%s:[[%.1f,%.1f,%.1f],[%.1f,%.1f,%.1f],%.1f%s]"%(k,x,y,z,x+F[0]*dist,y+F[1]*dist,z+F[2]*dist,math.degrees(h),",%.3f"%ro if abs(ro)>.001 else "")
import re
for k,d in [('green',420),('near',700),('broom',400)]:
    m=re.search(r'\b'+k+r':\[\[[-\d.,]+\],\[[-\d.,]+\],[-\d.,]+\]',s);assert m,k;print(m.group(0),'->',cam(k,d));s=s.replace(m.group(0),cam(k,d))
# one Astronomy tower, where all the frames meet
r("big(-98,-143,-.12,1.28,astro,.725);big(161,-3.5,.5,.52,astro,.58)","drop(()=>{big(-98,-143,-.12,1.28,astro,.725);big(157,0,.5,.5,astro,.53)});{const q=seed;big(62,-132,-.12,.94,astro,.86);seed=q}")
r("['Астрономическая башня',-98,-205,150]","['Астрономическая башня',62,-192,166]")
# greenhouse garden moves with its camera
g=L['green'];old=math.atan2(162.3-508,63.1-248.5);turn=1.0784+(g[3]-old);h=g[5]
ca,sa=math.sin(turn),math.cos(turn)
lvl=g[1]-5
r("GDN=[508,248.5,33,1.0784],KG=[2.8,2.29]","GDN=[%.1f,%.1f,%.1f,%.4f],KG=[2.8,%.2f]"%(g[0],g[2],lvl,turn,2.29*math.tan(math.radians(40.75))/math.tan(h/2)))
r("GF=(x,z)=>((GDN[0]-x)*.8812+(GDN[1]-z)*.4727)/KG[1],GR=(x,z)=>((x-GDN[0])*.4727-(z-GDN[1])*.8812)/KG[0]","GF=(x,z)=>((GDN[0]-x)*%.4f+(GDN[1]-z)*%.4f)/KG[1],GR=(x,z)=>((x-GDN[0])*%.4f-(z-GDN[1])*%.4f)/KG[0]"%(ca,sa,sa,ca))
r("else if(x>290&&x<570&&z>90&&z<430)","else if(x>240&&x<600&&z>90&&z<520)")
print('garden',g[0],g[2],lvl,turn,2.29*math.tan(math.radians(40.75))/math.tan(h/2))

r("mix(g,GDN[2],ss(-17,-8,f)","mix(g,GDN[2],ss(-9,-4,f)")
# no boulders on the garden or in front of its camera (scale 0 keeps the random sequence)
r("L.push([x,max(H(x,z),-3)+rnd()*2,z,2.5+pow(rnd(),2)*8])","const by=max(H(x,z),-3)+rnd()*2,bs=2.5+pow(rnd(),2)*8;L.push([x,by,z,(inGdn(x,z,12)||hypot(x-GDN[0],z-GDN[1])<60)&&by>26?0:bs])")
r("if(sl<.7)continue;L.push([x,H(x,z)-1.5,z,3+pow(rnd(),2)*8])","if(sl<.7)continue;const bs=3+pow(rnd(),2)*8;L.push([x,H(x,z)-1.5,z,inGdn(x,z,12)||hypot(x-GDN[0],z-GDN[1])<60?0:bs])")

# woods on the outer slope of the garden, below its camera, as in the boat and lake frames
k=" {const q=seed;for(let i=0;i<2000;i++){const f=60+rnd()*190"
r(k," {const q=seed;for(let i=0;i<5200;i++){const x=400+rnd()*260,z=250+rnd()*230,y=H(x,z),e=.75+rnd()*.7;if(y<3||y>GDN[2]-7||GF(x,z)>-3&&inGdn(x,z,2)||(abs(cvu(x,z))<30&&cvv(x,z)>-70)||y+13*e>GDN[2]+4&&hypot(x-GDN[0],z-GDN[1])<70||L[0].concat(L[1]).some(t=>hypot(t[0]-x,t[2]-z)<4.6))continue;L[rnd()<.2?0:1].push([x,y-1,z,e])}seed=q}\n"+k)
