# Sound for "What does your customer see first?" (chill, human-made: recordings + real piano; macros from SOUND-MAP.md)
import sfx7
from sfx_macros import *
LOGO=['C4','E4','G4','B4','D5']
E=[('piano',.4,.45,['C3','G3','E4'],.04),
 *typing(.4,3,.3),*typing(1.3,3,.3),
 ('pop',2.35,.3),
 ('pop',2.67,.3),('piano',2.7,.3,['C5']),('pop',3.57,.3),('piano',3.6,.3,['E5']),('pop',4.58,.3),('piano',4.6,.3,['G5']),
 *click(5.0),
 *ding(7.25),('piano',8.95,.26,['E3']),('pop',8.97,.25),
 *riser(9.1,9.86),*reveal(9.9),*wheel(10.05,10.9),
 ('pop',10.55,.25),('pop',11.05,.25),('pop',11.55,.25),
 ('pop',12.45,.3),('pop',12.68,.3),
 *[('piano',14.0+i*.09,.22,[n]) for i,n in enumerate(['C5','E5','G5','C6'])],
 *[('pop',14.5+i*.22,.25) for i in range(5)],
 ('piano',16.1,.45,LOGO,.07),('pop',16.45,.3),('pop',16.9,.3)]
sfx7.build(21.6,E,'sfx_see_first.wav')
