"""Population Trends No. 03 data (Dec 19 idea lab): Social Security at 62 vs 70 against the life table.
Source 1: SSA Office of the Chief Actuary, Actuarial Life Table (2023 period life table, used in the 2026 Trustees Report),
  https://www.ssa.gov/oact/STATS/table4c6.html, retrieved Dec 19, 2026 (ages 60 to 100, number of lives of 100,000 born,
  period life expectancy). Ages 65, 70, ..., 100 match the copy saved on Dec 12 in pt02_data.py.
Source 2: SSA Benefits Planner, born 1960 or later: full retirement age 67, benefit at 62 = 70.0% of the full benefit,
  https://www.ssa.gov/benefits/retirement/planner/1960.html, retrieved Dec 19, 2026.
Source 3: SSA Office of the Chief Actuary, Early or Late Retirement: delayed retirement credit 8.0% a year for people born
  1943 and later, https://www.ssa.gov/oact/quickcalc/early_late.html, retrieved Dec 19, 2026. 70 = 67 + 3 years x 8% = 124%.
Example full benefit at 67: $2,000 a month (round illustration, today's dollars). Cost-of-living raises apply to both claimers
the same way, so all totals are in today's dollars."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# exact age: (male lives, male e_x, female lives, female e_x)
RAW = """60,84544,21.79,91080,24.73
61,83585,21.04,90450,23.90
62,82563,20.29,89767,23.08
63,81473,19.56,89029,22.27
64,80314,18.83,88238,21.46
65,79084,18.12,87399,20.66
66,77783,17.41,86508,19.87
67,76416,16.71,85567,19.08
68,74984,16.02,84569,18.30
69,73486,15.34,83509,17.53
70,71916,14.66,82374,16.76
71,70269,14.00,81158,16.01
72,68539,13.34,79847,15.26
73,66722,12.69,78433,14.53
74,64811,12.05,76904,13.81
75,62797,11.42,75248,13.10
76,60675,10.80,73454,12.41
77,58429,10.19,71510,11.73
78,56024,9.61,69387,11.08
79,53477,9.04,67087,10.44
80,50785,8.50,64606,9.82
81,47960,7.97,61946,9.22
82,44998,7.46,59099,8.64
83,41922,6.97,56068,8.08
84,38760,6.50,52857,7.54
85,35529,6.04,49469,7.02
86,32236,5.61,45919,6.53
87,28901,5.20,42223,6.05
88,25563,4.81,38399,5.61
89,22265,4.45,34475,5.19
90,19063,4.11,30504,4.80
91,16023,3.80,26564,4.44
92,13194,3.50,22732,4.10
93,10617,3.23,19087,3.79
94,8320,2.99,15697,3.50
95,6333,2.77,12612,3.23
96,4672,2.58,9877,2.99
97,3335,2.41,7519,2.77
98,2298,2.27,5554,2.57
99,1534,2.15,3977,2.39
100,999,2.04,2758,2.23"""
M, F = {}, {}
for row in RAW.split("\n"):
    a, ml, me, fl, fe = row.split(",")
    M[int(a)] = (int(ml), float(me)); F[int(a)] = (int(fl), float(fe))

FULL = 2000.0                  # example full benefit at 67, $ a month
PCT62, DRC, FRA = 0.70, 0.08, 67
PCT70 = 1 + DRC * (70 - FRA)   # 1.24
DEE = FULL * PCT62             # claims at 62
VIC = FULL * PCT70             # claims at 70

def total(monthly, start, age):
    """Checks collected from `start` until death at `age` (years), $."""
    return monthly * 12 * max(age - start, 0)

# break-even: DEE*(a-62) = VIC*(a-70)
BE = (VIC * 70 - DEE * 62) / (VIC - DEE)
BE_MONTHS = (BE - 62) * 12       # months after 62

def lives(tab, age):
    """Lives at a fractional age, linear between whole ages."""
    a0 = int(age); f = age - a0
    return tab[a0][0] * (1 - f) + tab[a0 + 1][0] * f if f else tab[a0][0]

def alive(tab, age, frm=62):
    return lives(tab, age) / tab[frm][0]

AGES = [75, 80, 85, 90]
T_DEE = [total(DEE, 62, a) for a in AGES]
T_VIC = [total(VIC, 70, a) for a in AGES]

def expected_total(tab, monthly, start, r=0.0, frm=62, top=100):
    """Survival-weighted total of monthly checks (survival read at mid-month, alive from `frm`),
    discounted at real rate r back to age `frm`. Life table ends at 100; ages past 100 are ignored (tiny).
    (Dec 19 QC1: a yearly start-of-year version overstated the gain: 12%/19% vs 11%/18% monthly.)"""
    mr = (1 + r) ** (1 / 12) - 1; s = 0.0
    for m in range((start - frm) * 12, (top - frm) * 12):
        if frm + (m + 0.5) / 12 >= top: break
        s += monthly * alive(tab, frm + (m + 0.5) / 12, frm) / (1 + mr) ** m
    return s

def be_discounted(r, step=1 / 12):
    """Age at which Vic's discounted cumulative checks first match Dee's (monthly payments, real rate r)."""
    m = (1 + r) ** (1 / 12) - 1; d = v = 0.0; k = 0
    while True:
        age = 62 + k / 12; disc = 1 / (1 + m) ** k
        d += DEE * disc
        if age >= 70: v += VIC * disc
        if age >= 70 and v >= d: return age
        k += 1

if __name__ == "__main__":
    assert abs(PCT70 - 1.24) < 1e-12
    for a in (65, 70, 75, 80, 85, 90, 95, 100):   # matches Dec 12 copy
        assert {65: 79084, 70: 71916, 75: 62797, 80: 50785, 85: 35529, 90: 19063, 95: 6333, 100: 999}[a] == M[a][0]
    print("Dee", DEE, "Vic", VIC, "break-even", round(BE, 3), "months after 62", round(BE_MONTHS, 2))
    print("totals Dee", T_DEE, "Vic", T_VIC)
    for nm, t in (("men", M), ("women", F)):
        print(nm, "alive past BE", round(alive(t, BE) * 100, 1), {a: round(alive(t, a) * 100, 1) for a in AGES},
              "avg age at death if 62", round(62 + t[62][1], 2))
        for r in (0.0, 0.02, 0.03):
            ed, ev = expected_total(t, DEE, 62, r), expected_total(t, VIC, 70, r)
            print("   r", r, "expected Dee", round(ed), "Vic", round(ev), "Vic/Dee", round(ev / ed, 3))
    for r in (0.0, 0.01, 0.02, 0.03):
        b = be_discounted(r); print("BE at r", r, round(b, 2), "men alive", round(alive(M, b) * 100, 1), "women", round(alive(F, b) * 100, 1))
