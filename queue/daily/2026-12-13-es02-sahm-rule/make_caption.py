import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import es02_data as E
early = E.HITS[E.HITS.lag < 0].iloc[0]
d, v = E.LATEST
sign = "minus " if v < 0 else ""
cap = f"""The Sahm rule flagged all {E.N_REC} U.S. recessions since 1960. In {E.N_AFTER} of them, the recession had already begun.

The rule, named for economist Claudia Sahm, rings when the 3-month average unemployment rate rises 0.5 points or more above its low of the past 12 months. Using the real-time numbers people saw back then, the alarm came a median of {E.MED:.0f} months after a recession began. Add about a month more, because each month's unemployment rate is published early the following month. It came early once, in {early.signal:%B %Y}, {abs(int(early.lag))} months before the {early.rec_start.year} recession. It also rang twice with no recession: in {E.FALSE_YEARS[0]} and, so far, in {E.FALSE_YEARS[1]}. Latest reading ({d:%B %Y}): {sign}{abs(v):.2f}, well under the 0.50 alarm line, with unemployment at {E.LATEST_U:.1f}%.

Why it matters for your money: in {E.N_MOST_AFTER} of the {E.N_REC} recessions, most of the rise in unemployment came after the alarm, and the jobless rate kept climbing for another {E.RISE_MIN} to {E.RISE_MAX} months. In this record, the Sahm rule described a downturn already under way, while most of the rise in unemployment was still to come. That later stretch is the one an emergency fund exists to cover.

Had you heard of the Sahm rule before this? 👇

Past signals, not a forecast.
⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice.
Notes: real-time Sahm rule, first reading at or above 0.50 after at least 6 months below it. Recession start = first month of each NBER recession. Counting from the NBER peak month instead adds a month to every gap; counting only readings above 0.50 puts all 9 alarms after the start, stretches the 1973 gap to 7 months and drops the 1976 false alarm (that reading was exactly 0.50). The {early.signal:%B %Y} reading touched 0.50, dipped, then crossed again in February 1970. No recession has been dated since 2020. Jobless rise: from the lowest monthly rate in the 12 months before each recession to the highest within 48 months, stopping before the next recession (revised BLS data). Most = under half of that rise had happened by the alarm month.
Sources: FRED (Federal Reserve Bank of St. Louis): real-time Sahm rule indicator, NBER-based recession dates, BLS unemployment rate.

#recession #economy #unemployment #emergencyfund #sahmrule #economichistory #moneylessons"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap + "\n")
print(cap)
