"""Month-2 posts with category badges. Min text 24px."""
import math
from pathlib import Path
from build import page, render, HANDLE
from build2 import bag

SERIES = {
 "navy": """body{background:radial-gradient(1200px 800px at 80% -10%,#1C2A55 0%,#0B1020 55%) #0B1020;color:#F4EDE1}
.grain{mix-blend-mode:screen;opacity:.5} h1 span{color:#F2C14E} .sub{color:#D8D1C4} .lesson{color:#F2C14E} .foot{color:#9AA0AE}.handle{color:#F4EDE1}""",
 "cream": """body{background:#F4EDE1;color:#14181F} h1 span{color:#B4432E;font-style:italic} .sub{color:#3E434B} .lesson{color:#14181F} .foot{color:#5B6068}""",
 "green": """body{background:linear-gradient(180deg,#0F2A20 0%,#0A1C15 100%);color:#EFE9DC}
.grain{mix-blend-mode:screen;opacity:.45} h1 span{color:#E9C46A} .sub{color:#C2CCC6} .lesson{color:#E9C46A} .foot{color:#9AAAA2}.handle{color:#EFE9DC}""",
}
BADGES = {
 "history": ("📜", "Market History", "#F2C14E", "#0B1020"),
 "investor": ("🧠", "Investor Stories", "#8FC1FF", "#0B1020"),
 "thisweek": ("📅", "This Week in Markets", "#FF8A65", "#0B1020"),
 "mechanics": ("🧮", "Money Mechanics", "#B4432E", "#FFFFFF"),
 "thenvsnow": ("⏳", "Then vs. Now", "#1F4D3A", "#FFFFFF"),
 "gold": ("🪙", "Gold, Dollar & Crypto", "#E9C46A", "#0A1C15"),
}
BASE = """
.badge{position:absolute;left:80px;top:64px;display:inline-flex;align-items:center;gap:12px;padding:10px 22px 10px 16px;border-radius:999px;font-weight:800;font-size:25px;letter-spacing:.04em}
.badge i{font-style:normal;font-size:28px}
h1{position:absolute;left:80px;top:140px;width:930px;font-family:Lora;font-weight:700;font-size:72px;line-height:1.06;letter-spacing:-.01em}
.sub{position:absolute;left:80px;width:920px;font-size:32px;line-height:1.36}
.lesson{position:absolute;left:80px;right:80px;font-family:Lora;font-style:italic;font-size:36px;line-height:1.3}
.big{font-family:Anton}
.lab{font-size:26px;font-weight:600}
"""

def post(series, cat, headline, sub, sub_top, body, lesson, lesson_top, source, css=""):
    ic, name, bg, fg = BADGES[cat]
    html = f"""<div class="badge" style="background:{bg};color:{fg}"><i>{ic}</i>{name.upper()}</div>
<h1>{headline}</h1><div class="sub" style="top:{sub_top}px">{sub}</div>
{body}
<div class="lesson" style="top:{lesson_top}px">{lesson}</div>
<div class="foot"><span>{source}</span><span class="handle">{HANDLE}</span></div>"""
    return page(SERIES[series] + BASE + css, html)

def grid(cells, cols, size, gap, radius=6):
    sq = "".join(f"<i style='background:{c};{b}'></i>" for c, b in cells)
    return f"<div style='display:grid;grid-template-columns:repeat({cols},{size}px);gap:{gap}px'>{sq.replace('<i ', f'<i class=g ')}</div><style>.g{{display:block;width:{size}px;height:{size}px;border-radius:{radius}px}}</style>"

P = {}

# 1. Buffett tribute
cells = [("#F2C14E", "")] * 90 + [("#2A3557", "")] * 10
P["01_buffett"] = post("navy", "investor",
    "Most of Buffett's fortune came <span>after he turned 65.</span>",
    "Warren Buffett, 1930–2026. The Oracle of Omaha built most of his wealth in the final decades of his life.", 375,
    f"""<div style="position:absolute;left:80px;top:530px">{grid(cells,10,52,8)}</div>
<div style="position:absolute;left:700px;top:540px;width:300px">
<div class="big" style="font-size:120px;color:#F2C14E;line-height:1">90%+</div>
<div class="lab" style="margin-top:8px">of his net worth came after age 65</div>
<div style="margin-top:44px;font-size:26px;line-height:1.5"><b style="font-family:Anton;font-weight:400;font-size:32px;color:#F2C14E">AGE 11</b><br>buys his first stock</div>
<div style="margin-top:22px;font-size:26px;line-height:1.5"><b style="font-family:Anton;font-weight:400;font-size:32px;color:#F2C14E">1965</b><br>takes control of Berkshire Hathaway</div></div>""",
    "His greatest edge was time.", 1150, "Barron's; Berkshire Hathaway")

