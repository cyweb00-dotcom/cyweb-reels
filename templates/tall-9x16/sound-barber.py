import sys
from soundkit import *
from voice import speak
V=sys.argv[1] if len(sys.argv)>1 else 'bm_george'
T=[('Are you open?',.05,.93),('Where are you?',1.0,.97),('Can I book?',2.0,.97),('Same questions.',3.0,1.24),('All day.',4.28,.9),('Forty-seven messages.',5.25,1.7),('One of you.',7.0,.98),('Put the answers on your website.',8.02,1.9),('Hours.',10.02,.93),('Services.',10.98,.97),('Booking.',11.98,.98),('They look.',14.50,.96),('They book.',15.50,.96),('You work.',16.50,1.15),('Want a website like this?',17.72,1.3),('Comment website,',19.05,1.1),('or send us a dee em',20.22,1.52),("and we'll contact you.",21.8,1.4)]
PH=speak('vo-'+V,T,V)
fx=[('notif',.02,.42),('notif',1.0,.42),('notif',2.0,.42),('thump',3.0,.5)]
fx+=[('pop3',3.12+i*.21,.2+.012*i) for i in range(9)]
fx+=[('pop2',5.12,.34),*[('tick',5.25+i*.075,.16) for i in range(8)],('thump',5.92,.6),('pop1',7.0,.3),('pop2',8.03,.42),('click',9.28,.5),('pop1',9.46,.34),('thump',9.62,.5),('pop2',10.0,.3),
 ('pop3',10.08,.34),('pop3',11.0,.34),('pop3',12.0,.34),('click',12.64,.45),*[('tick',12.76+.05*i+.0022*i*i,.2) for i in range(11)],('click',13.64,.5),('pop2',13.74,.3),('confirm',14.06,.32),('pop1',14.6,.36),('pop1',15.56,.36),('confirm',15.82,.22),('pop1',16.56,.36),('thump',17.48,.7),
 ('pop1',19.1,.36),*typing(19.32,7,.4),('click',19.82,.5),('pop2',20.24,.38),('pop1',21.62,.36)]
build(f'mix-{V}.wav',24.0,None,PH,fx,'Am F Am F C G F G Am F C C',drop=(4,8),quiet=17.4,climb=8.0,logo_at=21.62)
