"""True or False No. 07 data (Dec 16 idea lab): tobacco vs tech hardware since July 1926.
Sources (retrieved Dec 16, 2026): Ken French Data Library, 30 Industry Portfolios (value-weighted, monthly, with and
without dividends; CRSP 202610), industry definitions Siccodes30; FRED CPIAUCNS (CPI-U, not seasonally adjusted).
Smoke = Tobacco Products. BusEq = Business Equipment (computers and office equipment, communications equipment,
electronic components incl. semiconductors). Software/data processing (SIC 7370-7372) sits in Servs, not BusEq."""
import csv, os, numpy as np
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
def _rows(fn): return list(csv.reader(open(os.path.join(HERE, fn))))
def block(rows, title):
    for i, r in enumerate(rows):
        if r and title in r[0]:
            hdr = [h.strip() for h in rows[i + 1][1:]]; d = {}; j = i + 2
            while j < len(rows) and rows[j] and rows[j][0].strip().isdigit():
                d[rows[j][0].strip()] = [float(x) for x in rows[j][1:]]; j += 1
            return hdr, d
    raise KeyError(title)
R = _rows("30_Industry_Portfolios.csv")
HDR, TR = block(R, "Average Value Weighted Returns -- Monthly")
_, NF = block(R, "Number of Firms in Portfolios")
_, SZ = block(R, "Average Firm Size")
_, PR = block(_rows("30_Industry_Portfolios_Wout_Div.csv"), "Average Value Weighted Returns -- Monthly")
KEYS = sorted(TR); K0, K1 = KEYS[0], KEYS[-1]; NM = len(KEYS)
assert K0 == "192607" and K1 == "202610" and sorted(PR) == KEYS
CPI = {}
for r in _rows("CPIAUCNS.csv")[1:]:
    if r[1].strip(): CPI[r[0][:7]] = float(r[1])
INFL = CPI["2026-10"] / CPI["1926-06"]          # returns start July 1926, so the base is end of June 1926
S, B = HDR.index("Smoke"), HDR.index("BusEq")
def grow(src, col):
    v = 1.0
    for k in KEYS:
        assert src[k][col] > -99, (col, k); v *= 1 + src[k][col] / 100
    return v
def ann(g): return g ** (12 / NM) - 1
def share(k):
    cap = [n * s for n, s in zip(NF[k], SZ[k])]; t = sum(cap); return [c / t * 100 for c in cap]
SH0, SH1 = share(K0), share(K1)
G = {h: grow(TR, i) for i, h in enumerate(HDR)}
GP = {h: grow(PR, i) for i, h in enumerate(HDR)}
REAL = {h: G[h] / INFL for h in HDR}; REALP = {h: GP[h] / INFL for h in HDR}
ANN_REAL = {h: ann(REAL[h]) for h in HDR}; ANN_NOM = {h: ann(G[h]) for h in HDR}
# whole U.S. market (Fama/French Mkt = Mkt-RF + RF), same months
MK = {}
for r in _rows("F-F_Research_Data_Factors.csv"):
    if len(r) >= 5 and r[0].strip().isdigit() and len(r[0].strip()) == 6: MK[r[0].strip()] = (float(r[1]) + float(r[4])) / 100
MKT_G = float(np.prod([1 + MK[k] for k in KEYS])); MKT_ANN_REAL = ann(MKT_G / INFL)
SHRANK = [h for i, h in enumerate(HDR) if SH1[i] < SH0[i]]; GREW = [h for i, h in enumerate(HDR) if SH1[i] >= SH0[i]]
SHRANK_BEAT = sum(ANN_REAL[h] > MKT_ANN_REAL for h in SHRANK); GREW_LAG = sum(ANN_REAL[h] <= MKT_ANN_REAL for h in GREW)
# year-end leadership of cumulative total return
_vs = _vb = 1.0; LEAD_S = 0; NYE = 0; SWAPS = 0; _prev = None
for k in KEYS:
    _vs *= 1 + TR[k][S] / 100; _vb *= 1 + TR[k][B] / 100
    if k.endswith("12"):
        NYE += 1; _l = _vs > _vb; LEAD_S += _l
        if _prev is not None and _l != _prev: SWAPS += 1
        _prev = _l
# end-date sensitivity: cumulative ratio one month earlier, and tobacco's biggest lead
_c = {}; _vs = _vb = 1.0; _best = (0, None)
for k in KEYS:
    _vs *= 1 + TR[k][S] / 100; _vb *= 1 + TR[k][B] / 100; _c[k] = (_vs, _vb)
    if _vs / _vb > _best[0]: _best = (_vs / _vb, k)
SEP_LEAD = (_c["202609"][1] / _c["202609"][0] - 1) * 100; MAX_TOB_LEAD, MAX_TOB_AT = _best
RANK = sorted(HDR, key=lambda h: -ANN_REAL[h])[:2]
if __name__ == "__main__":
    print("Sep 2026 tech lead %", SEP_LEAD, "max tobacco lead", MAX_TOB_LEAD, MAX_TOB_AT, "top2", RANK, "tob firms now", NF[K1][S])
    print("months", NM, K0, K1, "inflation x", round(INFL, 3))
    print("share Smoke %.2f -> %.2f ; BusEq %.2f -> %.2f" % (SH0[S], SH1[S], SH0[B], SH1[B]))
    print("total nominal $1:", round(G["Smoke"]), round(G["BusEq"]), "ann nom", ANN_NOM["Smoke"], ANN_NOM["BusEq"])
    print("total real $1:", REAL["Smoke"], REAL["BusEq"], "ann real", ANN_REAL["Smoke"], ANN_REAL["BusEq"])
    print("price only real $1:", REALP["Smoke"], REALP["BusEq"], "ann", ann(REALP["Smoke"]), ann(REALP["BusEq"]))
    print("market real ann", MKT_ANN_REAL, "real $1", MKT_G / INFL, "Servs ann real", ANN_REAL["Servs"])
    print("shrank", len(SHRANK), "beat mkt", SHRANK_BEAT, "| grew", len(GREW), "lagged", GREW_LAG)
    print("year-ends", NYE, "tobacco ahead at", LEAD_S, "swaps", SWAPS, "lead now tobacco", G["Smoke"] > G["BusEq"])
