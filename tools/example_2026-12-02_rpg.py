import asyncio, sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from rpg import *
COV=uri(cover(),5); PIPE=uri(pipe_scene(),5); KET=uri(kettle(),4); VAL=uri(valve(),4)
from playwright.async_api import async_playwright
OUT = sys.argv[1]
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1080px;background:#f4f1ea;font-family:'Noto Sans CJK JP';color:#1f3a4d}
.f{position:absolute;left:60px;top:60px;width:960px;height:960px;border:3px solid #1f3a4d;border-radius:40px;background:#fffdf8;padding:40px 70px 100px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.lb{background:#1f3a4d;color:#fffdf8;font-weight:700;font-size:32px;padding:14px 48px;border-radius:50px;letter-spacing:.1em}
h1{font-weight:900;font-size:64px;line-height:1.3;text-align:center;margin-top:30px}
h2{font-weight:900;font-size:50px;line-height:1.3;text-align:center;margin-top:26px}
.ac{color:#c0703a}
.bar{width:120px;height:6px;background:#c0703a;border-radius:3px;margin:26px 0}
p.t{font-size:30px;line-height:1.65;text-align:center;font-weight:500}
.big{font-weight:900;color:#c0703a;font-size:96px;line-height:1.1}
.pg{position:absolute;top:30px;right:40px;font-size:24px;font-weight:700;color:#1f3a4d;opacity:.75}
.ft{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-size:26px;font-weight:700;letter-spacing:.12em}
.ft span{color:#b9b3a6;margin:0 14px}
.sw{position:absolute;bottom:90px;right:46px;font-size:28px;font-weight:700;color:#c0703a}
.cmp{display:flex;gap:30px;margin-top:10px}
.box{border:3px solid #1f3a4d;border-radius:24px;padding:16px 28px;text-align:center;width:340px}
.box .k{font-size:26px;font-weight:700}
.box .v{font-size:64px;font-weight:900;line-height:1.2}
.box.hl{border-color:#c0703a}.box.hl .v{color:#c0703a}
.tags{display:flex;gap:14px;margin-top:24px;flex-wrap:wrap;justify-content:center}
.tag{background:#f4f1ea;border-radius:14px;padding:8px 20px;font-size:26px;font-weight:700}
.cl{width:100%;margin-top:22px}
.ci{display:flex;align-items:center;border:2.5px solid #1f3a4d;border-radius:18px;padding:12px 22px;margin-bottom:14px;font-size:28px;font-weight:700}
.ck{width:40px;height:40px;border-radius:8px;background:#c0703a;color:#fff;display:flex;align-items:center;justify-content:center;margin-right:18px;font-size:26px;flex-shrink:0}
.src{font-size:18px;line-height:1.55;text-align:center;color:#4a5d6b;margin-top:8px}
.win{background:#14234a;border:5px solid #fff;outline:4px solid #14234a;border-radius:12px;color:#fff;font-weight:700;font-size:28px;line-height:1.6;padding:16px 26px;text-align:left;width:100%}
.win .ac{color:#ffb56b}
.note{font-size:22px;color:#4a5d6b;text-align:center;margin-top:12px}
"""
N=3
def pg(i): return f'<div class="pg">{i}/{N}</div>'
FT='<div class="ft">ニチワメイト合同会社<span>｜</span>倉敷市玉島</div>'
pages=[
f"""<div class="f">{pg(1)}<div class="lb">冬じたく</div>
<h1 style="margin-top:14px;font-size:58px">水道管の<span class="ac">凍結</span>にご用心</h1>
<div style="margin-top:20px">{COV}</div>
<div class="win" style="margin-top:22px;width:500px">気温が <span class="ac" style="font-size:44px">−4℃</span> 以下になると、<br>水道管が凍ったり破裂したりする<br>おそれがあります。</div>
<div class="sw" style="bottom:100px">スワイプ →</div>{FT}</div>""",
f"""<div class="f">{pg(2)}<div class="lb">ポイント 1</div>
<h2>凍りやすい場所は<br><span class="ac">早めに防寒</span></h2>
<div class="tags" style="margin-top:22px"><span class="tag">むき出しの水道管</span><span class="tag">北向き</span><span class="tag">風あたりが強い所</span></div>
<div style="margin-top:18px">{PIPE}</div>
<div class="win" style="margin-top:20px;width:600px;font-size:27px;line-height:1.55">蛇口は毛布や布で包み、屋外は<br>濡れないようビニルで覆いましょう。<br>メーターボックスには古い毛布を入れ、<br>上にダンボールをのせて保温を。</div>
<p class="note" style="margin-top:6px">空き家の水道管も、凍って破裂することがあります。</p>
{FT}</div>""",
f"""<div class="f">{pg(3)}<div class="lb">ポイント 2</div>
<h2 style="font-size:46px">凍った・破裂したときは</h2>
<div class="cl">
<div class="ci win" style="padding:12px 22px;gap:22px;display:flex;align-items:center;margin-bottom:22px">{KET}<div><div style="color:#ffb56b;font-size:28px">水が出ない（凍った）</div><div style="font-size:26px;font-weight:500;line-height:1.5">タオルをかぶせ、ぬるま湯をゆっくり。<br>熱湯は破裂のもとなのでNG。</div></div></div>
<div class="ci win" style="padding:12px 22px;gap:22px;display:flex;align-items:center;margin-bottom:22px">{VAL}<div><div style="color:#ffb56b;font-size:28px">破裂した</div><div style="font-size:26px;font-weight:500;line-height:1.5">止水栓を閉め、布かテープで応急手当。<br>修理は市の指定工事事業者へ。</div></div></div>
</div>
<p class="t" style="font-weight:700;margin-top:2px">気になる方はお気軽にご相談ください</p>
<p class="src">出典：倉敷市水道局「水道管の冬じたく」（2025年）</p>
<p style="font-size:26px;font-weight:700;margin-top:6px">TEL 086-522-1176</p>
{FT}</div>""",
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pgx=await b.new_page(viewport={'width':1080,'height':1080})
        for i,body in enumerate(pages,1):
            await pgx.set_content(f"<html><head><style>{CSS}</style></head><body>{body}</body></html>")
            await pgx.wait_for_timeout(300)
            r=await pgx.evaluate("""()=>{const f=document.querySelector('.f').getBoundingClientRect();const ft=document.querySelector('.ft').getBoundingClientRect();let bad=[];document.querySelectorAll('.f *').forEach(e=>{if(e.classList.contains('ft')||e.closest('.ft')||e.classList.contains('pg')||e.classList.contains('sw'))return;const r=e.getBoundingClientRect();if(r.width&&(r.bottom>ft.top-4||r.right>f.right||r.left<f.left))bad.push(e.className+':'+e.textContent.slice(0,15)+':'+Math.round(r.bottom))});return bad}""")
            print(i, r)
            await pgx.screenshot(path=f"{OUT}/2026-12-02-{i}.jpg", type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
