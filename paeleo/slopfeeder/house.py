"""Slopfeeder • House Colors. Run beside prints.json with the Ensemble MP4s present.
Python 3, numpy, OpenCV, ffmpeg/ffprobe. Frame ranges are half open.
"""
import cv2 as c, numpy as np, json, csv, subprocess as sp, sys, os, hashlib, math, functools, random
from pathlib import Path
from math import sin,cos,pi
c.setNumThreads(1)
W,H=1152,480
def rgb(s):return tuple(bytes.fromhex(s)[::-1])
ink=rgb('130f20');coal=rgb('292338');cream=rgb('fff0c7');sun=rgb('ffc12d');rust=rgb('f25323');pur=rgb('8747df');night=rgb('38304b')
pal=[rust,pur,night,sun]
def mix(a,b,p):return tuple(int(i+(j-i)*p) for i,j in zip(a,b))
def line(a,x,y,u,v,k,w=1):c.line(a,(int(x),int(y)),(int(u),int(v)),k,max(1,int(w)),16)
def box(a,x,y,u,v,k):c.rectangle(a,(int(x),int(y)),(int(u),int(v)),k,-1)
def el(a,x,y,w,h,k,b=-1):c.ellipse(a,(int(x),int(y)),(max(1,int(w)),max(1,int(h))),0,0,360,k,b,16)
def poly(a,ls,k):c.fillPoly(a,[np.int32(ls)],k,16)
def stamp(a,x,y,s,k):
 # paired buttonholes, the Slopfeeder stamp
 for i in [-1,1]:
  el(a,x+i*s*.63,y,s*.48,s*.58,k)
  el(a,x+i*s*.63,y,s*.26,s*.34,ink)
def pointer(a,x,y,s=1,press=0):
 pts=np.array([[0,0],[1,48],[13,37],[23,57],[32,53],[23,34],[40,34]])*s
 if press:
  for r in range(2):el(a,x,y,press*85+r*10,press*85+r*10,cream,2)
 poly(a,pts+[x+5,y+7],ink);poly(a,pts+[x,y],cream);c.polylines(a,[np.int32(pts+[x,y])],True,ink,3,16)
def paste(a,b,x,y):
 x=int(x);y=int(y);h,w=b.shape[:2]
 l=max(x,0);t=max(y,0);r=min(x+w,W);d=min(y+h,H)
 if d<=t or r<=l:return
 z=b[t-y:d-y,l-x:r-x]
 c.copyTo(z[:,:,:3],z[:,:,3],a[t:d,l:r])
@functools.lru_cache(256)
def body(i,w,h,back):
 # round-ended characters with cylindrical falloff, boot gasket and seam
 y,x=np.mgrid[:h,:w].astype('f');x=(x+.5)*2/w-1;y=(y+.5)/h
 r=[.98,.18,.46,.99][i]
 dy=np.maximum(0,1-y*h*2/(w*r));dx=np.maximum(0,(abs(x)-1+r)/r)
 bot=np.maximum(0,1-(1-y)*h*2/(w*.22))
 if i==3: dist=x*x+(2*y-1)**2
 else: dist=np.maximum(dx*dx+dy*dy,(np.maximum(0,(abs(x)-.78)/.22))**2+bot**2)
 light=np.sqrt(np.maximum(0,1-x*x))*.44+.5-.29*x-.34*y+.15*dy
 light-=np.maximum(0,(x-.32)*.37)
 light+=.19*(abs(x)>.93)+.15*(dist>.92)-.22*(y>.87)
 k=np.float32(pal[i]);A=np.zeros((h,w,4),np.uint8)
 A[:,:,:3]=np.clip((light[:,:,None])*(k-ink)+ink+np.maximum(0,light[:,:,None]-.9)*145,0,255)
 A[:,:,3]=255*(dist<=1)
 if w>48:
  for p in [.14,.86]:
   el(A,p*w,.92*h,w*.015,w*.015,(*ink,255));el(A,p*w,.915*h,w*.008,w*.008,(*cream,255))
  if back:
   box(A,w*.32,h*.36,w*.68,h*.64,(*ink,255))
   for j in range(3):line(A,.36*w,(.42+j*.08)*h,.64*w,(.42+j*.08)*h,(*pal[i],255),w*.018)
   line(A,w*.5,h*.65,w*.5,h*.99,(*ink,255),2)
 return A
