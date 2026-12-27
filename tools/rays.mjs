import {pr} from '../src/fam.mjs';
const vq=(p,t,h,r)=>{const d=t.map((v,i)=>v-p[i]);return[...p,Math.atan2(d[0],d[2]),Math.atan2(d[1],Math.hypot(d[0],d[2])),h/57.29578,r]};
export const N=vq([29.4,213.3,-619.5],[-44,100.5,-242.8],94.9,-.005),B=vq([1215,479.7,-269],[860.9,373.1,-116.4],42.5,.025),HI=vq([979.7,374.6,-144.9],[666.7,125.5,-148.4],57.3,.334);
const n=v=>{const l=Math.hypot(...v);return v.map(a=>a/l)},cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
export const bk=(q,px,py,Y,cy=231)=>{const [x,y,z,a,b,h,r]=q,F=[Math.sin(a)*Math.cos(b),Math.sin(b),Math.cos(a)*Math.cos(b)],R0=n(cr(F,[0,1,0])),U0=cr(R0,F),c=Math.cos(r),s=Math.sin(r),R=R0.map((v,i)=>v*c+U0[i]*s),U=U0.map((v,i)=>v*c-R0[i]*s),k=Math.tan(h/2)/500,d=F.map((v,i)=>v+R[i]*(px-500)*k+U[i]*(cy-py)*k),t=(Y-y)/d[1];return[x+d[0]*t,Y,z+d[2]*t].map(v=>+v.toFixed(0))};
export const P=(q,X,c=231)=>{const v=pr(q,X);return[v[0],v[1]+c].map(Math.round)};
if(process.argv[1].endsWith('/rays.mjs')){for(const [x,y] of[[158,207],[150,225],[158,245],[168,262],[162,282],[140,298],[100,315],[50,327],[5,337]]){console.log(x,y,[150,140,130,120,110,100,90,80,70].map(Y=>{const w=bk(N,x,y,Y);return w[0]+','+w[2]+' b'+P(B,w,232).join('/')}).join(' | '))}
console.log('PATH now',[[238,149,-150],[250,126,-200],[218,104,-244],[204,91,-285],[222,78,-328],[292,54,-385],[410,26,-450],[560,14,-520]].map(p=>P(N,p).join('/')+' b'+P(B,p,232).join('/')+' h'+P(HI,p,235).join('/')).join('  '));
console.log('towers',[[213,150,-123],[231,150,-181],[194,150,-238],[212,150,-181]].map(p=>P(N,p).join('/')).join(' '))}
