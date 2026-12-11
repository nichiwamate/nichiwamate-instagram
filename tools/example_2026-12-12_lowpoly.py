# 12/12 投稿「年末の帰省・忘年会シーズンの車の事故」（5枚・ローポリ）  python3 example_2026-12-12_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_car as K
from lowpoly import fit
COV=fit(K.cover_night(),600,300); DRK=fit(K.drink_scene(),640,220); STR=fit(K.street_scene(),620,215); HOM=fit(K.home_scene(),600,240); ICO=fit(K.summary_icon(),220,100)
N=5
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.win ul{margin:0;padding-left:1.1em}.win li{margin:2px 0}
.cmp .box{width:300px;padding:10px 20px}.cmp .box .v{font-size:58px}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">年末の運転</div>
<h1 style="margin-top:16px;font-size:56px">忘年会・帰省シーズン<br><span class="ac">車の事故</span>にご用心</h1>
<div style="margin-top:20px">{COV}</div>
<div class="win" style="margin-top:22px;width:720px;text-align:center">飲酒運転の死亡事故率は、<br>飲んでいないときの <span class="ac" style="font-size:52px">約6.9倍</span>（令和7年）</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ポイント 1</div>
<h2>飲んだら乗らない<br><span class="ac">「しない」</span></h2>
<div style="margin-top:18px">{DRK}</div>
<div class="cmp" style="margin-top:20px"><div class="box"><div class="k">飲酒運転の事故</div><div class="v">2,283<span style="font-size:30px">件</span></div></div>
<div class="box hl"><div class="k">うち死亡事故</div><div class="v">125<span style="font-size:30px">件</span></div></div></div>
<p class="note" style="margin-top:6px">令和7年・全国（警察庁）</p>
<div class="win" style="margin-top:14px;width:760px">「少しだけ」「すぐ近くだから」もダメ。<br>夜遅くまで飲んだ<span class="ac">翌朝</span>も、体にアルコールが<br>残っていることがあります。</div>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">ポイント 2</div>
<h2>まわりの人も<br><span class="ac">「させない」</span></h2>
<div style="margin-top:18px">{STR}</div>
<div class="win" style="margin-top:22px;width:760px">次のようなことも、罰則の対象です。
<ul><li>飲む予定の人に<span class="ac">車を貸す</span></li><li>車で来た人に<span class="ac">お酒を出す</span></li><li>飲んだ人の運転する車に<span class="ac">乗る</span></li></ul></div>
<p class="note" style="margin-top:8px">※運転した人が飲酒運転をした場合</p>
<p class="t" style="font-weight:700;margin-top:6px;font-size:29px">帰り方（運転代行・タクシーなど）は<br><span class="ac">飲む前に</span>決めておきましょう</p>
{FT}</div>""",
f"""<div class="f">{pg(4)}<div class="lb">ポイント 3</div>
<h2 style="font-size:46px">帰省先で<span class="ac">実家の車</span>など<br>ほかの人の車を運転するとき</h2>
<div style="margin-top:18px">{HOM}</div>
<div class="win" style="margin-top:22px;width:780px;font-size:27px">
<ul><li>走り出す前に、ペダル・ミラー・車幅など<br>慣れない車の<span class="ac">操作を確認</span></li>
<li>その車の保険で<span class="ac">運転できる人の範囲</span><br>（年齢・家族限定など）を事前に確認</li>
<li>ご自身の保険での扱いも、確かめておくと安心</li></ul></div>
{FT}</div>""",
f"""<div class="f">{pg(5)}<div class="lb">今日からできること</div>
<div style="margin-top:16px">{ICO}</div>
<div class="cl" style="margin-top:14px">
<div class="ci"><div class="ck">✓</div>飲む日は車で行かない・帰り方を先に決める</div>
<div class="ci"><div class="ck">✓</div>飲んだ人に運転させない・その車に乗らない</div>
<div class="ci"><div class="ck">✓</div>夜遅くまで飲んだ翌朝の運転にも注意</div>
<div class="ci"><div class="ck">✓</div>ほかの人の車は、操作と保険を確認してから</div></div>
<p class="t" style="font-weight:700;margin-top:8px;line-height:1.5">気になる方はお気軽にご相談ください<br><span class="ac">自動車保険のご相談はニチワメイトへ</span></p>
<p class="src">出典：警察庁「みんなで守る『飲酒運転を絶対にしない、させない』」（令和7年中のデータ）<br>政府広報オンライン「飲酒運転は絶対に『しない！』『させない！』」</p>
<p style="font-size:30px;font-weight:900;margin-top:8px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-12', X)
