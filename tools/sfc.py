from PIL import Image, ImageDraw
import random, base64, io
C=dict(
 ink=(20,34,48), navy=(31,58,77),
 sky0=(22,36,70), sky1=(34,56,100), sky2=(52,82,130), sky3=(80,112,160),
 star=(255,248,210),
 wall0=(150,112,84), wall1=(178,136,100), wall2=(204,164,122), wall3=(226,192,150),
 m0=(70,84,98), m1=(110,128,144), m2=(160,178,192), m3=(214,226,234), mw=(250,252,255),
 o0=(140,70,34), o1=(192,112,58), o2=(226,152,96), o3=(246,196,150),
 i0=(120,180,220), i1=(176,220,244), i2=(232,248,255),
 sn0=(170,190,220), sn1=(214,226,244), sn2=(250,252,255),
 ground0=(96,120,160),
 st0=(160,150,140), st1=(205,198,188),
 cream=(255,253,248),
)
def px(d,x,y,c): d.point((x,y),fill=C[c] if isinstance(c,str) else c)
def rect(d,x0,y0,x1,y1,c): d.rectangle((x0,y0,x1,y1),fill=C[c] if isinstance(c,str) else c)
def dither_band(d,x0,x1,y,c1,c2):
    for x in range(x0,x1+1):
        px(d,x,y,c1 if (x+y)%2 else c2)
def outline(img):
    # add 1px ink outline around non-transparent pixels
    w,h=img.size; src=img.load(); out=img.copy(); o=out.load()
    for y in range(h):
        for x in range(w):
            if src[x,y][3]==0:
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    nx,ny=x+dx,y+dy
                    if 0<=nx<w and 0<=ny<h and src[nx,ny][3]>0:
                        o[x,y]=C['ink']+(255,);break
    return out
def uri(img,scale):
    img=img.resize((img.width*scale,img.height*scale),Image.NEAREST)
    b=io.BytesIO(); img.save(b,'PNG')
    return f'<img src="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" width="{img.width}" height="{img.height}" style="display:block;image-rendering:pixelated">'

def frame(img):
    W,H=img.size; d=ImageDraw.Draw(img)
    d.rectangle((0,0,W-1,H-1),outline=C['ink']); d.rectangle((1,1,W-2,H-2),outline=C['m3'])
    for (x,y) in((0,0),(W-1,0),(0,H-1),(W-1,H-1)): img.putpixel((x,y),(0,0,0,0))
    return img

