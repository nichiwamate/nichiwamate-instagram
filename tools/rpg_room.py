# 室内（上から見たマップ）と暖房器具・事務所まわりの部品（2026-12-05／12-09 投稿で追加）
from PIL import Image, ImageDraw
import random
from sfc import C, outline
from rpg import G, col, R, P, ground, pine, house
H2=dict(
 fl0=(118,78,50), fl1=(160,110,70), fl2=(186,136,92),
 tt0=(150,160,96), tt1=(184,192,120), tt2=(206,212,150),
 bl0=(40,70,130), bl1=(70,110,170), bl2=(130,170,220),
 hot0=(220,70,30), hot1=(255,130,40), hot2=(255,206,90),
 rd0=(140,30,30), rd1=(200,50,40), rd2=(240,110,90),
 gn0=(40,90,70), gn1=(70,130,100),
 se0=(40,80,140), se1=(60,110,170), se2=(110,160,210),
 lt=(250,212,120), lt2=(255,240,190),
)
G.update(H2)

def floor(d,W,H,y0=0):
    R(d,0,y0,W-1,H-1,'fl1')
    random.seed(11)
    for yy in range(y0,H,4):
        R(d,0,yy,W-1,yy,'fl0')
        off=random.randrange(0,20)
        for xx in range(off,W,22): P(d,xx,yy+1,'fl0'); P(d,xx,yy+2,'fl0')
        R(d,0,yy+1,W-1,yy+1,'fl2') if yy%8==0 else None
