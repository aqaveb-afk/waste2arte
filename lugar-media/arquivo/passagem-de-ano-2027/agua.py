# Aguarela e traço de caneta, feitos por código (linguagem Casas da Ilha: papel creme, tons pastel, caderno de viagem)
import numpy as np, cv2, math
from PIL import Image, ImageDraw

PAPEL = (247, 244, 238); TINTA = (38, 48, 46)
AZUL = (120, 160, 192); OLIVA = (138, 150, 96); TERRA = (203, 132, 112); AREIA = (222, 196, 150); ROSA = (226, 160, 178)
AGUA = (136, 200, 186); LILAS = (176, 160, 216); PRATA = (168, 178, 192); SOL = (236, 200, 118); CINZA = (150, 150, 150)
S = 2  # sobre-amostragem


def ruido(h, w, esc, rng):
    n = rng.random((max(2, h // esc + 2), max(2, w // esc + 2))).astype(np.float32)
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)


class Aguarela:
    def __init__(self, w, h, seed=1):
        self.w, self.h = w, h; self.rng = np.random.default_rng(seed)
        self.img = np.ones((h, w, 3), np.float32)          # multiplicador sobre o papel
        self.ink = Image.new('L', (w * S, h * S), 0)

    def mancha(self, desenha, cor, forca=0.8, treme=7, borda=0.55, seed=None):
        """desenha(ImageDraw, escala) pinta a forma a branco; vira uma mancha de aguarela"""
        m = Image.new('L', (self.w, self.h), 0); desenha(ImageDraw.Draw(m), 1)
        m = np.asarray(m, np.float32) / 255
        h, w = m.shape
        dx = (ruido(h, w, 28, self.rng) - .5) * 2 * treme; dy = (ruido(h, w, 28, self.rng) - .5) * 2 * treme
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        m = cv2.remap(m, xx + dx, yy + dy, cv2.INTER_LINEAR, borderValue=0)
        m = cv2.GaussianBlur(m, (0, 0), 1.6)
        ed = np.clip(m - cv2.GaussianBlur(m, (0, 0), 5), 0, 1) * 2.0
        gr = 0.55 + 0.45 * ruido(h, w, 46, self.rng); fino = 0.9 + 0.1 * self.rng.random((h, w)).astype(np.float32)
        d = np.clip((m * gr + ed * borda) * fino, 0, 1) * forca
        c = np.array(cor, np.float32) / 255
        self.img *= (1 - d[..., None] * (1 - c))
        return self

    def salpico(self, cx, cy, r, cores, n=26, seed=0):
        """fogo de artifício em aguarela: flor de pinceladas e salpicos"""
        rg = np.random.default_rng(seed)
        for k in range(n):
            an = k * 2 * math.pi / n + rg.uniform(-.12, .12); r1 = r * rg.uniform(0.55, 1.0); r0 = r * rg.uniform(0.12, 0.28)
            cor = cores[k % len(cores)]; lw = max(3, int(r * rg.uniform(0.035, 0.07)))
            p0 = (cx + r0 * math.cos(an), cy + r0 * math.sin(an)); p1 = (cx + r1 * math.cos(an), cy + r1 * math.sin(an))
            pe = (cx + (r1 + r * .1) * math.cos(an), cy + (r1 + r * .1) * math.sin(an)); rr = lw * rg.uniform(0.9, 1.7)
            self.mancha(lambda d, s, p0=p0, p1=p1, pe=pe, lw=lw, rr=rr: (d.line((p0, p1), fill=255, width=lw), d.ellipse((pe[0] - rr, pe[1] - rr, pe[0] + rr, pe[1] + rr), fill=255)),
                        cor, 0.75, treme=3, borda=0.4)
        self.mancha(lambda d, s: d.ellipse((cx - r * .16, cy - r * .16, cx + r * .16, cy + r * .16), fill=255), cores[0], 0.35, treme=5)
        return self

    def traco(self, pts, larg=2.4, fecha=False, treme=1.3):
        d = ImageDraw.Draw(self.ink); out = []
        for i in range(len(pts) - (0 if fecha else 1)):
            a = pts[i]; b = pts[(i + 1) % len(pts)]; n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 14))
            for j in range(n): out.append((a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n))
        out.append(pts[0] if fecha else pts[-1])
        out = [((x + self.rng.normal(0, treme)) * S, (y + self.rng.normal(0, treme)) * S) for x, y in out]
        d.line(out, fill=255, width=int(larg * S), joint='curve'); return self

    def tracejado(self, pts, larg=2.2, passo=16):
        d = ImageDraw.Draw(self.ink)
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]; L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L / passo)
            for j in range(n):
                t0, t1 = j / n, (j + 0.5) / n
                d.line(((a[0] + (b[0] - a[0]) * t0) * S, (a[1] + (b[1] - a[1]) * t0) * S, (a[0] + (b[0] - a[0]) * t1) * S, (a[1] + (b[1] - a[1]) * t1) * S), fill=255, width=int(larg * S))
        return self

    def elipse(self, cx, cy, rx, ry, a0=0, a1=360, larg=2.4, n=40):
        pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        return self.traco(pts, larg, treme=0.8)

    def mult(self):
        """devolve o multiplicador (h,w,3) float: papel * mult = ilustração"""
        ink = np.asarray(self.ink.resize((self.w, self.h), Image.LANCZOS), np.float32) / 255 * 0.86
        t = np.array(TINTA, np.float32) / 255 / (np.array(PAPEL, np.float32) / 255)
        return self.img * (1 - ink[..., None] * (1 - t))


def aplica(frame, mult, xy, rev=1.0, centro=None):
    """multiplica a ilustração no frame (np uint8 h,w,3). rev 0..1: a mancha abre a partir do centro."""
    if rev <= 0: return
    x, y = int(xy[0]), int(xy[1]); h, w = mult.shape[:2]
    m = mult
    if rev < 1:
        cx, cy = centro or (w / 2, h / 2); yy, xx = np.mgrid[0:h, 0:w]
        dist = np.hypot(xx - cx, yy - cy) / (math.hypot(w, h) * 0.62)
        k = np.clip((rev * 1.35 - dist) / 0.35, 0, 1)[..., None]
        m = 1 + (mult - 1) * k
    H, W = frame.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    reg = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = np.clip(reg * m[y0 - y:y1 - y, x0 - x:x1 - x], 0, 255).astype(np.uint8)
