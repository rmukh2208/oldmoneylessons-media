"""Jan 1 evening re-cut: LENA00 line 1 trimmed to one number (7 words or fewer), same data; year stays in the bar label."""
import sys, runpy, chalk
orig = chalk.make
def make(out, h1, h2, *a, **k):
    print("old:", h1, "|", h2); return orig("final/CHALK_LENA00B", "Lena started on New Year's: $228K.", h2, *a, **k)
chalk.make = make; sys.argv = ["reels_dec21.py", "LENA00"]; runpy.run_path("reels_dec21.py", run_name="__main__")
