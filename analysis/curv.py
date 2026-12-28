import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
D=ROOT+'/analysis/selected'
im=np.asarray(Image.open(D+'/P3_0043_t11.4083_upright.png').convert('L')).astype(float)
H,W=im.shape; gy=np.gradient(im,axis=0)
def snap_pts(p0,p1,half=8):
    p0=np.array(p0,float); p1=np.array(p1,float); d=p1-p0; pts=[]
    for t in np.linspace(0.05,0.95,80):
        b=p0+t*d; x=int(round(b[0])); yc=b[1]
        ys=np.arange(int(yc-half),int(yc+half+1)); ys=ys[(ys>2)&(ys<H-2)]
        if x<2 or x>W-2: continue
        w=np.abs(gy[ys,x])
        if w.max()<8: continue
        pts.append((x,(ys*w).sum()/w.sum()))
    return np.array(pts)
for name,seed in [('LEFT',((60,760),(620,432))),('RIGHT',((640,1000),(762,470)))]:
    P=snap_pts(*seed)
    for _ in range(3):
        A=np.c_[P[:,0],np.ones(len(P))]; s=np.linalg.lstsq(A,P[:,1],rcond=None)[0]
        r=P[:,1]-A@s; sig=max(1.0,np.std(r)); P=P[np.abs(r)<2.5*sig]
    A=np.c_[P[:,0],np.ones(len(P))]; lin=np.linalg.lstsq(A,P[:,1],rcond=None)[0]
    rl=P[:,1]-A@lin
    Q=np.c_[P[:,0]**2,P[:,0],np.ones(len(P))]; quad=np.linalg.lstsq(Q,P[:,1],rcond=None)[0]
    rq=P[:,1]-Q@quad
    print(f'{name}: n={len(P)} linear rms={np.sqrt((rl**2).mean()):.2f}px quad rms={np.sqrt((rq**2).mean()):.2f}px quad coeff={quad[0]:.2e}')
    # residual pattern vs x (systematic curvature?)
    order=np.argsort(P[:,0]); rr=rl[order]; xx=P[order,0]
    print('   resid by quintile:',[round(float(rr[i::5].mean()),2) for i in range(5)])
