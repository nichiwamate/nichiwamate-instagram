# 車・道路・お店・年末の場面のドット絵部品（2026-12-12 飲酒運転・帰省の運転／12-16 保険証券チェック で追加）
# 雪のない岡山の冬を想定（枯れ草の地面・雪なしの屋根）。人物・キャラクターは描かない。
from PIL import Image, ImageDraw
import random
from sfc import C
from rpg import G, col, R, P
import rpg_room as RR   # 床・机・書類・カレンダー・電話・松など（G に色を追加する）
from rpg_room import floor, back_wall, papers, calendar, phone, tea, plant, pine_green
G.update(dict(
 cr0=(150,30,40), cr1=(206,58,58), cr2=(240,120,110),     # 赤い車
 cb0=(30,60,110), cb1=(56,100,160), cb2=(120,160,214),     # 青い車
 cw0=(150,156,164), cw1=(214,218,224), cw2=(248,250,252),  # 白い車
 gl0=(30,44,70), gl1=(80,120,160),                         # 窓ガラス
 rd=(70,72,80), rd1=(96,98,106),                           # 道路
 beer0=(196,120,20), beer1=(240,176,40), beer2=(255,214,110), foam=(255,252,240),
 nite0=(30,46,40), nite1=(44,64,52),                        # 夜の地面
 ng=(220,40,40),
))
CARS={'r':('cr0','cr1','cr2'),'b':('cb0','cb1','cb2'),'w':('cw0','cw1','cw2')}

