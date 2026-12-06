"""House style v3: flat navy, thin/bold uppercase headlines, gradient hero numbers, emoji storytelling."""
import asyncio, os
from playwright.async_api import async_playwright
NAVY, INK, MUTED, RULE = "#0B1020", "#F4EDE1", "#B9B3A6", "#F2C14E"
TEAL, CORAL, GOLD = "#62D2B9", "#FF8A6B", "#F4C45A"
OUT = "/home/claude/v2/v3"
CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(1300px 900px at 85% -10%,#22335F 0%,#0B1020 60%) #0B1020;color:{INK};font-family:Montserrat;position:relative;overflow:hidden}}
.top{{position:absolute;left:56px;right:56px;top:64px;text-align:center}}
.t{{font-family:Lora;font-size:84px;line-height:1.02;font-weight:400;white-space:nowrap}}
.t b{{font-weight:700;color:{GOLD}}}
.rule{{height:4px;background:{RULE};border-radius:2px;margin-top:22px}}
.tag{{position:absolute;top:24px;left:56px;right:56px;display:flex;justify-content:space-between;font-size:20px;letter-spacing:.18em;font-weight:700;color:{MUTED}}}
.foot{{position:absolute;left:56px;right:56px;bottom:40px;text-align:center}}
.foot .rule{{margin:0 0 18px}}
.brand{{font-size:30px;letter-spacing:.32em;font-weight:300;color:{INK}}} .brand b{{font-weight:800}}
.src{{font-size:19px;color:{MUTED};margin-top:10px;letter-spacing:.02em}}
.row{{display:flex;align-items:center;gap:30px;margin:0 56px}}
.emo{{font-family:'Noto Color Emoji';font-size:150px;line-height:1}}
.txt{{font-size:40px;line-height:1.34;font-weight:500;text-align:center;flex:1}}
.tl{{color:{TEAL};font-weight:800}} .cr{{color:{CORAL};font-weight:800}} .gd{{color:{GOLD};font-weight:800}}
.hero{{font-weight:900;line-height:.95;background:linear-gradient(180deg,{CORAL} 0%,{GOLD} 55%,{TEAL} 100%);-webkit-background-clip:text;color:transparent;text-align:center;letter-spacing:-.01em}}
.heroT{{font-weight:900;line-height:.95;color:{TEAL};text-align:center}}
.swipe{{position:absolute;right:56px;bottom:150px;font-size:30px;font-weight:800;color:{TEAL}}}
"""
def page(light, bold, body, src, tag_l="", tag_r="", after=""):
    title = f"{light} <b>{bold}</b>" if bold else light
    return f"""<html><head><style>{CSS}</style></head><body>
<div class=tag><span>{tag_l}</span><span>{tag_r}</span></div>
<div class=top><div class=t>{title}</div><div class=rule></div></div>
{body}
<div class=foot><div class=rule></div><div class=brand>⌛ OLD MONEY <b>LESSONS</b></div><div class=src>{src}</div></div>{after}<script>const t=document.querySelector(".t");let fs=84;while(t.scrollWidth>t.clientWidth&&fs>40){{fs-=2;t.style.fontSize=fs+"px"}}</script></body></html>"""
async def _shot(items):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in items:
            await pg.set_content(html); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()
def render(items): asyncio.run(_shot(items))
