import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.optimize import least_squares
D=ROOT+'/analysis/selected'
a=np.asarray(Image.open(D+'/P3_0043_t11.4083_upright.png').convert('L')).astype(float)
# centerline x(y) from fitted rail lines
xl=lambda y:(798.02-y)/0.5927173
xr=lambda y:(3769.754-y)/4.3301223
ys=np.arange(545,1075,1.0)
prof=[]
for y in ys:
    xc=(xl(y)+xr(y))/2
    x=int(round(xc)); yi=int(y)
    prof.append(a[yi-1:yi+2, x-2:x+3].mean())
prof=np.array(prof)
# detect dark minima (tie gaps)
mins=[]
for i in range(3,len(prof)-3):
    if prof[i]<=prof[i-1] and prof[i]<prof[i+1] and prof[i]<prof[i-3] and prof[i]<prof[i+3] and prof[i]<prof[i-2] and prof[i]<prof[i+2]:
        mins.append(ys[i])
# merge close
rows=[]
for m in mins:
    if rows and m-rows[-1]<4: 
        if prof[int(m)-545]<prof[int(rows[-1])-545]: rows[-1]=m
    else: rows.append(m)
print('tie rows y:',[round(r,1) for r in rows])
print('spacings:',[round(rows[i+1]-rows[i],1) for i in range(len(rows)-1)])
f=1620.; cy=540.; Hg=1.6256
rows=np.array(rows)
def model(u):
    hc,th,Z0,d=u
    k=np.arange(len(rows))
    Z=Z0+k*d
    return cy+f*np.tan(np.arctan(hc/Z)-th)
def resid(u):
    hc,th,Z0,d=u
    r1=model(u)-rows
    Zg=Z0+ (608-rows[0])/ (rows[1]-rows[0]) *d  # approx girl index; refine below
    # girl feet at y=608: solve Z_g directly from model inverse
    ab=th+np.arctan((608-cy)/f); Zg=hc/np.tan(ab)
    at=th+np.arctan((215-cy)/f)
    r2=[hc-Zg*np.tan(at)-Hg]
    return np.concatenate([r1,r2])
r=least_squares(resid,[0.7,0.06,5.0,0.48],bounds=([0.2,-0.3,1.0,0.2],[2.0,0.3,30,0.9]))
hc,th,Z0,d=r.x
print('fit: h_cam=%.3f pitch=%.3fdeg Z0=%.2f d_tie=%.3f rms=%.2fpx'%(hc,np.degrees(th),Z0,d,np.sqrt((model(r.x)-rows)**2).mean()))
ab=th+np.arctan((608-cy)/f); Zg=hc/np.tan(ab)
at=th+np.arctan((215-cy)/f); Hg_fit=hc-Zg*np.tan(at)
print('girl: Z=%.2f H=%.3f (fixed 1.6256)'%(Zg,Hg_fit))
mb=th+np.arctan((484-cy)/f); Zm=hc/np.tan(mb)
mt=th+np.arctan((340-cy)/f); Hm=hc-Zm*np.tan(mt)
print('MAN: Z=%.2f m  H=%.3f m  (%.2f ft)'%(Zm,Hm,Hm*3.28084))
# sensitivity: d_tie fixed variants
for dfix in (0.40,0.45,0.495,0.55,0.60):
    def resid2(u):
        hc,th,Z0=u
        k=np.arange(len(rows)); Z=Z0+k*dfix
        r1=cy+f*np.tan(np.arctan(hc/Z)-th)-rows
        ab=th+np.arctan((608-cy)/f); Zg=hc/np.tan(ab)
        at=th+np.arctan((215-cy)/f)
        return np.concatenate([r1,[hc-Zg*np.tan(at)-Hg]])
    r2=least_squares(resid2,[0.7,0.06,5.0],bounds=([0.2,-0.3,1.0],[2.0,0.3,30]))
    hc2,th2,Z02=r2.x
    ab=th2+np.arctan((484-cy)/f); Zm2=hc2/np.tan(ab)
    mt=th2+np.arctan((340-cy)/f); Hm2=hc2-Zm2*np.tan(mt)
    print('d=%.3f -> H_man=%.3f Z_man=%.2f rms=%.2f'%(dfix,Hm2,Zm2,np.sqrt((cy+f*np.tan(np.arctan(hc2/(Z02+np.arange(len(rows))*dfix))-th2)-rows)**2).mean()))
