"""True or False No. 07 Reel (Dec 16 idea lab): since 1926 tobacco stocks kept pace with tech hardware stocks,
though tobacco's slice of the U.S. market shrank and tech hardware's grew. Chalk stick-figure style (chalk_signal)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import tf07_data as D
TOB = "#F5A65B"; TECH = "#6EC1FF"
S, B = D.S, D.B
pct = lambda v: f"{v:.1f}%"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'TF07_tobacco_vs_tech')
tob = [D.SH0[S], D.SH1[S], D.ANN_REAL["Smoke"] * 100]
tec = [D.SH0[B], D.SH1[B], D.ANN_REAL["BusEq"] * 100]
C.make(out,
       "Since 1926, tobacco stocks",
       "kept pace with tech hardware.", TECH,
       ("Slice = share of the value of all U.S. stocks.",
        "Return: dividends reinvested, after inflation.", ""),
       [("1926 slice", None), ("2026 slice", None), ("Yearly return", None)],
       [(tob, TOB, ["cheer", "sad", "cheer"]), (tec, TECH, ["sad", "cheer", "cheer"])],
       [("Tobacco: tobacco product makers", TOB), ("Tech hardware: computers, chips, telecom gear", TECH)],
       [("On price alone, after inflation:", C.INK),
        (f"\\$1 in tobacco became \\${D.REALP['Smoke']:,.0f}.", TOB),
        (f"In tech hardware: \\${D.REALP['BusEq']:,.0f}.", TECH)],
       "Dividends closed the gap.",
       pct, T=16.0, seed=1216, vmax=27.0, S=7.8, base=866, legend_y=1342, sub_gap=40, bulb_y=702, last_y=528, t0=-0.15,
       head1_col=TOB, vfp=C.HAND2,
       source="Source: Ken French Data Library (CRSP), CPI. July 1926 to Oct 2026.",
       send="Send this to someone who only checks price charts.")
