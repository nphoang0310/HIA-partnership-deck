import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage
src=Image.open(sys.argv[1]).convert('RGB'); a=np.array(src).astype(float); L=a.mean(2)
bg=L>140
lab,n=ndimage.label(bg); border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
bgm=np.isin(lab,list(border))
alpha=(~bgm).astype(np.uint8)*255
alpha=Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
box=src.convert('RGBA'); box.putalpha(alpha)
box=box.crop((150,390,560,605))  # offset
ox,oy=150,390
W,H=box.size
def seam(x):
    x+=ox
    y= 455+(x-150)*53/100 if x<250 else 508-(x-250)*45/300
    return y-oy
lidm=Image.new('L',(W,H),0); d=ImageDraw.Draw(lidm)
d.polygon([(0,0),(W,0),(W,seam(W)),(100,seam(100)),(0,seam(0))],fill=255)
lid=box.copy(); la=np.array(lid.split()[3]).astype(float)*np.array(lidm)/255; lid.putalpha(Image.fromarray(la.astype(np.uint8)))
base=box.copy(); ba=np.array(base.split()[3]).astype(float)*(1-np.array(lidm)/255); base.putalpha(Image.fromarray(ba.astype(np.uint8)))
S=1.85
CX=1450
def bgimg(open_):
    C=Image.new('RGB',(1920,1080))
    yy,xx=np.mgrid[0:1080,0:1920]
    cx,cy=CX,660
    r=np.sqrt(((xx-cx)/1.3)**2+(yy-cy)**2)
    t=np.clip(r/900,0,1)
    c0=np.array([28,70,63]) if not open_ else np.array([70,78,52]); c1=np.array([9,24,21])
    img=(c0[None,None,:]*(1-t[...,None])+c1[None,None,:]*t[...,None])
    if open_:
        g=np.exp(-(((xx-CX)/420)**2+((yy-520)/300)**2)); img+= g[...,None]*np.array([150,110,40])
    C=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).convert('RGBA')
    return C
bw,bh=int(W*S),int(H*S); px,py=CX-bw//2, 985-bh
def place(C,im,dx=0,dy=0,rot=0):
    im=im.resize((bw,bh),Image.LANCZOS)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=False,center=(bw*0.9,seam(W*0.9/1)*S))
    C.alpha_composite(im,(px+dx,py+dy))
def shadow(C):
    sh=Image.new('L',(1920,1080),0); d=ImageDraw.Draw(sh); d.ellipse((px+40,py+bh-60,px+bw-10,py+bh+40),fill=170)
    sh=sh.filter(ImageFilter.GaussianBlur(28)); black=Image.new('RGBA',(1920,1080),(4,12,10,255)); black.putalpha(sh); C.alpha_composite(black)
# closed
C=bgimg(False); shadow(C); place(C,box); C.convert('RGB').save('box_closed_new.jpg',quality=90)
# open
C=bgimg(True); shadow(C)
place(C,base)
# inner light in gap
gl=Image.new('L',(1920,1080),0); d=ImageDraw.Draw(gl)
pts=[(px+int(x*S), py+int(seam(x)*S)-10) for x in range(0,W,10)]
d.line(pts,fill=255,width=70); gl=gl.filter(ImageFilter.GaussianBlur(22))
gold=Image.new('RGBA',(1920,1080),(255,214,140,255)); gold.putalpha(gl); C.alpha_composite(gold)
place(C,lid,dx=-6,dy=-46,rot=-5)
# rays
ray=Image.new('L',(1920,1080),0); d=ImageDraw.Draw(ray)
import math
ox2,oy2=CX,py+int(seam(W/2)*S)-40
for ang in range(-160,-19,12):
    a1=math.radians(ang-3); a2=math.radians(ang+3); R=900
    d.polygon([(ox2,oy2),(ox2+R*math.cos(a1),oy2+R*math.sin(a1)),(ox2+R*math.cos(a2),oy2+R*math.sin(a2))],fill=38)
ray=ray.filter(ImageFilter.GaussianBlur(26)); g2=Image.new('RGBA',(1920,1080),(255,226,170,255)); g2.putalpha(ray); C.alpha_composite(g2)
C.convert('RGB').save('box_open_new.jpg',quality=90)
