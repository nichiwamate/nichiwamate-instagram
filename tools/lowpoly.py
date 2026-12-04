# ローポリ（三角形の面で作った立体風）イラストの部品（2026-12-04 森川さんの指示「イラストは lowpoly」で追加）
# 斜め上から見た立体（アイソメトリック）を SVG で描く。箱・円柱・屋根・木・床などを組み合わせて場面を作る。
import math, random

def hx(c): c = c.lstrip('#'); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
def sh(c, f):
    r, g, b = hx(c) if isinstance(c, str) else c
    f2 = lambda v: max(0, min(255, int(v*f))) if f <= 1 else max(0, min(255, int(v + (255-v)*(f-1))))
    return '#%02x%02x%02x' % (f2(r), f2(g), f2(b))

class Scene:
    def __init__(self, w, h, u=22, ox=None, oy=60, seed=1):
        self.w, self.h, self.u = w, h, u
        self.ox = w/2 if ox is None else ox; self.oy = oy
        self.el = []; self.r = random.Random(seed); self.pts = []
    def p(self, x, y, z=0):
        c, s = math.cos(math.pi/6), math.sin(math.pi/6)
        return (self.ox + (x - y)*c*self.u, self.oy + (x + y)*s*self.u - z*self.u)
    def poly(self, pts, fill, extra=''):
        self.pts += list(pts)
        self.el.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.6" stroke-linejoin="round"%s/>' % (
            ' '.join('%.1f,%.1f' % q for q in pts), fill, fill, extra))
    def tri3(self, a, b, c, col, j=0.05):
        f = 1 + self.r.uniform(-j, j)
        self.poly([self.p(*a), self.p(*b), self.p(*c)], sh(col, f))
    def quad3(self, a, b, c, d, col, j=0.05, split=True):
        # 2枚の三角形に分けて、面ごとに少し明るさを変える（ローポリらしさ）
        if split:
            self.tri3(a, b, c, col, j); self.tri3(a, c, d, sh(col, 0.95), j)
        else:
            self.poly([self.p(*a), self.p(*b), self.p(*c), self.p(*d)], col)
    def plane(self, x0, y0, x1, y1, z, col, n=4, j=0.06):
        dx, dy = (x1-x0)/n, (y1-y0)/max(1, round(n*(y1-y0)/max(1e-6, x1-x0)))
        ny = max(1, round((y1-y0)/dy))
        for i in range(n):
            for k in range(ny):
                a = (x0+i*dx, y0+k*dy, z); b = (x0+(i+1)*dx, y0+k*dy, z)
                c = (x0+(i+1)*dx, y0+(k+1)*dy, z); d = (x0+i*dx, y0+(k+1)*dy, z)
                if (i+k) % 2: self.tri3(a, b, c, col, j); self.tri3(a, c, d, col, j)
                else: self.tri3(a, b, d, col, j); self.tri3(b, c, d, col, j)
    def wall_y(self, x0, x1, z0, z1, y, col, n=4):
        # 奥の壁（y一定の面）
        dx = (x1-x0)/n
        for i in range(n):
            self.quad3((x0+i*dx, y, z0), (x0+(i+1)*dx, y, z0), (x0+(i+1)*dx, y, z1), (x0+i*dx, y, z1), col, 0.04)
    def wall_x(self, y0, y1, z0, z1, x, col, n=4):
        dy = (y1-y0)/n
        for i in range(n):
            self.quad3((x, y0+i*dy, z0), (x, y0+(i+1)*dy, z0), (x, y0+(i+1)*dy, z1), (x, y0+i*dy, z1), col, 0.04)
    def box(self, x, y, z, w, d, h, col, top=None):
        top = top or sh(col, 1.18)
        self.quad3((x, y, z+h), (x+w, y, z+h), (x+w, y+d, z+h), (x, y+d, z+h), top)
        self.quad3((x, y+d, z), (x+w, y+d, z), (x+w, y+d, z+h), (x, y+d, z+h), sh(col, 0.92))   # 左手前の面
        self.quad3((x+w, y, z), (x+w, y+d, z), (x+w, y+d, z+h), (x+w, y, z+h), sh(col, 0.74))   # 右手前の面
    def on_front(self, x, y, z, w, d, h, u0, v0, u1, v1, col, side='y'):
        # 箱の手前の面に四角（窓・ストーブの発熱部など）を描く
        if side == 'y':
            f = lambda u, v: (x+u*w, y+d+0.01, z+v*h)
        elif side == 'x':
            f = lambda u, v: (x+w+0.01, y+u*d, z+v*h)
        else:
            f = lambda u, v: (x+u*w, y+v*d, z+h+0.01)
        self.quad3(f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1), col, 0.03)
    def cyl(self, cx, cy, z, r, h, col, n=8, top=None):
        top = top or sh(col, 1.18)
        pts = [(cx + r*math.cos(2*math.pi*i/n + 0.4), cy + r*math.sin(2*math.pi*i/n + 0.4)) for i in range(n)]
        sides = []
        for i in range(n):
            a, b = pts[i], pts[(i+1) % n]
            mx, my = (a[0]+b[0])/2 - cx, (a[1]+b[1])/2 - cy
            if mx + my > -0.2*r:   # 手前に向いた面だけ
                light = 0.95 - 0.25*max(0, (mx - my)/(r*1.5))
                sides.append(((mx+my), a, b, light))
        for _, a, b, light in sorted(sides):
            self.quad3((a[0], a[1], z), (b[0], b[1], z), (b[0], b[1], z+h), (a[0], a[1], z+h), sh(col, light))
        c = (cx, cy, z+h)
        for i in range(n):
            self.tri3(c, (pts[i][0], pts[i][1], z+h), (pts[(i+1) % n][0], pts[(i+1) % n][1], z+h), top, 0.06)
    def gable(self, x, y, z, w, d, h, col):
        # 切妻屋根（棟は x 方向）
        m = d/2
        self.quad3((x-0.2, y-0.2, z), (x+w+0.2, y-0.2, z), (x+w+0.2, y+m, z+h), (x-0.2, y+m, z+h), sh(col, 1.15))
        self.quad3((x-0.2, y+m, z+h), (x+w+0.2, y+m, z+h), (x+w+0.2, y+d+0.2, z), (x-0.2, y+d+0.2, z), sh(col, 0.95))
        self.tri3((x+w+0.2, y-0.2, z), (x+w+0.2, y+d+0.2, z), (x+w+0.2, y+m, z+h), sh(col, 0.72))
    def tree(self, x, y, s=1.0, col='#3f8a5a'):
        bx, by = self.p(x, y, 0); u = self.u*s
        self.poly([(bx-0.18*u, by), (bx+0.18*u, by), (bx+0.18*u, by-0.6*u), (bx-0.18*u, by-0.6*u)], '#7a5236')
        for k, (yy, ww, hh) in enumerate(((0.5, 1.0, 1.3), (1.2, 0.8, 1.1), (1.8, 0.55, 0.9))):
            top = (bx, by - (yy+hh)*u); l = (bx-ww*u, by-yy*u); r_ = (bx+ww*u, by-yy*u); mid = (bx, by-(yy-0.15)*u)
            self.poly([top, l, mid], sh(col, 1.12 - 0.04*k)); self.poly([top, mid, r_], sh(col, 0.78 - 0.04*k))
    def flat(self, pts, col):  # 画面座標の多角形をそのまま
        self.poly(pts, col)
    def line3(self, a, b, col, w=3, dash=None):
        p1, p2 = self.p(*a), self.p(*b); self.pts += [p1, p2]
        self.el.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (
            p1[0], p1[1], p2[0], p2[1], col, w, ' stroke-dasharray="%s"' % dash if dash else ''))
    def svg(self, width=None, pad=8):
        # 描いた範囲にぴったり合わせて書き出す
        xs = [q[0] for q in self.pts]; ys = [q[1] for q in self.pts]
        x0, y0 = min(xs)-pad, min(ys)-pad; w, h = max(xs)-x0+pad, max(ys)-y0+pad
        width = width or w
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.1f %.1f %.1f %.1f" width="%d" height="%d" style="display:block">%s</svg>'
                % (x0, y0, w, h, width, int(width*h/w), ''.join(self.el)))

