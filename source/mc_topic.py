"""Generate the pre-show LED texture. This public MC link is unrelated to ticket validation."""
from pathlib import Path
import sys,random,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import qrcode
SHANGHAI='https://h5.48.cn/2026apppage/mc-topic-hub/index.html?brandId=1'
def card(cache):
 # Matched to the public pre-show screen in BV1Cq4h6aETf at 00:03.
 # Preserve the URL, brand, level and mask of the working Shanghai code.
 r=random.Random(29)
 W,H=3584,1120
 y,x=np.ogrid[:H,:W]
 q=np.sqrt(((x-.42*W)/W)**2+((y-.6*H)/H)**2)
 bg=np.zeros((H,W,3),dtype='uint8')
 bg[:,:,0]=np.clip(53-63*q+90*(y/H)**3+51*np.sin(x*.006),19,172)
 bg[:,:,1]=np.clip(3+20*np.exp(-q*4)-11*(y/H),2,101)
 bg[:,:,2]=np.clip(174+85*np.exp(-q*2.34)+48*(y/H)**3,151,255)
 im=Image.fromarray(bg);draw=ImageDraw.Draw(im,'RGBA')
 for i in range(166):
  a=r.uniform(0,2*math.pi);k=r.uniform(.43,1.75);l=r.uniform(.136,1.81);w=r.uniform(.007,.068)
  def point(a,k):return (W*.38+math.cos(a)*W*.63*k,H*.57+math.sin(a)*H*.78*k)
  c=r.choice([(255,228,97,252),(221,210,255,38),(26,103,232,191),(255,118,204,146),(142,31,205,226),(253,239,255,185)])
  draw.polygon([point(a,k),point(a,l),point(a+w,l)],fill=c)
 for j in range(5):
  loc=224+82*j
  draw.polygon([(0,loc),(3590,loc+146),(3587,loc+178),(4,loc+32)],fill=(72,23,135,71))
 for i in range(77):
  x=r.randrange(W);y=r.randrange(H);w=r.randint(1,9)
  draw.ellipse((x-w,y-w,x+w,y+w),fill=(255,248,249,195))
 qrc=qrcode.QRCode(version=6,error_correction=qrcode.constants.ERROR_CORRECT_M,
                    box_size=1,border=0,mask_pattern=4)
 qrc.add_data(SHANGHAI,optimize=0)
 qrc.make(fit=False)
 binary=qrc.get_matrix()
 assert len(binary)==41
 left,top=603,124
 draw.rounded_rectangle((left-80,top-80,left+899,top+899),radius=34,fill='white')
 for y,row in enumerate(binary):
  for x,dark in enumerate(row):
   if dark and not (18<=x<=22 and 18<=y<=22):
    i,j=left+20*x,top+20*y
    draw.rectangle((i,j,i+19,j+19),fill=(16,12,46))
 f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',76)
 draw.text((left+410,top+410),'48',font=f,anchor='mm',fill=(50,24,111))
 # Inclined display lettering and hand-drawn microphone, waves and sparkle.
 def lineart(txt,u,v,wide,high,ink):
  file='arialbd.ttf' if txt=='MC' else 'msyhbd.ttc'
  ft=ImageFont.truetype('C:/Windows/Fonts/'+file,194)
  for shadow in (True,False):
   col=(29,4,84,229) if shadow else ink
   pts=Image.new('RGBA',(2250,339))
   painter=ImageDraw.Draw(pts)
   painter.text((58,15),txt,font=ft,fill=col,stroke_width=5 if shadow else 3,stroke_fill=col)
   contours=pts.transform(pts.size,Image.Transform.AFFINE,(1,.19,-44,0,1,0),resample=Image.Resampling.BICUBIC)
   contours=contours.crop(contours.getbbox()).resize((wide,high),Image.Resampling.LANCZOS)
   im.paste(contours,(u+(13 if shadow else 0),v+(20 if shadow else 0)),contours)
 lineart('购买演出门票的用户',1625,286,1318,142,'#ffffff')
 lineart('扫一扫可提交',1614,479,867,142,'#ffffff')
 lineart('MC',2517,470,374,157,'#ffae20')
 lineart('话题，听成员说',1614,689,1314,145,'#ffffff')
 for j in range(48):
  h=16+156*math.exp(-((j-6)*.234)**2)*(.5+.6*r.random())
  x1=1626+29*j
  draw.line((x1,1019-h/2,x1,1019+h/2),fill=(253,237,255,205),width=16)
 for j in range(25):
  px=r.choice([r.randrange(68,523),r.randrange(1514,3463)])
  py=r.choice([r.randrange(59,211),r.randrange(944,1132)])
  a=r.randrange(19,75)
  star=[(px+math.cos(j*math.pi/4)*a*(.31 if j%2 else 1),py+math.sin(j*math.pi/4)*a*(.31 if j%2 else 1)) for j in range(8)]
  draw.line([*star,star[0]],width=4,fill=(255,250,244,245))
 for k in range(4):
  draw.ellipse((481+k*57,1060-k*9,1670-k*57,1153-k*9),outline=(252,190,239,183),width=8)
 for j in range(6):
  a=j*math.pi/3
  def rpoint(x,y):return (337+x*.955+y*.295,812-x*.295+y*.955)
  if not j:
   draw.polygon([rpoint(u,v) for u,v in [(-37,29),(31,34),(20,322),(-18,322)]],fill=(31,33,108),outline='white',width=6)
   draw.polygon([rpoint(73*math.cos(i*.0628),109*math.sin(i*.0628)) for i in range(101)],fill=(71,89,161),outline='white',width=7)
  draw.line((rpoint(-59,j*23-61),rpoint(59,j*23-61)),fill='white',width=4)
  draw.line((rpoint(j*21-54,-63),rpoint(j*21-54,57)),fill='white',width=3)
 draw.line((rpoint(-76,-18),rpoint(74,-18)),fill='white',width=7)
 im.save(cache/'standby.png',compress_level=7)

if __name__=="__main__":card(Path(sys.argv[1]))
