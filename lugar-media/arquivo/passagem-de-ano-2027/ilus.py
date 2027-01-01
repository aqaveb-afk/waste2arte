# Ilustrações (aguarela + caneta) do filme da passagem de ano
from agua import *


def casa(w=460, h=300):
    A = Aguarela(w, h, 11)
    A.mancha(lambda d, s: d.ellipse((10, 10, w - 20, 170), fill=255), AZUL, 0.45, 14)
    A.mancha(lambda d, s: d.polygon([(60, 150), (110, 100), (370, 100), (410, 150)], fill=255), TERRA, 0.8, 5)
    A.mancha(lambda d, s: d.rectangle((70, 150, 400, 226), fill=255), AREIA, 0.16, 4)
    for x in (110, 190, 300, 360): A.mancha(lambda d, s, x=x: d.rectangle((x, 172, x + 22, 198), fill=255), SOL, 0.9, 2)
    A.mancha(lambda d, s: d.ellipse((20, 214, w - 10, 280), fill=255), OLIVA, 0.55, 10)
    A.traco([(70, 226), (70, 150), (110, 100), (370, 100), (410, 150), (400, 226)]).traco([(60, 150), (412, 150)])
    A.traco([(244, 226), (244, 168), (272, 168), (272, 226)])
    for x in (110, 190, 300, 360): A.traco([(x, 172), (x + 22, 172), (x + 22, 198), (x, 198)], 1.8, True, 0.8)
    A.traco([(40, 228), (430, 228)], 2)
    for x, y in ((392, 52), (60, 44), (230, 30)): A.traco([(x - 5, y), (x + 5, y)], 1.6).traco([(x, y - 5), (x, y + 5)], 1.6)
    return A.mult()


def lume(w=340, h=340):
    A = Aguarela(w, h, 12)
    A.mancha(lambda d, s: d.polygon([(170, 40), (215, 120), (236, 190), (170, 222), (104, 190), (128, 120)], fill=255), SOL, 0.9, 10)
    A.mancha(lambda d, s: d.polygon([(170, 110), (198, 170), (170, 214), (142, 170)], fill=255), TERRA, 0.75, 8)
    A.mancha(lambda d, s: d.pieslice((60, 130, 280, 310), 0, 180, fill=255), CINZA, 0.6, 6)
    A.traco([(58, 220), (282, 220)]).elipse(170, 220, 112, 92, 0, 180)
    A.traco([(120, 300), (104, 326)]).traco([(220, 300), (236, 326)])
    A.traco([(170, 52), (196, 110), (212, 168)], 1.8).traco([(170, 52), (146, 112), (130, 168)], 1.8)
    for x, y in ((90, 80), (250, 66), (270, 130)): A.mancha(lambda d, s, x=x, y=y: d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=255), TERRA, 0.8, 2)
    return A.mult()


def copos(w=300, h=340):
    A = Aguarela(w, h, 13)
    for cx, inc in ((105, -1), (195, 1)):
        top = [(cx - 34 + inc * 14, 60), (cx + 34 + inc * 14, 60)]; bot = (cx, 190)
        A.mancha(lambda d, s, top=top, bot=bot, cx=cx: d.polygon([top[0], top[1], (cx + 10, 176), (cx - 10, 176)], fill=255), SOL, 0.7, 4)
        A.traco([top[0], (cx - 9, 180), bot, (cx + 9, 180), top[1]]).traco([top[0], top[1]], 2)
        A.traco([bot, (cx - inc * 6, 290)]).traco([(cx - inc * 6 - 30, 292), (cx - inc * 6 + 30, 292)])
    for x, y, r in ((150, 30, 6), (128, 18, 4), (176, 14, 4), (150, 100, 3)): A.mancha(lambda d, s, x=x, y=y, r=r: d.ellipse((x - r, y - r, x + r, y + r), fill=255), ROSA if r > 4 else AGUA, 0.8, 1)
    A.traco([(150, 44), (150, 60)], 1.6).traco([(142, 52), (158, 52)], 1.6)
    return A.mult()


