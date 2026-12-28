import numpy as np
from scipy.optimize import least_squares
f=1620.; cy=540.; Hg=1.6256
rows=np.array([602,615,627,640,653,666,681,697,714,732,750,770,793,817,845,880,910,945,980,1015,1055],float)
w=np.ones(len(rows)); w[15:]=0.5   # blurrier near zone
k=np.arange(len(rows))
def resid(u):
    hc,th,Z0,d=u
    Z=Z0+k*d
    r1=(cy+f*np.tan(np.arctan(hc/Z)-th)-rows)*w
    Zg=hc/np.tan(th+np.arctan((608-cy)/f))
    r2=[(hc-Zg*np.tan(th+np.arctan((215-cy)/f))-Hg)*3]
    return np.concatenate([r1,r2])
r=least_squares(resid,[0.7,0.06,6.5,0.5],bounds=([0.2,-0.3,1.0,0.2],[2.0,0.3,40,0.9]))
hc,th,Z0,d=r.x
rms=np.sqrt((((cy+f*np.tan(np.arctan(hc/(Z0+k*d))-th))-rows)**2).mean())
print('COUNTED-TIE FIT: h_cam=%.3f m pitch=%.2f deg Z0=%.2f m d_tie=%.3f m rms=%.2f px'%(hc,np.degrees(th),Z0,d,rms))
Zg=hc/np.tan(th+np.arctan((608-cy)/f))
print('girl Z=%.2f m'%Zg)
for yf,yc,lab in [(484,340,'MAN P3'),(485,339,'MAN P4*')]:
    Zm=hc/np.tan(th+np.arctan((yf-cy)/f))
    Hm=hc-Zm*np.tan(th+np.arctan((yc-cy)/f))
    print('%s: Z=%.2f m H=%.3f m (%.2f ft)'%(lab,Zm,Hm,Hm*3.28084))
# tie count between girl and man implied
print('implied ties girl->man: %.1f'%((hc/np.tan(th+np.arctan((484-cy)/f))-Zg)/d))
# sensitivity to row picking +-3px
for shift in (-3,0,3):
    rr=rows+shift
    def resid2(u):
        hc,th,Z0,d=u
        Z=Z0+k*d
        r1=(cy+f*np.tan(np.arctan(hc/Z)-th)-rr)*w
        Zg=hc/np.tan(th+np.arctan((608-cy)/f))
        return np.concatenate([r1,[(hc-Zg*np.tan(th+np.arctan((215-cy)/f))-Hg)*3]])
    r2=least_squares(resid2,[0.7,0.06,6.5,0.5],bounds=([0.2,-0.3,1.0,0.2],[2.0,0.3,40,0.9]))
    hc2,th2,Z02,d2=r2.x
    Zm2=hc2/np.tan(th2+np.arctan((484-cy)/f)); Hm2=hc2-Zm2*np.tan(th2+np.arctan((340-cy)/f))
    print('rows%+dpx: d=%.3f H_man=%.3f Z_man=%.2f'%(shift,d2,Hm2,Zm2))
