# Sound events for a new reel. Copy, change the times to match your reel, run:
#   PIANO=/tmp/sfxsrc/Meta-open-sound/systems/instruments/meta-piano/ogg python3 sfx_starter.py 20.0 sfx_new.wav
# Rules: human-made samples only, no swish/whoosh, at most about 1.5 sounds per second, quiet.
# Event = (name, time_seconds, volume[, [notes], spread]). Names: pop click thump notif confirm type piano.
import sys, sfx7
from sfx_macros import *   # typing, riser, reveal, ding, click, wheel (see sfx_macros.py)
dur=float(sys.argv[1]) if len(sys.argv)>1 else 20.0
out=sys.argv[2] if len(sys.argv)>2 else 'sfx_new.wav'
LOGO=['C4','E4','G4','B4','D5']
E=[
 ('piano',0.0,.5,['C3','G3','E4'],.03),                                  # soft opening chord with the hook
 *[('piano',0.6+i*.22,.28,[n]) for i,n in enumerate(['C5','E5','G5','C6'])],  # rising notes for steps
 ('pop',2.2,.3),('pop',2.6,.3),                                           # items appearing
 ('click',9.0,.4),('thump',9.02,.3),                                      # a button tap
 ('notif',4.0,.5),                                                        # WhatsApp message
 ('confirm',10.5,.45),                                                    # booking confirmed
 ('piano',dur-3.0,.5,LOGO,.06),                                           # logo / end card chord
]
# Example using the macros (replace the times with your reel's):
# E += [*typing(.3,4),*riser(2.5,3.4),*reveal(3.4),*ding(5.6),*click(7.6),*wheel(8.1,10.0)]
sfx7.build(dur,E,out)