# 2. Templeton
cells = [("#F2C14E", "")] * 100 + [("#E5484D", "")] * 4
P["02_templeton"] = post("navy", "investor",
    "In 1939, he bought <span>every stock under $1.</span>",
    "As WWII began, John Templeton borrowed $10,000 and bought 100 shares of each of 104 companies, 34 of them bankrupt.", 375,
    f"""<div style="position:absolute;left:80px;top:540px">{grid(cells,13,48,8)}</div>
<div style="position:absolute;left:80px;top:1000px;display:flex;gap:40px" class="lab">
<span><b style="display:inline-block;width:24px;height:24px;border-radius:5px;background:#F2C14E;vertical-align:-4px;margin-right:10px"></b>Made money: 100</span>
<span><b style="display:inline-block;width:24px;height:24px;border-radius:5px;background:#E5484D;vertical-align:-4px;margin-right:10px"></b>Worthless: 4</span></div>
<div style="position:absolute;left:840px;top:560px;text-align:right;width:160px">
<div class="lab" style="color:#9AA0AE">IN</div><div class="big" style="font-size:72px">$10k</div>
<div class="big" style="font-size:56px;color:#F2C14E">↓</div>
<div class="lab" style="color:#9AA0AE">OUT</div><div class="big" style="font-size:72px;color:#F2C14E">~$40k</div></div>""",
    "Buy when everyone else is selling.", 1090, "Templeton history via Nasdaq, Motley Fool")

# 3. Home price / income
rows = [("1990s", 3.2), ("2019", 4.1), ("2022", 5.6), ("2024", 5.0)]
rr = ""
for y, v in rows:
    full = int(v); part = v - full
    houses = "".join("<span class='yi'></span>" for _ in range(full))
    if part > 0.05:
        houses += f"<span class='yi' style='clip-path:inset(0 {100-part*100:.0f}% 0 0)'></span>"
    rec = " <b style='font-size:24px;color:#B4432E'>RECORD</b>" if y == "2022" else ""
    rr += f"<div class='row'><div class='yr'>{y}</div><div class='bills'>{houses}</div><div class='v'>{v}×{rec}</div></div>"
P["03_home_income"] = post("cream", "thenvsnow",
    "A home now costs <span>5 years of income.</span>",
    "Median US single-family home price divided by median household income. Each bill = one year of pay.", 375,
    f"<div style='position:absolute;left:80px;right:80px;top:540px'>{rr}</div>",
    "Affordability is price and income, not price alone.", 1140, "Harvard Joint Center for Housing Studies",
    """.row{display:grid;grid-template-columns:130px 1fr 190px;align-items:center;padding:34px 0;border-bottom:2px solid #DDD3C2}
.yr{font-family:Anton;font-size:40px}.v{font-family:Anton;font-size:52px;text-align:right;line-height:1}
.bills{display:flex;gap:10px}
.yi{display:block;width:96px;height:60px;border-radius:8px;background:#2F6B4F;position:relative;box-shadow:inset 0 0 0 4px #1F4D3A}
.yi:after{content:'$';position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:30px;color:#CFE3D6}""")

# 4. Santa rally
cells = [("#3FB27F", "")] * 78 + [("#E5484D", "")] * 22
P["04_santa_rally"] = post("navy", "thisweek",
    "Is the Santa Claus rally <span>real?</span>",
    "The last 5 trading days of December plus the first 2 of January. This year: Dec 24 – Jan 5.", 375,
    f"""<div style="position:absolute;left:80px;top:520px">{grid(cells,10,50,8)}</div>
<div style="position:absolute;left:680px;top:520px;width:330px">
<div class="big" style="font-size:110px;color:#3FB27F;line-height:1">78%</div><div class="lab">of years positive since 1950</div>
<div class="big" style="font-size:72px;color:#F2C14E;margin-top:30px;line-height:1">+1.3%</div><div class="lab">average gain vs +0.2% for a typical week</div>
<div class="lab" style="margin-top:30px;color:#FF8A8D">But it failed 3 years running (2024–26)</div></div>""",
    "Seasonal patterns are tendencies, not promises.", 1140, "Stock Trader's Almanac; LPL Research")

