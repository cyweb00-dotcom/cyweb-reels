# Sound for the mixed WhatsApp reel: calm recorded sounds + real piano notes. No swish, no music bed.
import sfx7
LOGO=['C4','E4','G4','B4','D5']
B=[('piano',0,.55,['C3','G3','E4'],.03),*[('piano',.55+i*.22,.28,[n]) for i,n in enumerate(['C5','D5','E5','G5'])],
   ('pop',2.12,.3),('pop',2.45,.3),
   ('thump',3.35,.4),('piano',3.4,.3,['G5']),('pop',3.55,.35),('notif',3.75,.55),('pop',3.82,.3),('pop',4.12,.3),('pop',4.5,.25),
   ('pop',4.78,.3),('piano',5.45,.4,['C2','C3']),
   ('piano',6.75,.3,['E6','G6'],.2),
   *[('piano',7.0+i*.3,.28,[n]) for i,n in enumerate(['C5','E5','G5'])],
   ('pop',8.2,.35),('click',9.95,.4),('thump',9.97,.3),('pop',10.07,.3),('pop',10.55,.4),('confirm',10.95,.45),('pop',11.2,.35),
   *[('piano',12.07+i*.16,.3,[n]) for i,n in enumerate(['C5','E5','G5','C6'])],
   *[('piano',13.05+i*.1,.24,[n]) for i,n in enumerate(['C6','E6','G6','C7'])],('pop',13.3,.3),
   *[('pop',13.25+i*.22,.25) for i in range(5)],
   *[('piano',13.9+i*.1,.28,[n]) for i,n in enumerate(['C4','E4','G4','C5','E5','G5','C6'])],
   ('piano',14.72,.5,LOGO,.06),('pop',15.08,.35),('pop',15.53,.35)]
sfx7.build(19.6,B,'sfx_mix.wav')
