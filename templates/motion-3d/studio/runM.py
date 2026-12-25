exec(open('/tmp/hon/setB.py').read());pose(9)
S.render.resolution_x=1080;S.render.resolution_y=1350;cam.dof.use_dof=True
for n,l,t,a,f in(('M1',(2.0,-3.0,.55),(.03,0,.62),19,1.6),('M2',(-1.7,-2.6,2.75),(0,0,.62),25,2.4),('M3',(-.95,-2.1,1.08),(-.05,0,.74),24,1.4)):
    co.location=l;co.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();cam.angle=math.radians(a);cam.dof.focus_distance=(Vector(l)-Vector((t[0],-.40,t[2]))).length;cam.dof.aperture_fstop=f/2
    shot(f'/tmp/hon/r/{n}.png',int(sys.argv[1]),int(sys.argv[2]))