# 5. Missing best days
def bags(n_full, frac, fill, stroke, size=96):
    s = "".join(bag(fill, stroke, size) for _ in range(n_full))
    if frac > 0.05:
        s += f"<span style='display:inline-block;clip-path:inset(0 {100-frac*100:.0f}% 0 0)'>{bag(fill, stroke, size)}</span>"
    return s
P["05_best_days"] = post("cream", "mechanics",
    "Missing 10 days <span>cost more than half.</span>",
    "$10,000 in the S&P 500 from 2005 to 2024. Each bag ≈ $10,000.", 375,
    f"""<div style="position:absolute;left:80px;right:80px;top:500px">
<div class="lab" style="font-size:28px;font-weight:800">Stayed invested</div>
<div style="display:flex;align-items:center;gap:4px;margin-top:6px">{bags(7, 0, '#2F6B4F', '#173A2A', 104)}<span class="big" style="font-size:60px;margin-left:16px">$71,750</span></div>
<div class="lab" style="font-size:28px;font-weight:800;margin-top:36px">Missed the 10 best days</div>
<div style="display:flex;align-items:center;gap:4px;margin-top:6px">{bags(3, 0, '#F6D9D2', '#B4432E', 104)}<span class="big" style="font-size:60px;margin-left:16px;color:#B4432E">$32,871</span></div>
<div style="margin-top:60px;font-size:32px;line-height:1.35;background:#14181F;color:#F4EDE1;padding:24px 28px;border-radius:16px">7 of the 10 best days came within two weeks of the 10 worst.</div></div>""",
    "Time in the market beats timing the market.", 1110, "J.P. Morgan Asset Management, Guide to Retirement")

# 6. S&P annual returns
R = [43.81,-8.30,-25.12,-43.84,-8.64,49.98,-1.19,46.74,31.94,-35.34,29.28,-1.10,-10.67,-12.77,19.17,25.06,19.03,35.82,-8.43,5.20,5.70,18.30,30.81,23.68,18.15,-1.21,52.56,32.60,7.44,-10.46,43.72,12.06,0.34,26.64,-8.81,22.61,16.42,12.40,-9.97,23.80,10.81,-8.24,3.56,14.22,18.76,-14.31,-25.90,37.00,23.83,-6.98,6.51,18.52,31.74,-4.70,20.42,22.34,6.15,31.24,18.49,5.81,16.54,31.48,-3.06,30.23,7.49,9.97,1.33,37.20,22.68,33.10,28.34,20.89,-9.03,-11.85,-21.97,28.36,10.74,4.83,15.61,5.48,-36.55,25.94,14.82,2.10,15.89,32.15,13.52,1.38,11.77,21.61,-4.23,31.21,18.02,28.47,-18.04,26.06,24.88,17.78]
bins = [(-50,-30),(-30,-20),(-20,-10),(-10,0),(0,10),(10,20),(20,30),(30,40),(40,60)]
cols = ""
for lo, hi in bins:
    n = sum(1 for x in R if lo <= x < hi)
    cs = ""
    for i in range(n):
        c = "#E5484D" if hi <= 0 else "#F2C14E"
        cs += f"<i style='display:block;width:84px;height:16px;border-radius:3px;background:{c};margin-top:4px'></i>"
    lab = f"{lo}" if lo > -50 else "< −30"
    lab = {(-50,-30):"<−30",(-30,-20):"−30",(-20,-10):"−20",(-10,0):"−10",(0,10):"0",(10,20):"10",(20,30):"20",(30,40):"30",(40,60):"40+"}[(lo,hi)]
    cols += f"<div style='display:flex;flex-direction:column;align-items:center;justify-content:flex-end'><div class='lab' style='margin-bottom:6px'>{n}</div>{cs}<div class='lab' style='margin-top:10px;color:#9AA0AE'>{lab}</div></div>"
