import numpy as np, subprocess, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
D = '/home/claude/pa/'
U = '/mnt/user-data/uploads/'
JOST = '/home/claude/natal/Jost.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
NAVY = (13, 21, 46); PANEL = (24, 36, 74); CREAM = (246, 239, 224); GOLD = (241, 220, 155)
PINK = (244, 182, 200); MINT = (169, 227, 208); LILAC = (203, 188, 240); SKY = (168, 205, 242)
PASTEL = [GOLD, PINK, MINT, LILAC, SKY]
hx = lambda c: '#%02x%02x%02x' % c


def F(sz, w=500):
    f = ImageFont.truetype(JOST, sz); f.set_variation_by_axes([w]); return f


def FI(sz):
    return ImageFont.truetype(INTER, sz)


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): return 1 - (1 - clamp(x)) ** 3
def back(x):
    x = clamp(x); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def T(text, font, color=CREAM, track=0, align='l', gap=1.18):
    """texto (pode ter \n) -> RGBA justo"""
    lines = text.split('\n')
    asc, desc = font.getmetrics(); lh = int((asc + desc) * gap)
    ws = []
    for ln in lines:
        w = sum(font.getlength(ch) + track for ch in ln) - track if track else font.getlength(ln)
        ws.append(int(math.ceil(w)))
    im = Image.new('RGBA', (max(ws) + 8, lh * len(lines) + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        x = 4 + (0 if align == 'l' else (max(ws) - ws[i]) / 2 if align == 'c' else max(ws) - ws[i])
        if track:
            for ch in ln:
                d.text((x, 4 + i * lh), ch, font=font, fill=color); x += font.getlength(ch) + track
        else:
            d.text((x, 4 + i * lh), ln, font=font, fill=color)
    return im


def rrect(w, h, r, fill, outline=None, ow=0):
    s = 2
    im = Image.new('RGBA', (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * s - 1, h * s - 1), r * s, fill=fill, outline=outline, width=ow * s)
    return im.resize((w, h), Image.LANCZOS)


def pill(text, font, fg=NAVY, bg=GOLD, px=26, py=12, track=0):
    t = T(text, font, fg, track)
    im = rrect(t.width + 2 * px, t.height + 2 * py, (t.height + 2 * py) // 2, bg + (255,))
    im.alpha_composite(t, (px, py - 2)); return im


def grad(h, top=0, bot=255, color=NAVY, power=1.0):
    a = (np.linspace(0, 1, h) ** power * (bot - top) + top).astype(np.uint8)
    arr = np.zeros((h, W, 4), np.uint8); arr[..., 0], arr[..., 1], arr[..., 2] = color; arr[..., 3] = a[:, None]
    return Image.fromarray(arr, 'RGBA')


def put(base, layer, xy, a=1.0, scale=1.0, center=False):
    if a <= 0.003: return
    if scale != 1.0:
        nw, nh = max(1, int(layer.width * scale)), max(1, int(layer.height * scale))
        if center: xy = (xy[0] + (layer.width - nw) / 2, xy[1] + (layer.height - nh) / 2)
        layer = layer.resize((nw, nh), Image.BILINEAR)
    if a < 0.997:
        layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v * a)))
    base.paste(layer, (int(round(xy[0])), int(round(xy[1]))), layer)


def enter(base, layer, xy, t, t0, d=0.5, dy=36):
    p = eo((t - t0) / d)
    put(base, layer, (xy[0], xy[1] + (1 - p) * dy), p)


def pop(base, layer, xy, t, t0, d=0.45):
    if t < t0: return
    p = (t - t0) / d
    put(base, layer, xy, clamp(p * 2.5), 0.6 + 0.4 * back(p), center=True)


def icon(name, size):
    p = D + 'ic/%s-%d.png' % (name, size)
    if not os.path.exists(p):
        subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), D + 'ic/%s.svg' % name, '-o', p], check=True)
    return Image.open(p).convert('RGBA')


def logo(w, color=CREAM):
    L = Image.open('/home/claude/natal/logo-alpha.png'); L = L.resize((w, int(L.height * w / L.width)), Image.LANCZOS)
    im = Image.new('RGBA', L.size, color + (0,)); im.putalpha(L); return im


def burst(d, cx, cy, r, p, colors, n=14, rot=0.0, lw=5):
    """estrela de fogo ilustrada: p 0..1 (abre e esvai-se)"""
    if p <= 0 or p >= 1: return
    r1 = r * eo(p * 1.4); r0 = r1 * (0.25 + 0.6 * p); a = int(255 * clamp((1 - p) * 2.2))
    for i in range(n):
        an = rot + i * 2 * math.pi / n; c = colors[i % len(colors)] + (a,)
        rr = r1 * (1.0 if i % 2 == 0 else 0.72)
        d.line((cx + r0 * math.cos(an), cy + r0 * math.sin(an), cx + rr * math.cos(an), cy + rr * math.sin(an)), fill=c, width=lw)
        d.ellipse((cx + rr * 1.1 * math.cos(an) - lw, cy + rr * 1.1 * math.sin(an) - lw,
                   cx + rr * 1.1 * math.cos(an) + lw, cy + rr * 1.1 * math.sin(an) + lw), fill=c)


def star(d, cx, cy, r, color):
    pts = []
    for i in range(8):
        an = i * math.pi / 4 - math.pi / 2; rr = r if i % 2 == 0 else r * 0.32
        pts.append((cx + rr * math.cos(an), cy + rr * math.sin(an)))
    d.polygon(pts, fill=color)


def video(src, ss, dur, vf, size):
    w, h = size
    cmd = ['ffmpeg', '-v', 'fatal', '-ss', str(ss), '-t', str(dur + 1), '-i', src, '-an', '-vf', vf + ',fps=30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3; last = None
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            if last is None: raise RuntimeError('sem frames ' + src)
            while True: yield last
        last = np.frombuffer(b, np.uint8).reshape(h, w, 3)
        yield last


def render(name, dur, framefn, only=None):
    """framefn(i,t)->PIL RGB. only: lista de tempos -> grava pngs de teste"""
    n = int(round(dur * FPS))
    if only is not None:
        want = {int(t * FPS): t for t in only}
        for i in range(max(want) + 1):
            im = framefn(i, i / FPS)
            if i in want: im.convert('RGB').save(D + 'test/%s-%05.2f.jpg' % (name, want[i]), quality=88)
        return
    tmp = D + 'sc/%s.tmp.mp4' % name
    enc = subprocess.Popen(['ffmpeg', '-v', 'fatal', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(framefn(i, i / FPS).convert('RGB').tobytes())
    enc.stdin.close()
    if enc.wait() != 0: raise RuntimeError('ffmpeg ' + name)
    os.rename(tmp, D + 'sc/%s.mp4' % name)
