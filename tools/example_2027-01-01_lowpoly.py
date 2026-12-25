# 2027/1/1 特別投稿「新年のあいさつ」（2枚・ローポリ）  python3 example_2027-01-01_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_bike as B
from lowpoly import fit
NY=fit(B.newyear_scene(),720,370); OF=fit(B.office_newyear(),600,225)
N=2
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.days{border:3px solid #c0703a;border-radius:24px;padding:12px 30px;text-align:center;margin-top:14px;background:#fffdf8}
.days .k{font-size:26px;font-weight:700}
.days .v{font-size:40px;font-weight:900;line-height:1.35;color:#c0703a}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">謹賀新年</div>
<h1 style="margin-top:16px;font-size:66px">あけまして<br><span class="ac">おめでとうございます</span></h1>
<div style="margin-top:14px">{NY}</div>
<p class="t" style="margin-top:14px;font-size:32px;font-weight:700">旧年中は大変お世話になり、<br>誠にありがとうございました。</p>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">本年もよろしくお願いいたします</div>
<div style="margin-top:14px">{OF}</div>
<div class="days"><div class="k">新年は</div><div class="v">1月4日（月）から営業いたします</div></div>
<div class="win" style="margin-top:16px">休業中（1月3日まで）に事故が起きた場合は、<br>ご契約の<span class="ac">保険会社の事故受付</span>（24時間・<br>保険証券に記載）へご連絡ください。<br><span class="ac">事故の際は、担当者か代理店へご連絡ください。</span></div>
<p class="t" style="font-weight:700;font-size:29px;margin-top:12px">皆さまにとって、穏やかで<br>安全な一年になりますように。</p>
<p style="font-size:36px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2027-01-01', X)
