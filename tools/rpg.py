from PIL import Image, ImageDraw
import random
from sfc import C, uri, kettle, valve
G=dict(g0=(24,64,48),g1=(40,104,72),g2=(72,144,96),
       r0=(60,40,60),r1=(120,60,70),r2=(170,90,90),
       st0=(110,100,96),st1=(160,150,140),st2=(200,192,180))
def col(k): return k if isinstance(k,tuple) else (C.get(k) or G[k])
def R(d,x0,y0,x1,y1,k):
    if x1<x0 or y1<y0: return
    d.rectangle((x0,y0,x1,y1),fill=col(k))
def P(d,x,y,k): d.point((x,y),fill=col(k))
def ground(d,W,H,seed=1):
    R(d,0,0,W-1,H-1,'sn1'); random.seed(seed)
    for _ in range(W*H//14):
        x,y=random.randrange(W),random.randrange(H); P(d,x,y,random.choice(['sn2','sn0','sn2']))
def pine(d,x,y):
    # x,y = top center; 11 wide, 14 tall
    for i in range(10):
        w=1+i//1 if i<10 else 10
        hw=min(5,(i+1)//2+ (1 if i>5 else 0))
        R(d,x-hw,y+i,x+hw,y+i,'g1' if i%3 else 'g0')
        P(d,x-hw,y+i,'g0'); P(d,x+hw,y+i,'g0')
        if i%3==0: R(d,x-hw+1,y+i,x+hw-1,y+i,'sn2')
    R(d,x-1,y+10,x+1,y+12,'wall0')
    d.ellipse((x-5,y+11,x+5,y+14),fill=col('sn0'))
def house(d,x,y):
    # 28 wide; roof 12 tall; wall 10 tall
    for i in range(12):
        R(d,x-i//3,y+i,x+27+i//3,y+i,'r1' if i%3 else 'r0')
    R(d,x-1,y,x+28,y+3,'sn2'); R(d,x-2,y+4,x+29,y+4,'sn1')
    for i in range(5,12,3): R(d,x-i//3,y+i,x+27+i//3,y+i,'r2')
    R(d,x-3,y+12,x+30,y+12,'r0')
    R(d,x-2,y+13,x+29,y+23,'wall2'); 
    for yy in range(y+15,y+24,3): R(d,x-2,yy,x+29,yy,'wall1')
    R(d,x-3,y+13,x-3,y+23,'wall0'); R(d,x+30,y+13,x+30,y+23,'wall0'); R(d,x-3,y+24,x+30,y+24,'wall0')
    # door
    R(d,x+11,y+15,x+16,y+23,'wall0'); R(d,x+12,y+16,x+15,y+23,'o0'); P(d,x+15,y+19,'o3')
    # windows lit
    for wx in (x+2,x+21):
        R(d,wx,y+15,wx+5,y+19,'ink'); R(d,wx+1,y+16,wx+4,y+18,(250,212,120)); P(d,wx+1,y+16,(255,240,190))
def faucet(d,x,y):
    # standpipe at x..x+2, y..y+10
    R(d,x-1,y-1,x+3,y+11,'ink'); R(d,x,y,x+2,y+10,'m1'); R(d,x,y,x,y+10,'m3')
    R(d,x+3,y+1,x+6,y+3,'ink'); R(d,x+3,y+2,x+5,y+2,'m2')
    R(d,x+5,y+3,x+7,y+5,'ink'); P(d,x+6,y+4,'m1')
    R(d,x,y-3,x+2,y-2,'o1'); P(d,x+1,y-1,'ink')
    R(d,x-1,y-2,x+3,y-1,'sn2')
    for i,k in enumerate(['i2','i1','i1','i0']): P(d,x+6,y+6+i,k)
    d.ellipse((x-3,y+9,x+5,y+13),fill=col('sn2'))
def pond(d,x,y,w,h):
    d.ellipse((x-1,y-1,x+w+1,y+h+1),fill=col('st0'))
    d.ellipse((x,y,x+w,y+h),fill=col('i1'))
    for i in range(3): R(d,x+3+i*5,y+2+i,x+6+i*5,y+2+i,'i2')
def cover():
    W,H=96,52; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img); ground(d,W,H,2)
    # path
    R(d,44,36,52,H-1,'sn0')
    pond(d,64,38,24,10)
    house(d,34,10)
    faucet(d,70,18)
    for (px,py) in ((8,4),(18,14),(6,26),(84,4),(16,36),(90,22)): pine(d,px,py)
    random.seed(5)
    for _ in range(18): P(d,random.randrange(W),random.randrange(H),'mw')
    return img
def pipe_scene():
    W,H=88,34; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img); ground(d,W,H,3)
    # back wall of house (side view band)
    R(d,0,0,W-1,17,'wall2')
    for yy in range(2,18,3): R(d,0,yy,W-1,yy,'wall1')
    R(d,0,18,W-1,18,'wall0')
    # pipe along wall foot y 12-15, then into ground at x 76
    R(d,0,11,77,16,'ink'); R(d,0,12,76,15,'m1'); R(d,0,12,76,12,'m3')
    R(d,72,11,78,28,'ink'); R(d,73,12,77,28,'m1'); R(d,73,12,73,28,'m3')
    d.ellipse((69,26,81,31),fill=col('sn2'))
    # wrap
    R(d,23,8,55,19,'ink'); R(d,24,9,54,18,'o1')
    for xx in range(24,55,6): R(d,xx,9,xx+1,18,'o2')
    for yy in (12,15): R(d,24,yy,54,yy,'o0')
    R(d,24,9,54,9,'o3')
    for tx in (27,50): R(d,tx,8,tx+1,19,'st2')
    for (px,py) in ((8,20),(88,20)): pine(d,px,py)
    random.seed(6)
    for _ in range(14): P(d,random.randrange(W),random.randrange(H),'mw')
    return img
