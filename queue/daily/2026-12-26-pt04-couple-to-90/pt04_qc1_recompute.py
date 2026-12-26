"""QC round 1: recompute every number from the raw SSA rows, independent of pt04_data's functions."""
import re
rows = {}
for line in open("pt04_data.py").read().split('RAW = """')[1].split('"""')[0].strip().split("\n"):
    a, m, f = map(int, line.split(",")); rows[a] = (m, f)
m65, f65 = rows[65]
def s(a): return rows[a][0] / m65, rows[a][1] / f65
out = {}
for a in (85, 90, 95):
    pm, pf = s(a); out[a] = (round(100*pm), round(100*pf), round(100*(pm + pf - pm*pf)))
print(out)
assert out == {85: (45, 57, 76), 90: (24, 35, 51), 95: (8, 14, 21)}
med_m = min(a for a in rows if a >= 65 and s(a)[0] <= .5); med_f = min(a for a in rows if a >= 65 and s(a)[1] <= .5)
assert (med_m, med_f) == (84, 87), (med_m, med_f)
pm, pf = s(84); assert round(100*(pm + pf - pm*pf)) == 80
cap = open("caption.txt").read()
for n in ["24%", "35%", "76% at 85", "51% at 90", "21% at 95", "before 84", "before 87", "4 of 5", "1 in 5", "25 years", "30 years"]:
    assert n in cap, n
assert 90 - 65 == 25 and 95 - 65 == 30
print("QC1 pass")