def actor(a,i,x,f,w,phase=0,look=0,back=False,blink=False,moving=False):
 w=max(5,int(w));h=int(w*[.58,1.85,1.62,1.03][i]);leg=.19*w
 b=f-leg-(abs(sin(phase))*.065*w if moving else 0)
 y=b-h
 if x+w<0 or x-w>W or b<0 or y>H:return
 el(a,x,f,w*.64,.072*w,ink)
 for j in [-1,1]:
  u=x+j*.20*w;v=u+(j*cos(phase)*w*.19 if moving else 0);m=f-(max(0,j*sin(phase))*w*.13 if moving else 0)
  line(a,u,b-5,v,m,ink,w*.085);el(a,v,m-w*.03,w*.135,w*.056,coal)
  line(a,v-w*.12,m,v+w*.12,m,pal[i],w*.022)
 paste(a,body(i,w,h,back),x-w*.5,y)
 if back:return
 r=w*(.115 if i==0 else .151);cy=y+h*[.53,.285,.26,.42][i]
 if w<25:
  el(a,x,cy,w*.18,w*.09,cream);return
 for j in [-1,1]:
  u=x+j*r*1.22+w*look*.04
  if blink:line(a,u-r,cy,u+r,cy,ink,r*.25);continue
  el(a,u,cy+r*.15,r*1.07,r*1.19,ink)
  el(a,u,cy,r,r*1.12,rgb('d2b896'));el(a,u-r*.08,cy-r*.1,r*.92,r,cream)
  el(a,u+r*.48*look,cy,r*.52,r*.74,ink);el(a,u+r*.48*look-r*.19,cy-r*.33,r*.14,r*.14,cream)
def shore(sky,glow):
 rng=np.random.default_rng(123)
 v,u=np.mgrid[:H,:W].astype('f')
 n=sum(c.resize(rng.normal(size=(i,i*3)).astype('f'),(W,H),interpolation=c.INTER_CUBIC)*q for i,q in [(4,11),(9,6),(25,4),(55,3),(120,2),(400,1)])
 t=np.clip(v/320+n/110,0,1)[:,:,None]
 a=sky+(np.float32(glow)-sky)*t
 return np.uint8(np.clip(a+n[:,:,None]*.7,0,255))
@functools.lru_cache(16)
def world(mode):
 a=shore(*[(rgb('4c3063'),rgb('ff9154')),(rgb('96585f'),rgb('ffdf9c')),(rgb('322344'),rgb('b88de7')),(rgb('9d301d'),rgb('ffc546'))][mode])
 k=rgb('ffd989') if mode!=2 else cream
 el(a,837,174,103,103,k)
 g=random.Random(717)
 for i in range(100):
  x=g.randrange(1152);y=g.randrange(60,308)
  line(a,x,y,x+g.randint(5,195),y,mix(tuple(map(int,a[y,x])),k,.22),g.randint(1,3))
 for p in range(3):
  m=mix([rgb('ff9154'),rgb('ffdf9c'),rgb('b88de7'),rgb('ffc546')][mode],ink,.33+p*.21)
  for i in range(32):
   x=g.randrange(W);y=g.randint(175,270)+18*p
   box(a,x,y,x+g.randint(12,65),345,m)
   if i%3==0:
    box(a,x+4,y-65,x+11,y,m);line(a,x+6,y-61,x+73,y-83,m,4);line(a,x+61,y-79,x+61,y-20,m)
   for j in range(3):box(a,x+5+9*j,y+8,x+7+9*j,y+11,k)
 box(a,0,318,W,H,coal)
 for i in range(1300):
  x=g.randrange(W);y=g.randrange(318,H);b=g.randint(4,44)
  line(a,x,y,x+b,y,mix(ink,k,g.uniform(.1,.68 if abs(x-840)<(y-280) else .25)),g.randint(1,3))
 return a
