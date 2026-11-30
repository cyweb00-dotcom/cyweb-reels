# Sound for the glass demo reel (calm human-made samples + real piano). No swish, no music bed.
import sfx7
LOGO=['C4','E4','G4','B4','D5']
E=[('piano',.35,.5,['C3','G3','E4'],.03),('pop',.4,.3),('pop',.7,.3),
 ('thump',2.5,.3),('pop',2.62,.3),('pop',2.78,.25),('pop',2.92,.25),
 ('piano',2.96,.3,['C5']),('pop',3.0,.25),('piano',4.2,.3,['E5']),('pop',4.24,.25),('piano',5.36,.3,['G5']),('pop',5.4,.25),
 ('pop',7.0,.3),('piano',7.11,.3,['C6']),
 ('type',7.3,.35),('type',7.55,.35),('type',7.85,.35),('type',8.1,.35),
 ('click',8.4,.4),('thump',8.42,.3),('confirm',8.9,.4),('piano',9.28,.3,['E6']),('notif',9.3,.5),('pop',9.45,.3),
 *[('piano',11.2+i*.1,.24,[n]) for i,n in enumerate(['C5','D5','E5','G5','C6','E6','G6','C7'])],
 *[('pop',11.2+i*.2,.25) for i in range(7)],('pop',11.95,.3),
 ('piano',12.95,.5,LOGO,.06),('pop',13.3,.35),('pop',13.75,.35)]
sfx7.build(18.4,E,'sfx_glass.wav')
