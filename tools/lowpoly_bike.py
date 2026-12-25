# ローポリの部品：自転車・ヘルメット・信号機・止まれの標識・青切符・鏡もち・初日の出・海（2026-12-26 自転車事故／12-30 年末の倉敷メモ／2027-01-01 新年のあいさつ で追加）
# 人物・キャラクターは描かない。
import math
from lowpoly import Scene, sh, office, fit, NAVY, ORANGE, CREAM, BLUE, RED, GREEN, GRASS, ROAD, METAL, SEA
from lowpoly_car import house, road, car, calendar, papers, DRY, LIGHT
from lowpoly_season import kadomatsu, sun, cloud, smartphone, PINE

TIRE = '#2a2a2a'

def wheel(s, cx, y, cz, r, col=TIRE, spokes=True):
    # x-z 面に立った車輪（だ円に見える）。外側の多角形の輪＋スポーク
    pts = [s.p(cx + r*math.cos(2*math.pi*i/12), y, cz + r*math.sin(2*math.pi*i/12)) for i in range(12)]
    s.pts += pts
    s.el.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"/>'
                % (' '.join('%.1f,%.1f' % q for q in pts), col, s.u*0.16))
    if spokes:
        c = s.p(cx, y, cz)
        for q in pts[::3]:
            s.el.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#9aa6b2" stroke-width="%.1f"/>' % (c[0], c[1], q[0], q[1], s.u*0.04))

def bicycle(s, x, y, col=BLUE, light=True, basket=False, k=1.0):
    # x 方向に向いた自転車（長さ約3.1×k）。前は x+2.0k 側
    r = 0.55*k
    wheel(s, x, y, r, r); wheel(s, x+2.0*k, y, r, r)
    w = s.u*0.13*k
    hub_r, hub_f = (x, y, r), (x+2.0*k, y, r)
    bb = (x+0.85*k, y, r*0.75); seat = (x+0.65*k, y, 1.35*k); head = (x+1.75*k, y, 1.3*k)
    for a, b in ((hub_r, seat), (hub_r, bb), (bb, seat), (seat, head), (bb, head), (head, hub_f)):
        s.line3(a, b, col, w)
    s.line3((x+1.75*k, y, 1.3*k), (x+1.7*k, y, 1.6*k), col, w)
    s.line3((x+1.7*k, y-0.45*k, 1.62*k), (x+1.7*k, y+0.45*k, 1.62*k), '#3a4350', w)       # ハンドル
    s.box(x+0.45*k, y-0.15*k, 1.38*k, 0.45*k, 0.3*k, 0.1*k, '#3a4350')                     # サドル
    if light:
        s.box(x+1.85*k, y-0.1*k, 1.2*k, 0.18*k, 0.2*k, 0.16*k, '#ffd45c')
    if basket:
        s.box(x+1.85*k, y-0.3*k, 1.25*k, 0.6*k, 0.6*k, 0.4*k, '#c9cfd6')