# ---- 色 ----
FLOOR = '#c79a6b'; WALL = '#efe6d6'; WALL2 = '#e2d6c2'; NAVY = '#1f3a4d'; ORANGE = '#c0703a'
HOT = '#ff8a3d'; HOT2 = '#ffc861'; METAL = '#b8c2cc'; TATAMI = '#b9bf7e'; BLUE = '#4d7fbf'; CREAM = '#fbf6ec'
RED = '#cf4a3a'; GREEN = '#4f9a6a'; GRASS = '#8cc07a'; SEA = '#5b9bd5'; ROAD = '#cfc6b6'

def room(s, X, Y, Z=3.2, night=False, win=True):
    s.plane(0, 0, X, Y, 0, FLOOR, n=max(3, int(X/1.6)))
    s.wall_x(0, Y, 0, Z, 0, WALL2, n=max(2, int(Y/1.6)))
    s.wall_y(0, X, 0, Z, 0, WALL, n=max(3, int(X/1.6)))
    if win:
        wx = X*0.55
        s.quad3((wx, 0.01, 1.4), (wx+2.0, 0.01, 1.4), (wx+2.0, 0.01, 2.8), (wx, 0.01, 2.8), NAVY if night else '#9fd0ef')
        if night:
            m = s.p(wx+0.6, 0.02, 2.35); s.el.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#ffe9a8"/>' % (m[0], m[1], s.u*0.22))
        s.line3((wx+1.0, 0.02, 1.4), (wx+1.0, 0.02, 2.8), CREAM, 3)