avg = sum(R) / len(R); near = sum(1 for x in R if 10 <= x < 14); neg = sum(1 for x in R if x < 0)
P["06_annual_returns"] = post("navy", "history",
    "The 'average' year <span>almost never happens.</span>",
    f"S&P 500 total return every year since 1928. Average: +{avg:.0f}%. Years that landed between +10% and +14%: just {near} of {len(R)}.", 375,
    f"""<div style="position:absolute;left:80px;right:80px;top:560px;height:490px;display:flex;justify-content:space-between;align-items:flex-end">{cols}</div>
<div class="lab" style="position:absolute;left:80px;right:80px;top:1080px;text-align:center;color:#9AA0AE">Annual return, % · one block = one year · {neg} down years</div>""",
    "Expect the average. Live through the extremes.", 1140, "Aswath Damodaran, NYU Stern (1928–2025)")

# 7. Bitcoin genesis
P["07_bitcoin_genesis"] = post("green", "gold",
    "Bitcoin's first block carried <span>a bailout headline.</span>",
    "On Jan 3, 2009, Satoshi Nakamoto embedded a line from that day's front page of The Times in Bitcoin's \"genesis block.\"", 375,
    """<div style="position:absolute;left:110px;right:110px;top:560px;background:#F3EEE2;color:#141414;padding:34px 40px 40px;transform:rotate(-1.5deg);box-shadow:0 30px 60px rgba(0,0,0,.5)">
<div style="display:flex;justify-content:space-between;border-bottom:3px solid #141414;padding-bottom:10px;font-family:Lora;font-size:28px;font-weight:700"><span>THE TIMES</span><span>3 JANUARY 2009</span></div>
<div style="font-family:Lora;font-weight:700;font-size:64px;line-height:1.08;margin-top:22px">Chancellor on brink of second bailout for banks</div>
<div style="margin-top:22px;font-size:26px;color:#444">The UK was weighing a second rescue for its banks as the financial crisis deepened.</div></div>
<div style="position:absolute;right:90px;top:900px;transform:rotate(-6deg);border:5px solid #E9C46A;color:#E9C46A;font-family:Anton;font-size:36px;padding:8px 18px;border-radius:10px;background:#0A1C15">BLOCK #0</div>""",
    "Every asset is born from the fears of its era.", 1080, "Bitcoin genesis block; The Times, Jan 3, 2009")

# 8. 1929 recovery
yrs = "".join(f"<i style='display:block;height:34px;border-radius:5px;background:{'#E5484D' if i<25 else '#F2C14E'}'></i>" for i in range(25))
P["08_1929_recovery"] = post("navy", "history",
    "The Dow took 25 years to recover from 1929. <span>Or did it?</span>", "", 9999,
    f"""<div style="position:absolute;left:80px;right:80px;top:400px;display:flex;gap:40px;align-items:flex-end">
<div><div class="lab" style="color:#9AA0AE">SEP 3, 1929</div><div class="big" style="font-size:96px;line-height:1">381</div></div>
<div class="big" style="font-size:72px;color:#E5484D;line-height:1.2">→</div>
<div><div class="lab" style="color:#9AA0AE">JUL 8, 1932</div><div class="big" style="font-size:96px;line-height:1;color:#E5484D">41</div></div>
<div><div class="big" style="font-size:64px;color:#E5484D;line-height:1.1">−89%</div></div></div>
<div class="lab" style="position:absolute;left:80px;top:600px">Price only: back to 381 in Nov 1954 · one block = one year</div>
<div style="position:absolute;left:80px;right:80px;top:645px;display:grid;grid-template-columns:repeat(25,1fr);gap:6px">{yrs}</div>
<div style="position:absolute;left:80px;right:80px;top:750px;background:#121A33;border-left:6px solid #F2C14E;padding:28px 32px;border-radius:12px">
<div class="big" style="font-size:56px;color:#F2C14E;line-height:1">~4½ YEARS</div>
<div style="font-size:30px;line-height:1.35;margin-top:12px">Counting dividends (near 14% at the 1932 low) and falling prices, a 1929 investor was made whole in less than 4½ years after the 1932 bottom, by Mark Hulbert's math.</div></div>""",
    "Price charts leave out dividends. Your returns don't.", 1150, "Dow Jones data; Mark Hulbert, NYT", "h1{font-size:62px}")

# 9. Asset classes since 1928
assets = [("Small caps", 47450.5, 11.74, "#E9C46A"), ("Stocks (S&P 500)", 9819.9, 9.94, "#E9C46A"), ("Gold", 126.9, 5.12, "#C7D3CC"),
          ("Bonds", 71.5, 4.50, "#C7D3CC"), ("Real estate", 55.6, 4.23, "#C7D3CC"), ("Cash", 23.5, 3.31, "#C7D3CC")]
