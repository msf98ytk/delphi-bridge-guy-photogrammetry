import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
D=ROOT+'/analysis/selected'
O='/tmp/opencode/zooms'
font=ImageFont.truetype('/usr/share/fonts/adwaita-mono-fonts/AdwaitaMono-Bold.ttf',20)
jobs=[('P2_0041_t04.3367.png',(590,20,700,120),'gh_P2.jpg'),
      ('P3_0043_t11.4083_upright.png',(400,180,530,280),'gh_P3.jpg'),
      ('P4_0061_t12.0083_upright.png',(950,150,1070,250),'gh_P4.jpg'),
      ('G1_0001_t08.0067.png',(660,290,780,400),'gh_G1.jpg'),
      ('G2_0013_t08.4067.png',(770,240,900,360),'gh_G2.jpg'),
      ('G3_0019_t08.6067.png',(350,0,480,110),'gh_G3.jpg'),
      ('G4_0057_t04.8700.png',(820,110,940,220),'gh_G4.jpg'),
      ('G5_0060_t04.9700.png',(880,150,1000,260),'gh_G5.jpg')]
for src,box,out in jobs:
    im=Image.open(D+'/'+src).convert('RGB').crop(box)
    fac=8; im=im.resize((im.width*fac,im.height*fac),Image.LANCZOS)
    d=ImageDraw.Draw(im); x0,y0,x1,y1=box
    for gx in range(x0-(x0%10),x1,10):
        X=(gx-x0)*fac; col=(255,0,255) if gx%50==0 else (0,255,255)
        d.line([(X,0),(X,im.height)],fill=col,width=1)
        if gx%50==0: d.text((X+2,2),str(gx),font=font,fill=(255,0,255))
    for gy in range(y0-(y0%10),y1,10):
        Y=(gy-y0)*fac; col=(255,0,255) if gy%50==0 else (0,255,255)
        d.line([(0,Y),(im.width,Y)],fill=col,width=1)
        if gy%50==0: d.text((2,Y+2),str(gy),font=font,fill=(255,0,255))
    im.save(O+'/'+out,quality=95); print(out,im.size)
