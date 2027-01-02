// Characters and props, built from simple shapes. Everything is a pure function of the pose, so frames can render in any order.
import * as T from './assets/three.module.js';
import {RoundedBoxGeometry} from './assets/jsm/RoundedBoxGeometry.js';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
const cache={};
export const M=(c,r=.75,o={})=>{const k=c+'|'+r+JSON.stringify(o);return cache[k]??=new T.MeshStandardMaterial({color:c,roughness:r,...o})};
const G={t:new T.CylinderGeometry(.8,1,1,20),s:new T.SphereGeometry(1,28,20),s2:new T.SphereGeometry(1,14,10),c:new T.CylinderGeometry(1,1,1,20),hemi:new T.SphereGeometry(1,24,12,0,6.2832,0,1.5708)};
export function add(p,g,m,x=0,y=0,z=0,sx=1,sy=sx,sz=sx,sh=true){const e=new T.Mesh(g,m);e.position.set(x,y,z);e.scale.set(sx,sy,sz);e.castShadow=sh;e.receiveShadow=true;p.add(e);return e}
export const ball=(p,m,x,y,z,sx,sy,sz)=>add(p,G.s,m,x,y,z,sx,sy??sx,sz??sx);
export const mini=(p,m,x,y,z,sx,sy,sz)=>add(p,G.s2,m,x,y,z,sx,sy??sx,sz??sx);
export const cyl=(p,m,x,y,z,r,h)=>add(p,G.c,m,x,y,z,r,h,r);
export const box=(p,m,x,y,z,w,h,d,r=.02)=>add(p,new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2,h/2,d/2)*.99),m,x,y,z);
export const grp=(p,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
const UP=V(0,1,0),d=V(0,0,0);
function bar(m,a,b,r){d.subVectors(b,a);const l=d.length();m.position.addVectors(a,b).multiplyScalar(.5);m.scale.set(r,l,r);m.quaternion.setFromUnitVectors(UP,d.normalize())}
export function canvas(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
function hand(p,m){const g0=grp(p),g=grp(g0);g.scale.setScalar(1.06);ball(g,m,0,.045,0,.047,.06,.026);for(let i=0;i<4;i++){const L=[.036,.044,.041,.03][i],x=-.033+i*.022,f=grp(g,x,.092-(i==3?.01:i==0?.004:0),0);f.rotation.set(.28+.07*i,0,(1.5-i)*.07);const c=(pp,y,l,r)=>add(pp,new T.CapsuleGeometry(r,l,4,10),m,0,y,0);c(f,L*.5,L,.0125);const k=grp(f,0,L+.004,0);k.rotation.x=.42+.08*i;c(k,L*.4,L*.72,.0112)}const t=grp(g,.04,.03,.008);t.rotation.set(.3,0,-.75);add(t,new T.CapsuleGeometry(.0155,.034,4,10),m,0,.02,0);const t2=grp(t,0,.045,0);t2.rotation.z=.35;add(t2,new T.CapsuleGeometry(.013,.022,4,10),m,0,.014,0);return g0}

const nz=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const tx=(w,f)=>{const t=canvas(w,w,f);t.colorSpace=T.NoColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return t};
export const pores=tx(256,(c,w)=>{c.fillStyle='#808080';c.fillRect(0,0,w,w);for(let i=0;i<5200;i++){const g=nz(i)>.5?255:0;c.fillStyle=`rgba(${g},${g},${g},.16)`;c.beginPath();c.arc(nz(i+9e3)*w,nz(i+2e4)*w,.6+nz(i+5e4)*1.3,0,7);c.fill()}});pores.repeat.set(5,4);
const knit=tx(128,(c,w)=>{c.fillStyle='#777';c.fillRect(0,0,w,w);for(let y=0;y<16;y++)for(let x=0;x<16;x++){c.fillStyle=(x+y)%2?'#b5b5b5':'#4c4c4c';c.beginPath();c.ellipse(x*8+4,y*8+4,3.6,2.4,.7,0,7);c.fill()}});knit.repeat.set(7,5);
export const skinM=c=>cache['skin'+c]??=new T.MeshPhysicalMaterial({color:c,roughness:.5,bumpMap:pores,bumpScale:.4,sheen:.5,sheenColor:new T.Color('#ff7a5c'),sheenRoughness:.45,clearcoat:.1,clearcoatRoughness:.5});
export const cloth=(c,o={})=>cache['cl'+c+(o.k||'')]??=new T.MeshPhysicalMaterial({color:c,roughness:.95,bumpMap:knit,bumpScale:.4,sheen:.35,sheenColor:new T.Color(c).lerp(new T.Color('#fff'),.5),sheenRoughness:.6,...o.m});
const strand=new T.ConeGeometry(1,1,4,3,true);{const p=strand.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i)+.5;p.setY(i,y);p.setZ(i,p.getZ(i)+0);p.setX(i,p.getX(i)+y*y*3.2)}strand.computeVertexNormals()}
// hair: a solid core plus real strands that follow a flow direction
function furry(parent,color){const list=[],core=M(new T.Color(color).multiplyScalar(.62).getStyle(),1);return{core,add(p,x,y,z,sx,sy,sz,rot,flow,n,len,rad=.0042){const e=ball(p,core,x,y,z,sx*.93,sy*.93,sz*.93);if(rot)e.rotation.set(...rot);e.updateMatrix();list.push({e,s:[sx,sy,sz],flow,n:Math.round(n*1.9),len,rad:rad*.74});return e},
  done(){let N=0;for(const l of list)N+=l.n;const m=new T.InstancedMesh(strand,new T.MeshPhysicalMaterial({color:'#fff',roughness:.55,sheen:.5,sheenColor:new T.Color(color).lerp(new T.Color('#ffd9a0'),.5)}),N),o=new T.Object3D(),c=new T.Color();let k=0;
    for(const l of list){const q=l.e.quaternion,C=l.e.position;for(let i=0;i<l.n;i++){const a=i*2.39996,y=1-2*(i+.5)/l.n,r=Math.sqrt(1-y*y),u=V(Math.cos(a)*r,y,Math.sin(a)*r),P=V(u.x*l.s[0],u.y*l.s[1],u.z*l.s[2]).applyQuaternion(q).add(C),nn=V(u.x/l.s[0],u.y/l.s[1],u.z/l.s[2]).normalize().applyQuaternion(q);
      const fl=typeof l.flow=='function'?l.flow(P,nn):V(...l.flow);fl.addScaledVector(nn,-fl.dot(nn)*.8).normalize();const D=fl.addScaledVector(nn,.16+.26*nz(k)).add(V(nz(k+1e3)-.5,nz(k+2e3)-.5,nz(k+3e3)-.5).multiplyScalar(.34)).normalize();
      const ln=l.len*(.65+.7*nz(k+4e3));o.position.copy(P).addScaledVector(nn,-.008);o.quaternion.setFromUnitVectors(UP,D);o.rotateY(nz(k+5e3)*6.28);o.scale.set(l.rad,ln,l.rad);o.updateMatrix();m.setMatrixAt(k,o.matrix);m.setColorAt(k,c.set(color).multiplyScalar(.6+.75*nz(k+6e3)));k++}}
    m.castShadow=true;m.receiveShadow=true;m.frustumCulled=false;parent.add(m);return m}}}