def helmet(s, x, y, z=0, col='#3f78c8', k=1.0):
    # 自転車用ヘルメット（横から見た丸いドーム＋通気口の穴＋前のひさし＋あごひも）。画面座標で描く
    cx, cy = s.p(x, y, z); u = s.u*k
    R, Hh = 1.25*u, 1.05*u
    n = 10
    rim = [(cx + R*math.cos(math.pi*t/n), cy) for t in range(n+1)]          # 下のふち（右→左）
    arc = [(cx + R*math.cos(math.pi*t/n), cy - Hh*math.sin(math.pi*t/n)) for t in range(n+1)]
    for t in range(n):                                                       # ドームを三角形で
        c = (cx, cy - 0.15*Hh)
        s.flat([c, arc[t], arc[t+1]], sh(col, 1.12 - 0.05*abs(t - 3.5)/1.0 if t < 7 else 0.85))
    s.flat([(cx-R, cy), (cx+R, cy), (cx+R*0.92, cy+0.22*u), (cx-R*0.92, cy+0.22*u)], sh(col, 0.7))   # ふちの帯
    for (a, b) in ((0.22, 0.38), (0.42, 0.58), (0.62, 0.78)):               # 通気口（細長い穴）
        pa = math.pi*a; pb = math.pi*b
        s.flat([(cx + 0.88*R*math.cos(pa), cy - 0.88*Hh*math.sin(pa)), (cx + 0.88*R*math.cos(pb), cy - 0.88*Hh*math.sin(pb)),
                (cx + 0.45*R*math.cos(pb), cy - 0.45*Hh*math.sin(pb)), (cx + 0.45*R*math.cos(pa), cy - 0.45*Hh*math.sin(pa))], '#1c2a3a')
    s.flat([(cx+R*0.8, cy-0.05*u), (cx+R*1.35, cy+0.12*u), (cx+R*1.3, cy+0.3*u), (cx+R*0.85, cy+0.22*u)], '#2a3340')   # ひさし
    for sx in (-0.35, 0.35):                                                 # あごひも
        s.el.append('<polyline points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#2a2a2a" stroke-width="%.1f" stroke-linejoin="round"/>'
                    % (cx+sx*R, cy+0.2*u, cx+sx*R*0.5, cy+0.75*u, cx, cy+0.9*u, 0.08*u))
    s.pts += [(cx, cy+0.95*u), (cx+R*1.4, cy)]

def signal(s, x, y, h=2.6):
    # 歩行者用ではなく車道用の信号機（柱＋横長の箱に3つの灯）
    s.cyl(x, y, 0, 0.12, h, METAL, n=6)
    s.box(x-0.1, y-0.2, h, 1.7, 0.4, 0.6, '#3a4350')
    for i, c in enumerate(('#4fbf6a', '#ffd45c', '#e0473a')):
        s.on_front(x-0.1, y-0.2, h, 1.7, 0.4, 0.6, 0.08+i*0.3, 0.2, 0.3+i*0.3, 0.8, c)

def stop_sign(s, x, y, h=2.2, text=True):
    # 逆三角形の止まれ標識
    s.cyl(x, y, 0, 0.09, h, METAL, n=6)
    cx, cy = s.p(x, y, h+0.45); R = s.u*0.75
    tri = [(cx-R, cy-R*0.55), (cx+R, cy-R*0.55), (cx, cy+R*0.85)]
    s.flat(tri, '#d8473a')
    s.flat([(cx-R*0.82, cy-R*0.45), (cx+R*0.82, cy-R*0.45), (cx, cy+R*0.65)], '#e0574a')
    if text:
        s.el.append('<text x="%.1f" y="%.1f" font-size="%.1f" font-weight="900" fill="#fff" text-anchor="middle" font-family="Noto Sans CJK JP">止まれ</text>' % (cx, cy-R*0.08, R*0.42))

def blue_ticket(s, x, y, z=0, k=1.0):
    # 青い切符（文字なし。線だけ）
    s.box(x, y, z, 1.8*k, 1.2*k, 0.06*k, '#3f78c8', top='#4f8ae0')
    for i in range(3):
        s.line3((x+0.3*k, y+0.3*k+i*0.28*k, z+0.07*k), (x+1.5*k, y+0.3*k+i*0.28*k, z+0.07*k), '#ffffff', 2)

def sea(s, x0, x1, y0, y1, z=-0.15):
    s.plane(x0, y0, x1, y1, z, SEA, n=6, j=0.1)

