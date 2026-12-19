"""Optical masters for the October NII paper stock.
All artwork is typeset from scratch in millimetres. These are Blender textures,
not admission documents. No QR payloads or personal serial numbers.
"""
from functools import lru_cache
from pathlib import Path
import math, random, sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from ticket_stock import WIDTH,LENGTH,NINE,INK_HEIGHT,INKBOX

@lru_cache(None)
def face(f):
 return ImageFont.truetype(str(Path('C:/Windows/Fonts')/f),310)
class Plate:
 def __init__(self,r,box):
  x,y,X,Y=box;self.x=x;self.y=y;self.r=r
  self.mask=Image.new('L',(round((X-x)*r),round((Y-y)*r)),0)
  self.pen=ImageDraw.Draw(self.mask)
 def pt(self,a,b):return round((a-self.x)*self.r),round((b-self.y)*self.r)
 def rect(self,x,y,X,Y,weight=255):self.pen.rectangle((*self.pt(x,y),*self.pt(X,Y)),fill=weight)
 def rule(self,coords,w,weight=255):
  self.pen.line([self.pt(x,y)for x,y in coords],fill=weight,width=max(1,round(w*self.r)),joint='curve')
 def type(self,x,cy,width,height,t,font='msyh.ttc',value=235,centre=False):
  f=face(font)
  x0,y0,x1,y1=f.getbbox(t)
  letter=Image.new('L',(x1-x0+6,y1-y0+6))
  ImageDraw.Draw(letter).text((3-x0,3-y0),t,font=f,fill=value or 255)
  bounds=letter.getbbox()
  ink=letter.crop(bounds).resize((round(width*self.r),round(height*self.r)),Image.Resampling.LANCZOS)
  dest=self.pt(x-.5*width if centre else x,cy-.5*height)
  if value:self.mask.paste(ink,dest)
  else:self.mask.paste(0,(*dest,dest[0]+ink.width,dest[1]+ink.height),ink)
 def traced(self,s,x,y,a,sep,h,weight=221,font='arial.ttf'):
  for j,t in enumerate(s):
   if t!=' ':self.type(x+j*(a+sep),y,a,h,t,font,weight)
def doors(p):
 # Contemporary lettering on BV1C6J96VEDF at 08:32.8, BV1MsRMB6EdF at
 # 01:53.7. The middle character uses three short vertical risers.
 x=109.9;y=28.81;size=9.63
 def b(x1,y1,x2,y2,o=247):
  p.rect(x+size*x1/100,y+size*y1/100,x+size*x2/100,y+size*y2/100,o)
 def l(seq,w=8.3):
  p.rule([(x+u*.01*size,y+v*.01*size)for u,v in seq],w*.01*size,247)
 def outline(a,b1,c,d,w=7):
  b(a,b1,c,d);b(a+w,b1+w,c-w,d-w,0)
 # 嘉
 b(3,7,97,14);b(45,0,54,23);b(10,20,90,27)
 outline(11,32,89,53,6.2)
 l([(27,52),(32,63)],7);l([(72,52),(67,63)],7)
 b(3,60,97,67);b(3,72,44,79);l([(23,65),(22,78),(17,90),(4,97)],7.5)
 l([(40,74),(37,96),(25,96)],7.3)
 outline(51,72,94,100,7.25)
 # 兴
 x+=10.23;b(3,47,97,56)
 l([(12,6),(18,38)],8.5);b(46,3,54,38);l([(89,5),(81,38)],8.5)
 l([(38,63),(24,83),(4,98)],8.6);l([(61,63),(76,83),(96,98)],8.6)
 # 路
 x+=10.21
 outline(3,5,33,43,7.5);b(18,42,26,94);b(3,54,10,94);b(22,58,36,65);b(3,91,38,98)
 l([(55,1),(53,13),(43,28)],8.3);l([(50,13),(92,13),(86,27),(76,37),(58,47),(39,54)],7.85)
 l([(49,24),(61,35),(80,47),(98,52)],8.3);outline(44,59,94,98,7.8)
 p.traced('SNH48 THEATER',110.01,41.86,1.515,.834,1.655,220)
 p.rect(143.13,28.57,143.89,43.,243)
 # The short top serif on 7 and the condensed double curve of 6 are visible
 # even under the red light at the outlet.
 for j,n in enumerate('267'):
  p.type(147.51+9.39*j,35.77,7.15,13.98,n,'ARIALNB.TTF',249)
