# ---------- A. Underwater chart ----------
idx = [1.0]
for r in R: idx.append(idx[-1] * (1 + r / 100))
peak, dd = idx[0], []
for v in idx[1:]:
    peak = max(peak, v); dd.append((v / peak - 1) * 100)
f = fig(1000, 800); ax = f.add_axes([0.09, 0.04, 0.89, 0.88]); style(ax)
ax.fill_between(YEARS, dd, 0, step="mid", color=RED, alpha=.88, linewidth=0)
ax.axhline(0, color=INK, linewidth=3)
ax.set_ylim(-72, 6); ax.set_xlim(1926, 2027)
ax.set_yticks([0, -20, -40, -60]); ax.set_yticklabels(["0%", "−20%", "−40%", "−60%"])
ax.set_xticks([1930, 1950, 1970, 1990, 2010]); ax.spines["bottom"].set_visible(False)
ax.tick_params(axis="x", labeltop=True, labelbottom=False)
def ann(x, y, t, dx=0, dy=0, ha="left"):
    ax.annotate(t, (x, y), (x + dx, y + dy), fontsize=24, fontweight="semibold", color=INK, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
ann(1932, dd[4], f"1932: {dd[4]:.0f}%\nback above the 1928 high\nin 1936, with dividends", 10, 2)
ann(2002, dd[2002-1928], f"Dot-com: {dd[2002-1928]:.0f}%\n7 years to a new high", -6, -20, "right")
ann(2008, dd[2008-1928], f"2008: {dd[2008-1928]:.0f}%", 4, -20)
ann(2022, dd[2022-1928], f"2022: {dd[2022-1928]:.0f}%", 4, -8, "right")
ca = save(f, "A")
under = sum(1 for d in dd if d < 0)
render("A_underwater", page("The Long Way Back", "07",
    "After 1929: back to even in 8 years. Back for good in 16.",
    f"S&P 500 with dividends reinvested: how far stocks sat below their last high at each year-end, 1928–2025. Recovered in 1936, fell 35% in 1937, above the 1928 high for good from 1944.", 268,
    ca, 430, 1000, "Aswath Damodaran, NYU Stern; annual data"))

# ---------- B. Every year since 1928 ----------
f = fig(1000, 760); ax = f.add_axes([0.02, 0.1, 0.96, 0.88])
ax.set_facecolor("none"); [s.set_visible(False) for s in ax.spines.values()]
bins = {}
for y, r in zip(YEARS, R):
    b = math.floor(r / 10) * 10; b = max(min(b, 50), -50)
    bins.setdefault(b, []).append((r, y))
ax.axvspan(10 - 0.5, 14 / 10 * 10 + 0.5 - 0, color=GOLD, alpha=0)
for b, items in bins.items():
    for i, (r, y) in enumerate(sorted(items)):
        c = RED if r < 0 else (GOLD if 10 <= r < 14 else INK)
        ax.add_patch(plt.Rectangle((b + 0.6, i * 1.0 + 0.08), 8.8, 0.84, color=c, linewidth=0))
        ax.text(b + 5, i + 0.5, f"’{str(y)[2:]}", ha="center", va="center", fontsize=19, fontweight="semibold", color="white" if c != GOLD else INK)
ax.set_xlim(-50, 60); ax.set_ylim(-1.6, 22)
for x in range(-40, 60, 10):
    ax.text(x, -0.9, f"{x:+d}%" if x else "0%", ha="center", va="center", fontsize=24, color=MUTED)
ax.plot([0, 0], [-0.2, 21.5], color=INK, lw=2)
ax.set_xticks([]); ax.set_yticks([])
cb = save(f, "B")
near = sum(1 for r in R if 10 <= r < 14); avg = sum(R) / len(R)
render("B_every_year", page("Sounds Wrong. It's True.", "03",
    f"Stocks averaged +{avg:.0f}% a year. Only {near} of 98 years came close.",
    "Every calendar year of S&P 500 total returns since 1928, grouped by return. That's the average year; compounded, it's about 10% a year. <b style='color:#C08A1E'>Gold</b>: years between +10% and +14%. <b style='color:#B23A2E'>Red</b>: losing years.", 268,
    cb, 430, 1000, "Aswath Damodaran, NYU Stern"))

# ---------- C. Range of outcomes by holding period ----------
def rolling(n):
    out = []
    for i in range(len(R) - n + 1):
        g = 1
        for x in R[i:i + n]: g *= 1 + x / 100
        out.append((g ** (1 / n) - 1) * 100)
    return out
H = [1, 5, 10, 15, 20, 30]
f = fig(1000, 720); ax = f.add_axes([0.1, 0.1, 0.88, 0.86]); style(ax)
for i, n in enumerate(H):
    v = rolling(n); lo, hi, md = min(v), max(v), st.median(v)
    ax.bar(i, hi - lo, bottom=lo, width=0.56, color=INK, zorder=2)
    if lo < 0:
        ax.bar(i, -lo, bottom=lo, width=0.56, color=RED, zorder=3)
    ax.plot([i - 0.32, i + 0.32], [md, md], color=GOLD, lw=5, zorder=4)
    ax.text(i, hi + 2.5, f"{hi:+.0f}%", ha="center", fontsize=24, fontweight="bold")
    ax.text(i, lo - 3.5, (f"{lo:+.1f}%" if abs(lo) < 1 else f"{lo:+.0f}%"), ha="center", va="top", fontsize=24, fontweight="bold", color=RED if lo < 0 else GREEN)
ax.axhline(0, color=INK, lw=2)
ax.set_xticks(range(len(H))); ax.set_xticklabels([f"{n} yr" if n == 1 else f"{n} yrs" for n in H], fontsize=26, fontweight="semibold", color=INK)
ax.set_yticks([-40, -20, 0, 20, 40]); ax.set_yticklabels(["−40%", "−20%", "0%", "+20%", "+40%"])
ax.set_ylim(-56, 64); ax.spines["bottom"].set_visible(False)
cc = save(f, "C")
v1 = rolling(1); v20 = rolling(20)
render("C_holding_period", page("Sounds Wrong. It's True.", "04",
    "Hold stocks 1 year: anything can happen. Hold 20: no loss, ever.",
    "S&P 500 with dividends, 1928–2025: the best and worst average yearly return over every stretch of 1, 5, 10, 15, 20 and 30 years. <b style='color:#C08A1E'>Gold line</b>: the median.", 268,
    cc, 450, 1000, "Aswath Damodaran, NYU Stern; returns before inflation"))

# ---------- D. Mortgage rates vs 50-yr average ----------
MR = {1972:7.38,1973:8.04,1974:9.19,1975:9.05,1976:8.87,1977:8.85,1978:9.64,1979:11.20,1980:13.74,1981:16.64,1982:16.06,1983:13.24,1984:13.88,1985:12.43,1986:10.39,1987:10.40,1988:10.38,1989:10.25,1990:9.97,1991:9.09,1992:8.27,1993:7.17,1994:8.28,1995:7.86,1996:7.76,1997:7.57,1998:6.91,1999:7.46,2000:8.08,2001:7.01,2002:6.57,2003:5.89,2004:5.88,2005:5.93,2006:6.47,2007:6.40,2008:6.23,2009:5.38,2010:4.86,2011:4.65,2012:3.88,2013:4.16,2014:4.31,2015:3.99,2016:3.79,2017:4.14,2018:4.70,2019:4.13,2020:3.38,2021:3.15,2022:5.53,2023:7.00,2024:6.90,2025:6.66}
avg = sum(MR.values()) / len(MR)
f = fig(1000, 740); ax = f.add_axes([0.08, 0.09, 0.9, 0.87]); style(ax)
xs, ys = list(MR), list(MR.values())
ax.fill_between(xs, ys, avg, where=[y >= avg for y in ys], color=RED, alpha=.18, interpolate=True, lw=0)
ax.fill_between(xs, ys, avg, where=[y < avg for y in ys], color=GREEN, alpha=.18, interpolate=True, lw=0)
ax.plot(xs, ys, color=INK, lw=4)
ax.axhline(avg, color=GOLD, lw=4, ls=(0, (7, 5)))
ax.text(1999, 15.6, f"Dashed line: {len(MR)}-year\naverage, {avg:.1f}%", fontsize=24, fontweight="bold", color=GOLD, va="center")
ax.scatter([2025], [6.66], s=200, color=RED, zorder=5)
ax.annotate("2025: 6.66%\nstill below average", (2025, 6.66), (2011, 11.4), fontsize=24, fontweight="bold", ha="left",
            arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
ax.annotate("1981: 16.6%", (1981, 16.64), (1985, 16.3), fontsize=24, fontweight="bold", va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
ax.annotate("2021: 3.15%,\nthe outlier", (2021, 3.15), (2008, 1.6), fontsize=24, fontweight="bold", va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
ax.set_ylim(0, 18); ax.set_xlim(1971, 2027)
ax.set_yticks([0, 5, 10, 15]); ax.set_yticklabels(["0%", "5%", "10%", "15%"])
ax.set_xticks([1975, 1985, 1995, 2005, 2015, 2025])
cd = save(f, "D")
render("D_mortgage_avg", page("History Rhymes", "01",
    "Today's 'high' mortgage rates are below the long-run average.",
    "Average 30-year fixed rate by year since 1972. It's the cheap money of 2012–2021 that was unusual.", 268,
    cd, 420, 1000, "Freddie Mac; Bankrate annual averages"))
print("avg mortgage", round(avg, 2), "under", under, "near", near, "1yr", round(min(v1),1), round(max(v1),1), "20yr min", round(min(v20),1))
