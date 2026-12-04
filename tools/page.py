# 1080x1080 の投稿画像を HTML から書き出す共通部品（CSSは 12/2 の見本と同じ）
import asyncio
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
FT='<div class="ft">ニチワメイト合同会社<span>｜</span>倉敷市玉島</div>'
CHECK = """()=>{const f=document.querySelector('.f').getBoundingClientRect();const ft=document.querySelector('.ft').getBoundingClientRect();let bad=[];document.querySelectorAll('.f *').forEach(e=>{if(e.classList.contains('ft')||e.closest('.ft')||e.classList.contains('pg')||e.classList.contains('sw'))return;const r=e.getBoundingClientRect();if(r.width&&(r.bottom>ft.top-4||r.right>f.right||r.left<f.left||r.top<f.top))bad.push(e.className+':'+e.textContent.slice(0,15)+':'+Math.round(r.bottom))});return bad}"""
def render(pages, out_dir, date, extra_css=""):
    from playwright.async_api import async_playwright
    async def main():
        async with async_playwright() as p:
            b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1080})
            for i,body in enumerate(pages,1):
                await pg.set_content(f"<html><head><style>{CSS}{extra_css}</style></head><body>{body}</body></html>")
                await pg.wait_for_timeout(300)
                print(i, await pg.evaluate(CHECK))
                await pg.screenshot(path=f"{out_dir}/{date}-{i}.jpg", type='jpeg', quality=92)
            await b.close()
    asyncio.run(main())
