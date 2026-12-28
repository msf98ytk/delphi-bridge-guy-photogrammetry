f_mm=4.15; pitch_um=1.22; Wpx=4032
sensor_w=Wpx*pitch_um/1000.0
f_px=f_mm*1920/sensor_w
print('sensor width %.4f mm  f_px=%.1f'%(sensor_w,f_px))
import math
print('vFOV(long axis)=%.1f deg  hFOV=%.1f deg'%(2*math.degrees(math.atan(1920/2/f_px)),2*math.degrees(math.atan(1080/2/f_px))))
Hg=1.6256
print('\ngirl calibration (raw pinhole Z=f*H/h, pose-uncorrected):')
for tag,h,t in [('P2',324,4.337),('G4',329,4.870),('G5',322,4.970),('G1',358,8.007),('G2',386,8.407),('G3',416,8.607),('P3',402,11.408),('P4',419,12.008)]:
    Z=f_px*Hg/h
    print('  %s t=%.3f h=%d px -> Z=%.2f m  (m/px=%.4f)'%(tag,t,h,Z,Z/f_px))
print('\ndeck width cross-check (f-independent): W = 409.6 px * Hg / 393 px = %.3f m'%(409.6*Hg/402))
print('\nMAN height vs assumed Z (span 144 px, f=%.0f):'%f_px)
for Z in (16,18,19,20,21,22,24,26,28.5,30):
    print('  Z=%5.1f m -> m/px=%.4f -> H=%.3f m (%.2f ft)'%(Z,Z/f_px,144*Z/f_px,144*Z/f_px*3.28084))
