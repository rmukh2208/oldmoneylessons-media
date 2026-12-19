"""QC round 1 for PT03: recompute every on-screen and caption number from the raw life-table text and SSA rules,
with a month-by-month simulation (independent of pt03_data's functions). Also checks text for dashes."""
import re, os
from pt03_data import RAW, HERE
lm, lf = {}, {}
for row in RAW.splitlines():
    a, ml, _, fl, _ = row.split(","); lm[int(a)] = int(ml); lf[int(a)] = int(fl)
ex = {int(r.split(",")[0]): (float(r.split(",")[2]), float(r.split(",")[4])) for r in RAW.splitlines()}
full = 2000; dee = full * (1 - 60 * 5 / 900)          # 5/9 of 1% per month for 36 months, 5/12 of 1% for 24 more
dee = full * (1 - 36 * 5 / 900 - 24 * 5 / 1200)
vic = full * (1 + 0.08 * 3)
assert round(dee) == 1400 and round(vic) == 2480
# month-by-month cumulative
cd = cv = 0.0; be = None; tot = {}
for m in range(0, 12 * 40):
    age = 62 + m / 12
    for A in (75, 80, 85, 90):
        if abs(age - A) < 1e-9: tot[A] = (cd, cv)
    cd += dee
    if age >= 70: cv += vic
    if be is None and age >= 70 and cv >= cd: be = 62 + (m + 1) / 12
print("break-even (month of catch-up)", round(be, 3), tot)
assert {A: (round(a / 1000), round(b / 1000)) for A, (a, b) in tot.items()} == {75: (218, 149), 80: (302, 298), 85: (386, 446), 90: (470, 595)}
assert round(dee * 96 / 1000) == 134 and 80.3 < be < 80.5
def surv(l, age):
    a = int(age); f = age - a; return (l[a] * (1 - f) + l[a + 1] * f) / l[62]
for nm, l, want in (("men", lm, 6), ("women", lf, 7)):
    s_be, s80 = surv(l, be), surv(l, 80)
    print(nm, "alive past break-even", round(s_be, 3), "past 80", round(s80, 3))
    assert round(s_be * 10) == want and round(s80 * 10) == want
assert round(62 + ex[62][0]) == 82 and round(62 + ex[62][1]) == 85
# survival-weighted totals, monthly, mid-month survival
def ev(l, monthly, start, r=0.0):
    mr = (1 + r) ** (1 / 12) - 1
    return sum(monthly * surv(l, 62 + (m + 0.5) / 12) / (1 + mr) ** m for m in range((start - 62) * 12, 38 * 12))
for nm, l, want in (("men", lm, 12), ("women", lf, 19)):
    g = ev(l, vic, 70) / ev(l, dee, 62) - 1; print(nm, "EV gain (monthly)", round(g, 4)); assert abs(g * 100 - want) < 1.5
def be_r(r):
    mr = (1 + r) ** (1 / 12) - 1; d = v = 0.0
    for m in range(0, 12 * 40):
        disc = (1 + mr) ** -m; d += dee * disc
        if m >= 96: v += vic * disc
        if m >= 96 and v >= d: return 62 + m / 12
for r, want, ms, ws in ((0.02, 82.7, (0.50, 0.55), (0.60, 0.65)), (0.03, 84.3, (0.40, 0.50), (0.55, 0.60))):
    b = be_r(r); sm, sw = surv(lm, b), surv(lf, b)
    print("r", r, round(b, 2), round(sm, 3), round(sw, 3))
    assert round(b) == round(want) and ms[0] <= sm < ms[1] and ws[0] <= sw < ws[1]
for f in ("caption.txt", "build_pt03.py"):
    s = open(os.path.join(HERE, f), encoding="utf-8").read()
    assert "\u2013" not in s and "\u2014" not in s, f
    assert not re.search(r"\d-\d", s), f
    emo = [c for c in s if ord(c) > 0x2190 and c != "\u231b"]
    assert len(emo) <= 1, (f, emo)
print("QC1 PASS")
