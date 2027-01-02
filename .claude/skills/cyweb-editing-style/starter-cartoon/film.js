// "My nephew does it": sets, shots and cameras. draw(t) paints second t.
import * as T from './assets/three.module.js';
import {RoomEnvironment} from './assets/jsm/RoomEnvironment.js';
import {V,M,add,ball,mini,cyl,box,grp,canvas,cloth} from './cast.js';
import {person,tourist,ready} from './human.js';
import {village} from './village.js';
await ready(['owner','neph','yia','cy','m1','f1','m2']);
const W=+(window.RW||720),HH=W*16/9,cv=document.getElementById('gl');
const r=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.setSize(W,HH,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(32,9/16,.1,120);
const pm=new T.PMREMGenerator(r);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
const hemi=new T.HemisphereLight('#fff','#a98',1),key=new T.DirectionalLight('#fff',2),rim=new T.DirectionalLight('#fff',1),pt=new T.PointLight('#fff',0,6,1.6);key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.bias=-.0006;key.shadow.normalBias=.014;key.shadow.radius=5;S.add(hemi,key,key.target,rim,rim.target,pt);
const RT=new T.WebGLRenderTarget(W,HH,{type:T.HalfFloatType,samples:4,depthTexture:new T.DepthTexture(W,HH,T.UnsignedIntType)}),qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),pu={c:{value:RT.texture},d:{value:RT.depthTexture},n:{value:.1},f:{value:120},fo:{value:3},st:{value:1},px:{value:new T.Vector2(1/W,1/HH)},k:{value:W/720},pr:{value:1}};
qs.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:pu,depthTest:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D c,d;uniform float n,f,fo,st,k,pr;uniform vec2 px;
float Z(vec2 u){float z=texture2D(d,u).x;return n*f/(f-z*(f-n));}float B(float z){return clamp((abs(1./z-1./fo)*fo-.1)*12.*st,0.,11.)*k;}
void main(){float z=Z(v),b=B(z);float h=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831;
vec3 s=texture2D(c,v).rgb;s=min(s,vec3(6.));float w=1.;for(int i=1;i<22;i++){float r=sqrt(float(i)/22.)*11.*k,a=float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*r*px;float q=Z(u),bb=B(q);if(q>z)bb=min(bb,b*1.0);float m=smoothstep(r-1.2,r+1.2,bb);vec3 t=min(texture2D(c,u).rgb,vec3(6.));m*=1.+2.*smoothstep(.9,2.2,dot(t,vec3(.33)));s+=t*m;w+=m;}s/=w;
float ao=0.;for(int i=0;i<9;i++){float a=float(i)*2.39996+h,r=(float(i)+.6)/9.;vec2 u=v+vec2(cos(a),sin(a))*r*.085/z*vec2(pr/.5625,pr)*1.5;float e=z-Z(u);ao+=smoothstep(.006,.04,e)*(1.-smoothstep(.1,.28,e));}s*=mix(vec3(1.),vec3(.42,.3,.26),clamp(ao/9.*1.15,0.,1.)*(1.-smoothstep(2.,7.,b/k)));
vec2 q=v-.5;s*=1.-.62*smoothstep(.25,.85,length(q*vec2(.85,1.)));gl_FragColor=vec4(s,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
vec3 g=gl_FragColor.rgb;g=mix(g,g*g*(3.-2.*g),.35);float l=dot(g,vec3(.3,.59,.11));g=mix(vec3(l),g,1.0);g+=vec3(.012,.004,-.008)*(1.-l);gl_FragColor.rgb=g;
gl_FragColor.rgb+=(h/6.2831-.5)*.012;}`})));
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),io=u=>{u=cl(u);return u*u*(3-2*u)},out=u=>1-Math.pow(1-cl(u),3),mix=(a,b,u)=>a+(b-a)*u,at=(t,a,d=.35)=>io((t-a)/d),bk=(t,a,d=.4)=>{const u=cl((t-a)/d)-1;return 1+2.4*u*u*u+1.4*u*u},rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5;return x-Math.floor(x)};
const env=(w,t)=>{const e=window.ENV[w]||{},f=t*30,i=Math.floor(f),a=e[i]||0,b=e[i+1]||0;return a+(b-a)*(f-i)};
const im=await new T.TextureLoader().loadAsync('assets/logo.png');im.colorSpace=T.SRGBColorSpace;
const logoT=canvas(256,256,(c,w)=>{const i=im.image,q=document.createElement('canvas');q.width=q.height=w;const x=q.getContext('2d'),k=Math.min(w/i.width,w/i.height);x.drawImage(i,(w-i.width*k)/2,(w-i.height*k)/2,i.width*k,i.height*k);x.globalCompositeOperation='source-in';x.fillStyle='#fff';x.fillRect(0,0,w,w);c.drawImage(q,0,0)});
// ---------- textures
const check=canvas(256,256,(c,w)=>{c.fillStyle='#fdfaf2';c.fillRect(0,0,w,w);c.fillStyle='#2f6fc4aa';for(let i=0;i<4;i++){c.fillRect(i*64,0,32,w);c.fillRect(0,i*64,w,32)}});check.wrapS=check.wrapT=T.RepeatWrapping;
const planks=(a,b)=>{const t=canvas(512,512,(c,w)=>{for(let i=0;i<8;i++){c.fillStyle=i%2?a:b;c.fillRect(i*64,0,64,w);c.strokeStyle='#0003';c.lineWidth=1.5;for(let k=0;k<5;k++){c.beginPath();const x=i*64+8+rnd(i*9+k)*48;c.moveTo(x,0);c.bezierCurveTo(x+6,170,x-6,340,x,w);c.stroke()}c.fillStyle='#0005';c.fillRect(i*64,0,3,w);c.fillRect(i*64,rnd(i)*w,64,3)}});t.wrapS=t.wrapT=T.RepeatWrapping;return t};
const stone=canvas(1024,512,(c,w,h)=>{c.fillStyle='#d8c3a0';c.fillRect(0,0,w,h);let n=0;for(let y=0;y<8;y++)for(let x=-1;x<9;x++){const q=rnd(n++),ox=(y%2)*60;c.fillStyle=`hsl(${34+q*8},${30+q*16}%,${68+rnd(n)*13}%)`;c.beginPath();c.roundRect(x*122+ox+4,y*64+4,114,56,18);c.fill()}});
const sea=canvas(256,512,(c,w,h)=>{let g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#f0964a');g.addColorStop(.56,'#ffe3a1');g.addColorStop(.565,'#d98a4a');g.addColorStop(1,'#5b86a0');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#ffffffcc';for(const[x,y,q]of[[60,120,26],[90,112,34],[126,124,24],[190,210,18],[212,206,22]]){c.beginPath();c.arc(x,y,q,0,7);c.fill()}});
// ---------- A: taverna
const A=grp(S);{
  const ft=planks('#a8693e','#9b5e36');ft.repeat.set(3,3);const f=add(A,new T.PlaneGeometry(16,14),new T.MeshStandardMaterial({map:ft,roughness:.6}),0,0,1);f.rotation.x=-1.5708;
  add(A,new T.PlaneGeometry(14,5),M('#98917c',.95),0,2.5,-4);const lo=add(A,new T.BoxGeometry(14,1.1,.12),new T.MeshStandardMaterial({map:stone,roughness:.95}),0,.55,-3.95);stone.wrapS=T.RepeatWrapping;stone.repeat.set(2.4,1);
  for(const s of[-1,1]){const q=add(A,new T.PlaneGeometry(14,5),M('#8a836f',.95),s*4.4,2.5,1);q.rotation.y=-s*1.5708}
  for(const x of[-2.1,0,2.1]){const sh=new T.Shape();sh.moveTo(-.55,0);sh.lineTo(.55,0);sh.lineTo(.55,1.1);sh.absarc(0,1.1,.55,0,Math.PI);const g=new T.ShapeGeometry(sh,24),uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,(uv.getX(i)+.55)/1.1,uv.getY(i)/1.65);const w=add(A,g,new T.MeshBasicMaterial({map:sea,toneMapped:false}),x,1.25,-3.88);w.castShadow=false;
    const e=new T.ExtrudeGeometry(sh,{depth:.02,bevelEnabled:true,bevelThickness:.05,bevelSize:.07,bevelOffset:.0});const fr=add(A,e,M('#2f6fc4',.6),x,1.25,-3.96);fr.scale.set(1.06,1.03,1);box(A,M('#2f6fc4',.6),x,2.05,-3.86,.05,1.62,.05);box(A,M('#2f6fc4',.6),x,2.05,-3.86,1.1,.05,.05);box(A,M('#fff',.9),x,1.2,-3.8,1.35,.07,.25)}
  for(let i=0;i<5;i++)box(A,M('#6d4226',.85),-4+i*2,3.55,-1,.2,.22,8);
  for(const[x,z]of[[-1.3,-1.6],[1.4,-2],[.1,-.6],[-2.6,.4],[2.7,.2]]){cyl(A,M('#222'),x,3,z,.012,1);const s=add(A,new T.CylinderGeometry(.06,.24,.2,24,1,true),M('#e0a83a',.35,{metalness:.5,side:T.DoubleSide}),x,2.48,z);ball(A,new T.MeshBasicMaterial({color:'#fff0c0'}),x,2.4,z,.075)}
  for(const[x,c]of[[-1.05,'#c8553d'],[1.05,'#3f8f5f']]){box(A,M('#8a5a34'),x,1.9,-3.8,.5,.06,.22);for(let i=0;i<4;i++){const b=cyl(A,M(i%2?c:'#caa23c',.25),x-.18+i*.12,2.05,-3.8,.04,.24);cyl(A,M(i%2?c:'#caa23c',.25),x-.18+i*.12,2.21,-3.8,.016,.1)}}
}
const tables=[[-1.55,-1.3],[1.55,-1.5],[0,-2.5],[-2.7,.3],[2.75,.2],[-3,-2.9],[3,-3]],food=[],guests=grp(A);
tables.forEach(([x,z],i)=>{const g=grp(A,x,0,z);cyl(g,M('#7a4b2a'),0,.36,0,.05,.72);const c=check.clone();c.repeat.set(3,3);add(g,new T.CylinderGeometry(.56,.56,.035,40),new T.MeshStandardMaterial({map:c,roughness:.9}),0,.74,0);add(g,new T.CylinderGeometry(.565,.6,.2,40,1,true),new T.MeshStandardMaterial({map:check,roughness:.9,side:T.DoubleSide}),0,.66,0);
  for(const[a]of[[.5],[2.6],[4.6]]){const k=grp(g,Math.sin(a)*.86,0,Math.cos(a)*.86);k.rotation.y=a+3.1416;const b=M('#2f6fc4',.6);box(k,M('#e8c98e',.9),0,.45,0,.4,.05,.4);for(const u of[-1,1])for(const v of[-1,1])box(k,b,u*.17,v<0?.5:.22,v*.17,.045,v<0?1:.44,.045);for(let j=0;j<3;j++)box(k,b,0,.66+j*.14,-.17,.34,.06,.03)}
  const fd=grp(g);for(const a of[.5,2.6,4.6]){const X=Math.sin(a)*.3,Z=Math.cos(a)*.3;cyl(fd,M('#fff',.3),X,.77,Z,.15,.02);for(let j=0;j<5;j++)mini(fd,M(['#d1462f','#6ba539','#f5f0e0','#e7a53a','#7b3f8c'][j],.5),X+Math.sin(j*1.26)*.07,.8,Z+Math.cos(j*1.26)*.07,.038)}cyl(fd,M('#7f1d2d',.15),0,.87,0,.045,.2);food.push(fd);
  cyl(g,M('#fff',.3),.12,.79,.02,.03,.07);
  for(const[j,a]of[.5,2.6,4.6].entries()){const p=tourist(guests,i*3+j,1);p.position.set(x+Math.sin(a)*.8,-.42,z+Math.cos(a)*.8);p.rotation.y=a+3.1416;p.userData.a=i*3+j}});
const weed=grp(A);for(let i=0;i<16;i++){const q=add(weed,new T.TorusGeometry(.17+.03*(i%3),.008,5,24),M('#a7803f',.95));q.rotation.set(rnd(i)*6,rnd(i+40)*6,rnd(i+90)*6)}
// ---------- B: the nephew's room
const B=grp(S),cans=[],later=grp(B);{
  const ft=planks('#5b4a6e','#524265');ft.repeat.set(2,2);const f=add(B,new T.PlaneGeometry(9,9),new T.MeshStandardMaterial({map:ft,roughness:.8}),0,0,0);f.rotation.x=-1.5708;
  add(B,new T.PlaneGeometry(9,5),M('#4a3f8f',.95),0,2.5,-1.7);
  const ps=(x,y,w,h,f)=>{const q=add(B,new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:canvas(256,Math.round(256*h/w),f),roughness:.8}),x,y,-1.68);return q};
  ps(-.75,1.95,.62,.86,(c,w,h)=>{c.fillStyle='#ff5d73';c.fillRect(0,0,w,h);c.fillStyle='#ffd23f';c.beginPath();c.arc(w/2,h*.42,78,0,7);c.fill();c.fillStyle='#1b1440';c.beginPath();c.moveTo(w*.5,h*.2);c.lineTo(w*.78,h*.72);c.lineTo(w*.22,h*.72);c.fill();c.fillRect(30,h*.82,w-60,18)}).rotation.z=.04;
  ps(.05,2.2,.5,.5,(c,w,h)=>{c.fillStyle='#2ec4b6';c.fillRect(0,0,w,h);c.fillStyle='#fff';c.fillRect(56,104,144,48);c.fillRect(104,56,48,144)}).rotation.z=-.05;
  box(B,M('#2b2347',.7),.82,1.75,-1.66,.86,1.05,.06);const glow=box(B,M('#ff4fa3',.5,{emissive:'#ff2f92',emissiveIntensity:1.6}),0,2.95,-1.64,6,.05,.05);
  box(B,M('#e9dcc7',.6),0,.72,.62,2.3,.06,.72);for(const s of[-1,1])box(B,M('#3a2f5c'),s*1.05,.35,.62,.07,.7,.6);
  const mo=grp(B,-.62,.75,.66);mo.rotation.y=2.25;box(mo,M('#15151c',.4),0,.36,0,.74,.46,.045);cyl(mo,M('#15151c',.4),0,.08,0,.03,.16);box(mo,M('#15151c',.4),0,.01,0,.26,.02,.18);const sc=add(mo,new T.PlaneGeometry(.69,.41),new T.MeshBasicMaterial({color:'#9fe8ff'}),0,.36,.024);
  box(B,M('#23232e',.5),-.02,.765,.62,.5,.03,.18);for(let i=0;i<24;i++)box(B,M(i%5?'#3d3d4d':'#37e0ff',.5),-.22+(i%8)*.056,.785,.57+Math.floor(i/8)*.05,.044,.015,.038,.004);ball(B,M('#e33',.4),.36,.77,.64,.04,.025,.06);
  for(let i=0;i<22;i++){const g=grp(B,.56+(i%4)*.135+(Math.floor(i/4)%2)*.05,.75+Math.floor(i/4)*.2,.5+(Math.floor(i/2)%2)*.13);cyl(g,M(['#37e0ff','#ff5d73','#7ee081'][i%3],.3,{metalness:.3}),0,.095,0,.052,.18);cyl(g,M('#dcdce4',.3,{metalness:.6}),0,.19,0,.044,.014);cans.push(g)}
  for(let i=0;i<3;i++){const b=box(later,M('#d8a05c',.9),1.0,.06+i*.1,1.05,.55,.07,.55);b.rotation.y=i*.35}
}
const winM=new T.MeshBasicMaterial({color:'#9ad8ff',toneMapped:false}),win=add(B,new T.PlaneGeometry(.74,.93),winM,.82,1.75,-1.62);win.castShadow=false;const sun=ball(B,new T.MeshBasicMaterial({color:'#fff3b0',toneMapped:false}),.8,1.8,-1.6,.09);
const web=(()=>{const g=new T.Group(),m=new T.LineBasicMaterial({color:'#ffffff',transparent:true,opacity:.75});const P=(a,q)=>V(Math.cos(a)*q,Math.sin(a)*q,0);for(let i=0;i<6;i++){const a=i*.314;g.add(new T.Line(new T.BufferGeometry().setFromPoints([V(0,0,0),P(a,.55)]),m))}for(let j=1;j<5;j++)g.add(new T.Line(new T.BufferGeometry().setFromPoints([...Array(6)].map((_,i)=>P(i*.314,j*.125-(i%2)*.0))),m));return g})();
const soil=canvas(512,512,(c,w)=>{c.fillStyle='#b5985c';c.fillRect(0,0,w,w);for(let i=0;i<9000;i++){c.fillStyle=['#8d9a4a88','#c9ac6c88','#9a7f4888','#78893c88'][i%4];c.fillRect(rnd(i)*w,rnd(i+2e4)*w,2+rnd(i+7)*3,3+rnd(i+9)*6)}});soil.wrapS=soil.wrapT=T.RepeatWrapping;soil.repeat.set(34,34);
// ---------- C: grandma's house
const C=grp(S),line=[];{
  const sky=add(C,new T.SphereGeometry(60,32,16),new T.MeshBasicMaterial({side:T.BackSide,toneMapped:false,fog:false,map:canvas(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#2f9be8');g.addColorStop(.47,'#bfe9ff');g.addColorStop(.5,'#fff1d0');g.addColorStop(1,'#fff1d0');c.fillStyle=g;c.fillRect(0,0,w,h)})}));sky.castShadow=sky.receiveShadow=false;
  const gr=add(C,new T.PlaneGeometry(120,120),new T.MeshStandardMaterial({roughness:1,map:soil}));gr.rotation.x=-1.5708;
  const rd=new T.Shape();const c1=[],c2=[];for(let i=0;i<=30;i++){const z=i*1.1,x=road(z);c1.push([x-1,z]);c2.unshift([x+1,z])}[...c1,...c2].forEach(([x,z],i)=>i?rd.lineTo(x,z):rd.moveTo(x,z));const rm=add(C,new T.ShapeGeometry(rd),M('#f0dfb8',1),0,.01,1);rm.rotation.x=-1.5708;
  box(C,M('#fffaf0',.95),-.3,1.25,-1.6,3.4,2.5,2.2,.05);box(C,M('#fffaf0',.95),-.3,2.55,-1.6,3.6,.14,2.4,.04);box(C,M('#1f6fd0',.55),-.55,.95,-.47,.84,1.9,.06);box(C,M('#fff',.9),-.55,.98,-.49,1,2.02,.04);for(let i=0;i<4;i++)box(C,M('#1859a8',.55),-.55,.35+i*.42,-.43,.62,.3,.02);ball(C,M('#e7b53a',.3),-.24,.95,-.41,.035);
  box(C,M('#1f6fd0',.55),.75,1.4,-.47,.8,.9,.05);box(C,M('#24344f',.2),.75,1.4,-.45,.62,.74,.05);for(const s of[-1,1])box(C,M('#1f6fd0',.55),.75+s*.56,1.4,-.45,.3,.9,.05);
  for(let i=0;i<60;i++)ball(C,M(['#e0218a','#f04fa8','#c2136f','#3e8e41'][i%4],.8),-1.95+rnd(i)*.75+(i>34?rnd(i+7)*2.6:0),i>34?2.45+rnd(i+3)*.3:.3+rnd(i+3)*2.2,-.42+rnd(i+9)*.18,.1+.06*rnd(i));
  for(const x of[.15,1.45]){add(C,new T.CylinderGeometry(.17,.12,.28,20),M('#c8613a',.9),x,.14,-.1);for(let i=0;i<7;i++)ball(C,M(i%2?'#e8402f':'#3e8e41',.8),x+Math.sin(i)*.12,.36+.05*(i%3),-.1+Math.cos(i)*.1,.08)}
  for(let i=0;i<14;i++){const x=(i%2?1:-1)*(8.8+rnd(i)*8),z=-6-rnd(i+5)*18;cyl(C,M('#7a5a3a'),x,.6,z,.12,1.2);for(let k=0;k<9;k++)ball(C,M(['#7f9660','#647f48','#92a670'][k%3],.95),x+Math.sin(k*2.4)*.6,1.6+.5*rnd(i*9+k),z+Math.cos(k*2.4)*.6,.42+.16*rnd(k+i))}
  for(let i=0;i<6;i++)ball(C,M(['#a9b86a','#93a95c','#bcae6b'][i%3],1),-26+i*11,-2,-34,11,7+3*rnd(i),8);
  for(let i=0;i<4;i++){const c=grp(C,-14+i*9,9+rnd(i)*3,-30);for(let k=0;k<4;k++){const q=ball(c,new T.MeshBasicMaterial({color:'#fff'}),k*1.3,Math.sin(k*1.8)*.4,0,1.3-.2*Math.abs(k-1.5));q.castShadow=false}}
  for(let i=0;i<44;i++){const z=1.4+i*.62,p=tourist(C,i);p.position.set(road(z)+((i%3)-1)*.34,0,-z);p.userData.z=z;line.push(p)}
}
function road(z){return 1.5+Math.sin(z*.17)*2.2+z*.05}
// the line of tourists goes BEHIND the house corner and up the hill, so move it to the right side of the house
line.forEach((p,i)=>{const z=i*.55;p.position.set(1.55+Math.sin(z*.16)*1.5+z*.06+((i%2)?.36:0),0,.9-z);p.rotation.y=-.9+rnd(i)*.5});
village(C,[[-4.6,-5,.35,2.8,2.1],[-7.2,-10,.5,3.2,2.3],[-3.2,-11.5,.15,2.6,2.2],[-.8,-16,.1,3.3,2.3],[-5.2,-19,.3,3,2.2],[6.6,-5.5,-.5,2.9,2.2],[7.4,-11,-.55,3.3,2.3],[6.2,-17,-.35,2.7,2.1],[10.8,-15.5,-.5,3.2,2.3],[1.6,-26,0,3.4,2.4],[6.4,-26,-.2,3,2.2],[-3.6,-27,.2,3.2,2.2],[11,-24,-.4,3.2,2.2]]);
const goat=grp(C,2.0,0,1.25);{const w=M('#f3e9da',.95),d=M('#6b4a33',.8);ball(goat,w,0,.5,0,.2,.22,.36);for(const s of[-1,1])for(const q of[-1,1])cyl(goat,w,s*.11,.18,q*.22,.04,.38);const h=grp(goat,0,.86,.36);h.name='h';ball(h,w,0,0,0,.13,.16,.15);ball(h,w,0,-.06,.14,.08,.075,.12);ball(h,M('#d98a86'),0,-.03,.25,.035);for(const s of[-1,1]){const e=ball(h,w,s*.19,.03,-.02,.11,.035,.06);e.rotation.z=-s*.3;const k=add(h,new T.TorusGeometry(.12,.026,8,16,1.8),d,s*.07,.13,-.1);k.rotation.y=1.57;ball(h,M('#fff'),s*.07,.05,.12,.04);ball(h,M('#111'),s*.07,.05,.155,.02)}ball(h,w,0,-.17,.14,.04,.09,.04);cyl(goat,w,0,.7,.28,.08,.32)}
// ---------- cast
const stripe=canvas(128,128,(c,w)=>{c.fillStyle='#fff';c.fillRect(0,0,w,w);c.fillStyle='#2b57a5';for(let i=0;i<4;i++)c.fillRect(i*32,0,15,w)});stripe.wrapS=T.RepeatWrapping;stripe.repeat.set(2,1);
const flow=canvas(256,256,(c,w)=>{c.fillStyle='#1d1a24';c.fillRect(0,0,w,w);for(let i=0;i<46;i++){const x=rnd(i)*w,y=rnd(i+50)*w;c.fillStyle=['#e0435c','#f2b134','#fff'][i%3];for(let k=0;k<5;k++){c.beginPath();c.arc(x+Math.sin(k*1.256)*7,y+Math.cos(k*1.256)*7,5.5,0,7);c.fill()}c.fillStyle='#3e8e41';c.beginPath();c.arc(x,y,4,0,7);c.fill()}});flow.wrapS=T.RepeatWrapping;flow.repeat.set(2,1);
const owner=person(S,{who:'owner',skin:'#d3a184',hair:'#4e4641',shirt:'#f3e9d6',pants:'#3a3f52',leg:.66,th:.64,w:1.16,belly:.13,nose:1.45,jaw:1.28,chin:1.12,neck:1.35,style:'bald',stache:1,brow:1.35,my:-.19,apron:cloth('#fff',{k:'st',m:{map:stripe}}),iris:'#4a3220',seed:1});
const neph=person(S,{who:'neph',skin:'#e3b79d',hair:'#5d4028',shirt:'#6b43c9',long:1,pants:'#2d3350',leg:.7,th:.56,w:.86,belly:0,nose:.95,jaw:.9,style:'mop',phones:1,beard:1,iris:'#6a5a34',seed:2.3,eye:1.08});
const yia=person(S,{who:'yia',skin:'#dcae95',chin:.95,hair:'#cfcbc6',shirt:'#23202b',long:1,pants:'#23202b',leg:.5,th:.56,w:1.0,belly:.1,bust:1,nose:1.35,jaw:1.1,style:'scarf',scarf:cloth('#fff',{k:'fl',m:{map:flow}}),apron:M('#f7efe0',.9),iris:'#4b3a2a',seed:3.7,head:1.04,blush:'#f06a5a'});
const cy=person(S,{who:'cy',skin:'#cf9c7c',hair:'#2a201b',shirt:'#15161c',pants:'#39405a',leg:.8,th:.6,w:1.02,belly:0,nose:1.0,jaw:1.02,style:'swept',logo:logoT,iris:'#3b2717',seed:5.1});
// props
const lap=grp(S);{box(lap,M('#b9bec9',.35,{metalness:.5}),0,0,0,.44,.018,.3);const u=grp(lap,0,.005,-.15);u.rotation.x=-.28;box(u,M('#b9bec9',.35,{metalness:.5}),0,.15,0,.44,.3,.014);const q=add(u,new T.PlaneGeometry(.15,.15),new T.MeshStandardMaterial({map:logoT,transparent:true,color:'#0a62c9'}),0,.15,-.009);q.rotation.y=3.1416}
const tel=grp(S);{const m=M('#d5322e',.3);const q=add(tel,new T.CapsuleGeometry(.026,.2,6,12),m);ball(tel,m,0,.13,.035,.05,.035,.05);ball(tel,m,0,-.13,.035,.05,.035,.05);tel.scale.setScalar(.56)}
const cell=grp(S);box(cell,M('#14151a',.25),0,0,0,.1,.2,.014,.012);const cs=add(cell,new T.PlaneGeometry(.088,.185),new T.MeshBasicMaterial({color:'#dff1ff'}),0,0,.0075);
const ladle=grp(S);cyl(ladle,M('#c9ccd4',.3,{metalness:.7}),0,.16,0,.013,.34);ball(ladle,M('#c9ccd4',.3,{metalness:.7}),0,-.02,.03,.065,.05,.065);
const tray=grp(S);cyl(tray,M('#cfd3da',.3,{metalness:.6}),0,0,0,.24,.018);for(let i=0;i<3;i++){const X=Math.sin(i*2.1)*.12,Z=Math.cos(i*2.1)*.12;cyl(tray,M('#fff',.3),X,.02,Z,.1,.02);for(let j=0;j<5;j++)mini(tray,M(['#d1462f','#6ba539','#f5f0e0','#e7a53a','#7b3f8c'][j],.5),X+Math.sin(j*1.26)*.05,.05,Z+Math.cos(j*1.26)*.05,.034)}
const conf=grp(B);for(let i=0;i<46;i++){const q=add(conf,new T.PlaneGeometry(.045,.03),M(['#ffd23f','#ff5d73','#37e0ff','#7ee081'][i%4],.6,{side:T.DoubleSide}));q.userData.i=i}
const fix=(p,g,x,y,z,rx=0,ry=0,rz=0)=>{p.updateMatrixWorld(true);g.visible=true;g.position.copy(p.body.localToWorld(V(x,y,z)));g.quaternion.setFromEuler(new T.Euler(rx,ry,rz)).premultiply(p.body.getWorldQuaternion(new T.Quaternion()))};
const all=[owner,neph,yia,cy,lap,tel,cell,ladle,tray];
const shot=(t,px,py,pz,tx,ty,tz,f=32,sh=0,K=1.36,Z=1)=>{const s=.006+sh;ty+=(K-1)*.33;py+=(K-1)*.33;px=tx+(px-tx)*K;py=ty+(py-ty)*K;K*=(window.ZK??.8)*Z;pz=tz+(pz-tz)*K;pu.fo.value=Math.hypot(px-tx,py-ty,pz-(tz+.25));cam.position.set(px+Math.sin(t*1.1)*s,py+Math.sin(t*1.7+1)*s,pz);cam.lookAt(tx+Math.sin(t*.9+2)*s+(sh?Math.sin(t*71)*sh:0),ty+Math.cos(t*1.3)*s+(sh?Math.cos(t*83)*sh:0),tz);cam.fov=f;cam.updateProjectionMatrix()};
function look(n){A.visible=n=='A';B.visible=n=='B';C.visible=n=='C';S.fog=null;pt.intensity=0;
  if(n=='A'){S.background=new T.Color('#ffe9c6');S.environmentIntensity=.2;hemi.color.set('#ffeedd');hemi.groundColor.set('#8a5f48');hemi.intensity=.55;key.color.set('#ffdcb4');key.intensity=3.0;key.position.set(-2.0,3.5,5);rim.color.set('#ffb060');rim.intensity=4.2;rim.position.set(2.6,2.8,-3.2);r.toneMappingExposure=1.0}
  if(n=='B'){S.background=new T.Color('#2a2358');S.environmentIntensity=.18;hemi.color.set('#a695ff');hemi.groundColor.set('#3a2c66');hemi.intensity=.5;key.color.set('#ffd9b8');key.intensity=2.7;key.position.set(2.8,3.0,3.4);rim.color.set('#ff5db0');rim.intensity=5;rim.position.set(2.4,2.6,-1.5);pt.color.set('#ffd2b0');pt.intensity=.55;pt.position.set(-.55,1.25,.95);r.toneMappingExposure=1.05}
  if(n=='C'){S.fog=new T.Fog('#cfeaf6',26,95);S.environmentIntensity=.36;hemi.color.set('#d5efff');hemi.groundColor.set('#d9b878');hemi.intensity=.8;key.color.set('#ffe9bd');key.intensity=2.9;key.position.set(-4,7,7);rim.color.set('#fff');rim.intensity=.7;rim.position.set(3,4,-4);r.toneMappingExposure=.86}
  const c=key.shadow.camera,q=n=='C'?9:3.6;c.left=c.bottom=-q;c.right=c.top=q;c.near=.5;c.far=26;c.updateProjectionMatrix();key.target.position.set(n=='C'?1.5:0,.8,n=='C'?-3:0)}
// ---------- the film: [start, function]
export const SHOTS=[
[0,t=>{look('A');guests.visible=false;food.forEach(f=>f.visible=false);const e=env('owner',t),p=out(t/.42),h=at(t,1.0,.3);
  owner.pose({x:-.4,z:.25,ry:.16,hy:mix(.5,-.1,h),hz:-.05+e*.03,lx:mix(.5,0,h),open:e,smile:1,raise:.7+e*.4,lid:.08,L:[-.3,.5+.06*Math.sin(t*9)*(1-h),.44],Lt:1.4,R:[.6-.02*Math.sin(t*14)*(1-p),.5,.16],sq:1+.03*Math.sin(t*12)*(1-cl(t/.6))},t);
  neph.pose({x:mix(.43,.33,p),z:.22,ry:-.14,hz:mix(-.45,-.14,p)+.1*Math.sin(t*16)*(1-cl(t/.9)),hy:-.05,lx:at(t,.9)*-.7,lid:mix(0,.42,at(t,.7)),raise:mix(1,.1,at(t,.7)),smile:-.1,beard:0,side:mix(-.14,-.02,p)},t);
  shot(t,.04,1.42,3.35-.2*io(t/1.9),.04,1.28,0,31,0,1.62)}],
[1.9,t=>{look('A');guests.visible=false;food.forEach(f=>f.visible=false);const u=t-1.9,e=env('owner',t),l=at(t,1.95,.25);
  owner.pose({x:-.48+.06*l,z:.15,ry:.72,lean:.1*l,hy:.12,open:e,smile:1,raise:1,lid:at(t,2.72,.08)*(1-at(t,2.86,.08)),R:[.05,.44,.42],Rt:.9,L:[-.28,.4,.4]},t);
  cy.pose({x:.38,z:-.02,ry:-.35,hy:mix(-.35,.3,at(t,2.45,.2)),lx:mix(-.6,0,at(t,2.45,.2)),lid:.3,brow:-.1,raise:.15,smile:0,L:[-.17,.3,.42],R:[.17,.3,.42]},t);fix(cy,lap,0,.27,.45);
  shot(t,0,1.5,3.1-.12*u,0,1.3,0,31,0,1.52)}],
[2.95,t=>room(t)],
[5.3,t=>room(t)],
[7.45,t=>{room(t)}],
[9.3,t=>{look('A');guests.visible=false;food.forEach(f=>f.visible=false);const u=t-9.3,e=env('owner',t);
  owner.pose({x:0,z:-.7,ry:mix(-.5,.45,at(t,9.9,.9)),hy:mix(-.35,.3,at(t,9.85,.7)),open:e*.8,smile:-.6,brow:-.8,raise:.5,L:[-.42,.42+.12*at(t,10.1),.3],R:[.42,.42+.12*at(t,10.1),.3],Lt:1.5,Rt:-1.5},t);
  weed.visible=true;const x=mix(-1.9,1.9,u/2.1);weed.position.set(x,.2+.13*Math.abs(Math.sin(u*5)),.65);weed.rotation.set(0,0,-x*4.5);
  shot(t,0,1.75,5.3-.55*io(u/2),0,1.1,-.7,34,0,1.1)}],
[11.3,t=>{look('A');guests.visible=false;food.forEach(f=>f.visible=false);const e=env('neph',t),z=at(t,13.95,.12);
  neph.pose({x:-.3,z:.2,ry:.3,hy:mix(.3,-.05,at(t,12.5,.25)),hx:.1,lx:mix(.5,-.4,at(t,12.6,.2)),open:e*.9,smile:-.1,brow:-.6,raise:.6,lid:.2,L:[-.2,.5,.34],R:[.12,.95+.02*Math.sin(t*14),.2]},t);
  owner.pose({x:.36,z:.1,ry:-.35,hy:mix(-.42,-.1,at(t,13.95,.2)),lx:mix(-.7,0,at(t,13.9,.1)),brow:mix(.25,-.3,z),raise:mix(-.1,1.2,z),lid:mix(.38,-.0,z),smile:-.6,open:.9*at(t,13.98,.12),L:[-.34,.16,.16],R:[.34,.16,.16]},t);
  shot(t,mix(0,.3,z),1.44,mix(3.05,1.75,z),mix(.02,.34,z),1.3,.1,31,0,1.46)}],
[14.3,t=>{look('C');pu.st.value=.55;goat.visible=true;const e=env('yia',t),k=io((t-15.75)/1.5);
  yia.pose({x:.1,z:.55,ry:mix(.1,.45,k),hy:mix(-.15,.2,k),hz:.1,open:e,smile:1,raise:.7+e*.5,lid:.15,lx:mix(0,.5,k),R:[.235,.64,.1],L:mix(0,1,k)>.02?[-.38,.55+.22*Math.sin(t*9)*k,.3]:[-.38,.5,.3],Lt:.5},t);
  yia.headG.updateWorldMatrix(true,false);tel.visible=true;tel.position.copy(yia.headG.localToWorld(V(.245,-.12,.1)));tel.quaternion.copy(yia.headG.getWorldQuaternion(new T.Quaternion())).multiply(new T.Quaternion().setFromEuler(new T.Euler(0,-1.5,.1)));fix(yia,ladle,-.38,.62+.22*Math.sin(t*9)*k*(k>.02?1:0),.34,.3,0,.2);
  line.forEach((p,i)=>{p.position.y=.07*Math.abs(Math.sin(t*6+i*1.7))});goat.getObjectByName('h').rotation.x=.25*Math.sin(t*9);
  shot(t,mix(.12,-1.1,k),mix(1.25,4.4,k),mix(3.1,7.6,k),mix(.12,2.0,k),mix(1.1,.75,k),mix(.4,-3.4,k),mix(31,37,k),0,mix(1.3,1.06,k),mix(.8,1,k))}],
[17.8,t=>{look('A');guests.visible=false;food.forEach(f=>f.visible=false);const e=env('cy',t);
  cy.pose({x:.12,z:.3,ry:-.08,hy:.05*Math.sin(t*2),open:e*.85,smile:.9,raise:.35+e*.3,lid:.1,R:[.22,.56,.36],L:[-.26,.34+.06*Math.sin(t*5),.34],Lt:1.2},t);fix(cy,cell,.215,.68,.415,-.15,-.1,-.08);
  owner.pose({x:-.52,z:-.35,ry:.45,hy:.1,lx:.5,ly:.1,smile:mix(-.5,.8,at(t,18.9,.3)),raise:mix(.1,1,at(t,18.9,.3)),lid:.05,L:[-.3,.1,.2],R:[.2,.5,.34]},t);
  shot(t,.12,1.52,3.15-.35*io((t-17.8)/1.9),.10,1.36,.1,31,0,1.36,.93)}],
[19.65,t=>{look('A');guests.visible=at(t,21.3,.01)>0;food.forEach(f=>f.visible=guests.visible);shot(t,.8,1.6,3.4,.3,1.3,-1,40)}],
[22.1,t=>{look('A');guests.visible=true;food.forEach(f=>f.visible=true);const e=env('owner',t),u=t-22.1;
  guests.children.forEach((p,i)=>{p.position.y=-.42+.05*Math.abs(Math.sin(t*6.5+i*1.9))});
  owner.pose({x:mix(-.5,0,out(u/.5)),z:.35,ry:.05,side:mix(.15,0,out(u/.5)),hz:.05*Math.sin(t*6),open:e,smile:1,raise:.9,lid:.1,R:[.46,.86,.2],Rt:1.2,L:[-.42,.55+.05*Math.sin(t*9),.34],Lt:.6},t);fix(owner,tray,.48,1.0,.22,.0,t*.6,.03*Math.sin(t*8));
  shot(t,0,1.62,3.9-.25*io(u/1.6),.02,1.26,0,34)}],
[23.75,t=>final(t)],[26.95,t=>final(t)]];
function room(t){look('B');const e=env('neph',t),yr=io((t-4.12)/1.1),n=Math.floor(mix(1,22,yr));cans.forEach((c,i)=>{c.visible=i<n;c.scale.setScalar(t>4.1?bk(t,4.12+i*.048,.16):1)});later.visible=yr>.5;conf.visible=t>7.6;
  const fl=t>4.1&&t<5.25?(Math.floor((t-4.1)*13)%2):0;winM.color.set(fl?'#141a4a':t>5.25?'#ffb37a':'#9ad8ff');sun.position.x=.55+.5*((t*2.2)%1)*(t>4.1&&t<5.25?1:0)+(t<4.1?.25:0);sun.material.color.set(fl?'#eef':'#fff3b0');if(fl){key.intensity=.7;hemi.intensity=.6}
  const on=t>7.5,k=at(t,8.02,.16),th=at(t,3.05,.25)*(1-at(t,4.05,.2)),nb=at(t,6.35,.2);
  neph.pose({x:-.02,y:-.40+(on?.16*Math.abs(Math.sin((t-7.6)*7))*at(t,7.6,.1)*(1-at(t,8.9)):0),z:.05,ry:on?0:mix(-.3,.05,Math.max(th,nb*.6)),lean:.05-.1*th,hy:on?0:mix(-.35,0,Math.max(th,0)),lx:mix(-.5,0,Math.max(th,on?1:0)),ly:-.1,hz:on?.08*Math.sin(t*14):.04,open:e,smile:on?1:th*.25,smirk:on?0:th*.9,browL:on?0:th*.8,raise:on?1:th*.2,lid:on?.02:t>5.2?.45:.22,beard:bk(t,4.2,.9)*(t>4.2?1:0),
    R:on?[mix(.14,.42,out((t-7.5)/.2)),mix(.3,1.12,out((t-7.5)/.2)),mix(.42,.18,out((t-7.5)/.2))]:[mix(.14,.3,th),mix(.28,.62,th),.42],Rt:on?0:th*1.5,L:on?[mix(-.14,-.42,out((t-7.5)/.2)),mix(.3,1.12,out((t-7.5)/.2)),mix(.43,.18,out((t-7.5)/.2))]:[-.14,.28+.02*Math.sin(t*31),.43]},t);
  if(t>5.2){const q=env('owner',t),i=out((t-5.3)/.3);owner.pose({x:mix(-1.3,-.6,i),y:-.24,z:-.6,ry:.35,side:mix(.25,.1,i),hy:.2,lx:.5,open:on?.9:q,smile:on?1:mix(1,-.6,at(t,6.95,.2)),raise:on?1:.9*(1-at(t,6.95,.2)),brow:-.3*at(t,6.95),lid:.1,R:on?[.4,1.1+.06*Math.sin(t*15),.1]:[.3,.6,.3],L:on?[-.4,1.1+.06*Math.cos(t*15),.1]:null},t)}
  if(on)conf.children.forEach((q,i)=>{const u=t-7.6-rnd(i)*.12,a=rnd(i+3)*6.28,v=.7+rnd(i+8);q.visible=u>0;q.position.set(Math.cos(a)*v*u*.8,1.15+v*2.4*u-2.3*u*u,.35+Math.sin(a)*u*.5);q.rotation.set(u*9+i,u*7,u*5)});
  web.visible=yr>.8;if(t<5.25)shot(t,.06,1.34,2.85-.1*io((t-2.95)/1.2),.03,1.09,0,33,0,1.36,.85);else if(!on)shot(t,-.1,1.36,2.95-.12*(t-5.3),-.12,1.15,-.1,33,0,1.35,.92);else shot(t,-.1,1.42,3.05,-.1,1.25,0,35,.004,1.35)}
web.position.set(-1.05,2.75,-1.6);web.rotation.z=-1.57;B.add(web);
function final(t){look('A');guests.visible=true;food.forEach(f=>f.visible=true);guests.children.forEach((p,i)=>{p.position.y=-.42+.04*Math.abs(Math.sin(t*5.5+i*1.9))});const eo=env('owner',t),ey=env('yia',t),en=env('neph',t),ec=env('cy',t);
  if(t<26.95){const g=at(t,25.42,.22);owner.pose({x:-.5,z:.1,ry:.5,hy:mix(.25,.1,g),lx:.5,hx:.08,open:eo,smile:mix(1,-.5,at(t,26.3)),raise:.7,brow:-.4*at(t,26.3),lid:.1,R:[.3,.5,.4],Rt:1.2},t);
    yia.pose({x:.34,z:.34,ry:mix(-.5,-.02,g),hx:-.12,hy:mix(-.35,.05,g),lx:mix(-.6,0,g),hz:.06*g,open:ey,smile:.68,raise:.5+.6*g,lid:mix(.3,.08,g),sq:1+.05*Math.sin((t-25.45)*18)*g*(1-at(t,25.9)),R:g>0?[mix(.3,.52,g),mix(.3,.78,g),.16]:[.3,.3,.3],L:[-.3,.32,.36],Lc:.95},t);fix(yia,ladle,-.335,.62,.44,2.95,0,-.12);
    const n=out((t-25.6)/.25);if(t>25.55)neph.pose({x:mix(1.4,.7,n),z:.0,ry:-.3,hz:mix(-.5,-.3,n)+.05*Math.sin(t*15),lid:.0,raise:1,smile:-.6,lx:-.6,beard:1,side:-.05},t);
    shot(t,mix(-.02,.27,g),1.34,3.1-.12*(t-23.75),mix(-.04,.27,g),1.16,.1,mix(31,33,g),0,1.5)}
  else{const k=at(t,26.98,.1),c=at(t,27.75,.35);owner.pose({x:-.38,z:.3,ry:.12,lean:.12*k*(1-c),open:mix(eo*1.3,0,c),brow:-.4,raise:1.2-.8*c,lid:mix(-.02,.25,c),smile:mix(-.4,-.6,c),L:[-.4,.75,.34],R:[.34,.72,.4],Lt:1.2,Rt:-1.2,hy:.05,lx:mix(0,.6,c)},t);cy.pose({x:.4,z:.1,ry:-.12,lean:.1*k*(1-c),open:mix(ec*1.3,0,c),brow:-.3,raise:1.1-.7*c,lid:mix(-.02,.2,c),smile:mix(-.3,1,c),L:[-.3,.78,.36],R:[.36,.78,.34],Lt:1.2,Rt:-1.2,hy:-.05,lx:mix(0,0,c)},t);
    shot(t,0,1.5,mix(3.3,3.05,k)+.2*c,0,1.34+.0*c,0,31,.012*k*(1-at(t,27.3,.3)),1.55)}}
export function draw(t){for(const o of all)o.visible=false;weed.visible=false;goat.visible=false;let s=SHOTS[0];for(const q of SHOTS)if(t>=q[0]-1e-4)s=q;pu.st.value=1;s[1](t);r.setRenderTarget(RT);r.render(S,cam);r.setRenderTarget(null);r.render(qs,qc)}
window.FILM={S,cam,T,key,rim,hemi,pt,pu};window.draw=draw;window.dispatchEvent(new Event('film-ready'));
