const n=v=>{const l=Math.hypot(...v);return v.map(a=>a/l)},cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],sub=(a,b)=>a.map((v,i)=>v-b[i]),ad=(a,b,k)=>a.map((v,i)=>v+b[i]*k);
const cam=(P,T,h,W,H)=>{const F=n(sub(T,P)),R=n(cr(F,[0,1,0])),U=cr(R,F),k=Math.tan(h*Math.PI/360)/(W/2);return{P,ray:(x,y)=>n(ad(ad(F,R,(x-W/2)*k),U,(H/2-y)*k)),pr:X=>{const d=sub(X,P),f=dot(d,F);return[Math.round(W/2+dot(d,R)/f/k),Math.round(H/2-dot(d,U)/f/k),Math.round(f)]}}};
const L=cam([586,62,754],[44,52,311],76.2,2576,1194),G=cam([703.1,32,-84],[323.7,76.2,34.9],71.7,2576,1079);
const X2=(a,b,c,d)=>{const p=L.ray(a,b),q=G.ray(c,d),w=sub(L.P,G.P),A=dot(p,q),D=dot(p,w),E=dot(q,w),s=(A*E-D)/(1-A*A),t=(E-A*D)/(1-A*A),x=ad(L.P,p,s),y=ad(G.P,q,t);return[x.map(v=>+v.toFixed(0)),y.map(v=>+v.toFixed(0)),'gap',Math.hypot(...sub(x,y)).toFixed(1),'dist',s.toFixed(0),t.toFixed(0)]};
// lake px of the slim spire; and the lake's other spires on the right end of the castle
const z=(x,y)=>[(x+8272)/3.5217,(y+1230)/3.5217];
for(const [nm,l] of [['edge spire',z(563,100)],['sp2240',[2240,262]],['sp2176',[2176,280]],['belfry',[2103,140]],['sp2005',[2005,185]]])for(const [g,q] of [['cone1930',[1930,30]],['tower2172',[2172,5]],['bel1755',[1755,5]]])console.log(nm,g,JSON.stringify(X2(...l,...q)));
console.log('mine in lawn px',G.pr([362.5,149,-131]),G.pr([351.7,54,-116]),G.pr([380,142,-152]),G.pr([332,88,-92]));
console.log('---');
for(const s of [600,700,750,800,850,900,950,1000,1050,1100,1150,1200,1300]){const at=q=>ad(L.P,L.ray(...z(...q)),s);const a=at([563,100]),b=at([415,850]),c=at([170,615]),d=at([780,160]);console.log(s,'tip',a.map(Math.round).join(),'foot',b.map(Math.round).join(),'| lawn tip',G.pr(a).join(),'foot',G.pr(b).join(),'wing',G.pr(c).join(),'roof',G.pr(d).join())}
console.log('=== broom px of 1700x791');
const Bc=[[1273.8,454.3,-283],[915,360,-133.2]],F=n(sub(Bc[1],Bc[0])),R0=n(cr(F,[0,1,0])),U0=cr(R0,F),kk=Math.tan(40.6*Math.PI/360)/850;
for(const sg of [1,-1]){const c=Math.cos(.03),q=Math.sin(.03)*sg,R=ad(R0.map(v=>v*c),U0,q),U=ad(U0.map(v=>v*c),R0,-q);const pr=X=>{const d=sub(X,Bc[0]),f=dot(d,F);return[Math.round(850+dot(d,R)/f/kk),Math.round(395-dot(d,U)/f/kk)]};
console.log('roll',sg,'pavilion',pr([334,75,51]),'belfry-ish tower 246,-79',pr([246,168,-79]),'mine',pr([358,172,-122]));
for(let s=800;s<=1100;s+=25)console.log(s,ad(L.P,L.ray(...z(563,100)),s).map(Math.round).join(),pr(ad(L.P,L.ray(...z(563,100)),s)).join(),'foot',pr(ad(L.P,L.ray(...z(415,850)),s)).join())}
console.log('+++');
const mk=(P,T,h,roll,W,H)=>{const F=n(sub(T,P)),R0=n(cr(F,[0,1,0])),U0=cr(R0,F),k=Math.tan(h*Math.PI/360)/(W/2);return X=>[1,-1].map(g=>{const c=Math.cos(roll),q=Math.sin(roll)*g,R=ad(R0.map(v=>v*c),U0,q),U=ad(U0.map(v=>v*c),R0,-q),d=sub(X,P),f=dot(d,F);return f<0?'behind':[Math.round(W/2+dot(d,R)/f/k),Math.round(H/2-dot(d,U)/f/k)].join()}).join(' | ')};
const Hi=mk([979.7,374.6,-144.9],[666.7,125.5,-148.4],57.3,.334,1700,799),No=mk([29.4,213.3,-619.5],[-44,100.5,-242.8],94.9,0,1700,786),Br=mk(...Bc,40.6,.03,1700,791);
console.log('lawn far corner check hi',Hi([482,25,-49]));
for(const s of [1050,1075,1100,1150,1200,1250,1300]){const a=ad(L.P,L.ray(...z(563,100)),s),b=ad(L.P,L.ray(...z(170,800)),s),c=ad(L.P,L.ray(...z(577,800)),s);console.log(s,c.map(Math.round).join(),'high tip',Hi(a),'foot',Hi(c),'north',No(a),No(b),'broom',Br(a),'wing',Br(b))}
{const s=1090,o=ad(L.P,L.ray(...z(577,850)),s),k=Math.tan(76.2*Math.PI/360)/1288,F=n(sub([44,52,311],L.P)),D=dot(sub(o,L.P),F);console.log('SITE',JSON.stringify(o.map(v=>+v.toFixed(1))),(D*k/3.5217).toFixed(4))}
console.log('LK');for(const [m,X] of Object.entries({ast:[121,300,-3],rt:[237,199,107],rtR:[246,199,97]}))console.log(m,L.pr(X),G.pr(X))
