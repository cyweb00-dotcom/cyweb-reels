# human.js with a joint meter inside, for joints.js
s=open('human.js').read();a="const cu=(a.i==0?p.Lc:p.Rc)";assert s.count(a)==1
s=s.replace(a,"""if(window.STAT){const dg=57.2958,ue=u.clone().applyQuaternion(cq.clone().invert()).normalize(),rq=q1.clone().invert().multiply(q2),ax0=a.df.clone().normalize(),tw2=2*Math.atan2(rq.x*ax0.x+rq.y*ax0.y+rq.z*ax0.z,rq.w)*dg;window.STAT.push({who:o.who,t,arm:a.s,rest,elbow:u.angleTo(f)*dg,twist:((tw2+540)%360)-180,back:-ue.z,cross:-s*ue.x,miss:Tg.distanceTo(Sg.clone().add(d)),yaw:Math.abs(hy)*dg,nod:hx*dg,roll:hz*dg})}
      """+a,1);open('human/human_stat.js','w').write(s)