def kagami(s, x, y, z=0, k=1.0):
    # 鏡もち（三方の台・白いもち2段・みかん・葉）
    s.box(x-0.9*k, y-0.9*k, z, 1.8*k, 1.8*k, 0.55*k, '#e8cfa0', top='#f3dfb8')
    s.on_front(x-0.9*k, y-0.9*k, z, 1.8*k, 1.8*k, 0.55*k, 0.3, 0.1, 0.7, 0.75, '#c9a86e')
    s.box(x-1.0*k, y-1.0*k, z+0.55*k, 2.0*k, 2.0*k, 0.12*k, '#f3dfb8')
    s.cyl(x, y, z+0.67*k, 0.85*k, 0.45*k, '#ffffff', n=12, top='#fbfbf6')
    s.cyl(x, y, z+1.12*k, 0.65*k, 0.38*k, '#ffffff', n=12, top='#fbfbf6')
    s.cyl(x, y, z+1.5*k, 0.32*k, 0.42*k, '#ff9a2e', n=8, top='#ffb04d')
    bx, by = s.p(x, y, z+1.92*k)
    s.flat([(bx, by), (bx+22*k, by-10*k), (bx+8*k, by+4*k)], PINE)

def cityhall(s, x, y):
    # 市役所のようなビル（4階建て・窓の列・入口のひさし・屋上の塔屋・旗のポール。文字なし）
    W, D, H = 4.6, 2.6, 3.4
    s.box(x, y, 0, W, D, H, '#e8e4dc', top='#d5d0c6')
    for f in range(4):
        v0 = 0.08 + f*0.235
        for i in range(6):
            u0 = 0.05 + i*0.157
            if f == 0 and i in (2, 3):
                continue
            s.on_front(x, y, 0, W, D, H, u0, v0+0.05, u0+0.11, v0+0.17, '#8fc3e6')
        for i in range(3):
            u0 = 0.1 + i*0.3
            s.on_front(x, y, 0, W, D, H, u0, v0+0.05, u0+0.18, v0+0.17, '#8fc3e6', side='x')
    s.on_front(x, y, 0, W, D, H, 0.36, 0, 0.64, 0.2, '#ffd98a')               # 入口
    s.box(x+1.5, y+D, 0.75, 1.6, 0.6, 0.12, '#3e6aa6')                         # ひさし
    s.box(x+1.6, y+0.7, H, 1.4, 1.2, 0.7, '#d8d3c9', top='#c9c3b8')            # 塔屋
    s.cyl(x+W+0.6, y+D+0.4, 0, 0.06, 3.6, METAL, n=6)                          # 旗のポール


def child_rider(s, x, y, k=1.0, shirt='#e0703a', pants=NAVY, helm='#3f78c8'):
    # bicycle(s, x, y, k=k) に乗る子ども（顔は描かない・ヘルメットをかぶる）。2026-12-25 森川さんの指示で追加
    u = s.u*k
    hip = (x+0.68*k, y, 1.5*k); sh_ = (x+1.0*k, y, 2.3*k); hand = (x+1.68*k, y, 1.66*k)
    knee = (x+1.12*k, y+0.15*k, 1.25*k); foot = (x+0.98*k, y+0.15*k, 0.45*k)
    knee2 = (x+0.95*k, y-0.15*k, 1.05*k); foot2 = (x+0.75*k, y-0.15*k, 0.35*k)
    s.line3(hip, knee2, sh(pants, 0.8), 0.2*u); s.line3(knee2, foot2, sh(pants, 0.8), 0.18*u)   # 奥の足
    s.line3(hip, sh_, shirt, 0.42*u)                                                            # 胴
    s.line3(hip, knee, pants, 0.2*u); s.line3(knee, foot, pants, 0.18*u)                        # 手前の足
    s.box(foot[0]-0.05*k, foot[1]-0.05*k, foot[2]-0.08*k, 0.25*k, 0.15*k, 0.12*k, '#2a3340')  # くつ
    s.line3((sh_[0], sh_[1]+0.12*k, sh_[2]-0.05*k), hand, sh(shirt, 0.9), 0.14*u)             # うで
    hx, hy = s.p(x+1.12*k, y, 2.72*k); R = 0.3*u                                              # 頭（顔なし）
    oc = [(hx + R*math.cos(2*math.pi*i/8 + 0.39), hy + R*math.sin(2*math.pi*i/8 + 0.39)) for i in range(8)]
    for i in range(8):
        s.flat([(hx, hy), oc[i], oc[(i+1) % 8]], sh('#f0c9a0', 1.05 - 0.12*(i in (0, 1, 2))))
    helmet(s, x+1.12*k, y, 2.8*k, helm, 0.3*k)

