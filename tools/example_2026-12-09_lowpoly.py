# 12/9 軽め投稿「ニチワメイトのご紹介」（3枚）  python3 example_2026-12-09_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly as L
COV=L.fit(L.town_cover(),600,280); DSK=L.fit(L.desk_scene(),600,300); INF=L.fit(L.info_scene(),600,270)
N=3
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.step{display:flex;align-items:center;gap:20px;width:100%;margin-bottom:14px}
.num{width:58px;height:58px;border-radius:50%;background:#c0703a;color:#fff;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.step .win{font-size:27px;line-height:1.45;padding:12px 22px}
.kv{display:flex;gap:16px}.kv b{color:#ffb56b;flex-shrink:0;width:4.5em}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">ニチワメイトのご紹介</div>
<h1 style="margin-top:16px;font-size:58px">保険のこと、<br><span class="ac">気軽に聞ける</span>窓口です</h1>
<div style="margin-top:18px">{COV}</div>
<div class="win" style="margin-top:22px;width:720px">倉敷市玉島で、損害保険の代理店をしています。<br>自動車・火災など、身近な保険のことを<br>いっしょに考えます。</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ご相談の流れ</div>
<div style="margin-top:22px">{DSK}</div>
<div style="width:720px;margin-top:22px">
<div class="step"><div class="num">1</div><div class="win">まずはお電話ください</div></div>
<div class="step"><div class="num">2</div><div class="win">今の保険のこと、気になっていることを<br>お聞かせください</div></div>
<div class="step"><div class="num">3</div><div class="win">保険証券をもとに、内容を<br>いっしょに確認します</div></div></div>
<p class="note" style="font-size:24px;font-weight:700;color:#1f3a4d">「ちょっと聞きたい」だけでも大丈夫です。</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">ご連絡先</div>
<div style="margin-top:22px">{INF}</div>
<div class="win st" style="margin-top:22px;width:720px;font-size:27px;line-height:1.55">
<div class="kv"><b>営業時間</b><div>9:00〜17:00</div></div>
<div class="kv"><b>定休日</b><div>土・日・祝日<br><span style="font-size:24px;font-weight:500">※ご依頼いただければ、休日も対応いたします</span></div></div>
<div class="kv"><b>所在地</b><div>倉敷市玉島柏島1531-2</div></div></div>
<p class="t" style="font-weight:700;margin-top:18px">気になる方はお気軽にご相談ください</p>
<p style="font-size:40px;font-weight:900;color:#c0703a;margin-top:4px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-09', X)
