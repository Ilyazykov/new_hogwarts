// for a camera held at (x,z): best yaw, pitch, lens, height; buildings and the tower are where they stand now
const n=v=>{const l=Math.hypot(...v);return v.map(a=>a/l)},cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
export const pr=(q,X)=>{const [x,y,z,a,b,h,r]=q,F=[Math.sin(a)*Math.cos(b),Math.sin(b),Math.cos(a)*Math.cos(b)],R0=n(cr(F,[0,1,0])),U0=cr(R0,F),c=Math.cos(r),s=Math.sin(r),R=R0.map((v,i)=>v*c+U0[i]*s),U=U0.map((v,i)=>v*c-R0[i]*s),k=500/Math.tan(h/2),d=[X[0]-x,X[1]-y,X[2]-z],f=Math.max(dot(d,F),1);return[500+k*dot(d,R)/f,-k*dot(d,U)/f]};
const P={HSw:[128,240,262],HSe:[150,240,262],FL:[139,244,217],K1:[111,258,158],K2:[149,258,160],K3:[147,257,121],HT:[142,313,81],RV:[141,367,6],BL:[217,275,-66],GR:[-170,320,155],AS:[62,306,-192],CAVE:[291,6,466],STT:[-425,59,346],BR:[-240,40,-374],FT:[62,170,-364]};
const M={lake:[231.8,{GR:[492,45],HSw:[588,38],HSe:[605,34],FL:[621,38],K1:[641,45],K2:[661,39],HT:[695,2],RV:[728,null],AS:[779,70],BL:[816,50],CAVE:[549,315],STT:[321,217]}],
boat:[236,{GR:[480,108],HSw:[568,45],HSe:[589,30],FL:[617,45],K1:[651,62],K2:[676,48],K3:[707,62],HT:[728,13],RV:[776,null],AS:[849,102],BL:[901,64]}],
green:[284,{HSe:[216,38],FL:[282,65],K1:[353,86],K2:[371,66],K3:[424,85],HT:[466,27],RV:[542,null],AS:[617,140],BL:[687,90]}],
north:[231,{BL:[208,29],RV:[314,null],AS:[551,4]}]};
export const fit=(k,x,z,Y,h0,yaw,free=0)=>{const [cy,m]=M[k];let q=[x,Y[0],z,yaw,-.05,h0,0];const st=[free,Y[1],free,.05,.05,.1,.02],cost=q=>{let s=0;for(const p in m){const v=pr(q,P[p]),t=m[p];s+=Math.min((v[0]-t[0])**2,2500);if(t[1]!==null)s+=Math.min((v[1]+cy-t[1])**2,2500)*.6}return s+((q[1]-Y[0])/Y[1])**2*4+(q[6]/.02)**2*3};let c=cost(q);for(let i=0;i<14000;i++){const g=Math.exp(-i/2200)*3,r=q.map((v,j)=>v+st[j]*g*(Math.random()+Math.random()-1));if(r[5]<.25||r[5]>1.9)continue;const d=cost(r);if(d<c){c=d;q=r}}return[q,c]};
const show=(k,[q,c])=>{const m=M[k][1];console.log(k,q.slice(0,3).map(Math.round).join(),'hfov',(q[5]*57.3).toFixed(0),'roll',q[6].toFixed(3),'cost',c.toFixed(0),'|',Object.keys(k==='north'?{...m,GR:[524,0],BR:[770,312],FT:[303,226]}:m).map(p=>{const v=pr(q,P[p]),t=(k==='north'?{...m,GR:[524,28],BR:[770,312],FT:[303,226]}:m)[p];return p+' '+(v[0]-t[0]).toFixed(0)+(t[1]===null?'':'/'+(v[1]+M[k][0]-t[1]).toFixed(0))}).join('  '))};
if(process.argv[2]==='scan'){
for(const [x,z] of [[519,684],[586,754],[620,800],[660,850],[720,920]])show('lake',fit('lake',x,z,[62,8],1.3,Math.atan2(-542,-443)));
for(const [x,z] of [[505,560],[540,600],[580,640],[640,700]])show('boat',fit('boat',x,z,[6,2],1.25,Math.atan2(-583,-365)));
for(const [x,z] of [[508,300],[505,340],[505,370],[502,400]])show('green',fit('green',x,z,[52,4],1.25,Math.atan2(-345,-230)));
for(const [x,z] of [[244,-438],[250,-520],[255,-600],[262,-700],[200,-520],[170,-560],[140,-600]])show('north',fit('north',x,z,[232,25],1.2,Math.atan2(62-x,-100-z)));}
