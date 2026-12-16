"""QC round 1: independent recompute of every TF07 number with pandas from the raw files (does not import tf07_data)."""
import pandas as pd, numpy as np, io, os, re
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
def section(fn, title):
    lines = open(os.path.join(H, fn)).read().splitlines()
    i = next(n for n, l in enumerate(lines) if title in l)
    if lines[i].startswith(","): i -= 1   # title is the header row itself
    j = i + 2
    while j < len(lines) and re.match(r"^\s*\d{6}\s*,", lines[j]): j += 1
    df = pd.read_csv(io.StringIO("\n".join(lines[i + 1:j])), index_col=0); df.columns = [c.strip() for c in df.columns]; df.index = df.index.astype(str).str.strip()
    return df
tr = section("30_Industry_Portfolios.csv", "Average Value Weighted Returns -- Monthly")
pr = section("30_Industry_Portfolios_Wout_Div.csv", "Average Value Weighted Returns -- Monthly")
nf = section("30_Industry_Portfolios.csv", "Number of Firms in Portfolios"); sz = section("30_Industry_Portfolios.csv", "Average Firm Size")
assert (tr > -99).all().all() and len(tr) == 1204 and tr.index[0] == "192607" and tr.index[-1] == "202610"
cpi = pd.read_csv(os.path.join(H, "CPIAUCNS.csv"), index_col=0)["CPIAUCNS"]
infl = cpi["2026-10-01"] / cpi["1926-06-01"]
gr = (1 + tr / 100).prod(); gp = (1 + pr / 100).prod()
real = gr / infl; realp = gp / infl; annr = real ** (12 / len(tr)) - 1
cap = nf * sz; share = cap.div(cap.sum(axis=1), axis=0) * 100
ff = section("F-F_Research_Data_Factors.csv", "Mkt-RF")
ff = ff.loc[tr.index]; mkt = ((1 + (ff["Mkt-RF"] + ff["RF"]) / 100).prod() / infl) ** (12 / len(tr)) - 1
shr = share.loc["202610"] < share.loc["192607"]
checks = {
    "1926 slice tobacco 3.6": round(share.loc["192607", "Smoke"], 1) == 3.6,
    "2026 slice tobacco 0.5": round(share.loc["202610", "Smoke"], 1) == 0.5,
    "1926 slice tech 1.5": round(share.loc["192607", "BusEq"], 1) == 1.5,
    "2026 slice tech 26.8": round(share.loc["202610", "BusEq"], 1) == 26.8,
    "real ann 9.5 both": round(annr["Smoke"] * 100, 1) == 9.5 and round(annr["BusEq"] * 100, 1) == 9.5,
    "$8,907 / $8,844": (round(real["Smoke"]), round(real["BusEq"])) == (8907, 8844),
    "price only $56 / $886": (round(realp["Smoke"]), round(realp["BusEq"])) == (56, 886),
    "market 7.1": round(mkt * 100, 1) == 7.1,
    "18 shrank, 6 beat": (shr.sum(), (annr[shr] > mkt).sum()) == (18, 6),
    "12 grew, 5 trailed": ((~shr).sum(), (annr[~shr] <= mkt).sum()) == (12, 5),
    "Servs 8.0": round(annr["Servs"] * 100, 1) == 8.0,
}
cs = (1 + tr[["Smoke", "BusEq"]] / 100).cumprod(); ye = cs[cs.index.str.endswith("12")]; lead = ye["Smoke"] > ye["BusEq"]
checks["37 of 100 year-ends"] = (len(ye), int(lead.sum())) == (100, 37)
checks["9 swaps"] = int((lead != lead.shift()).iloc[1:].sum()) == 9
checks["tobacco ahead now"] = gr["Smoke"] > gr["BusEq"]
r = cs["BusEq"] / cs["Smoke"]
checks["Sep 2026 tech ~21% ahead"] = round((r["202609"] - 1) * 100) == 21
checks["2016 tobacco >4x ahead"] = (1 / r).idxmax().startswith("2016") and 4 < (1 / r).max() < 5
checks["top two of 30"] = list(annr.sort_values(ascending=False).index[:2]) == ["Smoke", "BusEq"]
checks["5 tobacco companies now"] = nf.loc["202610", "Smoke"] == 5
checks["recreation grew by a hair"] = 0 < share.loc["202610", "Games"] - share.loc["192607", "Games"] < 0.001
for k, v in checks.items(): print("PASS" if v else "FAIL", k)
assert all(checks.values())
