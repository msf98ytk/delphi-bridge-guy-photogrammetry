from PIL import Image, ImageDraw, ImageFont
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=ROOT+'/analysis/selected'
O=ROOT+'/analysis/annotated'
os.makedirs(O,exist_ok=True)
F='/usr/share/fonts/adwaita-mono-fonts/AdwaitaMono-Bold.ttf'
f28=ImageFont.truetype(F,22); f24=ImageFont.truetype(F,19)
G=(0,230,118); M=(255,82,82)
def txt(d,xy,s,font,fill):
    x,y=xy
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            if dx or dy: d.text((x+dx,y+dy),s,font=font,fill=(0,0,0))
    d.text((x,y),s,font=font,fill=fill)
def measure(d,p0,p1,col,tag,side=1,ss=None):
    ss=side if ss is None else ss
    x0,y0=p0; x1,y1=p1
    d.line([p0,p1],fill=col,width=1)
    for (x,y),lab in ((p0,'CROWN'),(p1,'FEET')):
        d.ellipse([x-4,y-4,x+4,y+4],outline=col,width=1)
        d.line([(x-18,y),(x+18,y)],fill=col,width=1)
        tx=x+45*side if side>0 else x-45*side-260
        txt(d,(tx,y-14),f'{lab} y={y}',f24,col)
    mx,my=(x0+x1)//2,y0+(y1-y0)//3
    txt(d,(mx+45*ss if ss>0 else mx-45*ss-300,my-14),f'{tag} dy={abs(y1-y0)}px',f28,col)
jobs=[
 ('P3_0043_t11.4083_upright.png','P3 t=11.408s',[((465,206),(460,608),G,'ABIGAIL',1,-1),((632,338),(625,484),M,'BRIDGE GUY',1)],
  'Z_Abigail ~21.5 ft | Z_BridgeGuy ~65.6 ft (62-69 cond.)',
  'calib f=1620px: 0.49 in/px @BG | H_BG=146px -> 1.80 m = 5\'11"'),
 ('P2_0041_t04.3367.png','P2 t=4.337s',[((630,46),(640,370),G,'ABIGAIL',-1),((695,140),(695,268),M,'BRIDGE GUY',1)],
  'Z_Abigail ~26.7 ft | Z_BridgeGuy ~73.8 ft (est)',
  'calib f=1620px: 0.55 in/px @BG | H_BG=128px -> 1.78 m = 5\'10"'),
 ('P4_0061_t12.0083_upright.png','P4 t=12.008s',[((1015,178),(1005,597),G,'ABIGAIL',-1),((1172,334),(1160,485),M,'BRIDGE GUY',1)],
  'Z_Abigail ~20.6 ft | Z_BridgeGuy ~64.6 ft (cond.)',
  'calib f=1620px: 0.48 in/px @BG | H_BG=151px -> 1.84 m = 6\'00"'),
 ('M2_0073_t12.4083_upright.png','M2 t=12.408s',[((890,490),(870,625),M,'BRIDGE GUY',1)],
  'Z_BridgeGuy ~68.9 ft (est, pose varied)',
  'calib f=1620px: 0.51 in/px @BG | H_BG=135px -> 1.75 m = 5\'09"'),
 ('G1_0001_t08.0067.png','G1 t=8.007s',[((720,314),(720,672),G,'ABIGAIL',1)],
  'Z_Abigail ~24.1 ft | Z_BridgeGuy ~69.6 ft (interp, not visible)',
  'calib f=1620px: 0.18 in/px @Abigail | deck-width 5\'05"'),
 ('G2_0013_t08.4067.png','G2 t=8.407s',[((838,263),(836,649),G,'ABIGAIL',-1)],
  'Z_Abigail ~22.4 ft | Z_BridgeGuy ~69.2 ft (interp, sliver)',
  'calib f=1620px: 0.17 in/px @Abigail | deck-width 5\'05"'),
 ('G3_0019_t08.6067.png','G3 t=8.607s',[((405,6),(415,422),G,'ABIGAIL',1)],
  'Z_Abigail ~20.8 ft | Z_BridgeGuy ~68.9 ft (interp, sliver)',
  'calib f=1620px: 0.15 in/px @Abigail | deck-width 5\'05"'),
 ('G4_0057_t04.8700.png','G4 t=4.870s',[((893,138),(880,467),G,'ABIGAIL',-1)],
  'Z_Abigail ~26.2 ft | Z_BridgeGuy ~73.2 ft (interp, legs only)',
  'calib f=1620px: 0.19 in/px @Abigail | deck-width 5\'05"'),
 ('G5_0060_t04.9700.png','G5 t=4.970s',[((945,176),(943,498),G,'ABIGAIL',-1)],
  'Z_Abigail ~26.8 ft | Z_BridgeGuy ~73.2 ft (interp, legs only)',
  'calib f=1620px: 0.20 in/px @Abigail | deck-width 5\'05"'),
]
for src,title,lines,dist,calib in jobs:
    im=Image.open(os.path.join(D,src)).convert('RGB'); d=ImageDraw.Draw(im)
    for ln in lines: measure(d,*ln)
    d.rectangle([8,8,780,104],fill=(0,0,0))
    txt(d,(14,12),title,f28,(255,255,255))
    txt(d,(14,44),'ABIGAIL=ref 5\'04"  BRIDGE GUY=target',f24,(255,255,0))
    txt(d,(14,60),dist,f24,(0,220,255))
    txt(d,(14,80),calib,f24,(255,255,0))
    out=os.path.join(O,src.replace('.png','_annotated.png'))
    im.save(out); print(out)