def gantry(a,x,y,w,h,k,mark=True):
 box(a,x-w*.5,y,x+w*.5,y+h,k)
 box(a,x-w*.5,y,x-w*.38,y+h,mix(k,cream,.24))
 box(a,x+w*.28,y,x+w*.5,y+h,mix(k,ink,.55))
 for v in [y+6,y+h-12]:
  box(a,x-w*.54,v,x+w*.54,v+6,ink)
  for j in range(9):el(a,x-w*.46+j*w*.112,v+3,1,1,cream)
 if mark:stamp(a,x,y+h*.5,min(w*.31,h*.39),cream)
def belt(a,y,t):
 box(a,0,y,W,y+68,ink)
 line(a,0,y,W,y,cream,2)
 for x in range(-100,1200,52):
  u=x+int(t*415)%52
  el(a,u,y+25,21,21,night);el(a,u,y+25,14,14,ink);el(a,u,y+25,6,6,rust)
  line(a,u,y+25,u+15*cos(t*18),y+25+15*sin(t*18),cream,2)
def crane(a,x,y,k):
 box(a,x-16,y,x+16,477,k);line(a,x,y,x+317,y-101,k,11)
 line(a,x+284,y-90,x+284,y+110,k,2)
 for h in range(8):line(a,x-16,y+h*57,x+16,y+h*57+52,ink,6)
def order(a,t):
 # a cursor pulls a new workforce out of the press
 crane(a,36,143,coal)
 for i in range(11):actor(a,(i+2)%4,(i*139+210*t)%1530-140,342,76,t*15+i,1,False,False,True)
 belt(a,349,t)
 for i in range(6):
  x=(i*254+t*390)%1524-155
  actor(a,i%4,x,435,160,t*16+i,1,False,.46<t<.51,True)
 belt(a,438,t)
 for x in [70,1030]:
  box(a,x-42,-8,x+43,155,ink);gantry(a,x,75+sin(t*pi*4)*58,167,107,rust)
 pointer(a,436+312*t,94+65*sin(t*pi),1.1,(t*3)%1)
def parade(a,t,reverse=False):
 # same port from opposite sides of the crowd
 for x in [110,1040]:
  crane(a,x,110,coal);gantry(a,x,42,105,178,pur if x==110 else rust)
 for y in range(313,480):line(a,0,y,W,y,mix(rgb('846058'),ink,(y-313)/190))
 for x in range(-1300,2400,118):line(a,580+(x-580)*.094,313,x,480,ink,2)
 for r in range(8):
  w=int(21*1.37**r);f=320+int(8*1.55**r)
  for i in range(-int(580/(w*1.24))-1,int(580/(w*1.24))+2):
   if not i:continue
   x=576+i*w*1.26+(r%2)*16-15*t
   actor(a,[0,2,1,2][(r+i)%4],x,f,w,t*10+i,-np.sign(i),reverse,False,True)
 actor(a,3,574+54*t,360+54*t,86,11*t,np.clip(t*5-2,-1,1),False,.37<t<.42,True)
 pointer(a,515+105*t,180+t*92,1.18)
def ferry(a,t,i=1,close=False):
 # bucket ferry, not a walking tank
 for n in range(2):
  w=211 if n==0 else 401
  x=950-t*130 if n==0 else 342+t*205
  y=318 if n==0 else 392
  k=pal[0 if n==0 else i]
  for j in [-1,1]:
   u=x+j*w*.37;v=y-w*.23
   el(a,u,v,w*.245,w*.245,ink);el(a,u,v,w*.207,w*.207,k)
   for l in range(12):
    p=l*pi/6+t*2.2;line(a,u,v,u+w*.18*cos(p),v+w*.18*sin(p),ink,w*.029)
   el(a,u,v,w*.08,w*.08,coal);el(a,u,v,w*.044,w*.044,cream)
  v=y-w*.67+5*sin(9*t)
  for j in range(2):
   u=x+w*(j*.11-.39);box(a,u,v-w*.17,u+w*.075,v,ink)
   line(a,u,v-w*.13,u+w*.075,v-w*.13,rust,6)
  poly(a,[(x-w*.59,v),(x+w*.59,v),(x+w*.39,v+w*.42),(x-w*.39,v+w*.42)],ink)
  gantry(a,x,v,w*.93,w*.39,k,False)
  for j in [-1,1]:
   u=x+j*w*.119
   el(a,u,v+w*.18,w*.111,w*.13,coal);el(a,u,v+w*.18,w*.098,w*.115,cream)
   el(a,u+.043*w*cos(t*pi),v+.192*w,w*.059,w*.086,ink);el(a,u+.043*w*cos(t*pi)-w*.027,v+.16*w,w*.012,w*.012,cream)
  line(a,x+w*.21,v,x+w*.21,v-w*.26,ink,3)
  poly(a,[(x+w*.21,v-w*.26),(x-w*.07,v-w*(.23+.03*sin(t*12))),(x+w*.21,v-w*.14)],rust)
  for j in range(40):
   u=x-w*.6+j*w*.032+sin(t*14+j)*10
   line(a,u,y+3*sin(t*18+j),u+22,y+6,cream if j%4==0 else night,3)
 if close:
  u=int(115+t*171);a[:]=c.resize(a[60:318,u:u+618],(W,H))
