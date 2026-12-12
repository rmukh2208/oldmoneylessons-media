"""Population Trends No. 02 data (Dec 12 idea lab).
Source 1: SSA Office of the Chief Actuary, Actuarial Life Table (2023 period life table, used in the 2026 Trustees Report),
  https://www.ssa.gov/oact/STATS/table4c6.html, retrieved Dec 12, 2026. Columns kept: number of lives (of 100,000 born)
  and period life expectancy, by exact age.
Source 2 (cross-check): 2026 OASDI Trustees Report Table V.A4, Period Life Expectancy, 2023 row:
  at birth 75.8 (male), 81.1 (female); at 65: 18.1, 20.7. https://www.ssa.gov/oact/tr/2026/lr5a4.html
Also from V.A4, 1960 row: at birth 66.7 / 73.2, at 65: 12.9 / 15.9 (caption context only)."""
# exact age: (lives out of 100,000, life expectancy in years)
MALE = {0: (100000, 75.79), 65: (79084, 18.12), 70: (71916, 14.66), 75: (62797, 11.42), 80: (50785, 8.50),
        85: (35529, 6.04), 90: (19063, 4.11), 95: (6333, 2.77), 100: (999, 2.04)}
FEMALE = {0: (100000, 81.06), 65: (87399, 20.66), 70: (82374, 16.76), 75: (75248, 13.10), 80: (64606, 9.82),
          85: (49469, 7.02), 90: (30504, 4.80), 95: (12612, 3.23), 100: (2758, 2.23)}
VA4_2023 = {"male": (75.8, 18.1), "female": (81.1, 20.7)}
VA4_1960 = {"male": (66.7, 12.9), "female": (73.2, 15.9)}

def alive_at(tab, age, frm=65):
    """Share of people alive at `frm` who are still alive at `age` (2023 death rates)."""
    return tab[age][0] / tab[frm][0]

def e0(tab): return tab[0][1]
def age_if_65(tab): return 65 + tab[65][1]
def died_before_65(tab): return 1 - tab[65][0] / tab[0][0]

if __name__ == "__main__":
    for nm, t, k in (("men", MALE, "male"), ("women", FEMALE, "female")):
        # cross-check vs Trustees Report V.A4
        assert round(e0(t), 1) == VA4_2023[k][0] and round(t[65][1], 1) == VA4_2023[k][1], nm
        print(nm, "e0", e0(t), "age if 65", round(age_if_65(t), 2), "died<65", round(died_before_65(t) * 100, 1),
              {a: round(alive_at(t, a) * 100, 1) for a in (70, 75, 80, 85, 90, 95, 100)})
