# ローポリの部品：車・道路・家・お店（赤ちょうちん）・ジョッキ・かぎ・書類箱など
# （2026-12-12 飲酒運転・帰省の運転／12-16 保険証券チェック で追加。2026-12-11 森川さん「これからはローポリがよい」）
# 雪のない岡山の冬を想定。人物・キャラクターは描かない。
from lowpoly import Scene, sh, room, office, info_scene, fit, \
    NAVY, ORANGE, CREAM, BLUE, RED, GREEN, GRASS, METAL, WALL, WALL2, FLOOR

NIGHT_G = '#3e5a4a'; DRY = '#b9b67e'; ASPH = '#6e7178'; ASPH_N = '#4a4d55'
LIGHT = '#ffe7a8'; GLASS = '#5d7f9e'; WOOD = '#8a5a3a'; BEER = '#f0b028'

def road(s, x0, x1, y0, y1, night=False):
    s.plane(x0, y0, x1, y1, 0, ASPH_N if night else ASPH, n=max(3, int((x1-x0)/2)), j=0.03)
    ym = (y0+y1)/2
    x = x0+0.3
    while x < x1-0.6:
        s.line3((x, ym, 0.01), (min(x+0.9, x1), ym, 0.01), '#ffd45c' if night else '#ffffff', 3); x += 1.8

def car(s, x, y, col=RED, lights=False, back=False):
    # x 方向に長い乗用車（長さ3.0・幅1.4）。前は x+3.0 側
    for wx in (x+0.4, x+2.0):
        s.box(wx, y+1.35, 0, 0.6, 0.1, 0.38, '#2a2a2a')
    s.box(x, y, 0.2, 3.0, 1.4, 0.6, col)
    s.box(x+0.75, y+0.1, 0.8, 1.5, 1.2, 0.5, GLASS, top=sh(col, 1.1))
    s.on_front(x+0.75, y+0.1, 0.8, 1.5, 1.2, 0.5, 0.08, 0.15, 0.92, 0.9, '#7fa3c2')
    s.on_front(x, y, 0.2, 3.0, 1.4, 0.6, 0.1, 0.45, 0.3, 0.8, LIGHT, side='x')
    s.on_front(x, y, 0.2, 3.0, 1.4, 0.6, 0.7, 0.45, 0.9, 0.8, LIGHT, side='x')
    if lights:
        a, b, c, d = s.p(x+3.05, y+0.1, 0.4), s.p(x+3.05, y+1.3, 0.4), s.p(x+5.6, y+2.1, 0.0), s.p(x+5.6, y-0.7, 0.0)
        s.el.append('<polygon points="%s" fill="#ffe7a8" opacity="0.35"/>' % ' '.join('%.1f,%.1f' % q for q in (a, b, c, d)))

def house(s, x, y, roof='#a6463a', lit=False):
    s.box(x, y, 0, 3.2, 2.4, 1.5, CREAM)
    win = LIGHT if lit else '#9fd0ef'
    s.on_front(x, y, 0, 3.2, 2.4, 1.5, 0.4, 0, 0.6, 0.7, WOOD)
    s.on_front(x, y, 0, 3.2, 2.4, 1.5, 0.08, 0.35, 0.3, 0.75, win)
    s.on_front(x, y, 0, 3.2, 2.4, 1.5, 0.7, 0.35, 0.92, 0.75, win)
    s.on_front(x, y, 0, 3.2, 2.4, 1.5, 0.3, 0.3, 0.7, 0.75, win, side='x')
    s.gable(x, y, 1.5, 3.2, 2.4, 1.0, roof)

def izakaya(s, x, y):
    # 赤ちょうちんのお店（文字なし）
    s.box(x, y, 0, 3.4, 2.2, 1.6, '#9b6a44')
    s.on_front(x, y, 0, 3.4, 2.2, 1.6, 0.32, 0, 0.68, 0.7, LIGHT)
    s.on_front(x, y, 0, 3.4, 2.2, 1.6, 0.3, 0.62, 0.7, 0.92, NAVY)        # のれん
    s.on_front(x, y, 0, 3.4, 2.2, 1.6, 0.2, 0.3, 0.8, 0.75, '#ffd98a', side='x')
    s.gable(x, y, 1.6, 3.4, 2.2, 0.8, '#3d5a48')
    for lx in (x+0.4, x+3.0):
        s.cyl(lx, y+2.45, 0.75, 0.2, 0.5, '#e0473a', n=8, top='#2a2a2a')