def back_wall(d,W,h,night=True,win=None):
    R(d,0,0,W-1,h-1,'wall2')
    for yy in range(2,h,3): R(d,0,yy,W-1,yy,'wall1')
    R(d,0,h-1,W-1,h-1,'wall0'); R(d,0,h,W-1,h,'ink')
    if win:
        x,w=win
        R(d,x-1,1,x+w,h-3,'ink'); R(d,x,2,x+w-1,h-4,'sky0' if night else 'i1')
        R(d,x+w//2,2,x+w//2,h-4,'ink')
        if night:
            d.ellipse((x+2,3,x+5,6),fill=col('star')); P(d,x+w-3,4,'star'); P(d,x+w-5,6,'sn2')
def stove(d,x,y,on=True):
    # 電気ストーブ（正面が下向き）14x16
    R(d,x-1,y-1,x+14,y+14,'ink')
    R(d,x,y,x+13,y+13,'m2'); R(d,x,y,x+13,y+1,'m3'); R(d,x+12,y,x+13,y+13,'m1')
    R(d,x+2,y+3,x+11,y+11,'ink')
    for i,yy in enumerate(range(y+4,y+11,2)):
        R(d,x+3,yy,x+10,yy,'hot1' if on else 'm1');
        if on: R(d,x+4,yy,x+9,yy,'hot2')
    R(d,x+1,y+14,x+12,y+15,'ink'); R(d,x+2,y+14,x+11,y+14,'m0')
    R(d,x+11,y+1,x+12,y+2,'o1')
    if on:
        for i in range(1,5):
            for xx in range(x-i,x+14+i):
                if (xx+i)%2==0 and random.random()<0.55-0.1*i: P(d,xx,y+15+i,'hot1' if i<3 else 'o2')
def oil_stove(d,x,y,on=True):
    # 石油ストーブ（上から見た丸形）18x18
    d.ellipse((x-1,y-1,x+18,y+18),fill=col('ink'))
    d.ellipse((x,y,x+17,y+17),fill=col('m1'))
    d.ellipse((x+2,y+2,x+15,y+15),fill=col('m0'))
    d.ellipse((x+4,y+4,x+13,y+13),fill=col('hot1' if on else 'm1'))
    d.ellipse((x+6,y+6,x+11,y+11),fill=col('hot2' if on else 'm2'))
    for (a,b) in ((x+3,y+8),(x+14,y+8),(x+8,y+3),(x+8,y+14)): P(d,a,b,'ink')
    P(d,x+3,y+3,'m3'); P(d,x+4,y+2,'m3')
def futon(d,x,y,w=20,h=30,col_='bl'):
    R(d,x-1,y-1,x+w,y+h,'ink')
    R(d,x,y,x+w-1,y+h-1,'cream')
    R(d,x+3,y+2,x+w-4,y+6,'mw'); R(d,x+3,y+6,x+w-4,y+6,'sn0')
    R(d,x,y+9,x+w-1,y+h-1,col_+'1')
    for yy in range(y+11,y+h-1,4):
        for xx in range(x+1,x+w-1,4): P(d,xx,yy,col_+'2'); P(d,xx+1,yy+1,col_+'0')
    R(d,x,y+9,x+w-1,y+9,col_+'2'); R(d,x+w-1,y+9,x+w-1,y+h-1,col_+'0')
def rack(d,x,y):
    # 室内物干し（洗濯物）22x10
    R(d,x,y,x,y+9,'ink'); R(d,x+21,y,x+21,y+9,'ink'); R(d,x,y+1,x+21,y+1,'m1')
    cl=[('mw','sn0'),('bl1','bl0'),('o2','o0'),('mw','sn0'),('tt1','tt0')]
    for i,(a,b) in enumerate(cl):
        xx=x+2+i*4; R(d,xx-1,y+1,xx+3,y+8,'ink'); R(d,xx,y+2,xx+2,y+7,a); R(d,xx+2,y+2,xx+2,y+7,b)
def kotatsu(d,x,y):
    R(d,x-1,y-1,x+22,y+18,'ink'); R(d,x,y,x+21,y+17,'o1')
    for xx in range(x,x+22):
        for yy in range(y,y+18):
            if (xx-x)%5 in (0,) or (yy-y)%5==0: P(d,xx,yy,'o0')
    R(d,x+3,y+3,x+18,y+14,'ink'); R(d,x+4,y+4,x+17,y+13,'wall2'); R(d,x+4,y+4,x+17,y+4,'wall3')
    # みかん
    for (a,b) in ((x+8,y+7),(x+11,y+8)):
        R(d,a,b,a+2,b+2,'o1'); P(d,a,b,'o3'); P(d,a+1,b-1,'g1')
def polytank(d,x,y,c='rd'):
    R(d,x-1,y-1,x+9,y+12,'ink'); R(d,x,y,x+8,y+11,c+'1'); R(d,x,y,x+1,y+11,c+'2'); R(d,x+7,y,x+8,y+11,c+'0')
    R(d,x+1,y-3,x+3,y-1,'ink'); P(d,x+2,y-2,'m3')
    R(d,x+5,y-2,x+8,y-1,'ink'); R(d,x+5,y,x+8,y,'ink')
    for yy in (y+4,y+8): R(d,x+1,yy,x+7,yy,c+'0')
def cart_tank(d,x,y):
    # カートリッジタンク（横から）16x10
    R(d,x-1,y-1,x+16,y+10,'ink'); R(d,x,y,x+15,y+9,'m2'); R(d,x,y,x+15,y+1,'m3'); R(d,x,y+8,x+15,y+9,'m1')
    R(d,x+4,y-3,x+11,y-1,'ink'); R(d,x+5,y-2,x+10,y-2,'o1')
    R(d,x-4,y+3,x-1,y+6,'ink'); R(d,x-3,y+4,x-2,y+5,'o1')  # 口金
def gas_can(d,x,y):
    R(d,x-1,y-1,x+9,y+12,'ink'); R(d,x,y,x+8,y+11,'gn1'); R(d,x,y,x+1,y+11,'m2'); R(d,x+7,y,x+8,y+11,'gn0')
    R(d,x+6,y-3,x+8,y-1,'ink'); P(d,x+7,y-2,'m3')
    R(d,x+2,y+3,x+6,y+8,'gn0'); R(d,x+3,y+4,x+5,y+7,'gn1')
def outlet(d,x,y):
    R(d,x-1,y-1,x+9,y+11,'ink'); R(d,x,y,x+8,y+10,'mw'); R(d,x,y+10,x+8,y+10,'sn0')
    for yy in (y+2,y+6): R(d,x+2,yy,x+2,yy+2,'ink'); R(d,x+6,yy,x+6,yy+2,'ink')
def plug_cord(d,x,y,path,k='mw'):
    R(d,x-1,y-1,x+5,y+5,'ink'); R(d,x,y,x+4,y+4,k); R(d,x,y+4,x+4,y+4,'sn0')
    px_,py_=x+2,y+5
    for (dx,dy) in path:
        for _ in range(abs(dx)+abs(dy)):
            if dx: px_+=1 if dx>0 else -1; dx-=1 if dx>0 else -1
            elif dy: py_+=1 if dy>0 else -1; dy-=1 if dy>0 else -1
            P(d,px_,py_,'ink'); P(d,px_+1,py_,'m0')
def tap_strip(d,x,y,n=4):
    w=6*n+2
    R(d,x-1,y-1,x+w,y+7,'ink'); R(d,x,y,x+w-1,y+6,'mw'); R(d,x,y+6,x+w-1,y+6,'sn0')
    for i in range(n): R(d,x+2+i*6,y+1,x+5+i*6,y+5,'ink'); R(d,x+3+i*6,y+2,x+4+i*6,y+4,('mw','o2','bl2','tt1')[i%4])
    R(d,x+w-3,y+2,x+w-2,y+3,'hot0')
def spark(d,x,y):
    for (a,b,k) in ((0,0,'hot2'),(1,0,'hot2'),(-1,0,'hot2'),(0,1,'hot2'),(0,-1,'hot2'),(2,-2,'hot1'),(-2,2,'hot1'),(2,2,'hot1'),(-2,-2,'hot1'),(3,0,'o2'),(-3,0,'o2'),(0,3,'o2'),(0,-3,'o2')):
        P(d,x+a,y+b,k)
def blanket(d,x,y):
    # たたんだ電気毛布＋コントローラー
    for i in range(3):
        R(d,x-1,y+i*4-1,x+18,y+i*4+3,'ink'); R(d,x,y+i*4,x+17,y+i*4+2,'rd2' if i%2 else 'o3')
    R(d,x+19,y+5,x+24,y+5,'ink'); R(d,x+24,y+3,x+29,y+9,'ink'); R(d,x+25,y+4,x+28,y+8,'mw'); P(d,x+26,y+5,'hot1')
def extinguisher(d,x,y):
    R(d,x-1,y+2,x+7,y+17,'ink'); R(d,x,y+3,x+6,y+16,'rd1'); R(d,x,y+3,x+1,y+16,'rd2'); R(d,x+5,y+3,x+6,y+16,'rd0')
    R(d,x+1,y+7,x+5,y+11,'mw'); R(d,x+2,y+8,x+4,y+10,'o1')
    R(d,x+1,y-1,x+5,y+2,'ink'); R(d,x+2,y,x+4,y+1,'m2'); R(d,x+5,y,x+9,y,'ink'); R(d,x+9,y,x+9,y+8,'ink')
def warn(d,x,y):
    # オレンジのひし形の「！」
    for i in range(6):
        R(d,x+5-i,y+i,x+5+i,y+i,'ink'); R(d,x+5-i,y+11-i,x+5+i,y+11-i,'ink')
    for i in range(1,6):
        R(d,x+6-i,y+i,x+4+i,y+i,'hot1'); R(d,x+6-i,y+11-i,x+4+i,y+11-i,'hot1')
    R(d,x+5,y+3,x+5,y+6,'ink'); P(d,x+5,y+8,'ink')

# ---- 場面 ----
def heat_cover():
    W,H=96,56; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,12,True,(40,16))
    R(d,4,14,27,H-6,'tt1')
    for yy in range(14,H-6,8): R(d,4,yy,27,yy,'tt0')
    R(d,15,14,15,H-6,'tt0'); d.rectangle((3,13,28,H-5),outline=col('ink'))
    futon(d,6,18,20,30)
    random.seed(4); stove(d,36,18,True)
    rack(d,32,42)
    kotatsu(d,64,22)
    polytank(d,86,16)
    warn(d,52,30)
    return img
