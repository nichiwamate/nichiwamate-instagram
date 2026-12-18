# 12/19 年末年始休業のお知らせ（3枚・ローポリ）  python3 example_2026-12-19_lowpoly.py 出力フォルダ
# 休業日は森川さん指定（12/31〜1/3、1/4から営業）。共栄火災の番号は公式サイトで確認できなかったため空欄。
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_season as S
from lowpoly import fit
COV=fit(S.newyear_cover(),600,300); PH=fit(S.phone_scene(),640,230)
N=3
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
<p class="t" style="margin-top:14px;font-size:28px">新年は <b class="ac">1月4日（月）</b>から営業いたします。<br>休業中の事故のご連絡先は、次の画像へ。</p>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">休業中に事故が起きたら</div>
<h2 style="margin-top:14px;font-size:44px;margin-bottom:6px">ご契約の保険会社の<span class="ac">事故受付</span>へ</h2>
<p class="t" style="font-size:26px;margin-bottom:12px">どれも <b class="ac">24時間365日</b>受付・通話無料です</p>
<div class="win co"><div class="nm">損保ジャパン</div>
<div class="ln"><span>自動車の事故</span><b>0120-256-110</b></div>
<div class="ln"><span>火災・ケガなどの事故</span><b>0120-727-110</b></div></div>
<div class="win co"><div class="nm">あいおいニッセイ同和損保</div>
<div class="ln"><span>自動車の事故 ※</span><b>0120-024-024</b></div>
<div class="ln"><span>火災・ケガなどの事故</span><b>0120-985-024</b></div>
<div class="sm">※「タフ・つながるクルマの保険」は 0120-907-995</div></div>
<div class="win co"><div class="nm">共栄火災</div>
<div class="ln"><span>事故の受付</span><b class="blank">【　　　　　　　】</b></div></div>
<p class="note" style="margin-top:4px">保険証券にも事故受付の番号が載っています</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">休み前のチェック</div>
<div style="margin-top:16px">{PH}</div>
<div class="cl" style="margin-top:14px">
<div class="ci"><div class="ck">✓</div>事故受付の番号をスマホに登録</div>
<div class="ci"><div class="ck">✓</div>保険証券の置き場所を確認</div>
<div class="ci"><div class="ck">✓</div>事故のときは、まず安全確保と警察へ連絡</div></div>
<p class="t" style="font-weight:700;margin-top:4px;font-size:28px">年明けのご相談もお気軽にどうぞ。<br>本年もありがとうございました。</p>
<p style="font-size:38px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
<p class="src">出典：損害保険ジャパン、あいおいニッセイ同和損害保険 各公式サイト（2026年12月確認）</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-19', X)
