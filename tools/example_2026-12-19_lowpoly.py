# 12/19 年末年始休業のお知らせ（2枚・ローポリ。森川さんの指示で「休業中に事故が起きたら」のページは削除）  python3 example_2026-12-19_lowpoly.py 出力フォルダ
# 休業日は森川さん指定（12/31〜1/3、1/4から営業）。
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_season as S
from lowpoly import fit
COV=fit(S.newyear_cover(),560,260); PH=fit(S.phone_scene(),600,190)
N=2
def pg(i): return f'<div class="pg">{i}/{N}</div>'
BL='<span class="blank">【　月　日（　）】</span>'
X="""
.blank{color:#c0703a;font-weight:900;white-space:nowrap}
.win .blank{color:#ffb56b}
.days{border:3px solid #c0703a;border-radius:24px;padding:16px 30px;text-align:center;margin-top:20px;background:#fffdf8}
.days .k{font-size:28px;font-weight:700}
.days .v{font-size:40px;font-weight:900;line-height:1.4}
.co{width:100%;padding:12px 24px;margin-bottom:12px}
.co .nm{color:#ffb56b;font-size:28px;font-weight:900;margin-bottom:2px}
.co .ln{display:flex;justify-content:space-between;align-items:baseline;font-size:25px;font-weight:500;line-height:1.45}
.co .ln b{font-size:32px;font-weight:900;letter-spacing:.02em}
.sm{font-size:22px;font-weight:500;line-height:1.4;opacity:.9}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">お知らせ</div>
<h1 style="margin-top:14px;font-size:62px">年末年始<span class="ac">休業</span>のお知らせ</h1>
<div style="margin-top:14px">{COV}</div>
<div class="days"><div class="k">休業期間</div>
<div class="v"><span class="ac">12月31日（木）〜 1月3日（日）</span></div></div>
<p class="t" style="margin-top:14px;font-size:28px">新年は <b class="ac">1月4日（月）</b>から営業いたします。<br>休業中の事故は、ご契約の保険会社の<br>事故受付（24時間）へご連絡ください。</p>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">休み前のチェック</div>
<div style="margin-top:16px">{PH}</div>
<div class="cl" style="margin-top:14px">
<div class="ci"><div class="ck">✓</div>保険証券で事故受付の番号を確認</div>
<div class="ci"><div class="ck">✓</div>保険証券の置き場所を確認</div>
<div class="ci"><div class="ck">✓</div>事故のときは、まず安全確保と警察へ連絡</div></div>
<p class="t" style="font-weight:900;margin-top:4px;font-size:30px;color:#c0703a">事故の際は、担当者か代理店へご連絡ください。</p>
<p class="t" style="font-weight:700;margin-top:2px;font-size:28px">年明けのご相談もお気軽にどうぞ。<br>本年もありがとうございました。</p>
<p style="font-size:38px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-19', X)
