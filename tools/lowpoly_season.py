# ローポリの部品：門松・温度計・太陽・雲・雪のつぶ・スマホ（2026-12-19 年末年始休業のお知らせ／12-23 年末の天気 で追加）
# 人物・キャラクターは描かない。
import math
from lowpoly import Scene, sh, office, fit, NAVY, ORANGE, CREAM, BLUE, RED, GREEN, GRASS, ROAD, METAL
from lowpoly_car import house, road, car, calendar, DRY

BAMBOO = '#5aa067'; STRAW = '#d9b46a'; PINE = '#2f7a4f'

def kadomatsu(s, x, y, k=1.0):
    # 門松（竹3本・松・わらの台）。文字なし
    s.cyl(x, y, 0, 0.75*k, 0.9*k, STRAW, n=10, top='#b8924c')
    for (dx, dy, h) in ((-0.15, -0.2, 2.6), (0.25, 0.1, 2.1), (-0.25, 0.3, 1.7)):
        s.cyl(x+dx*k, y+dy*k, 0.9*k, 0.17*k, h*k, BAMBOO, n=6, top='#e9f2dc')
    bx, by = s.p(x, y+0.4*k, 1.1*k)
    for i, (dx, dy) in enumerate(((-26, -6), (24, -4), (-10, -16), (12, -14))):
        s.flat([(bx, by), (bx+dx*k-10, by+dy*k+8), (bx+dx*k+8, by+dy*k-6)], sh(PINE, 1.1-0.12*(i % 2)))

def thermo(s, x, y, z=0, hot=True, k=1.0):
    # 温度計（立てた筒＋丸い玉）
    s.box(x-0.25*k, y-0.15*k, z, 0.5*k, 0.3*k, 0.25*k, '#d6dde4')
    s.cyl(x, y, z+0.25*k, 0.18*k, 2.4*k, '#f4f7fa', n=8, top='#ffffff')
    col = RED if hot else BLUE
    s.cyl(x, y, z+0.25*k, 0.36*k, 0.5*k, col, n=10)
    s.cyl(x, y, z+0.75*k, 0.1*k, (1.5 if hot else 0.6)*k, col, n=6)

def sun(s, x, y, z, r=0.7):
    cx, cy = s.p(x, y, z); R = s.u*r
    pts = []
    for i in range(16):
        a = math.pi*2*i/16; rr = R*(1.45 if i % 2 == 0 else 1.05)
        pts.append((cx+rr*math.cos(a), cy+rr*math.sin(a)))
    s.flat(pts, '#ffc861')
    oct_ = [(cx+R*math.cos(math.pi*2*i/8), cy+R*math.sin(math.pi*2*i/8)) for i in range(8)]
    for i in range(8):
        s.flat([(cx, cy), oct_[i], oct_[(i+1) % 8]], sh('#ff9f2e', 1.0 + 0.06*((i % 3)-1)))

def cloud(s, x, y, z, col='#e9eef4', k=1.0):
    cx, cy = s.p(x, y, z); u = s.u*k
    for (dx, dy, r) in ((-0.9, 0.15, 0.6), (0.0, -0.2, 0.85), (0.9, 0.15, 0.6)):
        px, py = cx+dx*u, cy+dy*u; R = r*u
        hexa = [(px+R*math.cos(math.pi*2*i/6+0.3), py+R*math.sin(math.pi*2*i/6+0.3)) for i in range(6)]
        for i in range(6):
            s.flat([(px, py), hexa[i], hexa[(i+1) % 6]], sh(col, 1.0 - 0.07*(i % 2) - (0.08 if i in (0, 1) else 0)))

def flake(s, x, y, z, r=0.45, col='#7fb2e5'):
    cx, cy = s.p(x, y, z); R = s.u*r; s.pts += [(cx-R, cy-R), (cx+R, cy+R)]
    for i in range(3):
        a = math.pi*i/3
        s.el.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                    % (cx-R*math.cos(a), cy-R*math.sin(a), cx+R*math.cos(a), cy+R*math.sin(a), col, s.u*0.13))