// one smooth sculpted head (distance field -> surface nets)
const el=(x,y,z,a,b,c,A,B,C)=>{x-=a;y-=b;z-=c;const p=x/A,q=y/B,r=z/C,k0=Math.sqrt(p*p+q*q+r*r),k1=Math.sqrt(p*p/A/A+q*q/B/B+r*r/C/C);return k1<1e-6?-Math.min(A,B,C):k0*(k0-1)/k1},su=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},ss=(a,b,k)=>{const h=Math.max(k-Math.abs(a+b),0)/k;return Math.max(a,-b)+h*h*k*.25};
function net(f,x0,y0,z0,nx,ny,nz_,h){const I=(i,j,k)=>i+(nx+1)*(j+(ny+1)*k),T0=(nx+1)*(ny+1)*(nz_+1),F=new Float32Array(T0);for(let k=0;k<=nz_;k++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)F[I(i,j,k)]=f(x0+i*h,y0+j*h,z0+k*h);
  const id=new Int32Array(T0).fill(-1),P=[],Q=[];for(let k=0;k<nz_;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let c=0,a=0,b=0,g=0;const v=[];for(let q=0;q<8;q++)v.push(F[I(i+(q&1),j+(q>>1&1),k+(q>>2&1))]);for(let q=0;q<8;q++)for(const e of[1,2,4])if(!(q&e)){const u=v[q],w=v[q|e];if((u<0)!=(w<0)){const t=u/(u-w);a+=(q&1)+(e==1?t:0);b+=(q>>1&1)+(e==2?t:0);g+=(q>>2&1)+(e==4?t:0);c++}}if(c){id[I(i,j,k)]=P.length/3;P.push(x0+(i+a/c)*h,y0+(j+b/c)*h,z0+(k+g/c)*h)}}
  for(let k=1;k<nz_;k++)for(let j=1;j<ny;j++)for(let i=1;i<nx;i++){const s0=F[I(i,j,k)]<0;const qd=(a,b,c,d,fl)=>fl?Q.push(a,b,c,a,c,d):Q.push(a,c,b,a,d,c);if(s0!=F[I(i+1,j,k)]<0)qd(id[I(i,j-1,k-1)],id[I(i,j,k-1)],id[I(i,j,k)],id[I(i,j-1,k)],s0);if(s0!=F[I(i,j+1,k)]<0)qd(id[I(i-1,j,k-1)],id[I(i-1,j,k)],id[I(i,j,k)],id[I(i,j,k-1)],s0);if(s0!=F[I(i,j,k+1)]<0)qd(id[I(i-1,j-1,k)],id[I(i,j-1,k)],id[I(i,j,k)],id[I(i-1,j,k)],s0)}
  return{P,Q}}
