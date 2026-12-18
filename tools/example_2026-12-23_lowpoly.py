# 12/23 軽め投稿「年末のお天気メモ：クリスマスは暖かめ、年末は寒さが戻る見込み」（3枚・ローポリ）  python3 example_2026-12-23_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_season as S
from lowpoly import fit
COV=fit(S.weather_cover(),660,300); W=fit(S.warm_icon(),100,100); C=fit(S.cold_icon(),110,100); M=fit(S.mild_icon(),80,100)
PR=fit(S.prep_scene(),620,240)
N=3
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.row{display:flex;align-items:center;gap:24px;width:100%;margin-bottom:18px;padding:14px 24px}
.row .hd{color:#ffb56b;font-size:30px}.row .bd{font-size:27px;font-weight:500;line-height:1.5}
.ic{width:120px;display:flex;justify-content:center;flex-shrink:0}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">年末のお天気メモ</div>
<h1 style="margin-top:14px;font-size:54px">クリスマスは<span class="ac">暖かめ</span>、<br>年末は<span class="ac">寒さが戻る</span>見込み</h1>
<div style="margin-top:14px">{COV}</div>
<div class="win" style="margin-top:18px;width:740px">気象庁の1か月予報（12月17日発表）から、<br>西日本のこれからの気温の見通しを<br>まとめました。</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">気温の見通し（西日本）</div>
<h2 style="margin-bottom:24px">気温の<span class="ac">上がり下がり</span>に注意</h2>
<div class="win row"><div class="ic">{W}</div><div><div class="hd">クリスマスのころ</div><div class="bd">平年より高い見込み。<br>日中は過ごしやすい日もありそうです。</div></div></div>
<div class="win row"><div class="ic">{C}</div><div><div class="hd">12月26日ごろ〜年末</div><div class="bd">冬らしい寒さが戻る見込み。<br>急に冷えこむ日に気をつけましょう。</div></div></div>
<div class="win row"><div class="ic">{M}</div><div><div class="hd">年明け</div><div class="bd">ふたたび平年より高めの見込み。</div></div></div>
<p class="src">出典：気象庁 1か月予報（2026年12月17日発表）。予報は変わることがあります</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">寒さが戻る前に</div>
<div style="margin-top:16px">{PR}</div>
<div class="cl" style="margin-top:12px">
<div class="ci"><div class="ck">✓</div>お出かけ前に最新の天気予報を確認</div>
<div class="ci"><div class="ck">✓</div>寒暖差に合わせて、重ね着で調節</div>
<div class="ci"><div class="ck">✓</div>遠出の前は、行き先の道路の情報も</div></div>
<p class="t" style="font-weight:700;margin-top:4px;font-size:28px">暖かい日も油断せず、<br>元気に年末をお過ごしください。</p>
<p style="font-size:38px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-23', X)
