# v63: the western towers by the frames «Башни» and «Гриффиндор», the garden of beasts under Gryffindor tower, the western wall (two fan plans agree on it),
# a view of the whole grounds from above, points where the frames were taken from, the frame laid over the scene
# ---- western towers. SQT: square tower in stages with corner shafts and a steep pyramid roof
r("const RG=(x,z,dx,dz,len,wid,h,rh,o)=>range(x,z,len,wid,atan2(-dz,dx),h,rh,o);","""const RG=(x,z,dx,dz,len,wid,h,rh,o)=>range(x,z,len,wid,atan2(-dz,dx),h,rh,o);
const SQT=(x,z,w,h,rh,o={})=>inn(at(x,0,z,o.a||0),()=>{const b=TOP-(o.deep||70),t=TOP+h,c=o.c||ST2,e4=f=>{for(let e=0;e<4;e++)f(e*PI/2)};box(0,b,0,w,t-b,w,c);
 if(o.base){const W=o.base[0],H1=TOP+o.base[1];box(0,b,0,W,H1-b,W,c);box(0,H1,0,W+1.2,1.2,W+1.2,ST3);e4(a=>{for(let i=0;i<4;i++)box(sin(a)*W/2+cos(a)*(i-1.5)*W/4,H1+1,cos(a)*W/2-sin(a)*(i-1.5)*W/4,W*.13,1.8,1,ST3,a);for(const d of[-.24,.24])window_(sin(a)*(W/2+.2)+cos(a)*d*W,H1-14,cos(a)*(W/2+.2)-sin(a)*d*W,a,1.7,6,.25)});
  cyl(-W*.36,b,W*.36,2.7,2.7,H1-b+5,10,c);dome(-W*.36,H1+5,W*.36,2.9,10,.9,0)}
 for(const i of[-1,1])for(const j of[-1,1])box(i*w/2,b,j*w/2,w*.13,t-b+1.5,w*.13,ST3);
 const y0=TOP+(o.base?o.base[1]+2:12),n=o.tiers||2,s=(t-3-y0)/n;for(let k=0;k<n;k++){box(0,y0+k*s-1,0,w+.9,.9,w+.9,ST3);e4(a=>{for(const d of o.tiers?[-.27,0,.27]:[0])window_(sin(a)*(w/2+.15)+cos(a)*d*w,y0+k*s+s*.2,cos(a)*(w/2+.15)-sin(a)*d*w,a,w*.13,s*.55,.3)})}
 box(0,t-2,0,w+1.4,2,w+1.4,ST3);e4(a=>{for(let i=0;i<5;i++)box(sin(a)*(w/2+.3)+cos(a)*(i-2)*w/5,t,cos(a)*(w/2+.3)-sin(a)*(i-2)*w/5,w*.1,1.5,.8,ST3,a)});
 const R=w*.707;add('roof',new T.CylinderGeometry(R*.72,R*.98,rh*.2,4,1,true).rotateY(PI/4),SL,at(0,t+rh*.1,0));add('roof',new T.ConeGeometry(R*.72,rh*.8,4,1,true).rotateY(PI/4),SL,at(0,t+rh*.6,0));cyl(0,t+rh*.97,0,.35,.1,4,5,0x8d7a4a);
 if(o.lit)e4(a=>{const q=w*.33;box(sin(a)*q,t+rh*.06,cos(a)*q,w*.2,rh*.14,w*.16,ST3,a);window_(sin(a)*(q+w*.09),t+rh*.07,cos(a)*(q+w*.09),a,w*.13,rh*.11,1);add('roof',new T.ConeGeometry(w*.17,rh*.1,4,1,true).rotateY(PI/4),SL,at(sin(a)*q,t+rh*.25,cos(a)*q,a))})}),
 // builds the new instead of the old, the random numbers go on as after the old
 inst=(o,n)=>{let q;drop(()=>{o();q=seed});n();seed=q};""")