def witness(a,t,i,close=False):
 if close:
  actor(a,i,564+48*sin(t*3),[564,952,865,570][i], [827,470,491,476][i],t*10,math.tanh(8*t-3),False,.52<t<.58)
  pointer(a,902-247*t,262+74*sin(4*t),2)
 else:
  crane(a,78,105,night);actor(a,1,370,433,198,0,1);actor(a,0,811,434,290,0,-1)
  actor(a,i,580,433,104,0,cos(t*6),False,.6<t<.68)
  belt(a,439,t);pointer(a,900-260*t,73+222*t,1.5,t if t<.5 else 0)
def scene(name,t):
 mode={'ferry':1,'close':3,'press':2,'muster':1,'red':3,'eye':2,'watch':1,'hush':2}.get(name,0)
 a=world(mode).copy()
 if name in ['ferry','close']:ferry(a,t,1,name=='close')
 elif name in ['muster','backs']:parade(a,t,name=='backs')
 elif name=='press':order(a,t)
 elif name=='march':
  for j in range(2):
   for i in range(6):
    x=(i*331+t*505-j*93)%1986-321
    actor(a,[1,2,0,3][(i+j)%4],x,323+j*148,124+j*118,t*15+i*.22,1,False,.66<t<.71,True)
   belt(a,329+j*145,t)
 elif name=='bell':
  for j in range(4):
   w=(t*271+j*69)%276
   el(a,576,390,w*2,int(w*.24),sun,3)
  gantry(a,576,60+69*sin(4*pi*t),161,268,rust)
  line(a,576,0,576,391,ink,12);stamp(a,576,206+69*sin(4*pi*t),53,cream)
 elif name=='rescue':
  actor(a,1,320+t*122,451,191,t*9,1,False,False,True)
  actor(a,0,847-t*108,451,282,t*9,-1,False,False,True)
  y=367-180*t;actor(a,3,573,y,100,t*10,-1 if t<.4 else 1,False,.38<t<.44,True)
  pointer(a,590,y-11,1.8,(t*2)%1 if t<.5 else 0)
 else:witness(a,t,{'eye':1,'red':0,'hush':2}.get(name,3),name!='watch')
 # small camera drift, paper grain and ash
 d=int(6+5*cos(3*t));a=c.resize(a[5:475,d:d+1128],(W,H))
 for j in range(71):
  u=(13+j*223+t*(130+j))%W;v=(j*79-t*104+8*sin(t*11+j))%H
  line(a,u,v,u+2+j%6,v-1,cream if j%3 else ink,1)
 return a