mx = math.log10(47450.5)
rows = ""
for n, v, c, col in assets:
    w = math.log10(v) / mx * 100
    vv = f"${v:,.0f}"
    rows += f"""<div style="margin-bottom:12px"><div style="display:flex;justify-content:space-between" class="lab"><span>{n}</span><span style="color:#C2CCC6">{c:.1f}%/yr</span></div>
<div style="display:flex;align-items:center;gap:16px;margin-top:6px"><div style="height:34px;width:{w*0.72:.0f}%;background:{col};border-radius:6px"></div><span class="big" style="font-size:44px">{vv}</span></div></div>"""
P["09_asset_classes"] = post("green", "gold",
    "What $1 in 1928 <span>grew into.</span>",
    "By 2024, income reinvested, before inflation. Log scale.", 375,
    f"<div style='position:absolute;left:80px;right:80px;top:450px'>{rows}</div>",
    "Over decades, owning businesses beat owning metal.", 1175, "Damodaran, NYU Stern, via A Wealth of Common Sense")

# 10. LTCM
bars = [("1994", 21, "#3FB27F"), ("1995", 43, "#3FB27F"), ("1996", 41, "#3FB27F"), ("1998", -92, "#E5484D")]
bb = ""
for y, v, c in bars:
    h = abs(v) * 5.2
    lab = f"+{v}%" if v > 0 else "−$4.6B"
    if v > 0:
        bb += f"<div style='display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:300px'><div class='big' style='font-size:44px'>{lab}</div><div style='width:130px;height:{h:.0f}px;background:{c};border-radius:8px 8px 0 0'></div></div>"
    else:
        bb += f"<div style='display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:300px'><div class='big' style='font-size:44px;color:#FF8A8D'>{lab}</div></div>"
P["10_ltcm"] = post("navy", "history",
    "Two Nobel winners. <span>One $4.6B wipeout.</span>",
    "Long-Term Capital Management, run by star traders and two Nobel-winning economists, posted huge early returns using heavy leverage.", 375,
    f"""<div style="position:absolute;left:80px;right:80px;top:560px;display:flex;justify-content:space-between;border-bottom:3px solid #3A4566">{bb}</div>
<div style="position:absolute;left:80px;right:80px;top:870px;display:flex;justify-content:space-between" class="lab"><span>1994</span><span>1995</span><span>1996</span><span style="color:#FF8A8D">1998</span></div>
<div style="position:absolute;left:80px;right:80px;top:940px;font-size:30px;line-height:1.35">In 1998 it lost $4.6B in under four months. On Sept 23, the New York Fed brought 14 banks together for a <b style="color:#F2C14E">$3.6B</b> rescue.</div>""",
    "Leverage turns small mistakes into fatal ones.", 1140, "Federal Reserve History; LTCM annual returns after fees")

# 11. Dow dot-com
months = "".join(f"<i style='display:block;height:30px;border-radius:4px;background:#E5484D'></i>" for _ in range(81))
P["11_dow_dotcom"] = post("navy", "thisweek",
    "Jan 14, 2000: the Dow peaks. <span>Back 81 months later.</span>",
    "The Dow closed at a record 11,722.98, fell 38% by Oct 2002, and didn't beat that close until Oct 3, 2006.", 375,
    f"""<div class="lab" style="position:absolute;left:80px;top:540px;color:#9AA0AE">One block = one month below the peak</div>
<div style="position:absolute;left:80px;right:80px;top:590px;display:grid;grid-template-columns:repeat(15,1fr);gap:7px">{months}</div>
<div style="position:absolute;left:80px;right:80px;top:850px;display:flex;justify-content:space-between;align-items:flex-end">
<div><div class="lab" style="color:#9AA0AE">PEAK</div><div class="big" style="font-size:64px">11,723</div></div>
<div><div class="lab" style="color:#9AA0AE">OCT 2002 LOW</div><div class="big" style="font-size:64px;color:#E5484D">−38%</div></div>
<div style="text-align:right"><div class="lab" style="color:#9AA0AE">RECOVERED</div><div class="big" style="font-size:64px;color:#F2C14E">OCT 2006</div></div></div>""",
    "Even 'safe' blue chips can take years to heal.", 1140, "Dow Jones closing data; Financial Advisor magazine", "h1{font-size:64px}")

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for k, v in P.items():
        if not only or k in only:
            render("m2_" + k, v)
    print("rendered", len(P))