// torso with chest, shoulders, belly and hips, cut at the trouser line
function trunk(o){const w=o.w,t=o.th,B=o.belly,f=(x,y,z)=>{const X=Math.abs(x);let d=el(x,y,z,0,t*.7,-.005,.2*w,t*.3,.135*w);d=su(d,el(x,y,z,0,t*.28,.015+B*.45,.185*w+B*.75,t*.34,.13*w+B*.8),.14);d=su(d,el(x,y,z,0,-.02,0,.185*w+B*.35,.13,.125*w+B*.3),.1);
    d=su(d,el(X,y,z,.085*w,t*.71,.075,.09*w,.085,.07),.07);d=su(d,el(X,y,z,.195*w,t*.85,-.005,.078,.07,.075),.09);d=su(d,el(X,y,z,.075,t*.955,-.015,.1*w,.05,.065),.07);if(o.bust)d=su(d,el(X,y,z,.085,t*.6,.11,.085,.08,.07),.07);
    d+=.0035*Math.sin(y*46+X*22+z*9)*Math.max(0,1-Math.abs(y-t*.12)/.3);return d};
  const h=.0145,nx=Math.ceil(.84/h),ny=Math.ceil((t+.34)/h),nq=Math.ceil(.86/h),{P,Q}=net(f,-.42,-.2,-.36,nx,ny,nq,h),m=P.length/3,N=new Float32Array(m*3),U=new Float32Array(m*2),e=.004;for(let i=0;i<m;i++){const x=P[i*3],y=P[i*3+1],z=P[i*3+2],v=V(f(x+e,y,z)-f(x-e,y,z),f(x,y+e,z)-f(x,y-e,z),f(x,y,z+e)-f(x,y,z-e)).normalize();N.set([v.x,v.y,v.z],i*3);U.set([Math.atan2(x,z-.03)/6.283+.5,y/t],i*2)}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(P,3));G.setAttribute('normal',new T.BufferAttribute(N,3));G.setAttribute('uv',new T.BufferAttribute(U,2));G.setIndex(Q);G.surf=(x,y)=>{let z=.5;while(z>-.1&&f(x,y,z)>0)z-=.003;return z};
  // apron: the front part of the same surface, a little outside
  G.front=()=>{const g=G.clone(),p=g.attributes.position,q=[];for(let i=0;i<m;i++)p.setXYZ(i,P[i*3]+N[i*3]*.009,P[i*3+1]+N[i*3+1]*.009,P[i*3+2]+N[i*3+2]*.009);const ok=i=>{const x=P[i*3],y=P[i*3+1],z=P[i*3+2];return z>-.08};for(let i=0;i<Q.length;i+=3)if(ok(Q[i])&&ok(Q[i+1])&&ok(Q[i+2]))q.push(Q[i],Q[i+1],Q[i+2]);g.setIndex(q);return g};return G}