def flor(w, h, cores, seed, r=None, n=24):
    A = Aguarela(w, h, seed); A.salpico(w / 2, h / 2, r or min(w, h) * 0.42, cores, n, seed); return A.mult()


def pincelada(cor, seed, w=170, h=96):
    A = Aguarela(w, h, seed)
    A.mancha(lambda d, s: d.rounded_rectangle((14, 18, w - 14, h - 18), 22, fill=255), cor, 0.9, 7, 0.7)
    return A.mult()


def ponto(cor, seed, r=20):
    A = Aguarela(r * 3, r * 3, seed); A.mancha(lambda d, s: d.ellipse((r * .5, r * .5, r * 2.5, r * 2.5), fill=255), cor, 0.85, 3); return A.mult()


def mapa(w=960, h=780):
    """mapa desenhado à mão da festa: lagos, casas, lume, lançamento do fogo"""
    A = Aguarela(w, h, 21)
    A.mancha(lambda d, s: d.ellipse((30, 250, 930, 740), fill=255), OLIVA, 0.28, 24)
    # lago pequeno e lago grande
    A.mancha(lambda d, s: d.ellipse((60, 430, 330, 560), fill=255), AZUL, 0.75, 9)
    lg = [(360, 400), (470, 330), (650, 310), (760, 360), (770, 450), (690, 520), (520, 540), (400, 500)]
    A.mancha(lambda d, s: d.polygon(lg, fill=255), AZUL, 0.8, 10)
    A.mancha(lambda d, s: d.line([(780, 350), (810, 440), (740, 540)], fill=255, width=26), AREIA, 0.8, 6)
    # casas (telhados)
    c1 = [(330, 560), (650, 590), (640, 640), (320, 608)]; c2 = [(470, 650), (640, 668), (632, 720), (462, 700)]
    A.mancha(lambda d, s: d.polygon(c1, fill=255), TERRA, 0.85, 4); A.mancha(lambda d, s: d.polygon(c2, fill=255), TERRA, 0.85, 4)
    A.traco(c1, 2.2, True).traco(c2, 2.2, True)
    # lume no terraço
    A.mancha(lambda d, s: d.ellipse((268, 566, 304, 602), fill=255), SOL, 0.95, 2).elipse(286, 584, 24, 24, larg=2)
    # oliveiras
    for x, y in ((840, 560), (880, 610), (800, 630), (860, 680), (760, 690), (905, 520), (120, 640), (190, 690), (90, 330), (180, 300)):
        A.mancha(lambda d, s, x=x, y=y: d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=255), OLIVA, 0.8, 3)
    # caminhos tracejados
    A.tracejado([(286, 610), (300, 690), (420, 735), (700, 745), (840, 730)]).tracejado([(330, 560), (360, 520), (400, 505)])
    # lançamento e fogo
    A.traco([(756, 346), (772, 362)], 2.4).traco([(772, 346), (756, 362)], 2.4)
    A.tracejado([(764, 340), (752, 270), (745, 215)], 2, 14)
    A.salpico(740, 130, 105, [ROSA, LILAS, AGUA, SOL], 22, 5)
    A.traco([(70, 250), (120, 236), (200, 244), (330, 232), (520, 240), (640, 232), (900, 250)], 1.6)   # horizonte
    return A.mult()


if __name__ == '__main__':
    import sys
    fr = np.full((1100, 1900, 3), PAPEL, np.uint8)
    aplica(fr, casa(), (20, 20)); aplica(fr, lume(), (500, 10)); aplica(fr, copos(), (860, 10)); aplica(fr, flor(360, 360, [ROSA, LILAS, SOL], 3), (1170, 0))
    aplica(fr, mapa(), (20, 330) if False else (480, 300)); aplica(fr, flor(300, 300, [AGUA, AZUL], 4), (1560, 20))
    for k, c in enumerate([ROSA, AGUA, LILAS, PRATA]): aplica(fr, pincelada(c, 30 + k), (20 + k * 0, 380 + k * 100))
    aplica(fr, flor(300, 300, [ROSA, LILAS, SOL], 3), (150, 500), 0.5)
    Image.fromarray(fr).save('/home/claude/pa/test/ilus.jpg', quality=90)
