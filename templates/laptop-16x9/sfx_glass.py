# Sound for the glass demo reel: chill, human-made (recordings + real piano), built with sfx_macros.
import sfx7
from sfx_macros import *
LOGO=['C4','E4','G4','B4','D5']
E=[('piano',.35,.45,['C3','G3','E4'],.04),
 ('pop',.45,.3),('pop',.75,.3),
 ('pop',2.62,.3),('pop',2.8,.25),
 ('piano',2.96,.3,['C5']),('piano',4.2,.3,['E5']),('piano',5.36,.3,['G5']),
 ('pop',7.0,.3),('piano',7.11,.3,['C6']),
 *typing(7.3,4,.26),
 *click(8.4),*ding(8.9),
 ('piano',9.28,.3,['E6']),('notif',9.3,.5),
 *riser(10.3,11.15),*reveal(11.15),*wheel(11.3,12.6),('pop',11.95,.3),
 ('piano',12.95,.45,LOGO,.07),('pop',13.3,.3),('pop',13.75,.3)]
sfx7.build(18.4,E,'sfx_glass.wav')
