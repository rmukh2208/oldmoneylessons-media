"""Original lo-fi background loop, generated in code (fully owned, no licensing)."""
import numpy as np, wave, sys
SR = 44100; dur = float(sys.argv[1]) if len(sys.argv) > 1 else 13.0
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
out_path = sys.argv[3] if len(sys.argv) > 3 else "final/music.wav"
BPM = [84, 78, 90, 96, 80][seed % 5]; beat = 60 / BPM
n = int(SR * dur); t = np.arange(n) / SR; out = np.zeros(n)
def env(L, a=0.01, r=0.3):
    e = np.ones(L); A = int(a * SR); e[:A] = np.linspace(0, 1, A); e *= np.exp(-np.arange(L) / (r * SR)); return e
def note(f, start, length, vol, r=0.8, harm=(1, .5, .25)):
    s = int(start * SR); L = min(int(length * SR), n - s)
    if L <= 0: return
    tt = np.arange(L) / SR
    w = sum(h * np.sin(2 * np.pi * f * (k + 1) * tt) for k, h in enumerate(harm))
    out[s:s + L] += vol * w * env(L, 0.02, r)
# chords (Am7 - Fmaj7 - Cmaj7 - G6), 2 bars each... 1 bar each, 4 beats
PROGS = [
 [[220, 261.6, 329.6, 392], [174.6, 220, 261.6, 329.6], [130.8, 196, 246.9, 329.6], [196, 246.9, 293.7, 329.6]],
 [[146.8, 174.6, 220, 261.6], [196, 246.9, 293.7, 349.2], [130.8, 164.8, 196, 246.9], [220, 261.6, 329.6, 392]],
 [[164.8, 196, 246.9, 293.7], [130.8, 164.8, 196, 246.9], [146.8, 185, 220, 261.6], [196, 246.9, 293.7, 349.2]],
 [[174.6, 220, 261.6, 329.6], [196, 233.1, 293.7, 349.2], [220, 261.6, 329.6, 392], [130.8, 164.8, 196, 233.1]],
 [[196, 246.9, 293.7, 369.9], [164.8, 196, 246.9, 293.7], [130.8, 164.8, 196, 246.9], [146.8, 185, 220, 293.7]]]
prog = PROGS[seed % 5]
bar = 4 * beat; i = 0; tm = 0
while tm < dur:
    for f in prog[i % 4]: note(f, tm, bar, 0.055, r=1.6, harm=(1, .3, .1))
    note(prog[i % 4][0] / 2, tm, bar, 0.12, r=1.0, harm=(1, .2))  # bass
    for b in range(4):  # kick + hat
        s = int((tm + b * beat) * SR)
        if b in (0, 2) and s < n:
            L = min(int(0.25 * SR), n - s); tt = np.arange(L) / SR
            out[s:s + L] += 0.5 * np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)
        for h in (0, 0.5):
            s2 = int((tm + (b + h) * beat) * SR)
            if s2 < n:
                L = min(int(0.05 * SR), n - s2); out[s2:s2 + L] += 0.04 * np.random.default_rng(s2).standard_normal(L) * np.exp(-np.arange(L) / (0.01 * SR))
    tm += bar; i += 1
# soft fade in/out, vinyl warmth (gentle lowpass via moving average)
k = 6; out = np.convolve(out, np.ones(k) / k, mode="same")
fi, fo = int(0.6 * SR), int(1.2 * SR); out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
out = out / np.max(np.abs(out)) * 0.6
st = (np.stack([out, out], 1) * 32767).astype(np.int16)
with wave.open(out_path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("ok", dur)
