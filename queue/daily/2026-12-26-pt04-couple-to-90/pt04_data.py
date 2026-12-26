"""Population Trends No. 04 data (Dec 26 idea lab): one 65-year-old vs a 65-year-old couple. How often is at least one of
the two still alive at 85, 90, 95?
Source: SSA Office of the Chief Actuary, Actuarial Life Table, "Period Life Table, 2023, as used in the 2026 Trustees Report",
  https://www.ssa.gov/oact/STATS/table4c6.html, retrieved Dec 26, 2026 via WebFetch (number of lives of 100,000 born, ages 60 to 105).
  Same values as the Dec 12 and Dec 19 copies (pt02_data.py, pt03_data.py).
Assumptions: period table (2023 death rates held fixed; no future improvement); the two spouses' deaths are treated as
independent (real spouses' lifespans are positively correlated, which lowers the 'at least one' odds); population averages
(married people and higher earners tend to live longer than average)."""
RAW = """60,84544,91080
61,83585,90450
62,82563,89767
63,81473,89029
64,80314,88238
65,79084,87399
66,77783,86508
67,76416,85567
68,74984,84569
69,73486,83509
70,71916,82374
71,70269,81158
72,68539,79847
73,66722,78433
74,64811,76904
75,62797,75248
76,60675,73454
77,58429,71510
78,56024,69387
79,53477,67087
80,50785,64606
81,47960,61946
82,44998,59099
83,41922,56068
84,38760,52857
85,35529,49469
86,32236,45919
87,28901,42223
88,25563,38399
89,22265,34475
90,19063,30504
91,16023,26564
92,13194,22732
93,10617,19087
94,8320,15697
95,6333,12612
96,4672,9877
97,3335,7519
98,2298,5554
99,1534,3977
100,999,2758
101,633,1849
102,389,1196
103,232,745
104,133,446
105,74,256"""
M, F = {}, {}
for r in RAW.split("\n"):
    a, m, f = r.split(","); M[int(a)] = int(m); F[int(a)] = int(f)
A0 = 65
def pm(x): return M[x] / M[A0]          # man alive at x, given alive at 65
def pf(x): return F[x] / F[A0]
def either(x): return 1 - (1 - pm(x)) * (1 - pf(x))
def both(x): return pm(x) * pf(x)
def median_age(p):                      # first exact age where the chance of being alive drops to 50% or less
    return next(a for a in range(A0, 106) if p(a) <= 0.5)
AGES = (85, 90, 95)
MAN = {a: 100 * pm(a) for a in AGES}
WOMAN = {a: 100 * pf(a) for a in AGES}
EITHER = {a: 100 * either(a) for a in AGES}
BOTH = {a: 100 * both(a) for a in AGES}
MED_MAN = median_age(pm); MED_WOMAN = median_age(pf); MED_EITHER = median_age(either)
if __name__ == "__main__":
    for a in range(80, 101):
        print(a, f"man {100*pm(a):5.1f} woman {100*pf(a):5.1f} either {100*either(a):5.1f} both {100*both(a):5.1f}")
    print("median ages: man", MED_MAN, "woman", MED_WOMAN, "either", MED_EITHER)
