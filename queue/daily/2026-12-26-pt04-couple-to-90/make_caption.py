"""Caption for Population Trends No. 04 (every number from pt04_data)."""
import os, re
import pt04_data as D
r = lambda v: f"{v:.0f}%"
assert D.pm(83) > 0.5 > D.pm(84) and D.pf(86) > 0.5 > D.pf(87)
e84 = 100 * D.either(D.MED_MAN)
assert 79 < e84 < 81   # 'about 4 in 5'
assert 20 < D.EITHER[95] < 22.5   # 'about 1 in 5'
cap = f"""Len and Iris (a made-up couple) are both 65. Under 2023 U.S. death rates, there's about a 1 in 2 chance that at least one of them reaches 90.

On their own, Len has a {r(D.MAN[90])} chance of reaching 90 and Iris {r(D.WOMAN[90])}. But a couple's savings may need to cover whoever lives longer. The chance that at least one of them is still alive: {r(D.EITHER[85])} at 85, {r(D.EITHER[90])} at 90, {r(D.EITHER[95])} at 95.

Why it matters: about half of men who reach 65 die before {D.MED_MAN}, and about half of women before {D.MED_WOMAN}. A plan that runs out at {D.MED_MAN} would still leave at least one partner alive in about 4 of 5 couples like Len and Iris. Money that lasts to 90 covers 25 years from 65, and in about 1 in 5 couples at least one partner reaches 95, which is 30 years. The same math runs through pensions and Social Security: every extra year of survival is another year of checks to fund.

How we counted: SSA Office of the Chief Actuary period life table for 2023 (used in the 2026 Trustees Report), for people who have already reached 65. It holds 2023 death rates fixed, so it doesn't build in future gains. We treated the two lives as independent. Spouses' lifespans tend to move together, which pulls the "at least one" odds down a bit, while married people and higher earners tend to outlive the population average, which pushes them up. Same-age couple, one man and one woman.

Which number surprised you most: 85, 90 or 95? Save this.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice.

#retirementplanning #lifeexpectancy #personalfinance #demographics #retirement #longevity"""
assert "\u2013" not in cap and "\u2014" not in cap and not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "caption.txt"), "w").write(cap + "\n")
print(len(cap)); print(cap)