r("tower(-72,38,14.7,81,{roof:'cone',rh:41,deep:60,ring:1});","inst(()=>tower(-72,38,14.7,81,{roof:'cone',rh:41,deep:60,ring:1}),()=>{tower(-73,39,11.6,81,{n:8,roof:'crenel',deep:60,ring:1,step:24});add('roof',new T.CylinderGeometry(4.2,12.8,14,8,1,true),SL,at(-73,TOP+90,39));cyl(-73,TOP+92,39,4.4,4.2,7,8,ST3);for(let i=0;i<8;i++){const a=(i+.5)/8*2*PI;window_(-73+sin(a)*4.3,TOP+93,39+cos(a)*4.3,a,2,4.6,1)}cone(-73,TOP+99,39,5.4,24,8)});")
r("tower(-139,48,14.8,36,{n:8,roof:'cone',rh:52,deep:50});","inst(()=>tower(-139,48,14.8,36,{n:8,roof:'cone',rh:52,deep:50}),()=>SQT(-139,48,25,36,54,{a:.3,deep:50}));")
r("RG(-262,60,1,.3,34,20,8,9,{deep:40});","drop(()=>RG(-262,60,1,.3,34,20,8,9,{deep:40}));cyl(-238,TOP+30,79,1.9,1.9,.8,10,ST3);cone(-238,TOP+30.5,79,1.9,7,8);")
i=s.index("tower(-304,26,18.5,58,");j=s.index(";",i)+1;k=s.index("cyl(-323,TOP-60,83");l=s.index("inn(new T.Matrix4().makeTranslation(6.4,262,-237.5)",k)
assert k==j
s=s[:i]+"inst(()=>{"+s[i:l]+"},()=>{tower(-304,26,11.5,70,{n:8,roof:'crown',ring:1,deep:90,butt:1});SQT(-323,83,15,76,22,{a:.32,base:[23,44],tiers:3,lit:1,deep:110})});"+s[l:]
# ---- the western wall with turrets, along the edge of the plateau
r("// ---- Astronomy tower, 60 north of the scheme","""{const q=seed;wall([[-333,2],[-331,-60],[-329,-128],[-296,-166],[-262,-207],[-152,-217],[-92,-214]],9,5);for(const [x,z,w,h,o] of[[-331,-60,8,16,{roof:'crenel'}],[-329,-130,9.5,20,{n:8,roof:'cone',rh:18}],[-262,-207,8,17,{roof:'crenel'}],[-152,-217,7,15,{roof:'crenel'}]])tower(x,z,w,h,{deep:50,ring:1,...o});seed=q}
// ---- Astronomy tower, 60 north of the scheme""")
# ---- the garden of beasts: below Gryffindor tower, along the outer wall; the camera looks at the tower with the lake on the left
GC=(-77.6,236.8);GF=(-.8484,-.5293)
r("makeRotationY(-PI/2).scale(new T.Vector3(K,K,K)).setPosition(45,TOP,80)","makeRotationY(Math.atan2(.8484,.5293)).scale(new T.Vector3(K,K,K)).setPosition(%s,TOP,%s)"%GC)
r("topi:[[45,157.4,80],[145,129.5,80],45]","topi:[[%s,157.4,%s],[%.2f,129.5,%.2f],45]"%(*GC,GC[0]+100*GF[0],GC[1]+100*GF[1]))
r("const q=g[floor(rnd()*3)];if(x<-60","const q=g[floor(rnd()*3)],u=(x+77.6)*-.8484+(z-236.8)*-.5293,v=(x+77.6)*.5293-(z-236.8)*.8484;if(u>-8&&u<46&&v>-15&&v<20)return;if(x<-60")
r("['Двор для снежков',-70,236,28]","['Зимний сад',-95,226,28]")
# ---- everything from above
r("map:[[95.3,1531,51.4],[92.0,170,47.0],34]","map:[[95.3,1531,51.4],[92.0,170,47.0],34],top:[[45,2150,95],[45,100,94],44]")
r("map:'day'}","map:'day',top:'day'}")
r('<button data-v="map">По карте</button>','<button data-v="map">По карте</button><button data-v="top">Весь план</button>')
r("(['map',","(['map','top',")
r("if(!b){shot.hidden=true;return}","if(!b||k==='top'){shot.hidden=true;i.removeAttribute('src');ovl(0);return}")
r("i.src=`frames/${k}.jpg`","i.src=ov.src=`frames/${k}.jpg`;$('mixSet').hidden=false")
# ---- the frame over the scene
r('<div id="tags"></div>','<img id="ov" alt="" hidden><div id="tags"></div>')
r('<div class="set"><button id="spin"','<label class="set" id="mixSet" hidden>Кадр<input id="mix" type="range" min="0" max="1" step="any" value="0" aria-label="Наложить кадр на сцену"></label>\n<div class="set"><button id="spin"')
r("#msg{position:fixed","#ov{position:fixed;left:0;top:50%;width:100%;transform:translateY(-50%);pointer-events:none}#ov[hidden],#mixSet[hidden]{display:none!important}\n#tags .pt{position:fixed;left:0;top:0;min-height:28px;padding:0 9px;border:1px solid var(--gold);border-radius:14px;background:#10151cd9;color:#fff;font:500 14px/26px \"Alegreya Sans\",sans-serif;white-space:nowrap}#tags .pt[hidden]{display:none}#tags .pt:hover{background:var(--gold);color:#1c1509}\n#msg{position:fixed")
r("#zoomSet{align-items","#zoomSet,#mixSet{align-items")
r("#zoom{width:130px;accent-color","#mix{width:100px}#zoom,#mix{accent-color")
r("#mm{min-width","#zoom{width:130px}#mm{min-width")
r("const frame=k=>","const ov=$('ov'),ovl=v=>{$('mix').value=v;ov.style.opacity=v;ov.hidden=!(v>0);if(!v&&view==='top')$('mixSet').hidden=true};$('mix').oninput=e=>ovl(+e.target.value);\nconst frame=k=>")
r("ctl.addEventListener('start',()=>{","ctl.addEventListener('start',()=>{ovl(0);")
# ---- points: where each frame was taken from; a press flies there
r("let labs=false;","""let pts=false;const pick=k=>document.querySelector(`[data-v="${k}"]`).click(),PTS=[...document.querySelectorAll('[data-v]')].filter(b=>!['map','top'].includes(b.dataset.v)).map(e=>{const b=document.createElement('button');b.className='pt';b.textContent=e.textContent;b.hidden=true;b.onclick=()=>pick(e.dataset.v);$('tags').append(b);return{b,k:e.dataset.v,p:new T.Vector3(...VIEWS[e.dataset.v][0])}}),
 points=v=>{pts=v;$('pts').setAttribute('aria-pressed',v);PTS.forEach(l=>l.b.hidden=!v)};$('pts').onclick=()=>points(!pts);
let labs=false;""")
r('<button id="lab" aria-pressed="false">Названия</button>','<button id="lab" aria-pressed="false">Названия</button><button id="pts" aria-pressed="false">Точки съёмки</button>')
r("if(labs){const put=[];LAB.map(","if(labs||pts){const put=[];[...(pts?PTS.filter(l=>l.k!==view||!!fly):[]),...(labs?LAB:[])].map(")
r("setMode(VMODE[k]);go(k);frame(k)}}","setMode(VMODE[k]);go(k);frame(k);if(k==='top')points(true);else if(pts)points(false)}}")
r(" ctl.update(dt);roll+="," {const n=view==='gate'?.4:max(2,(cam.position.y-700)*.5);if(abs(n-cam.near)>n*.05){cam.near=n;cam.updateProjectionMatrix()}}ctl.update(dt);roll+=")
r("eye=(x,z,k)=>x>34&&x<84&&z>64&&z<96?3:","eye=(x,z,k)=>hypot(x+85,z-232)<32?3:")
r("post(x,H(x,z),z)}","(hypot(x+93,z-227)<20?drop:f=>f())(()=>post(x,H(x,z),z))}")
r("map:'plan',","map:'plan',top:'plan',")
r("RG(-268,96,.2,1,34,18,9,9,{deep:40});","drop(()=>RG(-268,96,.2,1,34,18,9,9,{deep:40}));")
r("gnd:0x3a2a1c,hi:3,fog:0x2a2725","gnd:0x3a2a1c,hi:2.1,dark:[.012,.012,.013],fog:0x2a2725")
r("frame(hv);\nconst calm","frame(hv);if(hv==='top')points(true);\nconst calm")
# ---- fewer houses in the middle: no frame shows the small ones between the long ranges, nor those that stood inside one another; the random numbers go on as before
r("function range(cx,cz,len,wid,ang,h,rh,o={}){","const GONE=new Set(['88,-212','26,-190','-14,-196','2,-120','-88,-122','-92,-190','20,-68','48,-88','128,-234','186,-172','-60,-30','-92,-12','-99,-170','-60,-150']);\nfunction range(cx,cz,...a){if(GONE.has(cx+','+cz))drop(()=>range1(cx,cz,...a));else range1(cx,cz,...a)}\nfunction range1(cx,cz,len,wid,ang,h,rh,o={}){")
# ruins belong to the slope: the pieces that fell inside the walls are left out
r("ruin2=(p,y,h,w)=>o(p.map(nmap),y,h*.8,w)","ruin2=(p,y,h,w)=>{const P=p.map(nmap);for(let i=1;i<P.length;i++)if(sd(...P[i-1])>-6&&sd(...P[i])>-6)o([P[i-1],P[i]],y,h*.8,w)}")