function sculpt(o){const J=o.jaw,N=o.nose;const f=(x,y,z)=>{const X=Math.abs(x);let d=el(x,y,z,0,.09,-.03,.248,.25,.255);d=su(d,el(x,y,z,0,-.05,.03,.2,.25,.212),.12);d=su(d,el(x,y,z,0,-.2,.045,.165*J,.125,.16),.12);if(o.chin)d=su(d,el(x,y,z,0,-.27,.0,.2*o.chin,.11,.17),.09);else d=su(d,el(x,y,z,0,-.265,.13,.06,.045,.05),.09);
    d=su(d,el(X,y,z,.125,-.095,.135,.082*(.6+.4*J),.07,.075),.07);d=su(d,el(X,y,z,.09,.142,.2,.085,.026,.045),.05);d=ss(d,el(X,y,z,.083,.05,.262,.07,.05,.058),.045);d=su(d,el(X,y,z,.135,-.02,.15,.06,.035,.06),.06);d=su(d,el(x,y,z,0,-.165,.2,.075,.05,.045),.05);
    d=su(d,el(x,y,z,0,.01,.228,.03*Math.sqrt(N),.085,.05),.05);d=su(d,el(x,y,z,0,-.055,.275,.05*N,.047*N,.058*N),.035);d=su(d,el(X,y,z,.04*N,-.066,.25,.026*N,.024*N,.034*N),.02);d=ss(d,el(X,y,z,.02*N,-.099*Math.sqrt(N),.272,.011*N,.014,.016*N),.012);
    d=su(d,el(X,y,z,.262,.0,-.02,.03,.078,.054),.03);d=ss(d,el(X,y,z,.295,.004,.005,.018,.045,.026),.02);return d};
  const{P,Q}=net(f,-.4,-.46,-.36,70,70,70,.82/70);
  const m=P.length/3,Nn=new Float32Array(m*3),U=new Float32Array(m*2),C=new Float32Array(m*3),e=.004;for(let i=0;i<m;i++){const[x,y,z]=[P[i*3],P[i*3+1],P[i*3+2]],v=V(f(x+e,y,z)-f(x-e,y,z),f(x,y+e,z)-f(x,y-e,z),f(x,y,z+e)-f(x,y,z-e)).normalize();Nn.set([v.x,v.y,v.z],i*3);U.set([Math.atan2(x,z)/6.283+.5,y+.5],i*2);
    const X=Math.abs(x),g=(a,b,c,r)=>Math.exp(-((X-a)**2+(y-b)**2+(z-c)**2)/r/r),red=Math.min(1,.75*g(0,-.06,.31,.075*N)+.6*g(.15,-.075,.2,.075)+.7*g(.27,0,0,.07)+.25*g(0,-.25,.15,.08)),ao=Math.min(.55,.5*g(.092,.06,.2,.085)+.35*g(0,-.37,-.02,.16)+.25*g(.05,-.1,.24,.03));C.set([(1-ao*.8),(1-.27*red)*(1-ao),(1-.27*red)*(1-ao*1.05)],i*3)}
  const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(P,3));G.setAttribute('normal',new T.BufferAttribute(Nn,3));G.setAttribute('uv',new T.BufferAttribute(U,2));G.setAttribute('color',new T.BufferAttribute(C,3));G.setIndex(Q);G.surf=(x,y)=>{let z=.44;while(z>-.1&&f(x,y,z)>0)z-=.003;return z};return G}

