import sys, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = '/home/claude/fontpkg/'
HAND = FD + 'fontsource-patrick-hand-5.3.1/package/files/patrick-hand-latin-400-normal.woff'
CAV = FD + 'fontsource-caveat-5.3.1/package/files/caveat-latin-700-normal.woff'
def F(path, s): return ImageFont.truetype(path, s)

PAPER = (250, 246, 236)
INK = (34, 34, 38)
GREEN = (36, 138, 84)
RED = (208, 69, 58)
GREY = (120, 116, 108)
LGREEN = (214, 238, 222)
LRED = (248, 222, 216)

# real annualized (CAGR) S&P 500 total return net of CPI; $10K grows to (real $)
ERAS = [
    ("1928-48", 2.4, "$16K", "flat", "Crash + war"),
    ("1949-68", 12.7, "$109K", "boom", "Postwar boom"),
    ("1969-84", 0.5, "$11K", "flat", "Inflation era"),
    ("1985-99", 15.1, "$83K", "boom", "Bull market"),
    ("2000-12", -0.8, "$9K", "flat", "Lost decade"),
    ("2013-25", 11.7, "$42K", "boom", "Big Tech run"),
]
SAY = {"flat": ["ugh", "meh", "...seriously?"], "boom": ["Wheee!", "Yes!!", "Nice!"]}

BASE = 1190          # baseline y
PX_PER_PCT = 21.0
XS = [125 + i * 140 for i in range(6)]
BW = 100

def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def wob(pts, seed, amp=2.2, step=18):
    rnd = random.Random(seed)
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / step))
        nx, ny = (-(y1 - y0) / L, (x1 - x0) / L) if L else (0, 0)
        for k in range(n):
            t = k / n; j = rnd.uniform(-amp, amp)
            out.append((x0 + (x1 - x0) * t + nx * j, y0 + (y1 - y0) * t + ny * j))
    out.append(pts[-1]); return out

def line(d, pts, seed, w=5, col=INK, amp=2.2):
    d.line(wob(pts, seed, amp), fill=col, width=w, joint='curve')
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=col)

def circle(d, cx, cy, r, seed, w=5, col=INK, fill=None):
    rnd = random.Random(seed); pts = []
    for k in range(29):
        a = k / 28 * 2 * math.pi * 1.04; rr = r + rnd.uniform(-1.6, 1.6)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    if fill: d.polygon(pts, fill=fill)
    d.line(pts, fill=col, width=w, joint='curve')

def text_c(d, x, y, s, font, col=INK, anchor='mm'):
    d.text((x, y), s, font=font, fill=col, anchor=anchor)

def hatched_bar(img, d, x, top, bot, col, light, seed):
    if abs(bot - top) < 2: top = bot - 2
    y0, y1 = min(top, bot), max(top, bot)
    x0, x1 = x - BW / 2, x + BW / 2
    d.rounded_rectangle([x0, y0, x1, y1], radius=min(10, (y1 - y0) / 2), fill=light)
    # hatch
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
    if y1 - y0 > 10: md.rounded_rectangle([x0 + 4, y0 + 4, x1 - 4, y1 - 4], radius=4, fill=255)
    hl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
    c = col + (110,)
    for k in range(-30, 60):
        o = k * 20
        hd.line([(x0 + o - 400, y1), (x0 + o, y1 - 400)], fill=c, width=2)
        hd.line([(x0 + o, y1), (x0 + o - 400, y1 - 400)], fill=c, width=2)
    img.paste(hl, (0, 0), Image.composite(hl, Image.new('RGBA', (W, H)), m).split()[3])
    line(d, [(x0, y1), (x0, y0 + 8), (x0 + 8, y0), (x1 - 8, y0), (x1, y0 + 8), (x1, y1)], seed, 5, col)

