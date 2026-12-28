import numpy as np
from scipy.optimize import least_squares
f=1620.; Hg=1.6256; cx,cy=960,540
frames={
 'P3': dict(g=((465,206),(460,608)), m=((632,338),(625,484))),
 'P4': dict(g=((1015,178),(985,597)), m=((1172,334),(1160,485))),
}
for name,fr in frames.items():
    (gt,gb),(mt,mb)=fr['g'],fr['m']
    print(f'--- {name}: girl dy={gb[1]-gt[1]} man dy={mb[1]-mt[1]}')
    for Zm in (26,28,28.5,30,32):
        def resid(u):
            hc,th,Zg=u
            return [f*np.tan(np.arctan(hc/Zg)-th)-(gb[1]-cy),
                    f*np.tan(np.arctan((hc-Hg)/Zg)-th)-(gt[1]-cy),
                    f*np.tan(np.arctan(hc/Zm)-th)-(mb[1]-cy)]
        r=least_squares(resid,[0.6,0.07,6.0],bounds=([0.2,-0.2,1],[2.0,0.3,60]))
        hc,th,Zg=r.x
        Hm=hc-Zm*np.tan(th+np.arctan((mt[1]-cy)/f))
        print(f'  Z_m={Zm:5.1f}: H_man={Hm:.3f} h_cam={hc:.2f} pitch={np.degrees(th):.2f} Z_g={Zg:.2f} resid={np.abs(r.fun).max():.2f}px')
