# Sound for the problem-and-fix reel: chill, human-made (recordings + real piano), macros from SOUND-MAP.md
import sfx7
from sfx_macros import *
LOGO=['C4','E4','G4','B4','D5']
E=[('piano',.35,.4,['A2','E3','C4'],.05),
 *typing(.4,3,.3),*typing(1.4,3,.3),
 ('notif',1.05,.5),
 ('piano',2.97,.3,['E3']),
 *[('pop',t,.15) for t in (3.0,3.35,3.7,4.05,4.4)],
 ('pop',4.45,.3),('pop',4.8,.3),('piano',4.85,.22,['G3']),
 ('piano',6.5,.3,['A2']),
 *riser(7.35,8.1),*reveal(8.15),
 ('pop',9.35,.3),('piano',9.45,.3,['C5']),
 *click(10.6),
 ('pop',11.5,.25),('piano',11.9,.3,['E5']),('piano',12.78,.3,['G5']),('piano',14.38,.3,['C6']),('piano',15.68,.3,['E6']),
 ('pop',12.3,.25),('notif',12.97,.4),('pop',14.45,.25),('pop',15.2,.25),('confirm',15.85,.45),
 *ding(17.5),('pop',18.2,.3),('piano',18.22,.25,['E5']),('pop',18.6,.3),('piano',18.62,.25,['G5']),('pop',19.0,.3),('piano',19.02,.25,['C6']),
 *[('piano',19.7+i*.09,.22,[n]) for i,n in enumerate(['C5','E5','G5','C6'])],
 *[('pop',20.0+i*.2,.25) for i in range(5)],
 ('piano',21.0,.45,LOGO,.07),('pop',21.4,.3),('pop',21.85,.3)]
sfx7.build(26.8,E,'sfx_problem_fix.wav')
