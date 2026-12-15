# BRIGHT variant (Fri/Sat audio test arm B, Dec 15): 2s chords, 16th-feel arpeggio with octave lift, open low-pass 7 kHz.
"""Calm organic bed (owner, Dec 6: no fake drums, less cheesy synth). Soft pad, sparse piano-like notes, warm low-pass,
slow chords, gentle swell. Usage: python3 music.py T seed out.wav [swell_time]"""
import sys, numpy as np, wave
import os
T = float(sys.argv[1]); seed = int(sys.argv[2]); out = sys.argv[3]; swell = float(sys.argv[4]) if len(sys.argv) > 4 else float(os.environ.get("MUSIC_SWELL", T * 0.62))
SR = 44100; rng = np.random.default_rng(seed); N = int(SR * (T + 1)); t = np.arange(N) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
# Hopeful major-key bed (owner, Dec 6: "a little less sad"). I V vi IV or I IV I V, warmer and brighter, 4s chords.
prog = [[48, 55, 60, 64, 67], [43, 50, 55, 59, 62], [45, 52, 57, 60, 64], [41, 48, 53, 57, 60]]  # C G Am F
if seed % 2: prog = [[48, 55, 60, 64, 67], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67], [43, 50, 55, 59, 62]]  # C F C G
CH = 2.0
pad = np.zeros(N)
for ci in range(int(T // CH) + 2):
    s0 = ci * CH; notes = prog[ci % 4]
    seg = (t >= s0 - 1.5) & (t < s0 + CH + 1.5); tt = t[seg] - s0
    env = np.clip((tt + 1.5) / 2.0, 0, 1) * np.clip((CH + 1.5 - tt) / 2.0, 0, 1)
    for m in notes[:4]:
        f = hz(m)
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            ph = rng.uniform(0, 6.28)
            pad[seg] += env * (np.sin(2 * np.pi * ff * tt + ph) + 0.25 * np.sin(4 * np.pi * ff * tt + ph) + 0.08 * np.sin(6 * np.pi * ff * tt)) / 12
piano = np.zeros(N)
def note(at, m, vel):
    i0 = int(at * SR); L = int(SR * 4.0); L = min(L, N - i0)
    if L <= 0: return
    tt = np.arange(L) / SR; f = hz(m); sig = np.zeros(L)
    for k, a in enumerate((1.0, 0.45, 0.22, 0.12, 0.06), 1):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        sig += a * np.sin(2 * np.pi * fk * tt) * np.exp(-tt * (1.1 + 0.9 * k))
    sig *= np.clip(tt / 0.006, 0, 1) * vel
    piano[i0:i0 + L] += sig
# gentle rising arpeggio, one note every 0.5s, accent on the chord change: forward motion without drums
tm = 1.0; k = 0
while tm < T - 1:
    ci = int(tm // CH); chord = prog[ci % 4]
    m = chord[2:][k % 3] + (12 if (k // 3) % 2 == 0 else 24)
    note(tm, int(m), (0.16 if k % 8 == 0 else rng.uniform(0.08, 0.12)))
    tm += 0.25; k += 1
# warm low-pass (one-pole x2) and simple reverb
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); acc = 0.0
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)
mix = 0.9 * pad + piano
mix = lp(mix, 7000)
ir_len = int(SR * 2.2); ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / SR * 3.0); ir[0] = 1.0; ir /= np.sqrt(np.sum(ir ** 2))
from scipy.signal import fftconvolve
wet = fftconvolve(mix, ir)[:N]
mix = 0.65 * mix + 0.35 * wet * 0.6
gain = 0.75 + 0.35 * np.exp(-((t - swell - 1.0) / 2.5) ** 2) + 0.15 * np.clip((t - swell) / 3, 0, 1)
mix *= gain
mix *= np.clip(t / 1.0, 0, 1) * np.clip((T - t) / 1.5, 0, 1)
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.5
st = np.stack([mix, np.roll(mix, int(SR * 0.012))], 1)
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