def stick(d, cx, feet, seed, walk=0.0, pose='stand', t=0.0):
    """feet = y of ground under figure"""
    s = 1.0
    leg, body, arm, hr = 58 * s, 66 * s, 50 * s, 24 * s
    hip = (cx, feet - leg)
    slump = 12 if pose == 'sad' else 0
    neck = (cx + slump * 0.4, hip[1] - body + slump * 0.6)
    head = (neck[0] + slump * 0.6, neck[1] - hr - 2 + slump * 0.5)
    # legs
    if walk:
        a = math.sin(walk) * 0.55
    else:
        a = 0.28
    bounce = 0
    if pose == 'cheer': bounce = -abs(math.sin(t * 10)) * 26
    hip = (hip[0], hip[1] + bounce); neck = (neck[0], neck[1] + bounce); head = (head[0], head[1] + bounce)
    for sgn in (1, -1):
        ang = sgn * a
        foot = (hip[0] + math.sin(ang) * leg, hip[1] + math.cos(ang) * leg)
        line(d, [hip, foot], seed + 3 + sgn)
    line(d, [hip, neck], seed + 7)
    sh = (neck[0] * 0.85 + hip[0] * 0.15, neck[1] * 0.85 + hip[1] * 0.15)
    if pose == 'cheer':
        w = math.sin(t * 10) * 0.2
        arms = [(sh[0] - 34, sh[1] - 44 + w * 20), (sh[0] + 34, sh[1] - 44 - w * 20)]
    elif pose == 'sad':
        arms = [(sh[0] - 14, sh[1] + 46), (sh[0] + 16, sh[1] + 46)]
    elif pose == 'point':
        arms = [(sh[0] - 22, sh[1] + 40), (sh[0] + 50, sh[1] - 18)]
    else:
        sw = math.sin(walk) * 0.5 if walk else 0.35
        arms = [(sh[0] - math.sin(sw) * arm, sh[1] + math.cos(sw) * arm),
                (sh[0] + math.sin(sw) * arm, sh[1] + math.cos(sw) * arm)]
    for k, h in enumerate(arms): line(d, [sh, h], seed + 11 + k)
    circle(d, head[0], head[1], hr, seed + 13, fill=PAPER)
    # face
    ex = head[0] + 5
    d.ellipse([ex - 9 - 3, head[1] - 6 - 3, ex - 9 + 3, head[1] - 6 + 3], fill=INK)
    d.ellipse([ex + 6 - 3, head[1] - 6 - 3, ex + 6 + 3, head[1] - 6 + 3], fill=INK)
    if pose == 'cheer':
        d.chord([ex - 12, head[1] - 4, ex + 10, head[1] + 14], 0, 180, fill=INK)
    elif pose == 'sad':
        d.arc([ex - 10, head[1] + 6, ex + 8, head[1] + 18], 200, 340, fill=INK, width=4)
    else:
        d.line([(ex - 8, head[1] + 8), (ex + 6, head[1] + 8)], fill=INK, width=4)
    return head

def cloud(d, cx, cy, seed, t):
    for dx, dy, r in [(-34, 6, 26), (0, -8, 32), (36, 4, 26), (6, 14, 26)]:
        circle(d, cx + dx, cy + dy, r, seed + dx, w=4, col=GREY, fill=(225, 225, 228))
    for k in range(4):
        ph = (t * 1.8 + k * 0.27) % 1.0
        x = cx - 36 + k * 24; y = cy + 30 + ph * 70
        d.line([(x, y), (x - 4, y + 14)], fill=(90, 130, 200), width=4)

def bubble(d, x, y, s, font, col, seed):
    bb = d.textbbox((x, y), s, font=font, anchor='mm')
    pad = 16
    box = [bb[0] - pad, bb[1] - pad + 2, bb[2] + pad, bb[3] + pad]
    d.rounded_rectangle(box, radius=22, fill=(255, 255, 255))
    line(d, [(box[0] + 18, box[1]), (box[2] - 18, box[1]), (box[2], box[1] + 18), (box[2], box[3] - 18), (box[2] - 18, box[3]),
             (box[0] + 40, box[3]), (box[0] + 18, box[3] + 22), (box[0] + 26, box[3]), (box[0] + 18, box[3]), (box[0], box[3] - 18),
             (box[0], box[1] + 18), (box[0] + 18, box[1])], seed, 4, col, 1.4)
    text_c(d, x, y, s, font, col)

