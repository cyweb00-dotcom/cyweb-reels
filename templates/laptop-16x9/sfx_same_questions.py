# Sound for "same questions" reel (no voice): chill, human-made (recordings + real piano), A minor pentatonic notes.
import sfx7
from sfx_macros import *
LOGO=['C4','E4','G4','B4','D5']
E=[('piano',.15,.4,['A2','E3','A3'],.05),
 ('notif',.25,.4),('pop',.85,.3),('pop',1.45,.3),
 *[('pop',t,.22) for t in (2.65,3.15,3.65,3.9)],
 *typing(4.9,4,.3),('piano',4.95,.22,['A3']),
 *riser(6.45,7.25),*reveal(7.3),
 ('pop',8.95,.3),('piano',9.4,.28,['A4']),('piano',9.8,.28,['C5']),('piano',10.2,.28,['D5']),
 ('pop',10.9,.25),('pop',11.35,.3),('piano',11.4,.3,['E5']),
 ('pop',13.5,.3),*click(15.0),('pop',15.35,.25),
 ('pop',16.25,.25),('notif',16.85,.4),
 ('pop',18.5,.3),*wheel(18.65,19.8),
 ('pop',20.25,.3),('piano',20.3,.28,['D5']),('notif',20.5,.4),
 ('pop',22.0,.25),*ding(22.55),('confirm',22.9,.4),
 ('pop',24.45,.3),('piano',24.5,.28,['A5']),
 *[('piano',26.3+i*.09,.22,[n]) for i,n in enumerate(['A4','C5','D5','E5'])],
 *[('pop',26.9+i*.22,.25) for i in range(5)],
 ('piano',28.5,.45,LOGO,.07),('pop',28.95,.3),('pop',29.4,.3)]
sfx7.build(32.0,E,'sfx_same_questions.wav')
