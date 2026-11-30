# Sound macros: the 6 sounds from the glass reference video (text typing, riser, light reveal, ding, click, wheel),
# built ONLY from human-made samples (sfx/ recordings + real Meta Piano notes). No swish, no synthesis.
# Each macro returns a list of events for sfx7.build(). Times are video seconds.
# Usage:  from sfx_macros import *;  E = [*typing(0.3,5), *riser(2.5,3.4), *reveal(3.4), *ding(5.6), *click(7.6), *wheel(8.1,10.0)]
import random
_r=random.Random(11)

def typing(t,n=4,gap=.11,g=.35):
    """keystroke burst while text is typed: n soft keys, a little uneven (reference: 2 to 3 keys per word)"""
    return [('type',t+i*gap+_r.uniform(-.02,.02),g) for i in range(n)]

def riser(t0,t1):
    """build-up before a reveal: piano notes climbing and speeding up (reference riser rises for ~0.9 s), a soft thump lands at t1"""
    notes=['C4','E4','G4','C5','E5','G5','C6']; ev=[]; n=len(notes)
    for i,nt in enumerate(notes):
        k=i/(n-1); ev.append(('piano',t0+(t1-t0)*(k**1.6)*.92,.16+.2*k,[nt]))
    ev.append(('thump',t1,.38)); return ev

def reveal(t):
    """light reveal: one soft high piano note that rings out (the airy tail of the reference), plus a quiet pop"""
    return [('piano',t,.3,['G6']),('pop',t+.02,.22)]

def ding(t):
    """ding: bright bell-like piano note with a long ring (reference: peak then ~1.4 s tail), on a message sent / item done"""
    return [('piano',t,.42,['C7']),('piano',t+.01,.2,['E6'])]

def click(t):
    """click / selection: soft click plus a low thump (reference: a firm click when the first tile lands)"""
    return [('click',t,.42),('thump',t+.02,.3)]

def wheel(t0,t1):
    """wheel: a run of soft ticks that speeds up then slows down while tiles cascade (reference 8.1 to 10.0 s), about 8 ticks per second at the fastest"""
    ev=[];t=t0;total=t1-t0
    while t<t1:
        k=(t-t0)/total; speed=1+7*(1-abs(2*k-1))     # 1 -> 8 -> 1 ticks per second shape
        ev.append(('pop',t,.2)); t+=1/max(2.5,speed)
    return ev
