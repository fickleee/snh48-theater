"""Print masters in local machine coordinates. No bitmaps of tickets, ID cards or screenshots.
Draw again with python source/ticketart.py on the Windows authoring host.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
import os,math,random
import numpy as np
dst=Path(os.environ.get('THEATER_CACHE',Path(__file__).resolve().parents[1]/'cache'))/'boxoffice'
dst.mkdir(exist_ok=True,parents=True)
@lru_cache(None)
def font(n,b):
 return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),n)
def tx(d,x,y,t,n,c,b=0,a='mm',**kw):
 d.text((x,y),t,font=font(n,b),fill=c,anchor=a,**kw)
def panel(k):
 X,Y=1800,1320
 u=np.linspace(0.,1.,X,dtype='f')[None,:]
 v=np.linspace(0.,1.,Y,dtype='f')[:,None]
 wave=.085*np.sin(5.24*u+6.65*v)-.066*np.cos(8.2*u-7*v)
 blue=.65+.32*np.cos(u*5.23+v*2.64)+wave
 blue+=.136*np.sin(10*u+5*v+2.2)
 blue+=.102*(v>.27+np.sin(u*5)*.072)-.071*(v>.46+np.sin(5*u+2.5)*.15)
 blue+=.127*(v>.69-.132*np.sin(u*6.41))
 base=np.dstack((37+134*blue,169+45*blue,215+27*blue))
 im=Image.fromarray(np.clip(base,0,255).astype('uint8'))
 d=ImageDraw.Draw(im)
 # Yellow, outlined logotype and dusky rose information panel.
 for offset,bg,ink,st in [(7,'#57665b','#7a7653',12),(0,'#fff9e0','#9a7b3e',9),(0,'#8a6531','#ffe367',3)]:
  tx(d,904,120+offset,'SNH48星梦剧院门票兑换',113,ink,1,stroke_width=st,stroke_fill=bg)
 d.rounded_rectangle((122,231,1680,927),41,'#876875')
 d.rounded_rectangle((119,225,1678,920),41,'#ffb0b4')
 ink='#253845'
 dark='#276066'
 def button(cx,t,w=454):
  for k2,s in enumerate(['#59b9d0','#3ebdd9','#00b5ce','#0ba1b8','#00abc3','#19b7c9']):
   pad=k2*7
   d.rounded_rectangle((cx-w/2+pad,946+pad,cx+w/2-pad,1226-pad),91-pad,s)
  d.arc((cx-w/2+33,981,cx-w/2+147,1096),180,270,'#eeffff',13)
  d.arc((cx+w/2-143,990,cx+w/2-38,1100),308,335,'#bcfcff',9)
  if isinstance(t,tuple):
   for j,title in enumerate(t):tx(d,cx,1038+84*j,title,70,'#fffaf4',1)
  else:tx(d,cx,1080,t,110,'#fffaf4',1)
 if k==0:
  tx(d,158,271,'请注意最近演出场次',39,dark,1,'lm')
  for j in range(2):
   b=311+j*287
   if not j:d.rectangle((148,b,1649,b+282),outline='#956268',width=4)
   col=['#8b365c','#124752'][j]
   d.rectangle((168,b+12,401,b+265),col)
   for i in range(5):
    d.arc((178+i*7,b+18+i*7,395-i*8,b+247-i*8),34,183,['#e39db1','#75c9bc'][j],width=2)
   tx(d,282,b+83,['11.5','11.6'][j],64,'#ffe5a0',1)
   tx(d,282,b+161,['Team NII','Team X'][j],31,'white',1)
   tx(d,282,b+206,'S N H 4 8',18,'#ffc386')
   tx(d,444,b+53,'2026年11月0%d日   19:30'%(5+j),37,ink,0,'lm')
   tx(d,440,b+118,'11月0%d日SNH48星梦剧院%s队公演'%(5+j,'NX'[j]),52,ink,0,'lm')
   tx(d,445,b+198,'上海  虹口区',31,dark,0,'lm')
   tx(d,445,b+241,'SNH48星梦剧院',30,dark,0,'lm')
   tx(d,1015,b+194,'演出日期     2026 - 11 - %02d'%(5+j),32,'#855950',0,'lm')
   tx(d,1015,b+241,'演出时间     19:30',32,'#855950',0,'lm')
  for i,t in enumerate([('使用身份证','扫描兑票'),('使用二维码','扫描兑票'),('输入兑换码','进行兑票')]):button(377+i*525,t,506)
 elif k==1:
  tx(d,900,361,'兑票规则',95,dark,1,stroke_width=4,stroke_fill='#ffd28d')
  for i,t in enumerate(['请先核对演出场次，妥善保管票根。','购票人可通过二维码、提取码或身份证兑票。','订单中购买多张门票将默认为连座，','当售票座位剩余不多的情况下，将无法保证连座，敬请谅解。']):
   tx(d,900,507+i*98,t,42,dark)
  button(900,'立即兑票',913)
 elif k==2:
  tx(d,900,480,'请将您的身份证',85,dark)
  tx(d,900,647,'放入读卡区',59,dark)
  button(900,'返  回',904)
 elif k==3:
  tx(d,900,472,'出票提示',86,ink)
  tx(d,900,633,'正在打印',60,ink)
 tx(d,900,1285,'SNH48  ·  Shanghai Star Dream Theater',24,'#edf3f4')
 im.save(dst/f'touch{k}.png',compress_level=5)
def thermal():
 from ticket_press import save
 from ticket_album import impress
 save(dst)
 impress(dst)
def programme():
 # Re-typeset removable notice. The seating sketch and wording are our
 # interpretation, not a transcription of the tiny lettering in the lobby.
 im=Image.new('RGB',(2152,2900),'#fffdfa')
 d=ImageDraw.Draw(im);red='#b33554';ink='#272422';soft='#765e53'
 tx(d,1076,214,'公 演 须 知',122,ink,1)
 tx(d,1076,371,'SNH48  星梦剧院     ·     上海市虹口区嘉兴路 267 号',46,soft)
 d.line((112,472,2040,472),fill=ink,width=7)
 tx(d,118,603,'11.05    星期四     19:30',69,red,1,'lm')
 tx(d,2033,603,'Team NII  《肆时墟》',78,ink,1,'rm')
 def line(y,s):tx(d,120,y,s,57,ink,0,'lm')
 for h,t,a,b in [(804,'兑  票','请在「我的门票」中核对演出日期及场次，提前准备兑票信息。','如需帮助，请至一楼服务台咨询。'),(1178,'入  场','请根据现场指引有序排队，检票后按票面信息入座。','实名场次需核验身份信息，请随身携带有效证件。'),(1552,'观  演','演出期间请将手机调至静音，保持过道畅通。','请妥善保管门票和随身物品，演出结束后有序离场。')]:
  d.line((120,h-93,2028,h-93),fill='#b8b2ac',width=3)
  tx(d,120,h,t,68,red,1,'lm');line(h+114,a);line(h+207,b)
 d.rounded_rectangle([128,1940,2024,2744],radius=12,outline='#b8b2ac',width=4)
 tx(d,1076,2015,'舞    台',55,ink,1)
 d.arc((606,1938,1546,2063),1,179,red,width=7)
 tx(d,1076,2140,'站    区',49,soft)
 for j in range(10):
  for s in (-1,1):
   for i in range(12):
    x=1076+s*(106+i*62);y=2227+j*39
    d.rounded_rectangle([x-21,y-13,x+21,y+13],4,fill='#be3d52' if j==0 or (j==1 and i<11) or (j<5 and i<10) else '#ccc0b8')
 for x,s in ((610,'双号'),(1076,'过道'),(1542,'单号')):tx(d,x,2676,s,43,ink)
 tx(d,1076,2818,'SNH48  THEATER     /     2026.11',42,soft,1)
 im.save(dst/'notice.png')
def prepare():
 for i in range(4):panel(i)
 thermal()
 programme()
if __name__=='__main__':prepare()
