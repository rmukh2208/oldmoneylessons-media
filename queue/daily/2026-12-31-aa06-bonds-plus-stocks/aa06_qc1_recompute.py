"""QC round 1: independent recompute from the raw xls with xlrd-free pandas, loops instead of numpy products, no aa06_data import."""
import pandas as pd, os
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
x = pd.read_excel(f, sheet_name='Returns by year', header=19)
x = x[pd.to_numeric(x['Year'], errors='coerce').between(1928, 2025)]
yr = [int(v) for v in x['Year']]; assert yr[0] == 1928 and yr[-1] == 2025 and len(yr) == 98
sp = list(x.iloc[:, 1].astype(float)); tb = list(x.iloc[:, 4].astype(float)); bill = list(x.iloc[:, 3].astype(float)); cpi = list(x['Inflation Rate'].astype(float))
def grow(w, i, h, bond):
    g = 1.0
    for k in range(i, i + h): g *= (1 + w * sp[k] + (1 - w) * bond[k]) / (1 + cpi[k])
    return g
def losses(w, h, bond=tb): return sum(grow(w, i, h, bond) < 1 for i in range(98 - h + 1))
chk = {}
chk['burt10'] = losses(0, 10); chk['opal10'] = losses(.2, 10); chk['burt30'] = losses(0, 30); chk['opal30'] = losses(.2, 30)
i51 = yr.index(1951); chk['burt51'] = round(10000 * grow(0, i51, 30, tb)); chk['opal51'] = round(10000 * grow(.2, i51, 30, tb))
b30 = [grow(0, i, 30, tb) for i in range(69)]; chk['burt_worst_start'] = yr[b30.index(min(b30))]
o30 = [grow(.2, i, 30, tb) for i in range(69)]; chk['opal_worst'] = (yr[o30.index(min(o30))], round(10000 * min(o30)))
one = lambda w: [((1 + w * sp[k] + (1 - w) * tb[k]) / (1 + cpi[k]) - 1, yr[k]) for k in range(98)]
chk['worst_yr'] = {w: (round(min(one(w))[0] * 100, 1), min(one(w))[1]) for w in (0, .2, .5, .6, 1)}
chk['sweep10'] = {w: losses(w, 10) for w in (0, .2, .6, 1)}
chk['tbill'] = (losses(0, 10, bill), losses(.2, 10, bill), losses(0, 30, bill), losses(.2, 30, bill))
nom = lambda w, i, h: __import__('math').prod(1 + w * sp[k] + (1 - w) * tb[k] for k in range(i, i + h))
chk['nominal_bond_10_losses'] = sum(nom(0, i, 10) < 1 for i in range(89))
o_only = sum(grow(.2, i, 10, tb) < 1 <= grow(0, i, 10, tb) for i in range(89)); chk['opal_only'] = o_only
print(chk)
assert chk['burt10'] == 33 and chk['opal10'] == 17 and chk['burt30'] == 23 and chk['opal30'] == 0
assert chk['burt51'] in range(6450, 6550) and chk['opal51'] in range(11250, 11350) and chk['burt_worst_start'] == 1951
assert chk['opal_worst'][0] == 1952 and round(chk['opal_worst'][1] / 100) == 111
assert chk['worst_yr'][0] == (-22.8, 2022) and chk['worst_yr'][.2][1] == 2022 and round(chk['worst_yr'][.2][0]) == -23
assert chk['worst_yr'][.6] == (-24.1, 1974) and chk['worst_yr'][1] == (-38.1, 1931)
assert chk['sweep10'] == {0: 33, .2: 17, .6: 10, 1: 11} and chk['tbill'] == (43, 22, 24, 0) and chk['nominal_bond_10_losses'] == 0 and o_only == 0
print('QC1 PASS')
