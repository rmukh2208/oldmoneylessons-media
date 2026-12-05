exec(open('research_posts.py').read().split('# ================= LV04')[0])
callout = lambda t, top=1080: f"<div style='position:absolute;left:72px;right:72px;top:{top}px;font-size:30px;line-height:1.35;border-left:6px solid {GOLD};padding-left:24px'>{t}</div>"
# ===== SW07 mortgage lock-in (FHFA NMDB Q2 2026 via Realtor.com) =====
theme('plum')
labs = ["Below 3%", "3–4%", "4–5%", "5–6%", "6% +"]; vals = [19.2, 29.9, 16.5, 12.0, 22.5]
f = fig(1000, 600); ax = f.add_axes([0.06, 0.12, 0.92, 0.84]); style(ax, ygrid=False)
ax.bar(range(5), vals, color=[GOLD, GOLD, "#7C6BB0", "#7C6BB0", RED], width=0.66, zorder=3)
for i, v in enumerate(vals): ax.text(i, v + 0.8, f"{v:.1f}%", ha="center", va="bottom", fontsize=34, fontweight="bold", color=INK)
ax.set_xticks(range(5)); ax.set_xticklabels(labs, fontsize=28, fontweight="bold", color=INK); ax.set_yticks([]); ax.set_ylim(0, 42)
ax.annotate("", (-0.35, 36), (1.35, 36), arrowprops=dict(arrowstyle="-", color=GOLD, lw=3))
ax.text(0.5, 37, "49% of all mortgages", ha="center", va="bottom", fontsize=28, fontweight="bold", color=GOLD)
c = save(f, "SW07")
render("SW07_lock_in", page(SW, "04", "Half of America's mortgages charge less than 4%.",
    "Outstanding first-lien mortgages by interest rate, Q2 2026. The average rate on existing loans: 4.4%.", 0,
    c, 380, 1000, "FHFA National Mortgage Database, via Realtor.com analysis",
    callout("This is the <b>lock-in effect</b>: moving means trading a 3% loan for a 6% one, so owners stay put and fewer homes come up for sale. It's mostly an American problem: 30-year fixed rates are the norm here, while in Canada and the U.K. rates reset every few years.", 1000)))
# ===== LV07 middle class share of stocks =====
theme('navy')
mid = {1989:17.4,1990:19.8,1991:18.6,1992:18.3,1993:16.7,1994:16.5,1995:15.2,1996:16.3,1997:16.4,1998:16.5,1999:16.8,2000:18.7,2001:19.9,2002:20.8,2003:18.2,2004:16.8,2005:15.7,2006:14.2,2007:13.6,2008:15.4,2009:13.9,2010:13.4,2011:14.2,2012:14.3,2013:13.7,2014:13.0,2015:12.7,2016:12.3,2017:11.6,2018:11.4,2019:11.1,2020:11.5,2021:11.6,2022:12.4,2023:12.1,2024:11.8,2025:11.6,2026:11.4}
xs, ys = list(mid), list(mid.values())
f = fig(1000, 600); ax = f.add_axes([0.08, 0.12, 0.74, 0.84]); style(ax)
ax.fill_between(xs, ys, 0, color="#8FB8FF", alpha=.13); gline(ax, xs, ys, "#8FB8FF", 7)
for y in (1989, 2026): ax.scatter([y], [mid[y]], s=220, color=INK, zorder=6, edgecolor=DARK, lw=3)
ax.text(1990, 21.6, "1989\n17.4%", fontsize=26, fontweight="bold", color=INK, va="bottom")
ax.text(2027, 11.4, "2026\n11.4%", fontsize=26, fontweight="bold", color=INK, va="center", clip_on=False)
ax.set_xlim(1988, 2026.5); ax.set_ylim(0, 26); ax.set_yticks([0, 5, 10, 15, 20, 25]); ax.set_yticklabels([f"{v}%" for v in (0, 5, 10, 15, 20, 25)])
ax.set_xticks([1990, 2000, 2010, 2020])
c = save(f, "LV07")
render("LV07_middle_stocks", page(LV, "07", "The middle class's slice of the stock market shrank by a third.",
    "Share of all U.S. stocks and stock funds owned by the middle class: households richer than half of America, but outside the top 10%.", 0,
    c, 400, 1000, "Federal Reserve Distributional Financial Accounts (FRED)",
    callout(f"In mid-2026 the richest 10% owned about <b>88%</b> of stocks; the bottom half owned <b style='color:{RED}'>0.6%</b>. When markets rise, the gains go to whoever owns the shares. Owning even a little puts you on that side.", 1060)))
print("done")