def mug(s, x, y, z):
    s.cyl(x, y, z, 0.32, 0.75, BEER, n=8, top='#fff8e6')
    s.box(x+0.3, y-0.05, z+0.2, 0.22, 0.1, 0.4, '#f6f0e0')

def bottle(s, x, y, z):
    s.cyl(x, y, z, 0.28, 1.2, '#2f7a4f', n=8)
    s.cyl(x, y, z+1.2, 0.12, 0.45, '#2f7a4f', n=6, top='#c0703a')

def key(s, x, y, z, k=1.0):
    s.box(x, y, z, 0.55*k, 0.45*k, 0.15*k, '#2d4f86')
    s.box(x+0.55*k, y+0.15*k, z, 0.9*k, 0.15*k, 0.06*k, METAL)

def ng(s, x, y, z, r=0.75):
    cx, cy = s.p(x, y, z); r = s.u*r
    for (a, b, c, d) in ((-1, -1, 1, 1), (-1, 1, 1, -1)):
        s.el.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#e02a2a" stroke-width="%.1f" stroke-linecap="round"/>'
                    % (cx+a*r, cy+b*r*0.8, cx+c*r, cy+d*r*0.8, s.u*0.28))
    s.pts += [(cx-r, cy-r), (cx+r, cy+r)]

def moon(s, x, y, z):
    cx, cy = s.p(x, y, z); r = s.u*0.5; s.pts += [(cx-r, cy-r), (cx+r, cy+r)]
    s.el.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#ffe9a8"/>' % (cx, cy, r))

# ---- 12/12 の場面 ----
def cover_night():
    s = Scene(520, 300, u=22, ox=200, oy=50, seed=21)
    s.plane(0, 0, 12, 5, 0, NIGHT_G, n=6, j=0.06)
    road(s, 0, 12, 5, 7.4, True)
    s.plane(0, 7.4, 12, 8.4, 0, NIGHT_G, n=6, j=0.06)
    house(s, 0.6, 1.2, lit=True)
    izakaya(s, 5.8, 1.4)
    s.tree(4.6, 0.8, 0.8, '#2f6a48'); s.tree(10.8, 1.0, 0.85, '#2f6a48')
    car(s, 1.0, 5.4, CREAM, True)
    return s.svg(480)

def drink_scene():
    # 壁なしの座敷（横長）：机の上にジョッキと一升びん、となりに×をつけた車
    s = Scene(560, 240, u=26, ox=170, oy=30, seed=23)
    s.plane(0, 0, 5.4, 3.4, 0, FLOOR, n=3)
    s.plane(5.4, 0, 10.2, 3.4, 0, ASPH, n=3, j=0.03)
    s.box(0.4, 0.4, 0, 4.4, 2.4, 0.9, '#b98a5e', top='#e7c79a')
    mug(s, 1.2, 1.4, 0.9); mug(s, 2.4, 2.0, 0.9); bottle(s, 3.7, 1.2, 0.9)
    car(s, 6.4, 0.9, BLUE); ng(s, 7.9, 1.6, 1.0, 1.2)
    return s.svg(480)

def street_scene():
    # 夜のお店と駐車場：×をつけた車
    s = Scene(520, 240, u=22, ox=150, oy=40, seed=25)
    s.plane(0, 0, 10, 4.0, 0, NIGHT_G, n=5, j=0.06)
    s.plane(4.4, 0.3, 9.8, 3.9, 0.01, '#5b5e66', n=3, j=0.03)
    for xx in (4.6, 9.6): s.line3((xx, 0.4, 0.02), (xx, 3.8, 0.02), '#ffffff', 3)
    road(s, 0, 10, 4.0, 5.6, True)
    izakaya(s, 0.5, 0.8)
    car(s, 5.6, 1.4, BLUE); ng(s, 7.1, 2.1, 1.0, 1.25)
    return s.svg(480)

