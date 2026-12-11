# 12/16 軽め投稿「大掃除のついでに保険証券チェック」（3枚）  python3 example_2026-12-16_rpg.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
from sfc import uri
import rpg_car as K
COV=uri(K.clean_scene(),6)
CAL=uri(K.icon(K.calendar,23,23,1,4),4); CAR=uri(K.icon(lambda d:K.car(d,1,1,'r'),24,14),4)
BOX=uri(K.icon(K.filebox,25,23,1,6),4); OFC=uri(K.RR.info_scene(),5)
N=3
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.row{display:flex;align-items:center;gap:24px;width:100%;margin-bottom:22px;padding:16px 24px}
.row .hd{color:#ffb56b;font-size:30px}.row .bd{font-size:27px;font-weight:500;line-height:1.5}
.ic{width:120px;display:flex;justify-content:center;flex-shrink:0}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">大掃除のついでに</div>
<h1 style="margin-top:16px;font-size:58px"><span class="ac">保険証券</span>、<br>どこにありますか？</h1>
<div style="margin-top:20px">{COV}</div>
<div class="win" style="margin-top:22px;width:720px">年末の片づけのついでに、保険証券を<br>一度出して見てみませんか。<br>確認しておきたいところは<span class="ac">3つ</span>です。</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">確認ポイント</div>
<h2 style="margin-bottom:26px">まずはこの<span class="ac">2つ</span></h2>
<div class="win row"><div class="ic">{CAL}</div><div><div class="hd">① 満期日（更新の時期）</div><div class="bd">いつまでの契約か確かめて、<br>カレンダーや手帳にメモしておくと安心です。</div></div></div>
<div class="win row"><div class="ic">{CAR}</div><div><div class="hd">② 登録している内容</div><div class="bd">住所・車・運転する人など、<br>今の暮らしと変わっていませんか。<br>引っ越しや車の買い替えがあれば、ご連絡を。</div></div></div>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">確認ポイント</div>
<h2 style="margin-bottom:26px">そして<span class="ac">置き場所</span>も</h2>
<div class="win row"><div class="ic">{BOX}</div><div><div class="hd">③ 保管場所を家族にも</div><div class="bd">しまった場所を家族にも伝えておくと、<br>いざというときに慌てずにすみます。</div></div></div>
<div style="margin-top:22px">{OFC}</div>
<p class="t" style="font-weight:700;margin-top:14px">読み方が分からないところなど、<br>気になる方はお気軽にご相談ください</p>
<p style="font-size:40px;font-weight:900;color:#c0703a;margin-top:6px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-16', X)
