import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from scipy.optimize import least_squares
D=ROOT+'/analysis/selected'
im=np.asarray(Image.open(D+'/P3_0043_t11.4083_upright.png').convert('L')).astype(float)
H,W=im.shape; gy=np.gradient(im,axis=0); gx=np.gradient(im,axis=1)
def snap(p0,p1,perp,half=6):
    p0=np.array(p0,float); p1=np.array(p1,float); d=p1-p0; pts=[]
    for t in np.linspace(0.1,0.9,50):
        b=p0+t*d
        if perp=='y':
            x=int(round(b[0])); yc=b[1]
            ys=np.arange(int(yc-half),int(yc+half+1)); ys=ys[(ys>2)&(ys<H-2)]
            if x<2 or x>W-2: continue
            w=np.abs(gy[ys,x])
            if w.max()<8: continue
            pts.append((x,(ys*w).sum()/w.sum()))
        else:
            y=int(round(b[1])); xc=b[0]
            xs=np.arange(int(xc-half),int(xc+half+1)); xs=xs[(xs>2)&(xs<W-2)]
            if y<2 or y>H-2: continue
            w=np.abs(gx[y,xs])
            if w.max()<8: continue
            pts.append((xx:=(xs*w).sum()/w.sum(),y))
    P=np.array(pts)
    for _ in range(3):
        if perp=='y':
            A=np.c_[P[:,0],np.ones(len(P))]; s=np.linalg.lstsq(A,P[:,1],rcond=None)[0]
            r=P[:,1]-A@s
        else:
            A=np.c_[P[:,1],np.ones(len(P))]; s=np.linalg.lstsq(A,P[:,0],rcond=None)[0]
            r=P[:,0]-A@s
        P=P[np.abs(r)<2.5*max(1.0,np.std(r))]
    if perp=='y':
        A=np.c_[P[:,0],np.ones(len(P))]; m,c=np.linalg.lstsq(A,P[:,1],rcond=None)[0]
        return ('y',m,c,len(P))
    A=np.c_[P[:,1],np.ones(len(P))]; m,c=np.linalg.lstsq(A,P[:,0],rcond=None)[0]
    return ('x',m,c,len(P))
def line_pt(L,t):
    k,m,c,n=L
    return np.array([t,m*t+c]) if k=='y' else np.array([m*t+c,t])
def inter(L1,L2):
    # solve param intersection
    p1=line_pt(L1,0); p2=line_pt(L1,100); q1=line_pt(L2,0); q2=line_pt(L2,100)
    d1=p2-p1; d2=q2-q1
    A=np.array([d1,-d2]).T; b=q1-p1
    t,s=np.linalg.solve(A,b); return p1+t*d1
right=snap((640,1000),(762,470),'y',8)
plat=snap((770,483),(880,505),'y',6)   # platform long edge (parallel to rails)
left=snap((60,760),(620,432),'y',8)
print('right',right,'platform',plat,'left',left)
VPb2=inter(right,plat); VPb1=inter(right,left)
print('VP via right+platform:',VPb2.round(1),' VP via right+left:',VPb1.round(1))
ties=[(-0.08871,988.1),(-0.08565,884.4),(-0.08711,780.3),(-0.09367,704.4),(-0.09390,633.2),(-0.10451,581.9),(-0.11201,557.1)]
A=np.array([[m,-1] for m,c in ties]); b=np.array([-c for m,c in ties])
VPt=np.linalg.lstsq(A,b,rcond=None)[0]
for name,VP in [('plat',VPb2),('left',VPb1)]:
    mh=(VPt[1]-VP[1])/(VPt[0]-VP[0]); ch=VP[1]-mh*VP[0]
    print(name,'horizon y@960=%.1f roll=%.2fdeg'%(mh*960+ch,np.degrees(np.arctan(mh))))
    f=1620.; Hg=1.6256; cx,cy=960,540
    rho=np.arctan(mh); theta=np.arctan(-(mh*cx+ch-cy)*np.cos(rho)/f)
    def lev(p): return -(p[0]-cx)*np.sin(rho)+(p[1]-cy)*np.cos(rho)
    ybg,ytg,ybm,ytm=map(lev,[(460,608),(460,175),(645,484),(645,390)])
    # platform-anchored: Z_m fixed 28 m; solve hc,theta,Zg from girl feet/head + man feet
    def resid(u):
        hc,th,Zg=u
        return [f*np.tan(np.arctan(hc/Zg)-th)-ybg, f*np.tan(np.arctan((hc-Hg)/Zg)-th)-ytg,
                f*np.tan(np.arctan(hc/28.0)-th)-ybm]
    r=least_squares(resid,[0.6,0.05,6.0],bounds=([0.2,-0.2,1],[2.0,0.3,60]))
    hc,th,Zg=r.x
    Hm=hc-28.0*np.tan(th+np.arctan(ytm/f))
    print('   anchored Z_m=28: h_cam=%.2f pitch=%.2f Z_g=%.2f H_man=%.3f resid=%.1fpx'%(hc,np.degrees(th),Zg,Hm,np.abs(r.fun).max()))
    for Zm in (24,26,30,32):
        def resid2(u):
            hc,th,Zg=u
            return [f*np.tan(np.arctan(hc/Zg)-th)-ybg, f*np.tan(np.arctan((hc-Hg)/Zg)-th)-ytg,
                    f*np.tan(np.arctan(hc/Zm)-th)-ybm]
        r2=least_squares(resid2,[0.6,0.05,6.0],bounds=([0.2,-0.2,1],[2.0,0.3,60]))
        hc2,th2,Zg2=r2.x; Hm2=hc2-Zm*np.tan(th2+np.arctan(ytm/f))
        print('   Z_m=%d: H_man=%.3f h_cam=%.2f pitch=%.2f resid=%.1f'%(Zm,Hm2,hc2,np.degrees(th2),np.abs(r2.fun).max()))