def e_stove(s, x, y, on=True):
    s.box(x, y, 0, 1.0, 0.6, 1.5, METAL)
    s.on_front(x, y, 0, 1.0, 0.6, 1.5, 0.15, 0.2, 0.85, 0.85, '#3a4350')
    if on:
        for v in (0.3, 0.48, 0.66):
            s.on_front(x, y, 0, 1.0, 0.6, 1.5, 0.2, v, 0.8, v+0.1, HOT2)
        # 前に広がる熱（半透明）
        a, b, c, d = s.p(x-0.2, y+0.7), s.p(x+1.2, y+0.7), s.p(x+1.5, y+2.2), s.p(x-0.5, y+2.2)
        s.el.append('<polygon points="%s" fill="%s" opacity="0.28"/>' % (' '.join('%.1f,%.1f' % q for q in (a, b, c, d)), HOT))
    else:
        for v in (0.3, 0.48, 0.66):
            s.on_front(x, y, 0, 1.0, 0.6, 1.5, 0.2, v, 0.8, v+0.1, '#6b7480')
def futon(s, x, y, w=2.0, d=3.2, col=BLUE):
    s.box(x, y, 0, w, d, 0.25, CREAM)
    s.box(x+0.05, y+0.9, 0.25, w-0.1, d-0.95, 0.12, col)
    s.box(x+0.4, y+0.15, 0.25, w-0.8, 0.55, 0.15, '#ffffff')
def rack(s, x, y):
    for xx in (x, x+2.2):
        s.box(xx, y, 0, 0.1, 0.1, 1.6, '#8a96a3')
    s.box(x, y, 1.5, 2.3, 0.1, 0.1, '#8a96a3')
    for i, c in enumerate(('#ffffff', BLUE, ORANGE, '#ffffff', '#9fbf6f')):
        s.box(x+0.2+i*0.42, y-0.02, 0.6, 0.34, 0.12, 0.9, c)
def kotatsu(s, x, y):
    s.box(x, y, 0, 2.0, 2.0, 0.7, ORANGE)
    s.box(x+0.1, y+0.1, 0.7, 1.8, 1.8, 0.1, '#d9b98f')
    for (a, b) in ((0.7, 0.8), (1.0, 1.05)):
        s.cyl(x+a, y+b, 0.8, 0.14, 0.18, '#f08a2c', n=6)
def polytank(s, x, y, col=RED):
    s.box(x, y, 0, 0.7, 0.45, 1.0, col)
    s.cyl(x+0.2, y+0.2, 1.0, 0.1, 0.12, '#f2f2f2', n=6)
def warn(s, x, y, z):
    cx, cy = s.p(x, y, z); r = s.u*0.55
    s.flat([(cx, cy-r), (cx+r, cy), (cx, cy+r), (cx-r, cy)], HOT)
    s.flat([(cx, cy-r), (cx+r, cy), (cx, cy)], sh(HOT, 1.15))
    s.el.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (cx-r*0.09, cy-r*0.55, r*0.18, r*0.62, NAVY))
    s.el.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy+r*0.33, r*0.11, NAVY))

def heat_cover():
    s = Scene(500, 300, u=26, ox=250, oy=70, seed=3)
    room(s, 8, 6, night=True)
    s.box(0.2, 0.5, 0, 2.6, 3.6, 0.08, TATAMI)
    futon(s, 0.5, 0.7)
    e_stove(s, 3.4, 0.6)
    polytank(s, 7.0, 0.5)
    rack(s, 3.0, 2.8)
    kotatsu(s, 5.3, 2.4)
    warn(s, 4.2, 2.8, 2.6)
    return s.svg(480)
def distance_scene():
    s = Scene(520, 230, u=24, ox=150, oy=40, seed=5)
    room(s, 8, 4.5, win=False)
    e_stove(s, 0.6, 0.6)
    s.line3((1.9, 1.0, 0.05), (5.0, 1.0, 0.05), NAVY, 3, '7 6')
    s.line3((1.9, 0.6, 0.05), (1.9, 1.4, 0.05), NAVY, 3); s.line3((5.0, 0.6, 0.05), (5.0, 1.4, 0.05), NAVY, 3)
    rack(s, 5.4, 0.6)
    futon(s, 5.4, 2.2, 2.2, 1.8)
    return s.svg(480)