def distance_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,8,False,(70,14))
    random.seed(8); stove(d,10,12,True)
    # 距離の点線
    for xx in range(28,66,3): P(d,xx,19,'ink'); P(d,xx+1,19,'ink')
    R(d,27,16,27,22,'ink'); R(d,66,16,66,22,'ink')
    rack(d,70,15)
    futon(d,70,29,22,10,'bl')
    return img
def night_scene():
    W,H=96,44; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,10,True,(12,18))
    R(d,40,12,92,H-3,'tt1')
    for xx in range(40,93,13): R(d,xx,12,xx,H-3,'tt0')
    d.rectangle((39,11,93,H-2),outline=col('ink'))
    futon(d,46,15,20,26); futon(d,70,15,20,26,'o')
    random.seed(2); stove(d,14,18,False)
    plug_cord(d,4,32,[(0,6),(8,0)])
    R(d,1,30,9,30,'ink')
    return img
def cord_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H,0); back_wall(d,W,14,False)
    outlet(d,6,2)
    tap_strip(d,4,24,4)
    for i,(dx) in enumerate((0,6,12,18)):
        xx=7+dx
        for yy in range(31,36): P(d,xx,yy,'ink')
    spark(d,30,27)
    kotatsu(d,40,18)
    blanket(d,66,22)
    plug_cord(d,6,12,[(0,6)])
    return img