def scene_cover():
    W,H=90,52; img=Image.new('RGBA',(W,H),C['sky0']+(255,)); d=ImageDraw.Draw(img)
    bands=[('sky0',0,9),('sky1',10,19),('sky2',20,29),('sky3',30,40)]
    for c,a,b in bands: rect(d,0,a,W-1,b,c)
    for y,(a,b) in ((9,('sky0','sky1')),(19,('sky1','sky2')),(29,('sky2','sky3'))): dither_band(d,0,W-1,y,a,b)
    random.seed(3)
    for _ in range(14): px(d,random.randint(2,W-3),random.randint(2,24),'star')
    # moon
    d.ellipse((70,5,79,14),fill=C['star']); d.ellipse((73,4,82,13),fill=C['sky0'])
    # house wall (left)
    rect(d,0,14,46,44,'wall1')
    for yy in range(14,45,4): rect(d,0,yy,46,yy,'wall0'); rect(d,0,yy+1,46,yy+1,'wall2')
    rect(d,47,14,47,44,'wall0')
    # roof snow edge
    rect(d,0,11,49,13,'sn2'); rect(d,0,13,49,13,'sn1')
    for x in (6,14,22,31,40,47): rect(d,x,14,x,14+ (x%3)+1,'i1'); px(d,x,15+(x%3),'i2')
    # window
    rect(d,8,20,20,32,'ink'); rect(d,9,21,19,31,(250,212,120)); rect(d,14,21,14,31,'ink'); rect(d,9,26,19,26,'ink')
    rect(d,9,21,13,22,(255,236,180))
    # thermometer on wall
    rect(d,37,18,40,32,'ink'); rect(d,38,19,39,31,'mw'); rect(d,38,27,39,31,'i0'); rect(d,36,30,41,34,'ink'); rect(d,37,31,40,33,'i0')
    for yy in (20,23,26): px(d,41,yy,'ink')
    # ground snow
    rect(d,0,44,W-1,H-1,'sn1'); rect(d,0,44,W-1,44,'sn2')
    for x in range(0,W,7): rect(d,x,45,x+3,45,'sn2')
    dither_band(d,0,W-1,49,'sn0','sn1'); rect(d,0,50,W-1,H-1,'sn0')
    # standpipe + faucet (outdoor) at x~58
    px0=58
    rect(d,px0,24,px0+5,46,'m1'); rect(d,px0,24,px0+1,46,'m2'); rect(d,px0+4,24,px0+5,46,'m0'); rect(d,px0+1,25,px0+1,45,'m3')
    d.rectangle((px0-1,23,px0+6,47),outline=C['ink'])
    # faucet head
    rect(d,px0-6,24,px0-1,29,'m1'); rect(d,px0-6,24,px0-1,25,'m3'); rect(d,px0-6,28,px0-1,29,'m0')
    d.rectangle((px0-7,23,px0,30),outline=C['ink'])
    rect(d,px0-7,30,px0-4,34,'m1'); rect(d,px0-7,30,px0-6,34,'m2'); d.rectangle((px0-8,30,px0-3,35),outline=C['ink'])
    # handle (orange)
    rect(d,px0-6,18,px0-2,22,'o1'); rect(d,px0-6,18,px0-3,19,'o3'); rect(d,px0-5,22,px0-3,22,'o0'); d.rectangle((px0-7,17,px0-1,23),outline=C['ink'])
    # icicle from spout
    for i,(w,c) in enumerate([(4,'i1'),(4,'i1'),(3,'i1'),(3,'i0'),(2,'i1'),(2,'i0'),(1,'i1'),(1,'i0')]):
        rect(d,px0-7+(4-w)//2,36+i,px0-7+(4-w)//2+w-1,36+i,c)
    rect(d,px0-7,36,px0-7,39,'i2')
    # snow cap on faucet & pipe
    rect(d,px0-7,22,px0,22,'sn2'); rect(d,px0-1,21,px0+6,22,'sn2'); rect(d,px0,21,px0+5,21,'sn1')
    # snow on ground mound at pipe base
    d.ellipse((px0-4,43,px0+10,49),fill=C['sn2'])
    # falling snow
    random.seed(7)
    for _ in range(22):
        x,y=random.randint(1,W-2),random.randint(1,42)
        if 0<=x<47 and 14<=y<=44: continue
        px(d,x,y,'sn2')
    return frame(img)

def scene_pipe():
    W,H=90,34; img=Image.new('RGBA',(W,H),C['wall1']+(255,)); d=ImageDraw.Draw(img)
    for yy in range(0,H,4): rect(d,0,yy,W-1,yy,'wall0'); rect(d,0,yy+1,W-1,yy+1,'wall2')
    # ground
    rect(d,0,27,W-1,H-1,'sn1'); rect(d,0,27,W-1,27,'sn2'); dither_band(d,0,W-1,31,'sn0','sn1'); rect(d,0,32,W-1,H-1,'sn0')
    # horizontal pipe y 9-15 then down into ground at x 74
    def hpipe(x0,x1,y):
        rect(d,x0,y,x1,y+5,'m1'); rect(d,x0,y,x1,y+1,'m2'); rect(d,x0,y+1,x1,y+1,'m3'); rect(d,x0,y+4,x1,y+5,'m0')
        rect(d,x0,y-1,x1,y-1,'ink'); rect(d,x0,y+6,x1,y+6,'ink')
    hpipe(0,72,9)
    rect(d,73,9,78,28,'m1'); rect(d,73,9,74,28,'m2'); rect(d,74,10,74,28,'m3'); rect(d,77,9,78,28,'m0')
    rect(d,72,8,79,8,'ink'); rect(d,79,8,79,28,'ink'); rect(d,72,16,72,28,'ink')
    # elbow highlight
    # wrapped section x 22-56: blanket (orange plaid) + vinyl shine
    x0,x1=22,56
    rect(d,x0,6,x1,18,'o1')
    for x in range(x0,x1+1):
        for y in range(6,19):
            if (x-x0)%6 in (0,1): px(d,x,y,'o2')
            if (y-6)%5==2: px(d,x,y,'o0' if (x-x0)%6 in (0,1) else 'o0')
    rect(d,x0,6,x1,6,'o3'); rect(d,x0,18,x1,18,'o0')
    # vinyl shine
    for x in range(x0+2,x1-1,9): rect(d,x,8,x+3,8,'i2'); px(d,x+4,9,'i1')
    d.rectangle((x0-1,5,x1+1,19),outline=C['ink'])
    # ties
    for tx in (x0+4,x1-4):
        rect(d,tx,5,tx+1,19,'st1'); rect(d,tx+1,5,tx+1,19,'st0')
    # snowflakes
    for (sx,sy) in ((8,22),(64,22),(84,4),(4,3),(46,24)):
        for dx,dy in ((0,0),(1,0),(-1,0),(0,1),(0,-1)): px(d,sx+dx,sy+dy,'sn2')
        for dx,dy in ((1,1),(-1,-1),(1,-1),(-1,1)): px(d,sx+dx*2,sy+dy*2,'sn1')
    return frame(img)

def kettle():
    W,H=28,26; img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    # steam
    for i,(x,y) in enumerate([(9,0),(10,1),(9,2),(10,3),(15,1),(16,2),(15,3),(16,4)]): px(d,x,y,'st1')
    # handle arc
    # side handle (orange)
    rect(d,0,13,1,19,'o1'); rect(d,0,13,3,13,'o1'); rect(d,0,19,3,19,'o1'); px(d,0,14,'o3')
    # lid knob
    rect(d,10,8,14,10,'o1'); rect(d,10,8,12,8,'o3')
    # body
    d.ellipse((3,10,21,24),fill=C['m1']); d.rectangle((3,17,21,23),fill=C['m1'])
    d.ellipse((4,11,19,21),fill=C['m2']); rect(d,6,11,18,11,'m0'); d.ellipse((5,12,11,17),fill=C['m3']); rect(d,6,13,7,14,'mw')
    rect(d,3,22,21,23,'m0')
    # spout
    for i in range(6): rect(d,21+i,19-i,22+i,20-i,'m1'); px(d,21+i,19-i,'m3')
    img=outline(img)
    return img

def valve():
    W,H=26,26; img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    # pipe horizontal
    rect(d,0,15,25,20,'m1'); rect(d,0,15,25,16,'m3'); rect(d,0,19,25,20,'m0')
    # valve body
    rect(d,9,11,16,22,'m1'); rect(d,9,11,10,22,'m2'); rect(d,15,11,16,22,'m0')
    rect(d,12,6,13,11,'m0')
    # wheel (orange) top
    d.ellipse((5,2,20,8),fill=C['o1']); d.ellipse((8,3,17,7),fill=(0,0,0,0)); rect(d,12,3,13,7,'o0'); rect(d,6,5,19,5,'o0')
    d.arc((5,2,20,8),200,330,fill=C['o3'])
    # tape on pipe left
    rect(d,2,14,6,21,'mw'); rect(d,2,14,6,14,'sn1'); rect(d,6,14,6,21,'sn0')
    # water drops
    px(d,22,23,'i0'); px(d,22,24,'i1'); px(d,19,24,'i0')
    return outline(img)
