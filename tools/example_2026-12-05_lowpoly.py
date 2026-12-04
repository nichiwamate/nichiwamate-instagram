# 12/5 投稿「暖房器具の火災予防」（6枚）  python3 example_2026-12-05_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly as L
COV=L.fit(L.heat_cover(),600,300); DIS=L.fit(L.distance_scene(),600,240); NIG=L.fit(L.night_scene(),600,290)
CRD=L.fit(L.cord_scene(),600,280); OIL=L.fit(L.oil_scene(),600,250); EXT=L.fit(L.ext_icon(),60,80)
N=6
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.st{display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.li{display:flex;gap:12px;align-items:flex-start}.li b{color:#ffb56b}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">冬の防火</div>
<h1 style="margin-top:16px;font-size:60px">暖房器具の<span class="ac">火災</span>にご用心</h1>
<div style="margin-top:18px">{COV}</div>
<div style="display:flex;align-items:baseline;gap:16px;margin-top:16px"><span style="font-size:28px;font-weight:700">暖房器具の事故</span><span class="big" style="font-size:88px">543件</span></div>
<p style="font-size:22px;color:#4a5d6b;font-weight:500">2021〜2025年の5年間・NITEに通知された件数</p>
<p style="font-size:24px;font-weight:700;margin-top:10px">ストーブが原因の火災も全国で <span class="ac" style="font-size:34px">1,016件</span>（2024年）</p>
<p class="t" style="margin-top:8px;font-size:28px">使い始めのいまこそ、4つのポイントを確認しましょう。</p>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ポイント 1</div>
<h2 style="margin-top:18px">燃えやすい物を<br><span class="ac">近づけない</span></h2>
<div style="margin-top:18px">{DIS}</div>
<div class="win" style="margin-top:18px;width:720px">洗濯物・布団・衣類・クッションは、<br>暖房器具のそばに置かないようにしましょう。</div>
<div class="cmp" style="margin-top:20px">
<div class="box hl" style="width:300px;padding:10px 20px"><div class="k">前方・上方</div><div class="v" style="font-size:56px">100<span style="font-size:34px">cm以上</span></div></div>
<div class="box" style="width:300px;padding:10px 20px"><div class="k">側方</div><div class="v" style="font-size:56px">30<span style="font-size:34px">cm以上</span></div></div></div>
<p class="note">電気ストーブ（2kW以下の前方放射型）の例。<br>必要な距離は機種ごとに取扱説明書で確認を。</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">ポイント 2</div>
<h2>寝るとき・出かけるときは<br><span class="ac">必ず電源オフ</span></h2>
<div style="margin-top:20px">{NIG}</div>
<div class="win" style="margin-top:22px;width:680px">つけたまま寝てしまい、寝返りで布団が<br>ストーブにかかって住宅が全焼した事故も<br>起きています。就寝前・外出前は電源を切り、<br>電気ストーブはプラグも抜いておくと安心です。</div>
{FT}</div>""",
f"""<div class="f">{pg(4)}<div class="lb">ポイント 3</div>
<h2>コード・プラグを<br><span class="ac">点検しよう</span></h2>
<div style="margin-top:18px">{CRD}</div>
<div class="win" style="margin-top:20px;width:680px">電気ストーブ・こたつ・電気毛布のコードや<br>プラグに、傷・変形・変色はありませんか？<br><span class="ac">たこ足配線</span>はやめましょう。</div>
<div class="tags" style="margin-top:18px"><span class="tag">リコール対象かも確認（NITE SAFE-Lite）</span></div>
{FT}</div>""",
f"""<div class="f">{pg(5)}<div class="lb">ポイント 4</div>
<h2>石油ストーブは<br><span class="ac">給油と灯油に注意</span></h2>
<div style="margin-top:16px">{OIL}</div>
<div class="win st" style="margin-top:18px;width:680px;font-size:27px;line-height:1.5">
<div class="li"><b>●</b>給油は必ず火を消してから</div>
<div class="li"><b>●</b>タンクのふたが閉まったか確認</div>
<div class="li"><b>●</b>昨シーズンの古い灯油は使わない</div>
<div class="li"><b>●</b>灯油とガソリンは別の場所に保管</div></div>
<p class="note" style="font-weight:700;color:#c0703a;font-size:24px">炎が背丈を超えたら、消火より避難を。</p>
{FT}</div>""",
f"""<div class="f">{pg(6)}<div class="lb">今日からできること</div>
<div class="cl" style="margin-top:20px">
<div class="ci"><div class="ck">✓</div>燃えやすい物を暖房器具から離す</div>
<div class="ci"><div class="ck">✓</div>寝る前・出かける前は電源オフ</div>
<div class="ci"><div class="ck">✓</div>コードの傷・たこ足配線をチェック</div>
<div class="ci"><div class="ck">✓</div>給油は消火してから・ふたを確認</div></div>
<div class="win" style="display:flex;align-items:center;gap:22px;margin-top:6px;font-size:27px;line-height:1.55">{EXT}<div>本格的な冬を迎える前に、<br>火災保険の内容を一度見直してみませんか。</div></div>
<p class="t" style="font-weight:700;margin-top:14px">気になる方はお気軽にご相談ください</p>
<p class="src">出典：製品評価技術基盤機構（NITE）「適切な離隔距離、知っていますか？」（2026年）<br>総務省消防庁「令和6年（1〜12月）における火災の状況（確定値）」（2025年）</p>
<p style="font-size:26px;font-weight:700;margin-top:6px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-05', X)