def night_scene():
    s = Scene(520, 250, u=24, ox=190, oy=40, seed=7)
    room(s, 9, 5, night=True)
    s.box(3.2, 0.3, 0, 5.6, 4.4, 0.08, TATAMI)
    futon(s, 3.5, 0.5, 2.3, 3.6); futon(s, 6.1, 0.5, 2.3, 3.6, ORANGE)
    e_stove(s, 0.8, 0.8, on=False)
    s.box(1.0, 2.2, 0, 0.35, 0.25, 0.25, '#f4f4f4')  # 抜いたプラグ
    s.line3((1.2, 2.5, 0.05), (1.2, 1.4, 0.05), '#2a2a2a', 3)
    return s.svg(480)
def cord_scene():
    s = Scene(520, 230, u=24, ox=150, oy=40, seed=9)
    room(s, 7, 5, win=False)
    s.on_front(1.0, -0.6, 0.6, 0.8, 0.6, 1.0, 0, 0, 1, 1, '#ffffff')  # コンセント
    s.box(0.6, 1.0, 0, 2.6, 0.6, 0.3, '#f4f4f4')  # 延長コード（たこ足）
    for i, c in enumerate(('#ffffff', ORANGE, BLUE, '#9fbf6f')):
        s.box(0.75+i*0.6, 1.1, 0.3, 0.35, 0.35, 0.35, c)
    sp = s.p(3.35, 1.3, 0.5)
    pts = []
    for i in range(10):
        a = math.pi*2*i/10; r = s.u*(0.55 if i % 2 == 0 else 0.22)
        pts.append((sp[0]+r*math.cos(a), sp[1]+r*math.sin(a)))
    s.flat(pts, HOT2)
    kotatsu(s, 4.4, 0.8)
    s.box(1.0, 2.8, 0, 2.0, 1.4, 0.15, '#e88f7a'); s.box(1.05, 2.85, 0.15, 1.9, 1.3, 0.15, '#f6c39a'); s.box(1.1, 2.9, 0.3, 1.8, 1.2, 0.15, '#e88f7a')
    s.box(3.4, 3.6, 0, 0.6, 0.4, 0.2, '#ffffff')
    return s.svg(480)
def oil_scene():
    s = Scene(520, 230, u=24, ox=150, oy=40, seed=11)
    s.plane(0, 0, 7, 5, 0, '#d4cdc1', n=5)
    s.wall_y(0, 7, 0, 2.6, 0, WALL, n=4); s.wall_x(0, 5, 0, 2.6, 0, WALL2, n=3)
    s.cyl(1.4, 1.4, 0, 0.9, 1.3, '#8b97a3', n=10, top='#4a5563')
    s.cyl(1.4, 1.4, 1.3, 0.5, 0.05, '#3a4350', n=8, top='#6b7480')
    s.cyl(3.4, 1.05, 0.25, 0.18, 0.4, ORANGE, n=6)
    s.box(3.5, 0.7, 0, 1.6, 0.7, 0.9, METAL)
    s.line3((3.9, 2.4, 0.02), (3.9, 4.8, 0.02), NAVY, 3, '6 6')
    polytank(s, 2.2, 3.2)
    s.box(4.8, 3.2, 0, 0.8, 0.5, 1.1, '#3f7a5c')
    s.cyl(5.45, 3.35, 1.1, 0.08, 0.15, METAL, n=6)
    return s.svg(480)
def ext_icon():
    s = Scene(90, 110, u=30, ox=40, oy=20, seed=2)
    s.cyl(0.9, 0.9, 0, 0.45, 2.1, RED, n=10)
    s.cyl(0.9, 0.9, 2.1, 0.18, 0.25, '#3a4350', n=6)
    return s.svg(70)

# ---- 事務所（12/9） ----
def office(s, x, y):
    s.box(x, y, 0, 3.4, 2.4, 1.6, CREAM)
    s.on_front(x, y, 0, 3.4, 2.4, 1.6, 0.38, 0, 0.62, 0.72, '#ffd98a')   # 入口
    s.on_front(x, y, 0, 3.4, 2.4, 1.6, 0.08, 0.35, 0.28, 0.75, '#ffe7a8')
    s.on_front(x, y, 0, 3.4, 2.4, 1.6, 0.72, 0.35, 0.92, 0.75, '#ffe7a8')
    s.on_front(x, y, 0, 3.4, 2.4, 1.6, 0.25, 0.8, 0.75, 0.95, ORANGE)    # 看板（文字なし）
    s.on_front(x, y, 0, 3.4, 2.4, 1.6, 0.25, 0.3, 0.75, 0.75, '#ffe7a8', side='x')
    s.gable(x, y, 1.6, 3.4, 2.4, 1.0, '#3e6aa6')
