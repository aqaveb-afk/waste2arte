# Passagem de ano nas Casas da Ilha — linguagem da casa: papel creme, polaroids, aguarela e caneta, Jost fino, sóbrio
import sys, json
from lib import *
import ilus
from agua import PAPEL, TINTA, AZUL, OLIVA, TERRA, AREIA, ROSA, AGUA, LILAS, PRATA, SOL, aplica

S = D + 'src/'
INK = (38, 48, 46); TIT = (31, 29, 26); OLV = (107, 107, 58); CZ = (104, 110, 104); FIO = (205, 200, 190); CARD = (255, 254, 250)
GRADE = 'eq=contrast=0.96:brightness=0.012:saturation=0.94,colorbalance=rm=0.035:gm=0.005:bm=-0.04:rh=0.02:bh=-0.03'
PB = 'hue=s=0,eq=contrast=1.1:brightness=0.02'
LUZ = {}
rng = np.random.default_rng(7)
PAPER = np.clip(np.array(PAPEL, np.float32)[None, None] + rng.normal(0, 1.6, (H, W, 1)), 0, 255).astype(np.uint8)


def foto(n, box, size, pb=False):
    im = Image.open(U + n + '-image.jpg').convert('RGB').crop(box).resize(size, Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255
    if pb:
        g = (a @ np.array([.3, .59, .11], np.float32))[..., None]; a = np.clip((g - .5) * 1.1 + .52, 0, 1).repeat(3, 2)
    else:
        a = np.clip((a - .5) * .96 + .512, 0, 1); m = a.mean(2, keepdims=True); a = m + (a - m) * .94; a[..., 0] += .012; a[..., 2] -= .014
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def sombra(w, h):
    s = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 48, w + 40, h + 48), fill=(40, 36, 30, 70))
    return s.filter(ImageFilter.GaussianBlur(16))


