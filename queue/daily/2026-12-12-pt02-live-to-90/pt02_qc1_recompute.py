"""QC round 1: independent recompute from the raw SSA columns (not the build script's variables)."""
import re
from pt02_data import MALE as M, FEMALE as F, VA4_2023, VA4_1960
cap = open("caption.txt").read()
screen = open("build_pt02.py").read()
chk = {}
chk["e0 men 76"] = round(M[0][1]) == 76
chk["V.A4 match"] = round(M[0][1],1)==VA4_2023["male"][0] and round(F[0][1],1)==VA4_2023["female"][0] and round(M[65][1],1)==VA4_2023["male"][1] and round(F[65][1],1)==VA4_2023["female"][1]
s = lambda t,a: t[a][0]/t[65][0]*100
bars = {"m":[round(s(M,a)) for a in (80,85,90,95)], "f":[round(s(F,a)) for a in (80,85,90,95)]}
chk["bars"] = bars == {"m":[64,45,24,8],"f":[74,57,35,14]}
chk["1 in 4 men (24.1%)"] = 22.5 < s(M,90) < 26.5
chk["1 in 3 women (34.9%)"] = 31 < s(F,90) < 36
chk["21 of 100 boys"] = round((1-M[65][0]/M[0][0])*100) == 21
chk["age 83 / 86"] = round(65+M[65][1]) == 83 and round(65+F[65][1]) == 86
chk["11 years"] = round(M[0][1]-65) == 11
chk["more than twice"] = 25/(M[0][1]-65) > 2
cpl = 1-(1-s(M,90)/100)*(1-s(F,90)/100); chk["couple 51%"] = round(cpl*100) == 51
chk["1960 12.9"] = VA4_1960["male"][1] == 12.9
for nm in ("76","1 in 4","21 of every 100 baby boys","about 83","about 86","24 are still alive at 90 and 8 at 95","it's 35 and 14","18 more years","11 years","51%","12.9","18.1"):
    chk["caption has "+nm] = nm in cap
# no dashes on screen or in caption
chk["no en/em dash"] = not re.search("[–—]", cap+screen)
chk["no digit-digit range"] = not re.search(r"\d-\d", cap)
chk["disclaimer"] = "Educational only, not financial advice." in cap
emo = [c for c in cap if ord(c) > 0x2600 and c != "⌛"]
chk["<=1 emoji"] = len(emo) <= 1
for k,v in chk.items(): print("PASS" if v else "FAIL", k)
assert all(chk.values())