def tide(name,t):
 # Evacuation. Yellow is the only one looking upriver.
 a=world(2 if name in ('quay','wake') else 3).copy()
 u=210+460*t
 if name in ('quay','wake'):
  a[285:]=c.resize(a[318:],(W,195))
  poly(a,[(0,307),(686,285),(759,293),(114,480),(0,480)],coal)
  for i in range(28):
   q=i/28; x=732-825*q*q
   y=294+194*q*q
   line(a,x,y,x,y+50,ink,7)
   line(a,x,y,x-152,y-4-i*1.2,ink,3)
   actor(a,[1,0,2,2][i%4],x-26,y,10+int(93*q*q),t*8-i*.4,1,False,False,True)
  x=852+64*t; y=360+5*sin(7*t)
  actor(a,3,x,y,87,0,math.tanh(8*t-3))
  poly(a,[(x-112,y-7),(x+135,y-7),(x+76,y+32),(x-73,y+32)],ink)
  line(a,x-112,y-6,x+135,y-6,rust,6)
  stamp(a,x,y+11,16,sun)
  for j in range(42):
   v=x-120-j*8;z=y+30+12*sin(t*10+j)
   line(a,v,z,v+27,z,cream,2)
  if name=='wake':
   x=int(423+t*100);a[:]=c.resize(a[171:428,x:x+617],(W,H))
 else:
  # night shift. lightning knocks out the shipyard
  for j in range(5):
   v=315+j*45; x=-60+250*j-80*t
   crane(a,x,90+j*26,ink)
  actor(a,2,319-74*t,423,154,7*t,1,True,False,True)
  actor(a,3,578+114*t,437,107,t*11,-1,False,.56<t<.64,True)
  if name=='storm':
   for j in range(520):
    x=(j*271-475*t)%1190;y=(j*175+856*t)%507
    line(a,x,y,x-10,y+18,cream if j%7==0 else night)
   if .35<t<.4 or .44<t<.46:a=c.addWeighted(a,.65,world(1),.6,18)
  else:
   pointer(a,u+80,137+144*t,1.7)
 return a
def overhead(t):
 # Top view of the yard. One row breaks step.
 a=world(2).copy()
 a[:]=c.addWeighted(a,.12,np.full_like(a,night),.88,0)
 for x in range(-60,1200,120):
  box(a,x+9,0,x+11,480,ink)
  for y in range(-100,500,90):
   v=y+int(90*t)
   line(a,x+14,v,x+126,v,ink,2)
   line(a,x+23,v-9,x+91,v-9,coal,3)
 for i in range(10):
  jx=34+i*120
  for j in range(-1,6):
   u=jx;v=j*94+int(t*94)
   k=[0,1,2,1][i%4]
   if i==5 and j==2:
    k=3;u+=80*max(0,t-.26);v-=int(t*142)
   el(a,u-22,v+13,47,29,ink)
   el(a,u,v,38,30,mix(pal[k],ink,.36));el(a,u+3,v-7,36,26,pal[k])
   stamp(a,u+5,v-9,18,cream)
 pointer(a,719-28*t,147+72*t,1.45,(t*2)%1)
 return a

# Every flagged franchise interval is fully replaced, including split shots.
edits={
'26':{2:'hush',4:'eye',10:'bell',11:'watch',17:'press',19:'red',20:'eye',22:'bell',24:'muster',25:'ferry',26:'close',27:'plan',28:'march',29:'backs',30:'watch',45:'quay',58:'rescue',60:'bell',61:'hush',62:'storm',76:'hush'},
'14':{6:'bell',8:'watch',15:'backs',16:'muster',17:'ferry',18:'march',30:'storm',31:'close',32:'night',40:'hush',44:'red',45:'backs',46:'hush',47:'ferry',48:'press',49:'march',52:'red',53:'eye',54:'bell',60:'night',61:'eye',62:'storm',63:'quay',64:'wake',67:'rescue',68:'bell',69:'hush',70:'storm',77:'hush'},
'06':{4:'quay',5:'wake',6:'storm',7:'night',8:'hush',34:'ferry',35:'quay',36:'close',40:'night',46:'wake'}}
def design(k,t):return tide(k,t) if k in ['quay','wake','storm','night'] else (overhead(t) if k=='plan' else scene(k,t))
def swatch(colors):
 p=np.array([rgb(i) for i in colors.split()])
 q=np.arange(256)
 l=np.array([np.interp(q,[0,16,54,112,178,232,255],v) for v in p.T]).T
 return np.uint8(np.clip(l,0,255))
