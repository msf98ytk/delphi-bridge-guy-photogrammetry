import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import numpy as np, os
D=ROOT+'/analysis/selected'
O='/tmp/opencode/zooms'; os.makedirs(O,exist_ok=True)
def z(src,box,fac,out):
    im=Image.open(os.path.join(D,src)).convert('RGB').crop(box)
    im.resize((im.width*fac,im.height*fac),Image.LANCZOS).save(os.path.join(O,out),quality=95)
    print(out,im.size)
z('P3_0043_t11.4083_upright.png',(560,440,760,570),6,'z_P3_manfeet.jpg')
z('P4_0061_t12.0083_upright.png',(1080,410,1280,540),6,'z_P4_manfeet.jpg')
z('M2_0073_t12.4083_upright.png',(780,550,980,690),6,'z_M2_manfeet.jpg')
z('P3_0043_t11.4083_upright.png',(360,540,560,660),6,'z_P3_girlfeet.jpg')
z('P3_0043_t11.4083_upright.png',(430,470,700,620),4,'z_P3_deckstrip.jpg')
# tie intensity profile along girl-feet -> man-feet -> beyond
a=np.asarray(Image.open(D+'/P3_0043_t11.4083_upright.png').convert('L')).astype(float)
p0=np.array([460,602.]); p1=np.array([645,505.]); p2=np.array([700,478.])
pts=[]; vals=[]
for t in np.linspace(0,1,240):
    p=p0+t*(p1-p0); x,y=p
    x0,y0=int(x),int(y); fx,fy=x-x0,y-y0
    v=(a[y0,x0]*(1-fx)*(1-fy)+a[y0,x0+1]*fx*(1-fy)+a[y0+1,x0]*(1-fx)*fy+a[y0+1,x0+1]*fx*fy)
    pts.append(t); vals.append(v)
vals=np.array(vals)
# smooth
k=np.ones(3)/3; sm=np.convolve(vals,k,mode='same')
# local minima (dark tie gaps)
mins=[]
for i in range(2,len(sm)-2):
    if sm[i]<=sm[i-1] and sm[i]<sm[i+1] and sm[i]<sm[i-2] and sm[i]<sm[i+2]:
        mins.append((pts[i],sm[i]))
print('minima t-positions:',[round(m[0],3) for m in mins])
d=np.diff([m[0] for m in mins])
print('gaps t:',[round(x,3) for x in d])
np.save('/tmp/opencode/tieprofile.npy',np.array([pts,vals]).T)
