window.clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
window.P=(t,a,b)=>clamp((t-a)/(b-a));
window.E=x=>1-Math.pow(1-x,3);
window.EIO=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
// visible between a and b with blur in/out
window.scene=(el,t,a,b,fi=.7,fo=.5)=>{
  if(t<a||t>=b){el.style.opacity=0;return;}
  const k=Math.min(E(P(t,a,a+fi)),1-E(P(t,b-fo,b)));
  el.style.opacity=k;
  el.style.filter=k<.999?`blur(${(1-k)*14}px)`:'none';
};
// rise in from a
window.pop=(el,t,a,d=.45,dist=40)=>{
  const k=t<a?0:E(P(t,a,a+d));
  el.style.opacity=k;
  el.style.transform=`translateY(${(1-k)*dist}px) scale(${.97+.03*k})`;
};
window.path=(t,kf)=>{
  if(t<=kf[0][0])return [kf[0][1],kf[0][2]];
  for(let i=0;i<kf.length-1;i++){
    const [t0,x0,y0]=kf[i],[t1,x1,y1]=kf[i+1];
    if(t<=t1){const k=EIO(P(t,t0,t1));return [x0+(x1-x0)*k,y0+(y1-y0)*k];}
  }
  const l=kf[kf.length-1];return [l[1],l[2]];
};
window.placeCursor=(el,t,kf,a,b)=>{
  if(t<a||t>b){el.style.opacity=0;return;}
  const [x,y]=path(t,kf);
  el.style.opacity=1;el.style.left=x+'px';el.style.top=y+'px';
};
window.ring=(el,t,a,x,y,d=.6)=>{
  const k=P(t,a,a+d);
  el.style.left=x+'px';el.style.top=y+'px';
  el.style.opacity=(k<=0||k>=1)?0:1-k;
  el.style.transform=`translate(-50%,-50%) scale(${.3+k*2.2})`;
};
window.drift=(t,T=24)=>{document.querySelectorAll('.blob').forEach((b,i)=>{
  const w=2*Math.PI/T;
  const x=Math.sin(t*w+i*2.1)*140,y=Math.cos(t*w*2+i*1.3)*160;
  b.style.transform=`translate(${x}px,${y}px)`;});};
window.splitWords=(el)=>{const w=el.textContent.trim().split(/\s+/);el.innerHTML=w.map(x=>`<span class="w" style="display:inline-block;opacity:0;white-space:pre">${x} </span>`).join('');return [...el.querySelectorAll('.w')];};
window.wordIn=(w,t,a,d=.5)=>{const k=t<a?0:E(P(t,a,a+d));w.style.opacity=k;w.style.filter=k<.999?`blur(${(1-k)*14}px)`:'none';w.style.transform=`translateY(${(1-k)*44}px)`;};
window.laptop=(el,t,a=2.3)=>{const k=E(P(t,a,a+2.1));
  const sway=t>4.4?Math.sin((t-4.4)*.7)*4:0;
  el.style.opacity=E(P(t,a-.1,a+.6));
  el.style.transform=`perspective(1800px) rotateX(${6+(1-k)*30}deg) rotateY(${sway}deg) translateY(${(1-k)*380}px) scale(${.9+.1*k})`;};
window.EB=x=>{const c=1.70158*1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);};
window.slide=(el,t,a,d=.6,dir='l',dist=180)=>{const k=E(P(t,a,a+d)),s=1-k;let x=0,y=0;
  if(dir==='l')x=-dist*s; if(dir==='r')x=dist*s; if(dir==='u')y=-dist*s; if(dir==='d')y=dist*s;
  el.style.opacity=k; el.style.transform=`translate(${x}px,${y}px)`; el.style.filter=s>.01?`blur(${s*10}px)`:'none';};
window.slideOut=(el,t,b,d=.5,dir='l',dist=180)=>{const k=E(P(t,b,b+d));let x=0,y=0;
  if(dir==='l')x=-dist*k; if(dir==='r')x=dist*k; if(dir==='u')y=-dist*k; if(dir==='d')y=dist*k;
  el.style.opacity=1-k; el.style.transform=`translate(${x}px,${y}px)`; el.style.filter=k>.01?`blur(${k*8}px)`:'none';};
window.life=(el,t,a,b,dir='l',dist=180,d=.6,od=.5)=>{
  if(t<a){el.style.opacity=0;el.style.visibility='hidden';return;}
  el.style.visibility='visible';
  if(t<a+d){slide(el,t,a,d,dir,dist);return;}
  if(t<b){el.style.opacity=1;el.style.transform='none';el.style.filter='none';return;}
  slideOut(el,t,b,od,dir,dist); if(t>=b+od) el.style.visibility='hidden';};
window.bounce=(el,t,a,d=.55)=>{const p=P(t,a,a+d);el.style.opacity=t<a?0:Math.min(1,p*3);el.style.transform=`scale(${t<a?0:Math.max(0,EB(p))})`;};
window.wipeIn=(el,t,a,d=.7)=>{const k=E(P(t,a,a+d));el.style.clipPath=`inset(0 ${(1-k)*100}% 0 0)`;};
window.wipeOut=(el,t,a,d=.7)=>{const k=E(P(t,a,a+d));el.style.clipPath=`inset(0 0 0 ${k*100}%)`;};
window.draw=(el,t,a,d=.6)=>{el.style.transform=`scaleX(${E(P(t,a,a+d))})`;};
window.caption=(el,t,S,texts)=>{let k=-1;for(let i=0;i<S.length;i++) if(t>=S[i]) k=i;
  if(k<0){el.style.opacity=0;return;}
  if(el.dataset.k!=String(k)){el.dataset.k=String(k);el.textContent=texts[k];}
  const nx=S[k+1]!==undefined?S[k+1]:1e9;
  const a=E(P(t,S[k],S[k]+.4)), o=1-E(P(t,nx-.25,nx-.05));
  el.style.opacity=Math.min(a,o); el.style.transform=`translateY(${(1-a)*24}px)`;};
