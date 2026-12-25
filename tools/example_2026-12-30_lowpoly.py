# 12/30 軽め投稿「年の瀬の倉敷メモ：年末年始のごみ出し・市の窓口」（3枚・ローポリ）  python3 example_2026-12-30_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_bike as B
from lowpoly import fit
COV=fit(B.town_year_end(),620,300); GM=fit(B.gomi_scene(),620,290); WN=fit(B.window_scene(),620,260)
N=3
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.row{width:100%;padding:12px 26px;margin-bottom:12px}
.row .hd{color:#ffb56b;font-size:27px}
.row .bd{font-size:30px;font-weight:900;line-height:1.45}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">年の瀬の倉敷メモ</div>
<h1 style="margin-top:14px;font-size:58px">年末年始の<br><span class="ac">ごみ出し</span>と<span class="ac">市の窓口</span></h1>
<div style="margin-top:12px">{COV}</div>
<div class="win" style="margin-top:14px;width:760px">今日12月30日は、ニチワメイトの<br>年内最後の営業日です。倉敷市の<br>年末年始の予定をまとめました。</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ごみ出し（倉敷市）</div>
<div style="margin-top:14px">{GM}</div>
<div class="win row" style="margin-top:14px"><div class="hd">ごみの持ち込み（環境センターなど）</div><div class="bd">本日12月30日（水）16:30まで</div></div>
<div class="win row"><div class="hd">年始の収集</div><div class="bd">1月4日（月）から通常どおり</div></div>
<p class="t" style="font-size:26px;line-height:1.5">年内のステーション収集は終わっています。<br>1月1日が資源・埋立ごみの日の地区は、2月から。</p>
<p class="src">出典：倉敷市「年末年始の業務（ごみ・し尿収集）」（2026年）。真備地区は一部異なります</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">市役所の窓口（倉敷市）</div>
<div style="margin-top:14px">{WN}</div>
<div class="win row" style="margin-top:14px"><div class="hd">本庁・各支所の市民課など</div><div class="bd">1月4日（月）8:30から</div></div>
<div class="win row"><div class="hd">証明書のコンビニ交付</div><div class="bd">1月4日（月）6:30から</div></div>
<p class="src" style="margin-top:0">出典：倉敷市「年末年始の業務」（2026年）</p>
<p class="t" style="font-weight:900;font-size:32px;margin-top:8px">今年も1年、ありがとうございました。<br>どうぞよいお年をお迎えください。</p>
<p style="font-size:36px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-30', X)