# ---- 12/26 自転車事故と賠償 ----
def bike_cover():
    # 夕方の道：自転車・信号機・家
    s = Scene(540, 300, u=24, ox=210, oy=60, seed=61)
    s.plane(0, 0, 11, 4.4, 0, GRASS, n=6, j=0.08)
    road(s, 0, 11, 4.4, 7.0)
    s.plane(0, 7.0, 11, 8.0, 0, ROAD, n=6)
    house(s, 0.6, 0.8, roof='#a6463a', lit=True)
    s.tree(5.0, 1.0, 0.9); house(s, 6.6, 0.8, roof='#3e6aa6')
    signal(s, 4.6, 4.0, 2.6)
    bicycle(s, 2.6, 5.2, BLUE, k=1.2)
    car(s, 7.4, 5.4, RED)
    return s.svg(480)

def count_scene():
    # 交差点の止まれ・自転車・車（件数のページ）
    s = Scene(520, 230, u=22, ox=200, oy=50, seed=63)
    s.plane(0, 0, 11, 4.4, 0, DRY, n=6, j=0.07)
    road(s, 0, 11, 4.4, 6.6)
    stop_sign(s, 2.4, 3.9)
    bicycle(s, 3.4, 5.2, ORANGE, k=1.2)
    car(s, 7.0, 4.9, BLUE)
    s.tree(9.8, 1.4, 0.9); house(s, 5.6, 0.6, roof='#3e6aa6')
    return s.svg(480)

def bike_alone():
    # 賠償のページ：道に倒れていない自転車と書類
    s = Scene(460, 220, u=26, ox=150, oy=50, seed=65)
    s.plane(0, 0, 8, 3.2, 0, ROAD, n=5, j=0.05)
    bicycle(s, 0.6, 1.8, BLUE, basket=True, k=1.5)
    papers(s, 5.4, 1.0, 0)
    return s.svg(440)

def okayama_scene():
    # 岡山県では加入が義務：家・自転車・書類
    s = Scene(520, 230, u=22, ox=180, oy=40, seed=67)
    s.plane(0, 0, 11, 5.0, 0, GRASS, n=6, j=0.08)
    house(s, 0.6, 0.8, roof='#a6463a')
    bicycle(s, 4.4, 2.4, GREEN, k=1.25)
    bicycle(s, 4.8, 4.0, ORANGE, k=1.25)
    papers(s, 8.6, 1.6, 0)
    return s.svg(480)

def ticket_scene():
    # 青切符と信号・自転車・スマホ×
    s = Scene(520, 230, u=22, ox=170, oy=40, seed=69)
    s.plane(0, 0, 11, 3.6, 0, DRY, n=6, j=0.07)
    road(s, 0, 11, 3.6, 6.0)
    signal(s, 1.2, 3.2, 2.4)
    bicycle(s, 3.2, 4.8, BLUE, k=1.25)
    blue_ticket(s, 7.6, 1.0, 0, 1.3)
    return s.svg(480)

def safe_scene():
    # まとめ：ヘルメットの子どもが乗ったライト付き自転車・書類
    s = Scene(520, 220, u=24, ox=150, oy=50, seed=71)
    # ヘルメットをかぶった子どもが自転車に乗る（2026-12-25 森川さんの指示）
    s.plane(0, 0, 9, 3.2, 0, ROAD, n=6, j=0.05)
    bicycle(s, 1.0, 1.8, BLUE, k=1.6)
    child_rider(s, 1.0, 1.8, k=1.6)
    papers(s, 6.6, 0.6, 0)
    return s.svg(480)

