"""Cut the main thing out of ONE real photo. python3 cut.py photo.jpg
Writes tex/b.png (studio version, brighter), tex/b0.png (as in the photo), tex/d.png (depth for the 3D shape), tex/photo.jpg (the owner's snapshot, 1200 px wide)
and prints where the thing sits in photo.jpg, needed for the moment it lifts out of the chat. Look at tex/b.png on a bright colour: no holes, no leftovers of the background."""
import sys,numpy as np,cv2
from PIL import Image
from rembg import remove,new_session
im=Image.open(sys.argv[1]).convert('RGB');im=im.resize((2400,int(2400*im.height/im.width)),3)
a=np.array(remove(im,session=new_session('isnet-general-use')))[...,3]/255.
m=(a>.6).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((25,25),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8));m=cv2.erode(m,np.ones((5,5),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+s[1:,4].argmax()).astype(np.uint8);al=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.2)
y,x=np.where(m);p=20;x0,x1,y0,y1=max(0,x.min()-p),x.max()+p,max(0,y.min()-p),y.max()+p
rgb=np.array(im).astype(np.float32)/255;g=np.clip((rgb**.8-.5)*1.1+.52,0,1);h=cv2.cvtColor((g*255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.1,0,255);g=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB)
def save(c,f):
    o=Image.fromarray(np.dstack([c,(al*255).astype(np.uint8)])[y0:y1,x0:x1]);o.resize((1400,int(1400*o.height/o.width)),3).save(f)
save(g,'tex/b.png');save((rgb*255).astype(np.uint8),'tex/b0.png')
d=cv2.distanceTransform(m,cv2.DIST_L2,5)[y0:y1,x0:x1];w=x1-x0;d=np.sqrt(np.clip(1-(1-np.clip(d/(w*.3),0,1))**2,0,1)).astype(np.float32);d=cv2.GaussianBlur(d,(0,0),14);Image.fromarray((d*255).astype(np.uint8)).resize((256,int(256*d.shape[0]/d.shape[1]))).save('tex/d.png')
H=min(im.height,2850);cy=(y0+y1)//2;T=int(min(max(0,cy-H*.53),im.height-H));S=Image.fromarray((np.clip(rgb**1.05*.93+.02,0,1)*255).astype(np.uint8)).crop((0,T,2400,T+H));S.resize((1200,H//2),3).save('tex/photo.jpg',quality=92)
k=296/2400;print(f'in the chat bubble (photo 296 dp wide): left {x0*k:.1f}, top {(y0-T)*k:.1f}, width {(x1-x0)*k:.1f} dp. In scene.html these are the numbers 63.8, 85.1 and 200 (bx, by, bw) and 177.8 / 184.7 (centre x+14, centre y) for the lift.')