def smartphone(s, x, y, z=0, k=1.0):
    s.box(x, y, z, 1.0*k, 0.18*k, 1.9*k, '#2a3340')
    s.on_front(x, y, z, 1.0*k, 0.18*k, 1.9*k, 0.08, 0.08, 0.92, 0.9, '#9fd0ef')
    for i in range(3):
        s.on_front(x, y, z, 1.0*k, 0.18*k, 1.9*k, 0.18, 0.62-0.18*i, 0.82, 0.72-0.18*i, '#ffffff')
    s.on_front(x, y, z, 1.0*k, 0.18*k, 1.9*k, 0.18, 0.12, 0.82, 0.22, ORANGE)

# ---- 12/19 年末年始休業のお知らせ ----
def newyear_cover():
    # 事務所の前に門松、横にカレンダー
    s = Scene(520, 280, u=23, ox=200, oy=30, seed=41)
    s.plane(0, 0, 11, 5, 0, DRY, n=6, j=0.07)
    s.plane(0, 5, 11, 6.4, 0, ROAD, n=6)
    office(s, 1.6, 1.0)
    kadomatsu(s, 1.4, 4.0, 0.7); kadomatsu(s, 4.9, 4.0, 0.7)
    calendar(s, 6.6, 2.2, 0, 1.9, 2.1)
    s.tree(9.8, 1.0, 0.9); s.tree(10.2, 3.4, 0.7)
    return s.svg(480)

def phone_scene():
    # スマホと車と家（休業中でも 24 時間つながる）
    s = Scene(520, 220, u=22, ox=170, oy=40, seed=43)
    s.plane(0, 0, 12, 4.6, 0, DRY, n=6, j=0.07)
    road(s, 0, 12, 4.6, 6.4)
    house(s, 0.6, 1.0, roof='#a6463a')
    car(s, 5.4, 1.6, BLUE)
    smartphone(s, 9.6, 2.0, 0, 1.2)
    return s.svg(480)

def check_icon_phone():
    s = Scene(120, 160, u=34, ox=40, oy=20, seed=45); smartphone(s, 0, 0); return s.svg(70)

# ---- 12/23 年末の天気 ----
def weather_cover():
    # 家並みに、太陽（暖かいクリスマス）と雲・雪のつぶ（年末の寒さ）
    s = Scene(540, 300, u=22, ox=230, oy=90, seed=47)
    s.plane(0, 0, 12, 5.2, 0, GRASS, n=6, j=0.08)
    road(s, 0, 12, 5.2, 6.8)
    house(s, 0.8, 1.2, roof='#a6463a', lit=True)
    house(s, 6.6, 1.0, roof='#3e6aa6')
    s.tree(4.9, 0.8, 0.85); s.tree(10.8, 1.2, 0.8)
    thermo(s, 5.0, 3.8, 0, hot=True, k=1.2)
    sun(s, 0.6, -0.6, 4.6, 0.9)
    cloud(s, 8.6, -0.4, 4.8, k=1.1); flake(s, 8.0, 0.4, 3.2, 0.4); flake(s, 9.4, 0.0, 3.0, 0.4)
    return s.svg(480)

def warm_icon():
    s = Scene(130, 150, u=30, ox=55, oy=55, seed=49); sun(s, 0, 0, 0, 0.9); return s.svg(100)
def cold_icon():
    s = Scene(160, 150, u=30, ox=70, oy=50, seed=51); cloud(s, 0, 0, 0); flake(s, -0.3, 1.2, -1.0, 0.35); flake(s, 1.0, 0.8, -1.2, 0.35); return s.svg(110)
def mild_icon():
    s = Scene(130, 150, u=30, ox=55, oy=55, seed=53); thermo(s, 0, 0, 0, hot=True, k=0.9); return s.svg(70)

def prep_scene():
    # 年末の準備：窓辺の部屋ではなく、家の前に車・温度計（冷たい）・雪のつぶ
    s = Scene(520, 230, u=22, ox=170, oy=60, seed=55)
    s.plane(0, 0, 12, 4.8, 0, '#c9cfa0', n=6, j=0.07)
    road(s, 0, 12, 4.8, 6.4)
    house(s, 0.6, 0.9, roof='#3e6aa6', lit=True)
    car(s, 5.2, 1.6, RED)
    thermo(s, 10.0, 2.4, 0, hot=False, k=1.3)
    cloud(s, 8.4, -0.2, 4.2, k=1.0); flake(s, 7.8, 0.6, 2.8, 0.38); flake(s, 9.2, 0.2, 2.6, 0.38)
    return s.svg(480)