class Polaroid:
    def __init__(self, pw, ph, ang, b=30, bot=118, leg=None):
        self.pw, self.ph, self.ang, self.b = pw, ph, ang, b
        w, h = pw + 2 * b, ph + b + bot
        self.card = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); self.card.alpha_composite(sombra(w, h))
        ImageDraw.Draw(self.card).rectangle((40, 40, w + 39, h + 39), fill=CARD + (255,))
        if leg:
            t = T(leg, F(34, 300), CZ); self.card.alpha_composite(t, (40 + (w - t.width) // 2, 40 + b + ph + (bot - t.height) // 2 - 4))

    def img(self, content):
        c = self.card.copy(); c.paste(content, (40 + self.b, 40 + self.b))
        return c.rotate(self.ang, Image.BICUBIC, expand=True) if self.ang else c


def trio():
    L = Image.new('RGBA', (W, 60), (0, 0, 0, 0)); f = F(28, 400)
    a, b, c = T('LUME', f, TIT, 5), T('LAGO', f, TIT, 5), T('MEIA-NOITE', f, TIT, 5)
    L.alpha_composite(a, (62, 8)); L.alpha_composite(b, (540 - b.width // 2, 8)); L.alpha_composite(c, (1018 - c.width, 8)); return L


def rodape():
    L = Image.new('RGBA', (W, 190), (0, 0, 0, 0)); lg = logo(74, OLV); L.alpha_composite(lg, (540 - 37, 0))
    a = T('CASAS DA ILHA', F(40, 300), TIT, 11); b = T('NO LUGAR DE PORTO COVO', FI(17), OLV, 6)
    L.alpha_composite(a, (540 - a.width // 2, 62)); L.alpha_composite(b, (540 - b.width // 2, 128)); return L


TRIO, ROD = None, None
def moldura(im, t, t0=0.0):
    global TRIO, ROD
    if TRIO is None: TRIO, ROD = trio(), rodape()
    a = eo((t - t0) / 0.6); put(im, TRIO, (0, 112), a); put(im, ROD, (0, 1690), a)


def num(n): return T('N.º 0%d' % n, F(26, 400), OLV, 5)
def titulo(s, sz=84): return T(s, F(sz, 300), TIT, gap=0.8)
def corpo(s, sz=40): return T(s, F(sz, 300), CZ, gap=1.3)
def entra(im, L, xy, t, t0): enter(im, L, xy, t, t0, 0.7, 18)
def lum(name, a): LUZ.setdefault(name, []).append(float(a[:, ::6][::6].mean()))


# 1 abertura: fogo em ecrã inteiro, que pousa como polaroid no papel quando entra o título
def c1(only=None):
    v = video(S + 'd523.mp4', 0, 5, 'crop=608:1080:740:0,scale=1080:1920:flags=bicubic,' + GRADE, (W, H))
    fl = ilus.flor(440, 440, [ROSA, LILAS, SOL], 3); fl2 = ilus.flor(300, 300, [AGUA, AZUL], 4)
    lab = T('CASAS DA ILHA  ·  PORTO COVO', F(26, 400), OLV, 6); t1 = titulo('Passagem de ano', 100)
    dt = T('31.12.2026  —  01.01.2027', F(32, 400), CZ, 5)
    D1 = (175, 255, 905, 1167); sh = sombra(790, 1060)
    lerp = lambda a, b, p: tuple(a[i] + (b[i] - a[i]) * p for i in range(4))

    def f(i, t):
        a = next(v); lum('c1', a)
        fr = PAPER.copy(); aplica(fr, fl, (660, 90), clamp(0.55 + t / 1.6)); aplica(fr, fl2, (-40, 980), clamp(0.45 + t / 2.0))
        im = Image.fromarray(fr); d = D1
        put(im, sh, (D1[0] - 30 - 40, D1[1] - 30 - 40))
        ImageDraw.Draw(im).rectangle((d[0] - 30, d[1] - 30, d[2] + 30, d[3] + 118), fill=CARD)
        z = 1.06 - 0.06 * eo(t / 5); cw, chh = int(W / z), int(1350 / z)
        ph = Image.fromarray(a).crop(((W - cw) // 2, 285 + (1350 - chh) // 2, (W - cw) // 2 + cw, 285 + (1350 - chh) // 2 + chh)).resize((d[2] - d[0], d[3] - d[1]), Image.BILINEAR)
        im.paste(ph, (d[0], d[1]))
        put(im, lab, (540 - lab.width // 2, 1362)); put(im, t1, (540 - t1.width // 2, 1400)); put(im, dt, (540 - dt.width // 2, 1545))
        moldura(im, 1.0); return im
    render('c1', 5, f, only)


# 2 ao cair da noite
def c2(only=None):
    P = Polaroid(640, 800, 2.5, leg='as casas acendem-se')
    pim = P.img(foto('7d342497', (190, 0, 950, 950), (640, 800)))
    casa = ilus.casa(); n = num(1); t1 = titulo('Ao cair\nda noite'); b = corpo('Primeiro a luz azul, depois a luz das casas.')

    def f(i, t):
        fr = PAPER.copy(); aplica(fr, casa, (560, 1215), clamp((t - 1.0) / 1.4)); im = Image.fromarray(fr)
        entra(im, pim, (120, 175), t, 0.1)
        entra(im, n, (110, 1270), t, 0.7); entra(im, t1, (106, 1312), t, 0.85); entra(im, b, (108, 1545), t, 1.5)
        moldura(im, t); return im
    render('c2', 5.5, f, only)


# 3 à volta do lume (vídeo a preto e branco, lume a cores na aguarela)
def c3(only=None):
    v = video(S + 'd525.mp4', 12, 7, 'crop=1080:1080:420:0,scale=700:700,' + PB, (700, 700))
    P = Polaroid(700, 700, -2, leg='visto de cima')
    lu = ilus.lume(); co = ilus.copos(); n = num(2); t1 = titulo('À volta\ndo lume', 80)
    b = corpo('Lume aceso, amigos por perto, espumante no copo.', 38)

    def f(i, t):
        fr = PAPER.copy(); aplica(fr, lu, (70, 1130), clamp((t - 0.9) / 1.3)); aplica(fr, co, (730, 1135), clamp((t - 1.9) / 1.3)); im = Image.fromarray(fr)
        put(im, P.img(Image.fromarray(next(v))), (110, 175), eo(t / 0.6))
        entra(im, n, (540 - n.width // 2, 1185), t, 0.6); entra(im, t1, (540 - t1.width // 2, 1225), t, 0.75)
        entra(im, b, (540 - b.width // 2, 1545), t, 2.4)
        moldura(im, t); return im
    render('c3', 7, f, only)


# 4 a festa, vista do ar (mapa à mão)
def c4(only=None):
    mp = ilus.mapa(); OX, OY = 60, 215
    P = Polaroid(320, 250, -4, b=18, bot=58); pim = P.img(foto('aeea93a4', (620, 250, 1800, 1172), (320, 250)))
    f24 = F(24, 400); et = lambda s: T(s, f24, TIT, 5)
    labs = [(et('O FOGO'), (OX + 520, OY + 80), 2.2), (et('LANÇAMENTO'), (OX + 500, OY + 262), 2.6), (et('O LAGO'), (OX + 505, OY + 410), 3.0),
            (et('O LUME'), (OX + 150, OY + 610), 3.4), (et('AS CASAS'), (OX + 672, OY + 598), 3.8)]
    n = num(3); t1 = titulo('A festa,\nvista do ar', 80); b = corpo('O fogo subiu da margem do lago,\nem frente às casas.', 36)
    lo = T('FONTE MOURO  ·  PORTO COVO', F(24, 400), OLV, 5)

    def f(i, t):
        fr = PAPER.copy(); aplica(fr, mp, (OX, OY), clamp(t / 2.4), (420, 560)); im = Image.fromarray(fr)
        for L, xy, t0 in labs: entra(im, L, xy, t, t0)
        entra(im, pim, (610, 1030), t, 1.2)
        entra(im, n, (108, 1080), t, 0.5); entra(im, t1, (104, 1118), t, 0.65); entra(im, lo, (108, 1345), t, 1.1); entra(im, b, (106, 1478), t, 4.2)
        moldura(im, t); return im
    render('c4', 7, f, only)


# 5 contagem
def c5(only=None):
    lab = T('CONTAGEM DECRESCENTE', F(28, 400), OLV, 8)
    digs = {k: T(str(k), F(430, 200), TIT) for k in range(1, 6)}
    y27 = T('2027', F(300, 300), TIT); fs = T('Feliz Ano Novo', F(60, 300), CZ)
    fls = [(ilus.flor(460, 460, [ROSA, LILAS, SOL], 41), (-70, 270)), (ilus.flor(420, 420, [AGUA, AZUL, LILAS], 42), (700, 330)),
           (ilus.flor(380, 380, [SOL, ROSA], 43), (120, 1080)), (ilus.flor(440, 440, [LILAS, AGUA, ROSA], 44), (640, 1040))]
    CX, CY, R = 540, 800, 300

    def f(i, t):
        tc = t - 0.5; z = tc - 4.0
        fr = PAPER.copy()
        if z >= 0:
            for k, (m, xy) in enumerate(fls): aplica(fr, m, xy, clamp((z - k * 0.12) / 0.7))
        im = Image.fromarray(fr); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        fa = int(255 * (1 - eo(z / 0.35))) if z >= 0 else 255
        pr = clamp(tc / 4.0)
        d.ellipse((CX - R, CY - R, CX + R, CY + R), outline=FIO + (fa,), width=2)
        if pr > 0: d.arc((CX - R, CY - R, CX + R, CY + R), -90, -90 + 360 * pr, fill=TINTA + (fa,), width=4)
        for k in range(12):
            an = -math.pi / 2 + k * math.pi / 6; on = pr * 12 > k
            d.line((CX + (R + 26) * math.cos(an), CY + (R + 26) * math.sin(an), CX + (R + (54 if on else 40)) * math.cos(an), CY + (R + (54 if on else 40)) * math.sin(an)),
                   fill=(TINTA if on else FIO) + (fa,), width=3 if on else 2)
        im.paste(ov, (0, 0), ov)
        put(im, lab, (540 - lab.width // 2, 300), eo(t / 0.5) * (fa / 255))
        if 0 <= tc < 4.0:
            k = 5 - int(tc / 0.8); ph = (tc % 0.8) / 0.8; dg = digs[k]
            put(im, dg, (CX - dg.width // 2, CY - dg.height // 2 - 30 + (1 - eo(ph * 3)) * 14), clamp(ph * 5) * clamp((1 - ph) * 5))
            hh = T('23:59:%02d' % (55 + int(tc / 0.8)), F(44, 300), CZ, 6); put(im, hh, (540 - hh.width // 2, 1250))
        elif z >= 0:
            put(im, y27, (CX - y27.width // 2, CY - y27.height // 2 - 20 + (1 - eo(z / 0.6)) * 18), eo(z / 0.5))
            entra(im, fs, (540 - fs.width // 2, 1010), t, 4.9)
        moldura(im, t); return im
    render('c5', 5.5, f, only)


# 6 as cores do céu
def c6(only=None):
    SEG = [('d523.mp4', 2.0, 650, 'ROSA', ROSA), ('d523.mp4', 13.7, 650, 'VERDE-ÁGUA', AGUA), ('d515.mp4', 36.8, 1056, 'LILÁS', LILAS), ('d523.mp4', 19.6, 650, 'PRATA', PRATA)]
    SD = 3.0
    vids = [video(S + s[0], s[1], SD, 'crop=864:1080:%d:0,scale=760:950:flags=bicubic,%s' % (s[2], GRADE), (760, 950)) for s in SEG]
    P = Polaroid(760, 950, 1.5, leg='fogo sobre o lago')
    t1 = titulo('As cores do céu', 70); pin = [ilus.pincelada(s[4], 30 + k) for k, s in enumerate(SEG)]
    nm = [T(s[3], F(22, 400), TIT, 5) for s in SEG]

    def f(i, t):
        k = min(3, int(t / SD)); a = next(vids[k]); lum('c6', a)
        fr = PAPER.copy()
        for j in range(4): aplica(fr, pin[j], (118 + j * 225, 1500), clamp((t - (j * SD + (0.9 if j == 0 else 0.15))) / 0.9), (30, 48))
        im = Image.fromarray(fr)
        put(im, P.img(Image.fromarray(a)), (58, 150), eo(t / 0.5))
        entra(im, t1, (540 - t1.width // 2, 1385), t, 0.5)
        d = ImageDraw.Draw(im)
        for j in range(4):
            t0 = j * SD + (1.1 if j == 0 else 0.35); entra(im, nm[j], (118 + j * 225 + 85 - nm[j].width // 2, 1604), t, t0)
            if j == k and t > t0: d.line((118 + j * 225 + 60, 1650, 118 + j * 225 + 110, 1650), fill=TINTA, width=2)
        moldura(im, t); return im
    render('c6', 4 * SD, f, only)


# 7 doze badaladas, doze desejos
def c7(only=None):
    t1 = titulo('Doze badaladas,\ndoze desejos.', 84); lab = T('PARA 2027, MAIS', F(26, 400), OLV, 6)
    ws = ['saúde', 'mar', 'natureza', 'tempo', 'lume', 'amigos', 'caminhos', 'pôr do sol', 'silêncio', 'mesa cheia', 'risos', 'estrelas']
    cs = [AZUL, OLIVA, AREIA, TERRA, ROSA, AGUA, SOL, PRATA, LILAS, ROSA, AZUL, OLIVA]
    rows = [(T('%02d' % (k + 1), F(28, 400), OLV, 3), T(w, F(54, 300), TIT), ilus.ponto(cs[k], 60 + k)) for k, w in enumerate(ws)]
    fl = ilus.flor(330, 330, [ROSA, LILAS, SOL], 9)

    def f(i, t):
        fr = PAPER.copy(); aplica(fr, fl, (760, 210), clamp((t - 0.8) / 1.4))
        for k, (_, _, p) in enumerate(rows):
            x = 110 + (k // 6) * 470; y = 720 + (k % 6) * 150; aplica(fr, p, (x + 345, y - 2), clamp((t - (1.1 + k * 0.24)) / 0.6))
        im = Image.fromarray(fr); d = ImageDraw.Draw(im)
        entra(im, t1, (104, 290), t, 0.2); entra(im, lab, (110, 590), t, 0.7)
        for k, (nn, w, _) in enumerate(rows):
            x = 110 + (k // 6) * 470; y = 720 + (k % 6) * 150; t0 = 1.0 + k * 0.24
            entra(im, nn, (x, y + 22), t, t0); entra(im, w, (x + 72, y - 8), t, t0)
            if t > t0: d.line((x, y + 84, x + 390 * eo((t - t0) / 0.6), y + 84), fill=FIO, width=2)
        moldura(im, t); return im
    render('c7', 6, f, only)


# 8 fecho (cartão azul da casa)
def c8(only=None):
    fe = Image.open('/home/claude/lugar/alm/fecho.png').convert('RGB'); pap = Image.fromarray(PAPER)
    t1 = T('Feliz 2027', F(120, 300), TIT); w = T('WWW.CASASDAILHA.COM', FI(20), TIT, 5)

    def f(i, t):
        im = Image.blend(pap, fe, eo(t / 0.7))
        entra(im, t1, (540 - t1.width // 2, 330), t, 0.9); entra(im, w, (540 - w.width // 2, 1712), t, 1.6)
        return im
    render('c8', 6, f, only)


CENAS = dict(c1=c1, c2=c2, c3=c3, c4=c4, c5=c5, c6=c6, c7=c7, c8=c8)
if __name__ == '__main__':
    modo = sys.argv[1]; quais = sys.argv[2:] or list(CENAS)
    TT = dict(c1=[0, 3.0], c2=[5.0], c3=[6.0], c4=[6.6], c5=[2.0, 5.3], c6=[7.4], c7=[5.7], c8=[5.0])
    for nme in quais:
        CENAS[nme](TT[nme] if modo == 'teste' else None); print(nme, 'ok', flush=True)
    if modo != 'teste' and LUZ:
        old = json.load(open(D + 'luz2.json')) if os.path.exists(D + 'luz2.json') else {}
        old.update(LUZ); json.dump(old, open(D + 'luz2.json', 'w'))