def home_scene():
    s = Scene(520, 260, u=22, ox=200, oy=40, seed=27)
    s.plane(0, 0, 12, 5, 0, DRY, n=6, j=0.07)
    s.plane(5.2, 0.6, 10.4, 4.4, 0.01, '#d4cdc1', n=4, j=0.03)
    road(s, 0, 12, 5, 7.2)
    s.plane(0, 7.2, 12, 8.0, 0, DRY, n=6, j=0.07)
    house(s, 0.8, 1.0, roof='#3e6aa6')
    car(s, 6.0, 1.6, CREAM)
    s.tree(11.2, 0.8, 0.85); s.tree(4.4, 0.6, 0.7)
    car(s, 1.4, 5.4, RED)
    return s.svg(480)

def summary_icon():
    s = Scene(260, 130, u=26, ox=60, oy=30, seed=29)
    car(s, 0, 0, RED)
    key(s, 3.6, 0.6, 0)
    return s.svg(220)

# ---- 12/16 保険証券チェック ----
def papers(s, x, y, z):
    s.box(x, y, z, 1.3, 1.7, 0.05, '#ffffff'); s.box(x+0.15, y+0.1, z+0.05, 1.2, 1.6, 0.05, '#f3f3f3')
    for k in range(4):
        s.line3((x+0.4, y+0.4+k*0.3, z+0.11), (x+1.15, y+0.4+k*0.3, z+0.11), '#9aa6b2' if k else ORANGE, 2)
def calendar(s, x, y, z=0, w=1.6, h=1.8):
    s.box(x, y, z, w, 0.2, h, '#ffffff')
    s.on_front(x, y, z, w, 0.2, h, 0, 0.8, 1, 1, ORANGE)
    for i in range(4):
        for k in range(3):
            s.on_front(x, y, z, w, 0.2, h, 0.1+i*0.22, 0.12+k*0.22, 0.24+i*0.22, 0.26+k*0.22, '#c03a2e' if i == 3 else '#9aa6b2')
def filebox(s, x, y, z=0):
    s.box(x, y, z, 2.0, 1.4, 0.75, '#d9b98f')
    for i, c in enumerate(('#ffffff', '#e6edf5', '#ffffff')):
        s.box(x+0.2+i*0.58, y+0.35, z+0.75, 0.12, 0.9, 0.6+0.1*(i%2), c)
    s.on_front(x, y, z, 2.0, 1.4, 0.75, 0.35, 0.4, 0.65, 0.6, '#8a6a48')
def clean_scene():
    s = Scene(520, 260, u=24, ox=150, oy=40, seed=31)
    room(s, 8, 5)
    s.box(0.6, 0.7, 0, 4.4, 2.4, 1.1, '#b98a5e', top='#e7c79a')
    papers(s, 1.0, 1.0, 1.1)
    calendar(s, 2.9, 1.2, 1.1, 1.4, 1.5)
    filebox(s, 5.6, 2.6)
    s.cyl(7.3, 0.9, 0, 0.4, 0.7, ORANGE, n=6)
    bx, by = s.p(7.3, 0.9, 0.7)
    for k, (dx, dy) in enumerate(((-14, -22), (12, -20), (0, -34))):
        s.flat([(bx, by), (bx+dx-10, by+dy+8), (bx+dx+8, by+dy-6)], sh(GREEN, 1.1 - 0.15*k))
    return s.svg(480)
def cal_icon():
    s = Scene(120, 120, u=30, ox=40, oy=20, seed=33); calendar(s, 0, 0); return s.svg(90)
def car_icon():
    s = Scene(180, 120, u=24, ox=40, oy=20, seed=35); car(s, 0, 0, RED); return s.svg(120)
def box_icon():
    s = Scene(150, 120, u=30, ox=40, oy=20, seed=37); filebox(s, 0, 0); return s.svg(100)
