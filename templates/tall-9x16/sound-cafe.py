import sys
from soundkit import *
from voice import speak
V=sys.argv[1] if len(sys.argv)>1 else 'bm_george'
T=[('Your café is open.',.05,1.33),('Nobody can find it.',1.45,1.28),('He searches,',2.78,.86),('coffee near me.',3.7,1.2),('No hours.',5.0,.95),('No menu.',6.0,.95),('No photos.',7.0,.97),('So he goes next door.',8.0,1.45),('Now, with your own website.',9.55,1.42),('Your hours.',11.0,.95),('Your menu.',12.0,.95),('One tap for directions.',13.0,1.45),('And he walks in.',14.5,1.3),('Want a website like this?',16.03,1.2),('Comment website,',17.25,1.0),('or send us a dee em',18.27,1.52),("and we'll contact you.",19.85,1.4)]
PH=speak('vc-'+V,T,V)
fx=[('pop2',.02,.3),('thump',1.46,.6),('switch',1.45,.16),('pop3',2.64,.34),('pop1',3.0,.2),*typing(3.62,14,.62),('click',4.4,.34),('pop2',4.87,.34)]
for a in (5,6,7): fx+=[('pop3',a-.02,.3),('thump',a+.13,.55)]
fx+=[('pop1',7.97,.34),('click',8.95,.45),('confirm',9.0,.24),('pop2',9.44,.3),('pop3',9.66,.42),('thump',10.0,.5),('pop2',10.94,.4),('pop1',11.42,.3),('pop2',11.94,.4),*[('pop3',12.1+i*.12,.17+.03*i) for i in range(3)],
 ('pop2',12.94,.4),('thump',13.12,.3),('click',13.55,.5),('confirm',14.22,.26),('pop2',14.44,.34),*[('pop3',a,.24) for a in (14.62,14.76,14.9)],('notif',14.93,.34),('thump',15.92,.7),('pop1',17.3,.36),*typing(17.52,7,.4),('click',18.02,.5),('pop2',18.26,.38),('pop1',19.7,.36)]
build('mix-cafe.wav',22.0,None,PH,fx,'C Am F Am G C G F Am F C',drop=(5,8),quiet=15.9,climb=10.0,logo_at=19.7)