def dry_ground(d,W,H,y0=0,seed=1,night=False):
    # 冬の枯れ草（雪なし）。night=True で夜の色
    base,ks=('nite1',['nite0','nite1','g0']) if night else ('tt1',['tt0','tt1','tt2','g1'])
    R(d,0,y0,W-1,H-1,base); random.seed(seed)
    for _ in range(W*(H-y0)//6): P(d,random.randrange(W),random.randint(y0,H-1),random.choice(ks))

def road_h(d,W,y,h=14,night=False):
    R(d,0,y,W-1,y+h-1,'rd'); R(d,0,y,W-1,y,'st1'); R(d,0,y+h-1,W-1,y+h-1,'st1')
    for x in range(2,W,10): R(d,x,y+h//2,x+4,y+h//2,'lt' if night else 'mw')

def car(d,x,y,c='r',lights=False,face='r'):
    # 上から見た乗用車（横向き 22×12）。face='r' で右向き
    k0,k1,k2=CARS[c]
    R(d,x,y+1,x+21,y+10,'ink'); R(d,x+1,y,x+20,y+11,'ink')
    R(d,x+1,y+1,x+20,y+10,k1); R(d,x+1,y+1,x+20,y+2,k2); R(d,x+1,y+9,x+20,y+10,k0)
    fx,bx=(x+13,x+4) if face=='r' else (x+4,x+13)
    R(d,fx,y+2,fx+4,y+9,'gl0'); R(d,fx+1,y+3,fx+1,y+5,'gl1')   # 前の窓
    R(d,bx,y+3,bx+3,y+8,'gl0')                                   # 後ろの窓
    R(d,min(fx,bx)+4,y+3,max(fx,bx)-1,y+8,k2)                    # 屋根
    hx=x+21 if face=='r' else x
    tx=x if face=='r' else x+21
    P(d,hx,y+2,'lt2'); P(d,hx,y+9,'lt2'); P(d,tx,y+2,'rd1' if not lights else 'ng'); P(d,tx,y+9,'ng' if lights else 'rd1')
    if lights:  # ヘッドライトの光
        for i in range(1,9):
            for j in range(-i//2,i//2+1):
                xx=hx+i if face=='r' else hx-i
                for yy in (y+2+j,y+9+j):
                    if (i+j)%2==0: P(d,xx,yy,'lt')

def plain_house(d,x,y,lit=True,roof='r'):
    # 雪のない家（28幅）
    rk=('r0','r1','r2') if roof=='r' else ('bl0','bl1','bl2')
    for i in range(11):
        R(d,x-i//3,y+i,x+27+i//3,y+i,rk[1] if i%3 else rk[0])
    for i in range(2,11,3): R(d,x-i//3,y+i,x+27+i//3,y+i,rk[2])
    R(d,x-3,y+11,x+30,y+11,'ink')
    R(d,x-2,y+12,x+29,y+21,'wall2')
    for yy in range(y+14,y+22,3): R(d,x-2,yy,x+29,yy,'wall1')
    R(d,x-3,y+12,x-3,y+21,'wall0'); R(d,x+30,y+12,x+30,y+21,'wall0'); R(d,x-3,y+22,x+30,y+22,'ink')
    R(d,x+11,y+14,x+16,y+21,'wall0'); R(d,x+12,y+15,x+15,y+21,'o0'); P(d,x+15,y+18,'o3')
    for wx in (x+2,x+21):
        R(d,wx,y+14,wx+5,y+18,'ink')
        R(d,wx+1,y+15,wx+4,y+17,'lt' if lit else 'i1'); P(d,wx+1,y+15,'lt2' if lit else 'i2')

def izakaya(d,x,y):
    # 赤ちょうちんのお店（30幅、文字なし）
    for i in range(8): R(d,x-i//4,y+i,x+29+i//4,y+i,'g0' if i%2 else 'gn0')
    R(d,x-2,y+8,x+31,y+8,'ink')
    R(d,x-1,y+9,x+30,y+20,'wall1')
    for xx in range(x,x+30,3): R(d,xx,y+9,xx,y+20,'wall0')
    R(d,x-2,y+21,x+31,y+21,'ink')
    # のれん（紺）
    R(d,x+9,y+9,x+20,y+14,'ink'); R(d,x+10,y+9,x+19,y+13,'bl0')
    for xx in (x+12,x+15,x+18): R(d,xx,y+10,xx,y+13,'ink')
    R(d,x+10,y+15,x+19,y+20,'lt')   # 入口の明かり
    # ちょうちん
    for lx in (x+2,x+24):
        R(d,lx+1,y+9,lx+3,y+9,'ink'); R(d,lx,y+10,lx+4,y+15,'ink'); R(d,lx+1,y+10,lx+3,y+15,'rd1'); R(d,lx+1,y+11,lx+1,y+13,'rd2')
        R(d,lx+1,y+12,lx+3,y+12,'rd0'); R(d,lx+1,y+16,lx+3,y+16,'ink')

def mug(d,x,y):
    # ジョッキ（上から少し斜め、10×13）
    R(d,x-1,y-1,x+8,y+12,'ink'); R(d,x,y+2,x+7,y+11,'beer1'); R(d,x,y+2,x+1,y+11,'beer2'); R(d,x+6,y+2,x+7,y+11,'beer0')
    R(d,x,y,x+7,y+2,'foam'); P(d,x+2,y+5,'foam'); P(d,x+4,y+8,'foam')
    R(d,x+9,y+3,x+11,y+3,'ink'); R(d,x+11,y+3,x+11,y+8,'ink'); R(d,x+9,y+8,x+11,y+8,'ink')

def bottle(d,x,y):
    # 一升びん（文字なし、6×18）
    R(d,x+1,y-1,x+4,y+4,'ink'); R(d,x+2,y,x+3,y+4,'g1')
    R(d,x-1,y+4,x+6,y+18,'ink'); R(d,x,y+5,x+5,y+17,'g1'); R(d,x,y+5,x+1,y+17,'g2')
    R(d,x,y+9,x+5,y+13,'mw'); R(d,x+1,y+10,x+4,y+10,'rd1')

def key(d,x,y):
    # 車のかぎ（16×8）
    R(d,x-1,y-1,x+7,y+7,'ink'); R(d,x,y,x+6,y+6,'bl0'); R(d,x+1,y+1,x+2,y+2,'bl2')
    R(d,x+2,y+4,x+4,y+4,'mw')
    R(d,x+7,y+2,x+16,y+4,'ink'); R(d,x+8,y+3,x+15,y+3,'m2'); P(d,x+12,y+4,'ink'); P(d,x+14,y+4,'ink')

def ng_mark(d,cx,cy,r=7):
    # 赤い「×」
    for i in range(-r,r+1):
        for t in (-1,0,1):
            P(d,cx+i+t,cy+i,'ng'); P(d,cx+i+t,cy-i,'ng')

def moon(d,x,y):
    d.ellipse((x,y,x+8,y+8),fill=col('star')); d.ellipse((x+3,y-1,x+11,y+7),fill=col('sky0'))

def night_sky(d,W,h,seed=3):
    R(d,0,0,W-1,h-1,'sky0'); random.seed(seed)
    for _ in range(W*h//40): P(d,random.randrange(W),random.randrange(h),'star')

def pedal_icon():
    # ペダル（アクセル・ブレーキ、18×16）
    img=Image.new('RGBA',(18,16),(0,0,0,0)); d=ImageDraw.Draw(img)
    R(d,0,2,9,15,'ink'); R(d,1,3,8,14,'m1');
    for yy in range(5,14,2): R(d,2,yy,7,yy,'m0')
    R(d,11,0,17,15,'ink'); R(d,12,1,16,14,'m1')
    for yy in range(3,14,2): R(d,13,yy,15,yy,'m0')
    return img

# ---- 12/12 の場面 ----
def cover_night():
    W,H=96,54; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    dry_ground(d,W,H,0,5,True); night_sky(d,W,9)
    moon(d,82,1)
    plain_house(d,6,6); izakaya(d,52,8)
    road_h(d,W,34,14,True)
    car(d,8,35,'w',True,'r'); car(d,62,35,'r',True,'l')
    for (x,y) in ((40,10),(90,18)): pine_green(d,x,y)
    R(d,0,49,W-1,H-1,'nite0')
    for x in range(4,W,16): R(d,x,50,x+1,51,'nite1')
    return img

def drink_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,8,True,(70,16))
    R(d,6,12,60,34,'ink'); R(d,7,13,59,33,'wall3'); R(d,7,13,59,14,(240,214,176)); R(d,7,32,59,33,'wall1')
    mug(d,12,17); mug(d,28,19); bottle(d,46,13)
    # かぎ＋×
    key(d,70,22); ng_mark(d,78,25,9)
    return img

def street_scene():
    W,H=96,40; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    dry_ground(d,W,H,0,8,True); night_sky(d,W,6,9); moon(d,6,0)
    izakaya(d,12,4)
    road_h(d,W,28,12,True)
    R(d,48,8,94,25,'rd1'); R(d,48,8,94,8,'st1')           # 駐車場
    R(d,75,9,75,25,'mw')
    car(d,51,12,'b',False,'r')
    key(d,78,14)
    ng_mark(d,86,17,7)
    return img

def home_scene():
    W,H=96,46; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    dry_ground(d,W,H,0,12)
    plain_house(d,10,4,False,'b')
    # 庭先の駐車スペース
    R(d,48,12,80,28,'st1'); R(d,48,12,80,12,'st2'); R(d,48,28,80,28,'st0')
    car(d,52,15,'w',False,'l')
    for (x,y) in ((88,6),(4,26),(88,26)): pine_green(d,x,y)
    road_h(d,W,32,12,False)
    car(d,20,33,'r',False,'r')
    return img

def summary_icon():
    W,H=40,16; img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    car(d,2,2,'r',False,'r'); key(d,26,5)
    return img

# ---- 12/16 保険証券チェック ----
def broom(d,x,y):
    R(d,x+3,y,x+4,y+14,'wall0'); P(d,x+3,y,'wall2')
    R(d,x-1,y+14,x+8,y+21,'ink'); R(d,x,y+15,x+7,y+20,'beer2')
    for xx in range(x,x+8,2): R(d,xx,y+17,xx,y+20,'beer0')
    R(d,x,y+15,x+7,y+15,'o1')
def filebox(d,x,y):
    # 書類箱（ふたが開いている、22×16）
    # 書類が上から少しのぞく
    for i,k in enumerate(['mw','sn1','mw']):
        R(d,x+2+i*6,y-5+i,x+9+i*6,y+4,'ink'); R(d,x+3+i*6,y-4+i,x+8+i*6,y+4,k); R(d,x+4+i*6,y-2+i,x+7+i*6,y-2+i,'m2')
    R(d,x-1,y+3,x+22,y+15,'ink'); R(d,x,y+4,x+21,y+14,'wall3'); R(d,x,y+4,x+21,y+5,(240,214,176)); R(d,x,y+13,x+21,y+14,'wall1')
    R(d,x+7,y+8,x+14,y+10,'ink'); R(d,x+8,y+9,x+13,y+9,'wall0')
def clean_scene():
    W,H=96,46; img=Image.new('RGB',(W,H)); d=ImageDraw.Draw(img)
    floor(d,W,H); back_wall(d,W,9,False,(64,18))
    # 机
    R(d,8,14,58,36,'ink'); R(d,9,15,57,35,'wall3'); R(d,9,15,57,16,(240,214,176)); R(d,9,34,57,35,'wall1')
    papers(d,14,18); calendar(d,34,19)
    filebox(d,66,26)
    plant(d,4,36)
    return img
def icon(fn,w,h,*a):
    img=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(img); fn(d,*a); return img