# ---- 12/30 年末の倉敷メモ ----
def town_year_end():
    # 玉島の町（事務所・家・海・門松）
    s = Scene(540, 300, u=22, ox=230, oy=40, seed=73)
    # 家と事務所が重ならないよう、間をあけて左から順に描く（2026-12-25 森川さんの指示）
    s.plane(0, 0, 16.4, 5.2, 0, GRASS, n=8, j=0.08)
    s.plane(0, 5.2, 16.4, 6.4, 0, ROAD, n=8)
    sea(s, 0, 16.4, 6.4, 9.6)
    house(s, 0.4, 1.4, roof='#a6463a')
    s.tree(5.0, 1.2, 0.8)
    office(s, 6.4, 1.2)
    s.tree(11.2, 1.2, 0.8)
    house(s, 12.6, 1.4, roof='#3e6aa6')
    kadomatsu(s, 6.4, 4.3, 0.6); kadomatsu(s, 9.6, 4.3, 0.6)
    s.box(7.0, 8.0, -0.15, 1.6, 0.7, 0.4, '#ffffff'); s.box(7.4, 8.1, 0.25, 0.5, 0.5, 0.35, ORANGE)
    return s.svg(480)

def gomi_scene():
    # ごみステーション（青いネット付きの箱）と袋
    s = Scene(500, 200, u=26, ox=160, oy=50, seed=75)
    s.plane(0, 0, 8, 3.6, 0, ROAD, n=5, j=0.05)
    s.box(0.6, 0.6, 0, 3.0, 1.8, 1.0, '#8fa7bf', top='#a9bfd6')
    for i, (bx, c) in enumerate(((0.9, '#ffffff'), (1.8, '#f3f6f9'), (2.6, '#ffffff'))):
        s.cyl(bx+0.3, 1.5, 1.0, 0.38, 0.55, c, n=8, top='#e6ebf0')
    calendar(s, 5.0, 1.2, 0, 1.6, 1.8)
    return s.svg(440)

def window_scene():
    # 市の窓口のイメージ：市役所のようなビル・前の道・止めた車・木（森川さんの指示でカレンダーとスマホはやめた）
    s = Scene(500, 200, u=24, ox=160, oy=40, seed=77)
    s.plane(0, 0, 10, 4.6, 0, GRASS, n=6, j=0.08)
    s.plane(0, 4.6, 10, 5.8, 0, ROAD, n=6)
    s.tree(0.4, 0.6, 0.8)
    cityhall(s, 1.2, 0.6)
    car(s, 7.0, 2.6, RED)
    s.tree(9.4, 0.8, 0.9)
    return s.svg(440)

# ---- 2027-01-01 新年のあいさつ ----
def newyear_scene():
    # 初日の出（海の向こう）・門松・鏡もち
    s = Scene(560, 320, u=24, ox=250, oy=150, seed=81)
    sea(s, 0, 12, -2.4, 1.2, z=-0.15)
    s.plane(0, 1.2, 12, 5.6, 0, '#d9c9a0', n=6, j=0.06)
    sun(s, 3.6, -4.4, 0.6, 1.3)
    kadomatsu(s, 2.2, 3.2, 1.05); kadomatsu(s, 10.4, 3.2, 1.05)
    kagami(s, 6.4, 3.4, 0, 1.4)
    return s.svg(480)

def office_newyear():
    # 事務所に門松（1/4から営業）・初日の出・木（森川さんの指示でスマホはやめた）
    s = Scene(520, 230, u=22, ox=200, oy=40, seed=83)
    s.plane(0, 0, 11, 5.0, 0, GRASS, n=6, j=0.08)
    s.plane(0, 5.0, 11, 6.2, 0, ROAD, n=6)
    office(s, 1.6, 1.0)
    kadomatsu(s, 1.4, 4.0, 0.7); kadomatsu(s, 4.9, 4.0, 0.7)
    sun(s, 8.0, -1.0, 3.6, 0.8)
    s.tree(8.4, 1.2, 0.95); s.tree(9.6, 3.2, 0.8)
    return s.svg(480)
