"""Dec 30 re-cuts: shorter headline lines (7 words or fewer, one number each), same data and rest of the Reel.
Runs the original script with chalk.make wrapped to swap only head1/head2 and the output name."""
import sys, runpy, chalk
NEW = {  # name: (script, head1, head2)
    "RUTH66": ("reels_dec27.py", "Ruth's money ran out.", "Abe had $5.32M left."),
    "EDNA29": ("reels_dec27.py", "Edna retired into the Great Crash: $523K.", "Milt retired near the bottom: $3.16M."),
    "LARS10": ("reels_dec28.py", "Lars chased emerging markets: $22.2K.", "Pete stayed in U.S. stocks: $82.8K."),
    "KURT90": ("reels_dec28.py", "Kurt chased foreign stocks: $20.3K.", "Moe stayed in U.S. stocks: $53.3K."),
    "FIRE06B": ("reels_dec29.py", "Mona spent with guardrails: $1.86M.", "Ezra spent a fixed amount: $1.60M."),
}
w = sys.argv[1]; script, h1, h2 = NEW[w]
for h in (h1, h2): assert len(h.split()) <= 7, h
orig = chalk.make
def make(out, head1, head2, *a, **k):
    print("old:", head1, "|", head2)
    return orig(out + "_short", h1, h2, *a, **k)
chalk.make = make
sys.argv = [script, w]; runpy.run_path(script, run_name="__main__")
