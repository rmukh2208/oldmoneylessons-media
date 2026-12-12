"""Caption for Population Trends No. 02, every number computed from pt02_data."""
from pt02_data import MALE, FEMALE, VA4_1960, alive_at, e0, age_if_65, died_before_65
r = round
pm90, pf90 = alive_at(MALE, 90), alive_at(FEMALE, 90)
couple = 1 - (1 - pm90) * (1 - pf90)
E0M = r(e0(MALE)); FUND = r(e0(MALE) - 65)
cap = f"""U.S. men's life expectancy at birth is {E0M}. Yet about 1 in 4 men who reach 65 live to 90.

Both figures use 2023 death rates. That {E0M} is an average that counts everyone who dies young: about {r(died_before_65(MALE)*100)} of every 100 baby boys never reach 65. Make it to 65 and the average man lives to about {r(age_if_65(MALE))}, the average woman to about {r(age_if_65(FEMALE))}. Out of every 100 men aged 65, {r(pm90*100)} are still alive at 90 and {r(alive_at(MALE,95)*100)} at 95. For women it's {r(pf90*100)} and {r(alive_at(FEMALE,95)*100)}.

What it means for retirement money: a retirement at 65 planned to age {E0M} covers {FUND} years of spending. The average for a man already 65 is {r(MALE[65][1])} more years, and living to 90 takes 25, more than twice as long as {FUND}. For a man and a woman who are both 65, the chance that at least one of them reaches 90 is about {r(couple*100)}%.

What age do you plan your retirement money around? 👇

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice.
Notes: these are period figures (2023 figures at 65 and older use preliminary data), built from one year's death rates. Death rates at older ages have mostly fallen over time (a 65-year-old man could expect {VA4_1960['male'][1]} more years in 1960 and {MALE[65][1]:.1f} in 2023), and if that continues, real lifespans come out longer. The couple figure assumes each person's odds are independent. Averages for the whole country; health, income and family history move any one person's odds a lot.
Sources: Social Security Administration, Office of the Chief Actuary, 2023 period life table (2026 Trustees Report) and 2026 Trustees Report Table V.A4.

#retirement #lifeexpectancy #retirementplanning #demographics #personalfinance #moneylessons"""
cap = cap.replace(f"{MALE[65][1]:.1f}", f"{MALE[65][1]:.1f}")
open("caption.txt", "w").write(cap)
print(cap)