export function person(scene,o){
  o={skin:'#e9a77c',hair:'#3a2418',shirt:'#fff',sleeve:null,pants:'#33415c',leg:.62,th:.6,w:1,belly:.05,nose:1,jaw:1,eye:1,iris:'#5a3a1c',head:1,...o};
  const g=grp(scene),sk=skinM(o.skin),ha=M(o.hair,.85),sh=cloth(o.shirt),sl=sh,pa=cloth(o.pants),fo=o.long?sl:sk;
  const b=grp(g,0,o.leg,0),w=o.w,th=o.th,R=o.belly;
  add(g,G.s,pa,0,o.leg-.03,.0,.19*w+R*.3,.15,.13*w+R*.3);for(const s of[-1,1]){const l=add(g,new T.CylinderGeometry(.098*w+R*.1,.066*w,o.leg-.06,20),pa,s*.095*w,o.leg/2+.03,0);ball(g,M(o.shoe||'#2b2522',.5),s*.1*w,.045,.045,.07,.05,.135)}
  const tg=trunk(o),torso=add(b,tg,sh);
  if(o.apron){const am=o.apron.clone();am.side=T.DoubleSide;const top=(th*.74).toFixed(4),mid=(th*.5).toFixed(4),bw=(.118*w).toFixed(4);am.onBeforeCompile=q=>{q.vertexShader='varying vec3 vO;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position;');q.fragmentShader='varying vec3 vO;\n'+q.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
{float hw=mix(1.,${bw},smoothstep(${mid}-.09,${mid}+.03,vO.y));if(vO.y>${mid}-.085)hw=min(hw,mix(.34,${bw},smoothstep(${mid}-.085,${mid}+.02,vO.y)));if(vO.y>${top}||vO.y<-.13||vO.z<-.01||abs(vO.x)>hw)discard;}`)};am.customProgramCacheKey=()=>'ap'+top+mid+bw;const a=add(b,tg.front(),am);a.castShadow=false;for(const s of[-1,1]){let q=V(s*.11*w,th*.73,tg.surf(s*.11*w,th*.73)+.008);for(let i=1;i<=6;i++){const u=i/6,x=s*(.11*w-.035*u),y=th*(.73+.24*u),n=V(x,y,tg.surf(x,y)+.007),l=add(b,G.c,o.apron);bar(l,q,n,.011);q=n}}}
  if(o.logo){const p=add(b,new T.PlaneGeometry(.12,.12),new T.MeshStandardMaterial({map:o.logo,transparent:true,roughness:.9,polygonOffset:true,polygonOffsetFactor:-2}),.085,th*.7,tg.surf(.085,th*.7)+.012);p.rotation.set(-.1,.3,0);p.castShadow=false}
  add(b,G.c,sk,0,th+.05,-.01,.076*(o.neck||1),.24,.076*(o.neck||1));const co=add(b,new T.TorusGeometry(.092*(o.neck||1),.017,10,30),sh,0,th-.012,-.005);co.rotation.x=1.5708;
  const H=grp(b,0,th+.045,0),h=grp(H,0,.345,.02);H.scale.setScalar(o.head*.8);
  const hg=sculpt(o),hm=sk.clone();hm.vertexColors=true;add(h,hg,hm);const fur=furry(h,o.hair);
  const ld=skinM(new T.Color(o.skin).multiply(new T.Color(.9,.78,.74)).getStyle()),ey=[],wh=M('#fffdf8',.18),ir=M(o.iris,.3),bk=M('#0d0907',.2),hi=new T.MeshBasicMaterial({color:'#fff'}),er=.064*o.eye;
  for(const s of[-1,1]){const c=grp(h,s*.083,.048,.183);ball(c,wh,0,0,0,er);const q=grp(c),I=ball(q,ir,0,0,er*.52,er*.68,er*.68,er*.46),P=ball(q,bk,0,0,er*.84,er*.31,er*.31,er*.2);mini(q,hi,er*.16,er*.2,er*1.0,er*.1);
    const L=add(c,G.hemi,ld,0,0,0,er*1.1),B=add(c,G.hemi,ld,0,0,0,er*1.09);{const la=add(L,new T.TorusGeometry(1.0,.045,6,24,3.1416),M('#2a1a14',.8),0,.0,0);la.rotation.x=1.5708}
    const br=grp(h,s*.088,.135,.235),bf=furry(br,o.hair),bw=o.brow||1;for(const[a,b2,w]of[[-.05,0,.9],[-.018,.006,1.1],[.018,.004,1],[.05,-.008,.7]])bf.add(br,s*a,b2,-Math.abs(a+.02)*.35,.032,.0145*bw*w,.013*bw,null,[s,.1,.05],Math.round(44*bw),.042*Math.sqrt(bw),.0042);bf.done();ey.push({s,q,L,B,br})}
  const my=o.my??-.165,mz=hg.surf(0,my)-.006,mo=grp(h,0,my,mz),op=ball(mo,M('#4a0f16',.6),0,0,0,.08,.05,.03),te=box(mo,M('#fff',.3),0,.02,.012,.1,.022,.03,.008),to=ball(mo,M('#d9606a',.5),0,-.03,.012,.045,.02,.02);
  const mkL=(a)=>{const c=[];for(let i=0;i<=10;i++){const u=i/5-1;c.push(V(u*.085,a*(u*u-.5)*.05,.018-u*u*.022))}return c};
  const lm=skinM(o.lip||new T.Color(o.skin).multiply(new T.Color(.84,.5,.48)).getStyle()),lips=[1,.1,-1].map(a=>{const g=grp(mo),cv=new T.CatmullRomCurve3(mkL(a));for(const[u,r]of[[.55,.0095],[-.6,.013]]){const G1=new T.TubeGeometry(cv,24,1,10),p=G1.attributes.position,q=V();for(let i=0;i<=24;i++){cv.getPointAt(i/24,q);const k=Math.pow(Math.max(0,1-Math.pow(Math.abs(i/12-1),2.4)),.6),rr=r*(.18+.82*k);for(let j=0;j<=10;j++){const n=i*11+j;p.setXYZ(n,q.x+(p.getX(n)-q.x)*rr,q.y+(p.getY(n)-q.y)*rr+u*r*1.3*k,q.z+(p.getZ(n)-q.z)*rr+.003)}}G1.computeVertexNormals();add(g,G1,lm)}return g}),ring=add(mo,new T.TorusGeometry(1,.16,10,30),lm);
  if(o.stache)for(const s of[-1,1]){const z=(x,y)=>hg.surf(x,y);fur.add(h,s*.045,-.118,z(s*.045,-.118)+.018,.06,.034,.034,[0,s*.3,-s*.2],[s*.8,-.75,.25],210,.075);fur.add(h,s*.105,-.137,z(s*.105,-.137)+.016,.058,.032,.03,[0,s*.6,-s*.35],[s,-.6,.1],190,.08);fur.add(h,s*.165,-.165,z(s*.165,-.165)+.012,.04,.022,.022,[0,s*.8,-s*.2],[s,-.1,-.1],110,.07)}
  let beard;if(o.beard){beard=grp(h,0,-.12,.05);const bm=furry(beard,o.hair),dn=(P)=>V(P.x*.6,-1,.12);for(let i=0;i<9;i++){const u=i/8*2-1;bm.add(beard,u*.19,-.03-.085*(1-u*u),.055+.115*(1-u*u),.055,.085,.05,null,dn,90,.1)}bm.add(beard,0,-.18,.09,.15,.12,.1,null,dn,420,.13,.006);bm.add(beard,0,-.33,.1,.115,.15,.085,null,dn,420,.15,.006);bm.add(beard,.015,-.48,.1,.065,.13,.055,null,dn,240,.16,.006);for(const s of[-1,1])bm.add(beard,s*.055,.012,.2,.06,.022,.024,[0,s*.4,-s*.3],[s,-.6,.1],120,.06);bm.done()}
  const hr=grp(h);hr.scale.set(.86,.94,.95);const H2=furry(hr,o.hair);
  if(o.style=='bald'){for(const s of[-1,1]){const fl=P=>V(s*.5,-.5,-.6);H2.add(hr,s*.272,.1,-.06,.045,.085,.1,null,fl,230,.085);H2.add(hr,s*.255,-.0,-.13,.055,.11,.09,null,fl,230,.085);H2.add(hr,s*.17,.02,-.2,.11,.13,.08,null,fl,230,.08)}H2.add(hr,0,.0,-.235,.14,.13,.06,null,[0,-.6,-.6],200,.08);for(let i=0;i<9;i++)H2.add(hr,-.05+i*.0125,.345,.02-.01*(i%3),.008,.006,.01,null,[.9,.9,-.2+.1*(i%4)],9,.15,.0032)}
  if(o.style=='mop'){const fl=P=>V(P.x*3.2+.25,-.55,P.z*2.6);H2.add(hr,0,.11,-.045,.31,.275,.285,null,fl,620,.12,.007);for(let i=0;i<15;i++){const a=i/15*6.283,f=Math.cos(a);H2.add(hr,Math.sin(a)*.25,.2+.05*Math.sin(i*2.4)-(f<0?.1:0),f*.225-.02,.085,.075+.02*(i%3),.075,[0,0,-Math.sin(a)*.8],fl,95,.11,.007)}H2.add(hr,.02,.3,-.03,.24,.11,.22,null,P=>V(P.x*3+.3,-.1,P.z*3+.1),420,.13,.006);for(let i=0;i<6;i++)H2.add(hr,-.2+i*.08,.235-.02*(i%2),.235,.05,.07,.04,[0,0,.5-.1*i],[.5-.15*i,-1,.35],90,.1,.0065)}
  if(o.style=='swept'){const fl=P=>V(.55,.25+(P.y<.15?-1:0),-.75);H2.add(hr,0,.12,-.065,.305,.262,.262,null,P=>V(P.x*.5,-.7,-.7),560,.06,.006);for(let i=0;i<8;i++)H2.add(hr,-.2+i*.057,.27+.04*Math.sin(i*.5),.145-.01*i,.075,.06,.12,[-.35,0,.3-.03*i],fl,120,.12,.0066)}
  if(o.style=='scarf'){const sc=o.scarf;ball(hr,sc,0,.065,-.055,.327,.318,.3);const q=add(hr,new T.TorusGeometry(.262,.045,10,30),sc,0,.03,.085);q.scale.set(1.13,1.42,1);q.position.y=-.015;q.rotation.x=-.1;ball(hr,sc,0,-.405,.15,.06,.045,.05);for(const s of[-1,1]){const k=ball(hr,sc,s*.075,-.47,.17,.042,.09,.022);k.rotation.z=s*.5}for(const s of[-1,1])H2.add(hr,s*.1,.225,.235,.1,.04,.035,[0,0,-s*.25],[s,-.2,.1],170,.09)}
  H2.done();fur.done();
  if(o.style=='hat'){ball(hr,ha,0,.05,-.07,.305,.25,.26);add(hr,G.c,o.hat,0,.2,-.01,.46,.022,.46);ball(hr,o.hat,0,.22,-.01,.25,.2,.25)}
  if(o.phones){const t=add(hr,new T.TorusGeometry(.335,.026,10,40,3.14),M('#1c1c26',.4),0,.02,-.01);for(const s of[-1,1]){const c=add(hr,G.c,M('#1c1c26',.4),s*.325,0,0,.095,.07,.095);c.rotation.z=1.57;const r=add(hr,G.c,M('#37e0ff',.4,{emissive:'#1fb6e0',emissiveIntensity:.9}),s*.363,0,0,.06,.012,.06);r.rotation.z=1.57}}
  if(o.glasses)for(const s of[-1,1]){add(h,new T.TorusGeometry(.1,.011,8,30),M(o.glasses,.35),s*.108,.04,.3);}
  if(o.shades)for(const s of[-1,1])ball(h,M('#15151c',.15),s*.105,.045,.27,.1,.075,.05);
  const A=[];for(const s of[-1,1]){const u=add(b,G.t,sl),f=add(b,G.t,fo),S=ball(b,sl,0,0,0,.078),E=ball(b,fo,0,0,0,.055),C=ball(b,sk,0,0,0,.043),hd=hand(b,sk);if(s>0)hd.scale.x=-1;A.push({s,u,f,S,E,C,hd})}
  const P0={x:0,y:0,z:0,ry:0,lean:0,side:0,hx:0,hy:0,hz:0,lx:0,ly:0,lid:.12,brow:0,raise:0,open:0,smile:.6,L:null,R:null,sq:1,beard:1};
  g.pose=(p,t=0)=>{p={...P0,...p};g.visible=true;const sd=(o.seed||0);
    g.position.set(p.x,p.y,p.z);g.rotation.y=p.ry;const br=Math.sin(t*2.6+sd)*.006;b.scale.set(1/Math.sqrt(p.sq),p.sq*(1+br),1/Math.sqrt(p.sq));b.rotation.set(p.lean,0,p.side);
    H.rotation.set(p.hx+p.open*-.06+Math.sin(t*1.7+sd)*.012,p.hy,p.hz+Math.sin(t*1.3+sd*2)*.014,'YXZ');
    const bl=((t*.33+sd*.37)%1)<.035?1:0;
    for(const e of ey){e.q.rotation.set(-p.ly*.5,p.lx*.6,0);const c=Math.max(bl,p.lid);e.L.rotation.x=-.86+c*2.3;e.B.rotation.x=Math.PI+.86-c*.66;e.br.position.y=.134+p.raise*.05+bl*-.008;e.br.position.z=.238-.012*Math.max(0,p.raise);e.br.rotation.set(0,e.s*.3,e.s*(-p.brow*.45+.06)*-1*-1)}
    const k=Math.min(1,p.open);op.visible=te.visible=to.visible=ring.visible=k>.06;op.scale.set(.05+.022*Math.max(0,p.smile)+.006*k,.01+.05*k,.024);op.position.y=-.02*k;ring.scale.set(op.scale.x*.98,op.scale.y*1.02,.05);ring.position.set(0,op.position.y,.008);te.position.y=.002+.024*k;te.scale.set(.66+.24*Math.max(0,p.smile),k>.25?1:.5,1);to.position.y=-.05*k;
    lips[0].visible=k<=.06&&p.smile>.3;lips[1].visible=k<=.06&&Math.abs(p.smile)<=.3;lips[2].visible=k<=.06&&p.smile<-.3;
    if(beard){beard.visible=p.beard>.02;beard.scale.set(.75+.25*p.beard,p.beard,.8+.2*p.beard)}
    for(const a of A){const s=a.s,S=V(s*.215*w,th*.83,-.005),t0=(s<0?p.L:p.R)||[s*(.3*w+R*.6),.0+Math.sin(t*2+s)*.006,.07],Tg=V(...t0),l1=.285,l2=.265;d.subVectors(Tg,S);let D=d.length();const mx=(l1+l2)*.995;if(D>mx){Tg.copy(S).addScaledVector(d.clone().normalize(),mx);D=mx}
      const dir=Tg.clone().sub(S).normalize(),c=(l1*l1+D*D-l2*l2)/(2*l1*D),an=Math.sqrt(Math.max(0,1-c*c))*l1,pole=V(s*.75,-.55,-.5);pole.addScaledVector(dir,-pole.dot(dir)).normalize();const El=S.clone().addScaledVector(dir,c*l1).addScaledVector(pole,an);
      a.S.position.copy(S);a.E.position.copy(El);a.C.position.copy(Tg);bar(a.u,S,El,.072);bar(a.f,El,Tg,o.long?.06:.053);a.hd.position.copy(Tg);const fd=Tg.clone().sub(El).normalize();a.hd.quaternion.setFromUnitVectors(UP,fd);const tw=(s<0?p.Lt:p.Rt)||0;a.hd.rotateY(tw)}
    return g};
  g.headG=h;g.body=b;g.arms=A;return g}

// Cheap tourists for crowds
export function tourist(p,i){const g=grp(p),c=['#ff6f59','#ffd23f','#2ec4b6','#f26ca7','#3b9bf5','#ff9f1c','#9b5de5','#ffffff'],sk=M(['#f2b18d','#ef8f74','#d99a6c','#8d5a3a','#f5c6a5'][i%5],.6),sh=M(c[(i*5)%8],.85);
  const s=.86+.05*((i*7)%5);for(const q of[-1,1])add(g,new T.CapsuleGeometry(.07,.4,4,8),q<0?M('#c9b48a',.9):M('#c9b48a',.9),q*.1,.3,0);add(g,new T.CapsuleGeometry(.2,.3,6,14),sh,0,.85,0,1,1,.85);ball(g,sk,0,1.43,0,.25,.27,.245);mini(g,sk,0,1.4,.25,.045);
  for(const q of[-1,1]){if(i%3==0)mini(g,M('#15151c',.2),q*.09,1.47,.21,.085,.06,.05);else{mini(g,M('#fff',.3),q*.085,1.47,.19,.065);mini(g,M('#111',.3),q*.085,1.47,.245,.03)}const a=add(g,new T.CapsuleGeometry(.055,.36,4,8),sh,q*.25,.86,.03);a.rotation.z=q*.22}
  const ht=M(['#f3dfae','#ffffff','#e9c46a','#3b9bf5'][i%4],.9);if(i%4!=3){add(g,G.c,ht,0,1.6,-.01,.38,.02,.38);ball(g,ht,0,1.62,-.01,.21,.16,.21)}else ball(g,M(['#5b3a22','#caa04a','#222'][i%3],.9),0,1.5,-.05,.265,.24,.25);
  if(i%2)box(g,M('#222',.4),0,.98,.22,.13,.09,.07);const m=mini(g,M('#5a1018',.5),0,1.31,.215,.06,.03,.02);g.scale.setScalar(s);g.userData={i};return g}