def oil_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    # 屋外（玄関先）と土間
    R(d,0,0,W-1,H-1,'st1'); random.seed(9)
    for _ in range(260): P(d,random.randrange(W),random.randrange(H),random.choice(['st0','st2']))
    R(d,0,0,W-1,10,'wall2')
    for yy in range(2,11,3): R(d,0,yy,W-1,yy,'wall1')
    R(d,0,11,W-1,11,'ink')
    oil_stove(d,8,16,False)
    cart_tank(d,36,22)
    polytank(d,62,20,'rd')
    gas_can(d,82,20)
    # 灯油とガソリンの間の仕切り
    for yy in range(14,H-2,2): P(d,77,yy,'ink')
    return img
def ext_icon():
    img=Image.new('RGBA',(12,20),(0,0,0,0)); d=ImageDraw.Draw(img); extinguisher(d,1,1); return img

# ---- 事務所（12/9） ----
def pine_green(d,x,y):
    # 雪のない松（11幅・14高）
    for i in range(10):
        hw=min(5,(i+1)//2+(1 if i>5 else 0))
        R(d,x-hw,y+i,x+hw,y+i,'g1' if i%3 else 'g0'); P(d,x-hw,y+i,'g0'); P(d,x+hw,y+i,'g0')
        if i%3==1: P(d,x-hw+1,y+i,'g2')
    R(d,x-1,y+10,x+1,y+12,'wall0')
def plant(d,x,y):
    R(d,x-1,y+8,x+7,y+14,'ink'); R(d,x,y+9,x+6,y+13,'o1'); R(d,x,y+9,x+6,y+9,'o3')
    d.ellipse((x-3,y-2,x+9,y+9),fill=col('ink')); d.ellipse((x-2,y-1,x+8,y+8),fill=col('g1'))
    for (a,b) in ((1,1),(4,3),(2,5),(6,1)): P(d,x+a,y+b,'g2')
def sea(d,x0,y0,x1,y1):
    R(d,x0,y0,x1,y1,'se1'); random.seed(21)
    for _ in range((x1-x0)*(y1-y0)//10):
        x,y=random.randint(x0,x1-2),random.randint(y0,y1)
        R(d,x,y,x+1,y,random.choice(['se2','se0','se2']))
def office(d,x,y):
    # 平屋の事務所（30幅）
    for i in range(10):
        R(d,x-i//4,y+i,x+29+i//4,y+i,'bl0' if i%3==0 else 'bl1')
    R(d,x-3,y+10,x+32,y+10,'ink')
    R(d,x-2,y+11,x+31,y+22,'cream')
    for yy in range(y+13,y+23,3): R(d,x-2,yy,x+31,yy,'sn1')
    R(d,x-3,y+11,x-3,y+22,'sn0'); R(d,x+32,y+11,x+32,y+22,'sn0'); R(d,x-3,y+23,x+32,y+23,'ink')
    # 看板（文字なし）
    R(d,x+6,y+11,x+23,y+14,'ink'); R(d,x+7,y+12,x+22,y+13,'o1')
    # 入口（明かり）
    R(d,x+11,y+15,x+18,y+22,'ink'); R(d,x+12,y+16,x+17,y+22,'lt'); R(d,x+14,y+16,x+15,y+22,'lt2')
    for wx in (x+1,x+22):
        R(d,wx,y+15,wx+5,y+19,'ink'); R(d,wx+1,y+16,wx+4,y+18,'lt'); P(d,wx+1,y+16,'lt2')
def town_cover():
    W,H=96,54; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    R(d,0,0,W-1,H-1,'g2'); random.seed(31)
    for _ in range(300): P(d,random.randrange(W),random.randrange(38),random.choice(['g1','g2','g1','tt1']))
    sea(d,0,40,W-1,H-1)
    R(d,0,38,W-1,39,'st1'); R(d,0,40,W-1,40,'st0')
    R(d,0,30,W-1,35,'st1'); R(d,0,30,W-1,30,'st2'); R(d,0,35,W-1,35,'st0')
    office(d,34,6)
    R(d,45,30,52,30,'st2')
    for yy in range(23,30): R(d,46,yy,51,yy,'st2')
    for (px_,py_) in ((6,4),(18,12),(84,4),(90,16)): pine_green(d,px_,py_)
    # 船
    R(d,14,45,27,48,'ink'); R(d,15,45,26,47,'mw'); R(d,19,42,22,44,'ink'); R(d,20,43,21,44,'o1')
    R(d,70,48,79,50,'ink'); R(d,71,48,78,49,'o3')
    # 島
    d.ellipse((58,41,72,47),fill=col('g1')); d.ellipse((60,42,70,46),fill=col('g2'))
    return img
def phone(d,x,y):
    R(d,x-1,y+3,x+15,y+13,'ink'); R(d,x,y+4,x+14,y+12,'bl1'); R(d,x,y+4,x+14,y+5,'bl2')
    R(d,x+3,y+7,x+11,y+11,'ink')
    for (a,b) in ((4,8),(7,8),(10,8),(4,10),(7,10),(10,10)): P(d,x+a,y+b,'mw')
    R(d,x-1,y-1,x+15,y+2,'ink'); R(d,x,y,x+14,y+1,'bl0'); R(d,x-1,y+1,x+2,y+4,'ink'); R(d,x+12,y+1,x+15,y+4,'ink')
def papers(d,x,y):
    R(d,x+2,y-2,x+15,y+15,'ink'); R(d,x+3,y-1,x+14,y+14,'sn1')
    R(d,x-1,y-1,x+12,y+16,'ink'); R(d,x,y,x+11,y+15,'mw')
    for yy in range(y+3,y+14,3): R(d,x+2,yy,x+9,yy,'m2')
    R(d,x+2,y+3,x+6,y+3,'o1')
def tea(d,x,y):
    d.ellipse((x-1,y-1,x+8,y+8),fill=col('ink')); d.ellipse((x,y,x+7,y+7),fill=col('mw'))
    d.ellipse((x+2,y+2,x+5,y+5),fill=col('tt0'))
def desk_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,8,False,(8,14))
    R(d,14,12,82,34,'ink'); R(d,15,13,81,33,'wall3'); R(d,15,13,81,14,(240,214,176)); R(d,15,32,81,33,'wall1')
    phone(d,22,16); papers(d,44,15); tea(d,64,20)
    # ペン
    R(d,70,26,77,27,'ink'); R(d,71,26,76,26,'o1')
    plant(d,87,14)
    return img
def calendar(d,x,y):
    R(d,x-1,y-1,x+20,y+18,'ink'); R(d,x,y,x+19,y+17,'mw'); R(d,x,y,x+19,y+3,'o1')
    for r_ in range(3):
        for c_ in range(5):
            R(d,x+2+c_*4,y+6+r_*4,x+3+c_*4,y+7+r_*4,'m2' if c_<4 else 'rd2')
    R(d,x+4,y-3,x+5,y+1,'ink'); R(d,x+14,y-3,x+15,y+1,'ink')
def info_scene():
    W,H=96,34; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    R(d,0,0,W-1,H-1,'g2'); random.seed(41)
    for _ in range(200): P(d,random.randrange(W),random.randrange(H),random.choice(['g1','tt1']))
    R(d,0,28,W-1,H-1,'st1'); R(d,0,28,W-1,28,'st2')
    office(d,8,3)
    calendar(d,52,8); phone(d,78,12)
    return img
