# 12/26 投稿「自転車の事故と賠償」（6枚・ローポリ）  python3 example_2026-12-26_lowpoly.py 出力フォルダ
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from page import render, FT
import lowpoly_bike as B
from lowpoly import fit
COV=fit(B.bike_cover(),600,300); CNT=fit(B.count_scene(),620,270); ALN=fit(B.bike_alone(),480,235)
OKA=fit(B.okayama_scene(),580,245); TKT=fit(B.ticket_scene(),620,265); SAFE=fit(B.safe_scene(),620,245)
N=6
def pg(i): return f'<div class="pg">{i}/{N}</div>'
X="""
.case{width:100%;padding:14px 26px;margin-top:12px}
.case .hd{color:#ffb56b;font-size:28px;font-weight:900}
.case .bd{font-size:27px;font-weight:500;line-height:1.55}
.mid{font-weight:900;color:#c0703a;font-size:60px;line-height:1.15}
"""
pages=[
f"""<div class="f">{pg(1)}<div class="lb">自転車の事故と賠償</div>
<h1 style="margin-top:14px;font-size:56px">自転車の事故でも<br>賠償額<span class="ac">9,521万円</span>のことも</h1>
<div style="margin-top:12px">{COV}</div>
<div class="win" style="margin-top:14px;width:760px">冬休み・年末年始は自転車に乗る機会も<br>増える時期。事故の数と、備えのポイントを<br>まとめました。</div>
<div class="sw">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ポイント1</div>
<h2>自転車の事故は<span class="ac">約8分に1件</span></h2>
<div style="margin-top:12px">{CNT}</div>
<div class="big" style="margin-top:8px">67,470<span style="font-size:48px">件</span></div>
<p class="t" style="margin-top:4px">2025年に起きた自転車乗用中の事故の件数です。<br>死傷者の約半数は<b class="ac">20歳未満と65歳以上</b>。<br>子どもにも、高齢の方にも身近な事故です。</p>
<p class="src">出典：日本損害保険協会（2026年）／警察庁交通局データ（2025年）より</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">ポイント2</div>
<h2>自転車でも<span class="ac">加害者</span>になることがある</h2>
<div style="margin-top:12px">{ALN}</div>
<div class="win case"><div class="hd">9,521万円（神戸地裁・2013年）</div><div class="bd">夜、11歳の小学生が乗った自転車が歩行者と衝突。<br>歩行者は意識が戻らない状態になりました。</div></div>
<div class="win case"><div class="hd">9,330万円（高松高裁・2020年）</div><div class="bd">夜、イヤホンをつけ無灯火で走った高校生の<br>自転車が衝突し、相手の方が亡くなりました。</div></div>
<p class="src">出典：日本損害保険協会（2026年）。金額は判決の認容額（概算）です</p>
{FT}</div>""",
f"""<div class="f">{pg(4)}<div class="lb">ポイント3</div>
<h2>岡山県では<span class="ac">自転車保険</span>の<br>加入が義務です</h2>
<div style="margin-top:10px">{OKA}</div>
<div class="mid" style="margin-top:6px">2024年10月1日から</div>
<p class="t" style="margin-top:8px">自転車に乗る人（未成年はその保護者）は、<br>自転車の事故の賠償に備える保険などへの<br>加入が必要です。ご家族の保険で備えている<br>場合もあるので、保険証券で確かめましょう。</p>
<p class="src">出典：岡山県「岡山県自転車の安全で適正な利用の促進に関する条例」</p>
{FT}</div>""",
f"""<div class="f">{pg(5)}<div class="lb">ポイント4</div>
<h2>2026年4月から<span class="ac">自転車にも青切符</span></h2>
<div style="margin-top:12px">{TKT}</div>
<p class="t" style="margin-top:10px">16歳以上の自転車の交通違反に、<br>反則金が科されるようになりました。</p>
<div class="win case" style="text-align:center"><div class="bd">自転車の死亡・重傷事故のうち、<br>自転車側に法令違反があったのは</div><div style="font-size:64px;font-weight:900;color:#ffb56b;line-height:1.2">約75％</div><div class="bd" style="font-size:24px">（2025年）</div></div>
<p class="src">出典：警察庁「自転車ポータルサイト」（2026年）</p>
{FT}</div>""",
f"""<div class="f">{pg(6)}<div class="lb">今日からできること</div>
<div style="margin-top:14px">{SAFE}</div>
<div class="cl" style="margin-top:10px">
<div class="ci"><div class="ck">✓</div>暗くなる前に、早めにライトを点灯</div>
<div class="ci"><div class="ck">✓</div>ヘルメットをかぶる</div>
<div class="ci"><div class="ck">✓</div>信号・一時停止を守り、スマホは見ない</div>
<div class="ci"><div class="ck">✓</div>自転車保険に入っているか、証券で確認</div></div>
<p class="t" style="font-weight:700;font-size:28px;margin-top:2px">自転車保険のご相談もお気軽にどうぞ。</p>
<p class="src" style="margin-top:2px">出典：日本損害保険協会（2026年）、警察庁（2026年）、岡山県</p>
<p style="font-size:36px;font-weight:900;color:#c0703a;margin-top:2px">TEL 086-522-1176</p>
{FT}</div>""",
]
render(pages, sys.argv[1], '2026-12-26', X)
