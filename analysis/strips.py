import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
D=ROOT+'/analysis/selected'
O='/tmp/opencode/zooms'
font=ImageFont.truetype('/usr/share/fonts/adwaita-mono-fonts/AdwaitaMono-Bold.ttf',20)
im=Image.open(D+'/P3_0043_t11.4083_upright.png').convert('RGB')
xl=lambda y:(798.02-y)/0.5927173
xr=lambda y:(3769.754-y)/4.3301223
for (ya,yb),name in [((590,840),'strip_P3_a.jpg'),((840,1080),'strip_P3_b.jpg')]:
    pts=[((xl(y)+xr(y))/2,y) for y in range(ya,yb)]
    x0=int(min(p[0] for p in pts))-70; x1=int(max(p[0] for p in pts))+70
    c=im.crop((x0,ya,x1,yb)); fac=4
    c=c.resize((c.width*fac,c.height*fac),Image.LANCZOS)
    d=ImageDraw.Draw(c)
    for gy in range(ya-(ya%10),yb,10):
        Y=(gy-ya)*fac; col=(255,0,255) if gy%50==0 else (0,255,255)
        d.line([(0,Y),(c.width,Y)],fill=col,width=1)
        if gy%50==0: d.text((2,Y+2),str(gy),font=font,fill=(255,0,255))
    c.save(O+'/'+name,quality=95); print(name,c.size,'x',x0,x1)