def write_on(img, x, y, s, font, col, prog, anchor='mm'):
    if prog <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text((x, y), s, font=font, fill=col, anchor=anchor)
    bb = ld.textbbox((x, y), s, font=font, anchor=anchor)
    cut = bb[0] + (bb[2] - bb[0] + 10) * ease(prog)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rectangle([0, 0, cut, H], fill=255)
    a = lay.split()[3]; a = Image.composite(a, Image.new('L', (W, H), 0), m)
    img.paste(lay, (0, 0), a)

# ---------------- timeline ----------------
T_INTRO = 1.6
T_ERA = 1.55
T_END_START = T_INTRO + 6 * T_ERA      # 10.9
DUR = T_END_START + 5.1                # 16.0

fT = F(CAV, 92); fT2 = F(CAV, 70); fH = F(HAND, 44); fS = F(HAND, 36); fXS = F(HAND, 30)
fP = F(CAV, 56); fB = F(HAND, 40); fK = F(CAV, 62)

def bar_h(v): return v * PX_PER_PCT

def frame(fi):
    t = fi / FPS
    img = Image.new('RGBA', (W, H), PAPER + (255,)); d = ImageDraw.Draw(img)
    boil = fi // 4
    # brand (always on)
    text_c(d, 60, 268, "@oldmoneylessons", F(HAND, 40), INK, 'lm')
    text_c(d, 920, 268, "MARKET HISTORY", F(HAND, 34), GREY, 'rm')
    line(d, [(60, 298), (920, 298)], 900 + boil, 3, GREY, 1.2)
    # title
    write_on(img, 490, 370, "S&P 500 after inflation:", fT2, INK, t / 0.6)
    write_on(img, 490, 455, "3 of 6 eras paid", fT, INK, (t - 0.35) / 0.6)
    write_on(img, 490, 545, "2.4% a year or less", fT, RED, (t - 0.7) / 0.6)
    d = ImageDraw.Draw(img)
    # baseline + axis note
    line(d, [(50, BASE), (930, BASE)], 1000 + boil, 6)
    # determine era state
    era_i = int((t - T_INTRO) // T_ERA) if t >= T_INTRO else -1
    era_i = min(era_i, 5)
    local = (t - T_INTRO - era_i * T_ERA) / T_ERA if era_i >= 0 else 0
    ending = t >= T_END_START
    if ending: era_i, local = 5, 1.0
    # bars
    for i, (lab, v, end, kind, nick) in enumerate(ERAS):
        col, light = (GREEN, LGREEN) if kind == 'boom' else (RED, LRED)
        if i < era_i or (i == era_i and local >= 0.25):
            g = 1.0 if i < era_i else ease((local - 0.25) / 0.40)
            h = bar_h(v) * g
            hatched_bar(img, d, XS[i], BASE - h, BASE, col, light, 2000 + i * 50 + boil)
            d = ImageDraw.Draw(img)
            line(d, [(50, BASE), (930, BASE)], 1000 + boil, 6)

        # year labels always visible once reached
        if i <= era_i:
            a_, b_ = lab.split('-')
            text_c(d, XS[i], BASE + 36, a_, fS, INK)
            text_c(d, XS[i], BASE + 70, 'to ' + ('19' if int(b_) > 25 else '20') + b_, fXS, GREY)
            if i < era_i or local > 0.6 or ending:
                c2 = GREEN if kind == 'boom' else RED
                text_c(d, XS[i], BASE + 122, ("+" if v > 0 else "") + f"{v:.1f}%".replace("-", "−"), F(CAV, 50), c2)
                text_c(d, XS[i], BASE + 172, end, fB, c2)
    if era_i >= 0 and not ending:
        text_c(d, 60, BASE + 96, "/yr", fXS, GREY, "lm") if False else None
        text_c(d, 490, BASE + 220, "real total return per year  ·  what $10K became  ·  data: NYU Stern", F(HAND, 27), GREY)
    # figure
    if era_i < 0:
        x = -60 + (XS[0] - 120 + 60) * ease(t / T_INTRO)
        stick(d, x, BASE - 3, 5000 + boil, walk=t * 9)
        fx = x
    else:
        i = era_i; lab, v, end, kind, nick = ERAS[i]
        prev_x = XS[i] - 120 if i == 0 else XS[i - 1]
        prev_top = BASE if i == 0 else BASE - max(bar_h(ERAS[i - 1][1]), 0)
        if not ending and local < 0.25:
            # walk/hop to next bar
            p = ease(local / 0.25)
            x = prev_x + (XS[i] - prev_x) * p
            y = prev_top + (BASE - prev_top) * p - math.sin(p * math.pi) * 40
            stick(d, x, y - 3, 5000 + boil, walk=t * 12)
            fx = x
        else:
            g = 1.0 if ending else ease((local - 0.25) / 0.40)
            top = BASE - max(bar_h(v) * g, 0) if v > 0 else BASE - bar_h(v) * g * 0  # stand on baseline for negative
            if v < 0: top = BASE + abs(bar_h(v)) * g * 0.9  # sinks a bit
            pose = 'cheer' if kind == 'boom' and g > 0.5 else ('sad' if kind == 'flat' and g > 0.3 else 'stand')
            if ending: pose = 'point'
            hd = stick(d, XS[i], top - 3, 5000 + boil, pose=pose, t=t)
            fx = XS[i]
            if not ending and local > 0.45:
                if kind == 'flat':
                    cloud(d, XS[i], hd[1] - 80, 6000 + boil, t)
                    bubble(d, min(XS[i] + 112, 840), hd[1] - 40, SAY['flat'][i // 2], fH, RED, 7000 + boil)
                else:
                    bubble(d, max(XS[i] - 125, 110), hd[1] - 10, SAY['boom'][i // 2], fH, GREEN, 7000 + boil)
            # era nickname
            if not ending:
                a_, b_ = lab.split('-'); full = a_ + ' to ' + ('19' if int(b_) > 25 else '20') + b_
                text_c(d, 490, 640, f"{nick}, {full}", F(CAV, 58), GREEN if kind == 'boom' else RED)
    # ending takeaway
    if ending:
        e = t - T_END_START
        # mark flat eras
        for i, (lab, v, end, kind, nick) in enumerate(ERAS):
            if kind == 'flat' and e > 0.2:
                pr = ease((e - 0.2) / 0.5)
                r = 88 * pr
                circle(d, XS[i], BASE - 48, max(r * 0.66, 1), 8000 + i * 7 + boil, w=5, col=RED)
        write_on(img, 490, 630, "Both later weak eras", fK, INK, (e - 0.6) / 0.6)
        write_on(img, 490, 700, "started right after a boom.", fK, RED, (e - 1.1) / 0.6)
        d = ImageDraw.Draw(img)
        if e > 2.0:
            pr = ease((e - 2.0) / 0.5)
            box = [60, 1388, 920, 1466]
            d.rounded_rectangle(box, radius=26, fill=(255, 255, 255))
            line(d, [(box[0] + 20, box[1]), (box[2] - 20, box[1]), (box[2], box[1] + 20), (box[2], box[3] - 20), (box[2] - 20, box[3]),
                     (box[0] + 20, box[3]), (box[0], box[3] - 20), (box[0], box[1] + 20), (box[0] + 20, box[1])], 9000 + boil, 5, INK)
            write_on(img, 490, 1427, "Weak stretches lasted 13 to 21 years.", fH, INK, pr * 1.4)
            d = ImageDraw.Draw(img)
    # source (always)
    return img.convert('RGB')

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        for s in map(float, sys.argv[2:]):
            frame(int(s * FPS)).save(f'/home/claude/reel/still_{s:05.2f}.png')
    else:
        out = sys.argv[2]
        n = int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for fi in range(n):
            p.stdin.write(frame(fi).tobytes())
        p.stdin.close(); sys.exit(p.wait())
