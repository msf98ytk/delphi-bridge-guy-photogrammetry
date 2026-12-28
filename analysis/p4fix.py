import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
D=ROOT+'/analysis/selected'
O='/tmp/opencode/zooms'
font=ImageFont.truetype('/usr/share/fonts/adwaita-mono-fonts/AdwaitaMono-Bold.ttf',20)
def gz(src,box,fac,step,out):
    im=Image.open(D+'/'+src).convert('RGB').crop(box)
    im=im.resize((im.width*fac,im.height*fac),Image.LANCZOS)
    d=ImageDraw.Draw(im); x0,y0,x1,y1=box
    for gx in range(x0-(x0%step),x1,step):
        X=(gx-x0)*fac; col=(255,0,255) if gx%50==0 else (0,255,255)
        d.line([(X,0),(X,im.height)],fill=col,width=1)
        if gx%50==0: d.text((X+2,2),str(gx),font=font,fill=(255,0,255))
    for gy in range(y0-(y0%step),y1,step):
        Y=(gy-y0)*fac; col=(255,0,255) if gy%50==0 else (0,255,255)
        d.line([(0,Y),(im.width,Y)],fill=col,width=1)
        if gy%50==0: d.text((2,Y+2),str(gy),font=font,fill=(255,0,255))
    im.save(O+'/'+out,quality=95); print(out,im.size)
gz('P4_0061_t12.0083_upright.png',(1140,315,1225,405),10,10,'fx_P4_man.jpg')
gz('P3_0043_t11.4083_upright.png',(600,315,685,405),10,10,'fx_P3_man.jpg')
gz('P4_0061_t12.0083_upright.png',(930,150,1080,620),4,25,'fx_P4_girl.jpg')