luts=[swatch(i) for i in (
'0e0b16 221628 7d252e d44a2b ff8950 ffd997 fff4d3',
'0d0916 211538 523597 8d58db c28cf0 f5cfbd fff3d7',
'0d0a14 191424 372d47 776380 bda09b f5d197 fff5d4',
'100c19 2b1923 8e4724 e39720 ffc238 ffe7a2 fff6d8',
'0f0b17 211936 51355e c06253 ffad50 ffdd97 fff6db')]
# Track dark connected costume regions using lightness keys inside hand-blocked moving windows.
# (start center, end center, horizontal half width, top, bottom, ink)
windows={
'26':{1:[(660,656,252,0,480,0)],3:[(618,612,250,0,480,0)],14:[(958,910,210,0,480,1)],
46:[(182,192,224,0,480,1),(986,943,217,0,480,0)],48:[(267,255,315,215,480,1)],49:[(843,850,293,0,437,0)],50:[(258,247,292,0,480,1)],51:[(701,731,311,0,480,1)],52:[(546,528,150,0,480,0),(917,942,194,60,480,1)],55:[(280,310,255,164,480,0)],56:[(577,567,348,0,480,1)],65:[(323,313,355,30,410,1),(902,898,250,26,380,0)],66:[(164,149,237,0,480,0)],67:[(568,581,208,0,480,0)],77:[(605,623,261,0,480,0)]},
'14':{19:46,21:49,22:50,23:51,28:55,29:56,33:[(567,562,154,32,480,1)],56:14},
'06':{9:[(731,700,350,0,480,1)],12:[(444,400,242,0,480,1),(821,904,245,0,480,0)],13:[(873,900,315,0,480,1),(173,163,176,0,480,0)],14:48,32:14,38:[(560,555,147,0,480,1)],43:[(713,707,287,21,480,1)],47:[(238,212,161,0,480,0)],48:[(917,920,208,0,480,1)],49:[(246,184,249,0,480,0),(954,968,191,0,480,1)],50:[(387,374,219,0,480,1)],52:[(828,789,236,0,480,1)]}}
def cut(key,row):
 i=int(row[2])
 if key=='14' and i==60 and int(row[5])==2834:return None
 return edits[key].get(i)
def tint(a,key,row,t):
 n=int(row[2]);src=row[7]
 gray=c.cvtColor(a,c.COLOR_BGR2GRAY)
 # preserve light in the original face and costume ridges
 y=c.addWeighted(gray,1.62,c.GaussianBlur(gray,(7,7),1.8),-.62,0)
 p=4 if src in ['There Will Be Blood','We Were Soldiers','Apocalypse Now','Holes','Frostpunk','Saving Private Ryan','Dunkirk','Battlefield 1'] else 2
 if src in ('Modern Times','The Stanley Parable Ultra Deluxe','Office Space','WarGames','The Social Network','Inception'):p=1
 out=c.applyColorMap(y,luts[p].reshape(256,1,3))
 masks=windows[key].get(n,[])
 if isinstance(masks,int):masks=windows['26'][masks]
 if masks:
  # Luma segmentation with a soft falloff at the edge of each search region.
  # Compute broad spatial weights at 1/8 scale. Luma boundaries stay at source resolution.
  threshold=55 if src=='Dunkirk' and n in (33,38) else (74 if n in (65,67) else 111)
  ramp=np.uint8(np.clip((threshold-np.arange(256))*6,0,255)*np.clip(np.arange(256)/13,.08,1))
  m=c.LUT(gray,ramp)
  for x,u,r,b,f,i in masks:
   xx,yy=np.meshgrid(np.arange(144)*8+4,np.arange(60)*8+4)
   radius=((xx-x-(u-x)*t)/r)**2+((yy-(b+f)*.5)/((f-b)*.68))**2
   falloff=np.uint8(np.clip((1.26-radius)*.93,0,1)*245)
   matte=c.multiply(m,c.resize(falloff,(W,H)),scale=1/255.)
   z=c.applyColorMap(c.addWeighted(y,1.12,y,0,13),luts[i].reshape(256,1,3))
   weight=c.cvtColor(matte,c.COLOR_GRAY2BGR)
   out=c.add(c.multiply(out,c.bitwise_not(weight),scale=1/255.),c.multiply(z,weight,scale=1/255.))
 # Give existing saturated hand-animated characters, tracking marks and rescue cursor priority.
 hsv=c.cvtColor(a,c.COLOR_BGR2HSV)
 if src in ['Life of Pi','Factorio','WarGames','Papers Please','The Stanley Parable Ultra Deluxe','Spec Ops The Line','Thomas Was Alone','White Chicks','The Menu','Modern Times','Holes','Metal Gear Solid V','Everything Everywhere All at Once','Titanic']:
  m=c.bitwise_or(c.inRange(hsv,(0,114,96),(28,255,255)),c.inRange(hsv,(117,67,54),(164,255,255)))
  c.copyTo(c.addWeighted(a,.78,out,.22,0),m,out)
 return out