def square(p):
 # Interrupted, unregistered blocks rather than functional QR syntax.
 rng=random.Random(2671105)
 for j in range(33):
  for i in range(33):
   if (i in (5,27) and j%9==0) or (9<i<23 and 10<j<22):continue
   if rng.random()<.494:
    x=56.72+.446*i;y=46.75+.446*j
    p.rect(x,y,x+.444,y+.444,233)
 p.type(64.1,54.06,4.12,2.76,'48','arialbd.ttf',233,True)
def printface(p):
 # Fine inset line on all four sides. No secondary programme block or
 # dashed cut line across the 267 panel on this stock.
 p.rule([(3.51,2.27),(181.64,2.27),(181.64,72.43),(3.51,72.43),(3.51,2.27)],.165,115)
 p.type(10.66,9.76,36.5,4.06,'SNH48星梦剧院','simsun.ttc',250)
 p.type(10.31,17.63,62.23,6.45,'Team NII《肆时墟》','msyhbd.ttc',249)
 p.type(10.42,25.51,43.02,3.79,'Team NII《肆时墟》','msyh.ttc',225)
 p.type(10.43,31.17,43.57,2.16,'演出地址  上海虹口区嘉兴路267号','simsun.ttc',227)
 for j,(cn,en,t) in enumerate([('座位号','SEAT','普通座票'),('票价','PRICE','118'),('日期','DATE','2026-11-05'),('时间','TIME','19:30')]):
  cy=39.02+7.37*j
  p.type(10.41,cy-1.12,5.73 if not j else 4.13,1.67,cn,'simhei.ttf',233)
  p.type(10.39,cy+1.11,4.16 if j!=1 else 5.14,1.43,en,'arial.ttf',225)
  p.type(19.38,cy,[19.45,9.05,30.33,13.95][j],[4.67,4.71,4.57,4.73][j],t,
         'msyh.ttc'if j==0 else 'arial.ttf',228)
 square(p)
 doors(p)
 p.type(150.6,64.34,20.63,2.06,'SNH2611050809','ARIALNB.TTF',234)
 p.type(150.71,68.17,20.54,1.19,'复原纪念票样  不作入场凭证','simsun.ttc',154)
def number(p):
 # Sub-pixel aiming uses the centre of the inked 9, not the em square.
 x,y=NINE
 for off,w,h,txt,font in [(-8.51,2.35,3.62,'8','arial.ttf'),(-4.37,3.82,3.95,'排','msyh.ttc'),
                         (0,2.35,INK_HEIGHT,'9','arial.ttf'),(4.29,3.75,3.92,'座','msyh.ttc')]:
  p.type(x+off,y,w,h,txt,font,248,True)
def pepper(plate,strength):
 # Fine thermal density variation. Specks and roller drift are attached to
 # the UV, so there is no frame-to-frame boiling during the macro push.
 a=np.array(plate.mask);h,w=a.shape
 rng=np.random.default_rng(1105267)
 grain=Image.fromarray(rng.integers(0,255,(round(h/(plate.r*.042)),round(w/(plate.r*.042))),dtype='uint8'))
 grain=grain.resize((w,h),Image.Resampling.BILINEAR)
 line=rng.normal(0,.009,(1,w)).astype('f')
 for start in range(0,h,128):
  s=slice(start,start+128)
  tone=(np.asarray(grain.crop((0,start,w,min(h,start+128))),dtype='f')-127.)/74.
  a[s]=np.clip(a[s]*(1+line+strength*tone),0,255).astype('uint8')
 plate.mask=Image.fromarray(a)
def save(folder,ppm=40):
 target=Path(folder);target.mkdir(exist_ok=True,parents=True)
 front=Plate(ppm,(0.,0.,LENGTH*1000,WIDTH*1000))
 printface(front);pepper(front,.031)
 inset=Plate(230,INKBOX)
 number(inset);pepper(inset,.022)
 # Neutral blush seen in the hand-held pair, not the scanner's red cast.
 base='#f5e3e1';ink='#211b21'
 facecolor=Image.new('RGB',front.mask.size,base)
 facecolor.paste(ink,(0,0,*front.mask.size),front.mask)
 facecolor.transpose(Image.Transpose.ROTATE_90).save(target/'thermal.png',compress_level=6)
 dye=Image.new('RGBA',inset.mask.size,ink)
 dye.putalpha(inset.mask)
 dye.transpose(Image.Transpose.ROTATE_90).save(target/'seatline.png',compress_level=5)
 print('B /',target,front.mask.size,inset.mask.size,flush=True)
if __name__=='__main__':save(sys.argv[1])

