// Shape grammar: a few building rules, applied again and again, make a whole village of different houses.
// A rule gets a box (x,y,z = middle of its floor; w,h,d = size) and replaces it with smaller boxes until only real parts are left.
import * as T from './assets/three.module.js';
export function village(parent,plots,seed=3){
  let n=seed;const rnd=()=>{n=(n*16807)%2147483647;return n/2147483647},pick=(...a)=>a[Math.floor(rnd()*a.length)],parts=[],tri=[];for(let i=0;i<9;i++)rnd();
  const put=(c,x,y,z,w,h,d)=>parts.push([c,x,y+h/2,z,w,h,d]);
  const split=(w,min)=>{const k=Math.max(1,Math.floor(w/min+rnd()*.4));return[...Array(k)].map((_,i)=>[(i+.5)/k*w-w/2,w/k])};
  const R={
    house(b){const f=rnd()<.45?2:1,h=1.5+rnd()*.25,s={wall:pick('#fffaf0','#fff3dc','#f7e3c4','#fbeee6','#efe0c8'),wood:pick('#1f6fd0','#2f8f83','#8a4a2f','#3f7d4a','#b8462f')};for(let i=0;i<f;i++)R.floor({...b,y:i*h,h,i,last:i==f-1,w:b.w*(i?.86+.14*Math.round(rnd()):1)},s);R[pick('flat','gable','gable')]({...b,y:f*h},s);if(rnd()<.5)R.annex(b,s)},
    annex(b,s){const q=pick(-1,1),w=b.w*.42;R.floor({x:b.x+q*(b.w/2+w/2-.05),y:0,z:b.z-.2,w,h:1.25,d:b.d*.7,i:1,last:true},s);R.flat({x:b.x+q*(b.w/2+w/2-.05),y:1.25,z:b.z-.2,w,d:b.d*.7},s)},
    floor(b,s){put(s.wall,b.x,b.y,b.z,b.w,b.h,b.d);const B=split(b.w,1.05),door=b.i==0?Math.floor(rnd()*B.length):-1,bal=b.i&&b.last&&b.w>2.4&&rnd()<.7?Math.floor(rnd()*B.length):-1;B.forEach(([x,w],i)=>R[i==door?'door':i==bal?'balcony':'window']({x:b.x+x,y:b.y,z:b.z+b.d/2,w,h:b.h},s))},
    door(b,s){put('#ffffff',b.x,b.y,b.z+.01,.66,1.2,.06);put(s.wood,b.x,b.y,b.z+.03,.54,1.13,.07);put('#e6d7b5',b.x,b.y,b.z+.16,.8,.07,.3);if(rnd()<.5)R.awning({...b,y:b.y+1.24},s)},
    awning(b,s){for(let i=0;i<5;i++)put(i%2?'#ffffff':s.wood,b.x-.36+i*.18,b.y,b.z+.2,.18,.05,.42)},
    window(b,s){const w=Math.min(.5,b.w*.45),h=.6,y=b.y+b.h*.42;put('#ffffff',b.x,y-.04,b.z+.01,w+.1,h+.08,.05);put('#2d4160',b.x,y,b.z+.03,w,h,.05);put('#ffffff',b.x,y,b.z+.05,.03,h,.05);if(rnd()<.8)for(const q of[-1,1])put(s.wood,b.x+q*(w/2+w*.28),y-.02,b.z+.04,w*.46,h+.04,.05);if(rnd()<.45)R.flowers({x:b.x,y:y-.14,z:b.z+.1,w},s)},
    flowers(b){put('#b5573a',b.x,b.y,b.z,b.w,.1,.14);for(let i=0;i<5;i++)put(pick('#e0218a','#f04fa8','#e8402f','#3e8e41'),b.x-b.w*.4+i*b.w*.2,b.y+.08,b.z+.02,.1,.07+.06*rnd(),.1)},
    balcony(b,s){R.door({...b,y:b.y+.05},{...s});put('#efe3cb',b.x,b.y,b.z+.28,b.w*.95,.07,.56);put(s.wood,b.x,b.y+.5,b.z+.54,b.w*.95,.05,.05);for(let i=0;i<8;i++)put(s.wood,b.x-b.w*.44+i*b.w*.126,b.y+.05,b.z+.54,.03,.46,.03)},
    flat(b,s){put('#ffffff',b.x,b.y,b.z,b.w+.16,.13,b.d+.16);if(rnd()<.6){const x=b.x+(rnd()-.5)*b.w*.5;for(const q of[-.2,.2])put('#8b8f98',x+q,b.y+.1,b.z,.04,.4,.3);put('#f4f4f2',x,b.y+.45,b.z,.7,.3,.32)}},
    gable(b){const h=.55+rnd()*.3;tri.push([pick('#c8613a','#b9502f','#d0764a'),b.x,b.y,b.z,b.w+.3,h,b.d+.34]);if(rnd()<.6)put('#f3e6d0',b.x+b.w*.25,b.y+h*.3,b.z-.1,.24,h*.95,.24)},
  };
  const g=new T.Group();parent.add(g);
  for(const[x,z,ry,w,d]of plots){const a=parts.length,b=tri.length;R.house({x:0,y:0,z:0,w,d});for(const p of[...parts.slice(a),...tri.slice(b)])p.at=[x,z,ry]}
  const roof=new T.BufferGeometry();{const v=[[-.5,0,.5],[.5,0,.5],[.5,0,-.5],[-.5,0,-.5],[-.5,1,0],[.5,1,0]],f=[[0,1,5],[0,5,4],[2,3,4],[2,4,5],[1,2,5],[3,0,4],[0,3,2],[0,2,1]];roof.setAttribute('position',new T.Float32BufferAttribute(f.flat().flatMap(i=>v[i]),3));roof.computeVertexNormals()}
  const make=(geo,L)=>{const q=new T.InstancedMesh(geo,new T.MeshStandardMaterial({roughness:.9}),L.length),m=new T.Matrix4(),o=new T.Matrix4(),c=new T.Color();L.forEach((p,i)=>{const[X,Z,ry]=p.at;o.makeRotationY(ry).setPosition(X,0,Z);m.makeScale(p[4],p[5],p[6]).setPosition(p[1],p[2],p[3]).premultiply(o);q.setMatrixAt(i,m);q.setColorAt(i,c.set(p[0]))});q.castShadow=q.receiveShadow=true;q.frustumCulled=false;g.add(q)};
  make(new T.BoxGeometry(1,1,1),parts);if(tri.length)make(roof,tri);return g}