def data():
 return json.load(open('prints.json')),list(csv.reader(open('sources.csv')))[1:]
def checkaudio(file):
 return sp.check_output(['ffmpeg','-v','error','-i',str(file),'-map','0:a','-c','copy','-f','hash','-'])
def check(file,frames):
 v=c.VideoCapture(str(file));assert v.isOpened() and v.get(7)==frames and v.get(5)==24 and v.get(3)==W and v.get(4)==H,(file,frames,v.get(7))
 v.release()
def encode(path,audio=None):
 return sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1152x480','-r','24','-i','-']+(['-i',str(audio),'-map','0:v','-map','1:a','-c:a','copy'] if audio else [])+['-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-maxrate','3220k','-bufsize','5000k','-g','48','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=sp.PIPE)
def render(key):
 d,rows=data();source=d[key]['file'];target=source.replace('Ensemble','House-Colors')
 check(source,d[key]['frames'])
 assert hashlib.sha256(Path(source).read_bytes()).hexdigest()==d[key]['sha256']
 v=c.VideoCapture(source);write=encode(target,source);idx=0
 R=[r for r in rows if r[0]==key]
 grains=np.random.default_rng(19).normal(0,2.6,(5,H,W)).astype(np.int16)
 for f in range(d[key]['frames']):
  if f%600==0:print(key,f,flush=True)
  ok,a=v.read();assert ok
  while idx+1<len(R) and int(R[idx+1][5])<=f:idx+=1
  row=R[idx];m,b=map(int,row[5:7]);t=(f-m)/(b-m)
  k=cut(key,row)
  if k:
   out=design(k,t)
   out=c.add(out,c.cvtColor((grains[f%5]+12).astype('uint8'),c.COLOR_GRAY2BGR));out=c.subtract(out,(12,12,12,0))
  else:out=tint(a,key,row,t)
  write.stdin.write(out.tobytes())
 write.stdin.close();assert write.wait()==0
 check(target,d[key]['frames']);assert checkaudio(source)==checkaudio(target);assert os.stat(target).st_size<99000000
 print(key,'verified',flush=True)
def finish():
 d,rows=data();manifest={}
 f=open('house-shots.csv','w');w=csv.writer(f);w.writerow(['Track','Selection','First','End exclusive','Ensemble source','House Colors'])
 for r in rows:
  k=cut(r[0],r)
  if any(tag in r[7] for tag in ('Dune','Star Wars','Empire Strikes Back')):assert k
  w.writerow([r[0],r[2],r[5],r[6],r[7],('Replaced / '+k) if k else ('Local masks + palette' if int(r[2]) in windows[r[0]] else 'Palette')])
 f.close()
 for key in ['26','14','06']:
  rec=d[key].copy();rec['file']=rec['file'].replace('Ensemble','House-Colors')
  path=Path(rec['file']);check(path,rec['frames']);assert checkaudio(path)==checkaudio(d[key]['file'])
  rec.update(bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
  manifest[key]=rec
 manifest['26']['cues']=[[36,'Request'],[1047,'Press'],[1368,'Roll call'],[1647,'March'],[1687,'Backs'],[2227,'Corridor'],[3366,'Rescue']]
 manifest['14']['cues']=[[435,'Line'],[1002,'Tower'],[2048,'Order'],[2336,'Press'],[3265,'Rescue']]
 manifest['06']['cues']=[[287,'Pier'],[1011,'Coats'],[1681,'Exit'],[2831,'Ferry'],[3123,'Tower']]
 Path('house.json').write_text(json.dumps(manifest,indent=2)+'\n')
 c.imwrite('port.jpg',design('press',.2),[1,94])
if __name__=='__main__':
 if sys.argv[1]=='finish':finish()
 else:render(sys.argv[1])