def town_cover():
    s = Scene(500, 290, u=24, ox=230, oy=30, seed=13)
    s.plane(0, 0, 10, 6, 0, GRASS, n=6, j=0.08)
    s.plane(0, 6, 10, 7.2, 0, ROAD, n=6)
    s.plane(0, 7.2, 10, 11, -0.2, SEA, n=6, j=0.1)
    for (x, y) in ((0.8, 0.8), (1.2, 3.6), (8.6, 0.6), (9.0, 3.2)):
        s.tree(x, y, 0.9)
    office(s, 3.4, 1.6)
    s.box(3.6, 9.0, -0.2, 1.6, 0.7, 0.4, '#ffffff'); s.box(4.0, 9.1, 0.2, 0.5, 0.5, 0.4, ORANGE)
    s.box(7.2, 9.6, -0.2, 1.4, 1.2, 0.35, GREEN, top='#7fb87a')
    return s.svg(480)
def phone(s, x, y, z):
    s.box(x, y, z, 1.2, 0.9, 0.3, BLUE)
    s.box(x+0.1, y+0.05, z+0.3, 1.0, 0.3, 0.2, sh(BLUE, 0.8))
    for i in range(3):
        for k in range(2):
            s.on_front(x, y, z, 1.2, 0.9, 0.3, 0, 0, 1, 1, '#ffffff', side='t') if False else None
    s.on_front(x+0.25, y+0.45, z, 0.7, 0.35, 0.3, 0, 0, 1, 1, '#e9eef4', side='t')
def desk_scene():
    s = Scene(520, 230, u=24, ox=160, oy=40, seed=15)
    room(s, 7.5, 4.5, win=True)
    s.box(0.8, 0.8, 0, 5.4, 2.6, 1.2, '#b98a5e', top='#e7c79a')
    phone(s, 1.3, 1.4, 1.2)
    s.box(3.0, 1.3, 1.2, 1.3, 1.6, 0.05, '#ffffff'); s.box(3.15, 1.4, 1.25, 1.2, 1.5, 0.05, '#f3f3f3')
    s.cyl(5.0, 2.1, 1.2, 0.35, 0.45, '#ffffff', n=8, top='#9fb36a')
    s.box(4.9, 1.1, 1.2, 0.9, 0.12, 0.1, ORANGE)
    s.cyl(6.8, 1.0, 0, 0.4, 0.7, ORANGE, n=6)
    bx, by = s.p(6.8, 1.0, 0.7)
    for k, (dx, dy) in enumerate(((-14, -22), (12, -20), (0, -34))):
        s.flat([(bx, by), (bx+dx-10, by+dy+8), (bx+dx+8, by+dy-6)], sh(GREEN, 1.1 - 0.15*k))
    return s.svg(480)
def info_scene():
    s = Scene(520, 210, u=22, ox=190, oy=20, seed=17)
    s.plane(0, 0, 11, 5, 0, GRASS, n=6, j=0.08)
    s.plane(0, 5, 11, 6.2, 0, ROAD, n=6)
    office(s, 0.8, 1.0)
    # カレンダー（立て札）
    s.box(5.4, 2.0, 0, 1.8, 0.25, 2.0, '#ffffff')
    s.on_front(5.4, 2.0, 0, 1.8, 0.25, 2.0, 0, 0.8, 1, 1, ORANGE)
    for i in range(4):
        for k in range(3):
            s.on_front(5.4, 2.0, 0, 1.8, 0.25, 2.0, 0.1+i*0.22, 0.12+k*0.22, 0.24+i*0.22, 0.26+k*0.22, '#c03a2e' if i == 3 else '#9aa6b2')
    phone(s, 8.2, 2.4, 0)
    s.tree(10.2, 0.8, 0.9)
    return s.svg(480)

def fit(svg, maxw, maxh):
    # 画像を「幅maxw・高さmaxh」の枠に収まる大きさにする
    import re
    vb = re.search(r'viewBox="([\d.\-]+) ([\d.\-]+) ([\d.]+) ([\d.]+)"', svg)
    w, h = float(vb.group(3)), float(vb.group(4))
    k = min(maxw/w, maxh/h)
    return re.sub(r'width="\d+" height="\d+"', 'width="%d" height="%d"' % (w*k, h*k), svg, count=1)
