# EP 05 — Caça ao Fantasma: 17 em tamanho de cinema (lado, costas e gesto), telhados, ruas da perseguição, escadaria e objetos. Grava temporada-1/ep-05-caca-ao-fantasma/dados.js
import json, random
from rua3 import *
from mapas import novo as tela, xadrez, borda
SW, SH = 230, 230; F_ = lambda a: (math.sin(math.radians(a)), math.cos(math.radians(a)))
def lado17(tx=0, tr=0, cb=0, pn=((0, 0), (0, 0)), br=((0, 0), (0, 0)), hy=128, hx=112, volta=0, mao=0):
    """Vista de lado, olhando para a direita. Ângulos em graus a partir de 'para baixo'; + = para a frente. pn/br: (perto, longe), cada um (coxa, canela) ou (braço, antebraço)."""
    s = Des(SW, SH); s.lim = 120; u = F_(tr); om = (hx + u[0] * 52, hy - u[1] * 52)
    def perna(k, b):
        a, c = pn[k]; A, C = F_(a), F_(c); j = (hx + A[0] * 41, hy + A[1] * 41); p = (j[0] + C[0] * 38, j[1] + C[1] * 38); n = (C[1], -C[0])
        s.lin([(hx, hy), j], [21, 16.5], C7, base=b); s.lin([j, p], [16, 11.4], C7, base=b, linha=0); s.lin([(j[0] - C[0] * 4 + n[0] * 6, j[1] - C[1] * 4 + n[1] * 6), (j[0] + C[0] * 5 + n[0] * 5, j[1] + C[1] * 5 + n[1] * 5)], 1.1, '#454858', linha=0)
        s.lin([(p[0] - C[0] * 7, p[1] - C[1] * 7), p], 13.4, BT, base=b); q = lambda x, y: (p[0] + n[0] * x + C[0] * y, p[1] + n[1] * x + C[1] * y); s.pol([q(-7.4, -3), q(6, -4), q(16, 4), q(17, 9.4), q(-7, 9.4), q(-9, 4)], BT, base=b + .06); s.lin([q(-7, 8.8), q(16, 8.8)], 1.8, '#3e3c48', linha=0)
    def braco(k, b):
        a, c = br[k]; A, C = F_(a), F_(c); o = (om[0] - u[0] * 5, om[1] + u[1] * 5); j = (o[0] + A[0] * 28, o[1] + A[1] * 28); p = (j[0] + C[0] * 25, j[1] + C[1] * 25); s.lin([o, j], [17, 13.6], J7, base=b); s.lin([j, p], [13.6, 10], J7, base=b, linha=0); n = (C[1], -C[0]); [s.lin([(j[0] + n[0] * 5 + C[0] * q, j[1] + n[1] * 5 + C[1] * q), (j[0] - n[0] * 3 + C[0] * (q + 1), j[1] - n[1] * 3 + C[1] * (q + 1))], .9, '#454858', linha=0) for q in (-2, 3)]
        s.lin([(p[0] - n[0] * 4.4, p[1] - n[1] * 4.4), (p[0] + n[0] * 4.4, p[1] + n[1] * 4.4)], 3.4, '#3c4050'); h = (p[0] + C[0] * 6.4, p[1] + C[1] * 6.4); s.eli(h[0], h[1], 5.8, 5.8, LV, base=b + .1); [s.lin([(h[0] + n[0] * q, h[1] + n[1] * q), (h[0] + n[0] * q * 1.3 + C[0] * (9 if mao else 5.6), h[1] + n[1] * q * 1.3 + C[1] * (9 if mao else 5.6))], 2.6, LV, linha=0) for q in (-3, 0, 3)]
    braco(1, -.26); perna(1, -.24); perna(0, .02)
    R = lambda P: [(hx + (a * u[1] - b * -u[0]), hy + (a * u[0] * 1 + b * u[1])) for a, b in P]  # a = para a frente, b = para baixo no tronco reto
    R = lambda P: [(hx + a * u[1] - b * u[0], hy + a * u[0] + b * u[1]) for a, b in P]
    s.pol(R([(-13, -58), (-19, -48), (-17, -24), (-14, 6), (13, 6), (17, -24), (17, -46), (11, -58)]), J7, suave=0); s.pol(R([(-14, -4), (13, -4), (14, 8), (-15, 8)]), J8, linha=0); s.lin(R([(-14, -3), (13, -3)]), 1, '#14141a', linha=0); s.lin(R([(14.6, -46), (12, 6)]), 1.8, '#5a5f78', linha=0); s.lin(R([(4, -14), (10, -4)]), 1.3, '#4c5064', linha=0); s.lin(R([(-8, -40), (4, -34)]), 1, '#3e4250', linha=0)
    # cabeça de lado
    ca = tr * .55 + cb; v = F_(ca); nx, ny = om[0] + u[0] * 5, om[1] - u[1] * 5; e = -1 if volta else 1; H = lambda P: [(nx + e * a * v[1] - b * v[0], ny + e * a * v[0] + b * v[1]) for a, b in P]
    s.pol(H([(-14, 6), (-21, -8), (-21, -28), (-12, -42), (3, -45), (15, -38), (19, -26), (17, -8), (14, 5), (4, 10)]), J7, suave=1); s.pol(H([(3, -36), (13, -33), (17.4, -24), (16, -6), (9, 1), (4, -6), (1, -20)]), '#100e15', suave=1, chapado=1, linha=0)
    s.pol(H([(6, -27), (17, -27), (18.6, -19), (20, -14), (17, -10), (6, -12)]), P7, linha=0); s.pol(H([(5, -15), (17, -17), (21, -13), (19, -4), (10, 0), (5, -4)]), '#1c1d26'); s.lin(H([(6, -14), (18, -15.4)]), .9, '#4c5064', linha=0)
    s.lin(H([(11, -21.6), (17, -21.6)]), 1.6, '#16121a', linha=0); s.lin(H([(13, -19), (16, -19)]), 2.2, '#8494a8', linha=0); s.lin(H([(14.6, -19.4), (15.6, -19)]), 1.4, '#14141c', linha=0); s.pol(H([(3, -36), (12, -36), (18.6, -29), (19, -22), (14, -26), (11, -20), (8, -25), (6, -13), (2, -24)]), '#20212c'); s.lin(H([(6, -32), (14, -30)]), 1.2, '#565c78', linha=0); s.lin(H([(-8, -40), (4, -42.6), (14, -36), (17, -27)]), 2.2, '#3c3f4e', linha=0); s.pol(H([(-15, 2), (-4, 8), (10, 6), (14, 2), (12, 11), (-6, 13), (-15, 9)]), J8)
    braco(0, .04); return s.fim(cor='#0c0a12')
def corrida(i):
    p = i / 8 * math.tau; L = lambda q: (46 * math.sin(q) + 6, 46 * math.sin(q) + 6 - 26 - 48 * max(0, math.cos(q + .5))); B = lambda q: (-56 * math.sin(q) - 6, -56 * math.sin(q) + 74); return lado17(tr=17, cb=-8, pn=(L(p), L(p + math.pi)), br=(B(p), B(p + math.pi)), hy=126 - 5 * abs(math.sin(p + .5)))
POSE = dict(freia=dict(tr=-13, cb=4, pn=((44, 30), (16, -4)), br=((-40, -20), (52, 86)), hy=136), pe=dict(tr=1, pn=((4, 0), (-5, -7)), br=((-5, 8), (6, 16))), olha=dict(tr=1, volta=1, pn=((4, 0), (-5, -7)), br=((-5, 8), (6, 16))), agacha=dict(tr=46, cb=-26, pn=((78, -34), (52, -62)), br=((-64, -48), (-44, -26)), hy=158, hx=100), impulso=dict(tr=24, cb=-14, pn=((-34, -46), (82, -8)), br=((128, 150), (-70, -40)), hy=122), voo=dict(tr=28, cb=-16, pn=((78, 46), (-52, -84)), br=((112, 96), (-96, -112)), hy=122, mao=1), bola=dict(tr=62, cb=16, pn=((128, -18), (112, -30)), br=((74, 22), (62, 10)), hy=128, hx=92), abre=dict(tr=12, cb=2, pn=((36, 4), (-14, -44)), br=((-116, -128), (104, 122)), hy=122, mao=1), pousa=dict(tr=52, cb=-30, pn=((94, -28), (40, -84)), br=((34, 14), (-104, -118)), hy=166, hx=98, mao=1), ergue=dict(tr=30, cb=-12, pn=((60, -18), (24, -36)), br=((16, 40), (-30, -8)), hy=146, hx=104))
ORD = list(POSE)
# ---- de costas e o gesto de despedida ----
def corpo_pe(k=0, on=0, costas=0):  # parado de frente ou de costas; k = quanto a mão subiu, on = inclinação da mão
    s = Des(W7, H7); s.lim = 120; x = X
    for d in (-1, 1): s.lin([(x + d * 11, 160), (x + d * 13, 206)], [24, 18.6], C7); s.lin([(x + d * 13, 206), (x + d * 13, 251)], [18.2, 14], C7, linha=0); s.lin([(x + d * 13, 243), (x + d * 13, 253)], 15.4, BT); s.pol([(x + d * 13 - 8.4, 251), (x + d * 13 + 8.4, 251), (x + d * 14 + 9.4, 261), (x + d * 14 + 6, 265), (x + d * 14 - 6, 265), (x + d * 14 - 9.4, 261)], BT, suave=1); s.lin([(x + d * 13 - 5, 208), (x + d * 13 + 4, 209.4)], 1, '#3c3e4c', linha=0)
    def braco(d, k):
        o = (x + d * 32.4, 96); a = (x + d * 41.6, 128); m = (x + d * 40, 158); e2 = (x + d * (41.6 + 5 * k), 128 - 1 * k); g = (a[0] + (x + d * 49 - a[0]) * 0, 0); th = math.radians(180 * 0 + 4 - 150 * k); M = (e2[0] + d * math.sin(math.radians(150 * k)) * 12 * (1 if k else 0), e2[1] + 30 * math.cos(math.radians(158 * k))); M = m if not k else M
        s.lin([o, e2], [20, 17], J7, linha=0); s.lin([e2, M], [16.8, 12.6], J7, linha=1 if k > .5 else 0); s.lin([(o[0] - d * 9.6, 108), (e2[0] - d * 8, e2[1] + 1)], 1.3, '#0e0d13', linha=0); [s.lin([(e2[0] - d * 5, e2[1] + q), (e2[0] + d * 3, e2[1] + q + 1.6)], .9, '#3a3d4a', linha=0) for q in (-2, 3)]
        dx, dy = M[0] - e2[0], M[1] - e2[1]; n = max(1, math.hypot(dx, dy)); dx /= n; dy /= n; dx += on * .35; s.lin([(M[0] - dy * 5.4, M[1] + dx * 5.4), (M[0] + dy * 5.4, M[1] - dx * 5.4)], 4, '#3c4050'); h = (M[0] + dx * 8, M[1] + dy * 8); s.eli(h[0], h[1], 7, 7.6, LV, base=.1)
        if k > .7:  # dois dedos erguidos, os outros recolhidos
            for q, t in ((-1, 12), (1, 12.6)): s.lin([(h[0] + q * 2.4, h[1] - 3), (h[0] + q * 2.6 + dx * t, h[1] + dy * t)], 4, LV)
            s.lin([(h[0] - 5, h[1] + 1), (h[0] + 4, h[1] + 2)], 1, '#3a3a46', linha=0)
        else: [s.lin([(h[0] - 4 + q * 2.8, h[1] + .4), (h[0] - 3.6 + q * 2.6, h[1] + 6)], .9, '#3a3a46', linha=0) for q in range(4)]
    braco(-1, 0) if not k else None; braco(1, 0)
    s.pol([(x - 18, 80), (x - 35, 88), (x - 37, 104), (x - 30, 134), (x - 28, 166), (x + 28, 166), (x + 30, 134), (x + 37, 104), (x + 35, 88), (x + 18, 80)], J7); s.pol([(x - 27, 150), (x + 27, 150), (x + 28.4, 167), (x - 28.4, 167)], J8, linha=0); s.lin([(x - 27, 151), (x + 27, 151)], 1, '#14141a', linha=0)
    if costas: s.lin([(x, 100), (x, 149)], 1, '#14141a', linha=0); s.lin([(x - 28, 104), (x + 28, 104)], 1, '#393c49', linha=0); s.pol([(x - 25, 74), (x + 25, 74), (x + 22, 92), (x, 102), (x - 22, 92)], J8)
    else: [s.lin([(x + d * 11, 134), (x + d * 22, 146)], 1.4, '#4c5064', linha=0) for d in (-1, 1)]; s.lin([(x, 92), (x, 166)], 2, '#5a5f78', linha=0); s.eli(x, 106, 1.5, 2.6, '#a8acc0', linha=0); s.pol([(x - 25, 76), (x - 12, 86), (x, 95), (x + 12, 86), (x + 25, 76), (x + 21, 90), (x + 6, 104), (x, 107), (x - 6, 104), (x - 21, 90)], J8)
    if k: braco(-1, k)
    return s.fim(cor='#0c0a12')
def nuca(v=0):  # cabeça de costas; v = 1 virada, mostrando o perfil
    s = Des(W7, 110); s.lim = 120; x, y = X, 48
    if v: s.pol([(x + 20, y + 30), (x + 28, y + 6), (x + 26, y - 16), (x + 14, y - 33), (x - 4, y - 37), (x - 19, y - 28), (x - 25, y - 12), (x - 24, y + 8), (x - 18, y + 24), (x - 6, y + 36), (x + 10, y + 36)], J7, suave=1); s.pol([(x - 10, y - 26), (x - 20, y - 20), (x - 23, y - 6), (x - 21, y + 12), (x - 13, y + 20), (x - 8, y + 6), (x - 6, y - 10)], '#100e15', suave=1, chapado=1, linha=0); s.pol([(x - 11, y - 10), (x - 22, y - 9), (x - 24, y - 1), (x - 26, y + 5), (x - 22, y + 9), (x - 11, y + 8)], P7, linha=0); s.pol([(x - 10, y + 6), (x - 23, y + 3), (x - 27, y + 8), (x - 25, y + 19), (x - 14, y + 23), (x - 9, y + 16)], '#1c1d26'); s.lin([(x - 14, y - 2), (x - 22, y - 2)], 2, '#16121a', linha=0); s.lin([(x - 16, y + 1), (x - 20, y + 1)], 2.8, '#8494a8', linha=0); s.lin([(x - 19, y + .6), (x - 20, y + 1)], 1.8, '#14141c', linha=0); s.pol([(x - 5, y - 27), (x - 16, y - 24), (x - 24, y - 12), (x - 24, y - 4), (x - 18, y - 10), (x - 14, y - 2), (x - 11, y - 10), (x - 8, y + 4), (x - 5, y - 12)], '#20212c'); s.lin([(x - 9, y - 20), (x - 18, y - 16)], 1.3, '#565c78', linha=0); s.lin([(x + 8, y - 34), (x + 20, y - 20), (x + 23, y)], 1.6, '#3c3f4e', linha=0)
    else: s.pol([(x - 23, y + 30), (x - 28, y + 8), (x - 27, y - 14), (x - 17, y - 32), (x, y - 38), (x + 17, y - 32), (x + 27, y - 14), (x + 28, y + 8), (x + 23, y + 30), (x + 10, y + 37), (x - 10, y + 37)], J7, suave=1); s.lin([(x, y - 34), (x + 1, y + 30)], 1.4, '#14141a', linha=0); s.lin([(x - 16, y - 26), (x - 22, y - 8), (x - 21, y + 10)], 1.6, '#3c3f4e', linha=0); s.lin([(x - 14, y + 24), (x, y + 30), (x + 14, y + 24)], 1.4, '#16161d', linha=0)
    return s.fim(cor='#0c0a12')
def rostos():  # olhos de 17: frente, fechado, para o lado (os dois), semicerrado
    o = [cabeca17(0), cabeca17(1)]
    for q in (-2, 2, 9):
        A = cabeca17(0).copy(); x, y = X, 48
        for d in (-1, 1):
            e = int(round(x + d * 8.4))
            for a in range(-4, 5):
                for b in range(1, 5):
                    if abs(a) == 4 and b in (1, 4): continue
                    A[y + b, e + a] = (*hexc('#dcdce4' if b > 1 else '#c8c8d2'), 255)
            w = 0 if q == 9 else q
            for a in range(-2, 2):
                for b in range(0, 5): A[y + b, e + a + w] = (*hexc('#788498' if b > 1 else '#3c4456'), 255)
            for a in (-1, 0):
                for b in (1, 2): A[y + b, e + a + w] = (*hexc('#14141c'), 255)
            for a in range(-5, 6): A[y + (abs(a) > 4), e + a] = (*hexc('#16121a'), 255)
            if q == 9:
                for a in range(-4, 5): A[y + 1, e + a] = (*hexc('#16121a'), 255); A[y, e + a] = (*hexc('#d8b8a4'), 255); A[y - 1, e + a] = (*hexc('#d8b8a4'), 255); A[y + 4, e + a] = (*hexc('#d8b8a4'), 255)
        fr = cabeca17(0); m = (np.abs(fr[..., :3].astype(int) - np.array(hexc('#20212c'))).sum(-1) < 90) & (np.arange(110)[:, None] < y + 2) & (np.arange(110)[:, None] > y - 6); o.append(A)
    return o
# ---- céu, cidade e telhados vistos de lado ----
def poente():
    w, h = 900, 360; A = np.zeros((h, w, 3)); C = [(0, '#1c1d3c'), (.3, '#3a3258'), (.55, '#7c4a5c'), (.74, '#c4705c'), (.88, '#e8a468'), (1, '#f4c484')]
    for y in range(h):
        t = y / (h - 1)
        for (a, c), (b, d) in zip(C, C[1:]):
            if a <= t <= b: A[y] = mist(hexc(c), hexc(d), (t - a) / (b - a)); break
    A = np.round(A / 5) * 5; im = Image.fromarray(np.clip(A, 0, 255).astype('uint8')); im = mancha(im, 560, 292, 260, 130, '#ffb070', .5); g = ImageDraw.Draw(im); g.ellipse([522, 246, 598, 322], fill=hexc('#ffe2a8')); g.ellipse([530, 254, 590, 314], fill=hexc('#fff2cc')); r = random.Random(8)
    for _ in range(26):
        x, y = r.randrange(w), r.randrange(60, 270); L = r.randrange(60, 220); c = mist(hexc('#5c3c5c'), hexc('#f0a878'), y / 300)
        for k in range(3): g.ellipse([x + k * 16 - L / 2 * (1 - k * .2), y + k * 3, x + k * 10 + L / 2 * (1 - k * .2), y + k * 3 + 4], fill=c)
    [g.point((r.randrange(w), r.randrange(70)), fill=hexc('#c8c4e0')) for _ in range(50)]; return im
def perfil():
    w, h = 1300, 260; im = Image.new('RGBA', (w, h)); g = ImageDraw.Draw(im); r = random.Random(3)
    for cor_, jan, y0, dy, l0 in (('#6c4458', '#a8705c', 90, 60, 40), ('#3c2c48', '#d89860', 130, 70, 54)):
        x = -10
        while x < w:
            l = r.randrange(l0 - 10, l0 + 40); y = y0 + r.randrange(-dy, dy); g.rectangle([x, y, x + l, h], fill=hexc(cor_)); g.line([(x + l, y), (x + l, h)], fill=mist(hexc(cor_), hexc('#f0a070'), .4))
            if r.random() < .4: g.rectangle([x + l // 2 - 1, y - r.randrange(10, 34), x + l // 2, y], fill=hexc(cor_))
            for a in range(int(x) + 5, int(x + l) - 5, 8):
                for b in range(y + 8, h, 11):
                    if r.random() < .28: g.rectangle([a, b, a + 2, b + 4], fill=hexc(jan))
            x += l + r.randrange(-6, 10)
    return im
def telhados():
    w, h = 1560, 900; im = Image.new('RGBA', (w, h)); g = ImageDraw.Draw(im); r = random.Random(12); R = lambda x, y, a, b, c: g.rectangle([x, y, x + a - 1, y + b - 1], fill=hexc(c))
    def predio(x0, x1, y0, c, ce, jx, jy):
        R(x0, y0, x1 - x0, h - y0, c); [R(x0, y, x1 - x0, 1, ce) for y in range(y0 + 26, h, 9)]
        for i, y in enumerate(range(y0 + 44, h, jy)):
            R(x0, y + 46, x1 - x0, 5, ce)
            for x in range(x0 + 24, x1 - 40, jx):
                on = r.random() < .34; R(x - 3, y - 3, 34, 42, '#2a2430'); R(x, y, 28, 36, '#e8b068' if on else '#3c3a54'); R(x + 13, y, 2, 36, '#2a2430'); R(x, y + 16, 28, 2, '#2a2430'); R(x - 4, y + 38, 36, 4, '#a09098')
                if on and r.random() < .5: R(x + 2, y + 2, 8, 32, '#c88850')
                elif not on: g.polygon([(x + 3, y + 14), (x + 11, y + 2), (x + 13, y + 2), (x + 5, y + 14)], fill=hexc('#7c7490'))
        R(x1 - 5, y0, 5, h - y0, '#c8805c'); R(x0, y0 - 2, x1 - x0, 22, '#4c4454'); R(x0, y0 - 2, x1 - x0, 3, '#c09088'); R(x0, y0 + 18, x1 - x0, 4, '#28222e')
    def mureta(x, y): R(x - 16, y - 16, 20, 18, '#6c6070'); R(x - 18, y - 20, 24, 5, '#b89088'); R(x + 1, y - 16, 3, 18, '#d8946c')
    def casinha(x, y, L, A, porta, ab=0): R(x, y - A, L, A, '#544a5c'); R(x - 4, y - A - 6, L + 8, 8, '#74687c'); R(x - 4, y - A - 6, L + 8, 2, '#c89c90'); R(x + L - 4, y - A, 4, A, '#c8805c'); R(porta - 3, y - 70, 42, 70, '#1c1822'); R(porta, y - 67, 36, 67, '#0c0a10' if ab else '#7c4c44'); (None if ab else R(porta + 28, y - 34, 4, 5, '#e8c890')); R(porta + 12, y - 84, 14, 7, '#fff0c0'); [R(x + 6, v, L - 14, 1, '#463e4e') for v in range(y - A + 8, y - 4, 8)]
    predio(0, 640, 340, '#5c4650', '#4e3c48', 62, 78); predio(900, 1560, 520, '#4c4a60', '#403e54', 66, 78)
    casinha(60, 340, 120, 106, 120); casinha(1290, 520, 130, 96, 1296, 1); mureta(636, 340); mureta(918, 520)
    for x, y in ((250, 340), (1130, 520)): R(x, y - 30, 58, 30, '#6c7080'); R(x, y - 30, 58, 3, '#c8b0a8'); [R(x + 6, v, 30, 2, '#40424e') for v in range(y - 24, y - 6, 5)]; g.ellipse([x + 39, y - 23, x + 53, y - 9], fill=hexc('#2c2e38')); R(x + 4, y - 2, 6, 3, '#2a2430'); R(x + 48, y - 2, 6, 3, '#2a2430')
    X, Y = 360, 340; [R(X + d, Y - 46, 4, 46, '#40343c') for d in (4, 52)]; R(X, Y - 104, 60, 60, '#7c5040'); [R(X, v, 60, 2, '#54342c') for v in (Y - 92, Y - 74, Y - 56)]; [R(v, Y - 104, 1, 60, '#64402f') for v in range(X + 8, X + 60, 9)]; g.polygon([(X - 4, Y - 104), (X + 64, Y - 104), (X + 30, Y - 124)], fill=hexc('#4c3a44')); R(X + 54, Y - 104, 6, 60, '#c8805c')
    for x, y, a in ((30, 340, 90), (220, 340, 64), (1480, 520, 84)): R(x, y - a, 2, a, '#2c2632'); [R(x - 9 + k * 2, y - a + 8 + k * 10, 20 - k * 4, 2, '#2c2632') for k in range(3)]
    A = np.asarray(im).copy(); v = np.clip((np.arange(h) - 420) / 480, 0, 1)[:, None, None]; A[..., :3] = (A[..., :3] * (1 - v * .72) + np.array([30, 22, 44]) * v * .72).astype('uint8'); return Image.fromarray(A)
def queda():  # olhando para baixo, por cima do vão
    w, h = 900, 560; im = Image.new('RGB', (w, h), hexc('#22202e')); g = ImageDraw.Draw(im); r = random.Random(5); P = lambda p, c: g.polygon(p, fill=hexc(c)); y0, y1 = -40, h + 40; a, b = 372, 512  # rua entre a e b
    P([(a, y0), (b, y0), (b, y1), (a, y1)], '#2e2f3c'); P([(a, y0), (a + 22, y0), (a + 22, y1), (a, y1)], '#4a4858'); P([(b - 22, y0), (b, y0), (b, y1), (b - 22, y1)], '#4a4858'); [g.rectangle([(a + b) // 2 - 1, y, (a + b) // 2 + 1, y + 12], fill=hexc('#b0a070')) for y in range(-6, h, 26)]
    for x, y, c in ((400, 60, '#a83c44'), (400, 210, '#c8c4cc'), (468, 130, '#3c5478'), (468, 330, '#8c8890'), (400, 430, '#4c4c5c'), (468, 480, '#b88040')): g.rectangle([x, y, x + 13, y + 26], fill=hexc(c)); g.rectangle([x + 2, y + 6, x + 11, y + 11], fill=hexc('#1c2030')); g.rectangle([x + 2, y + 18, x + 11, y + 22], fill=hexc('#1c2030')); g.rectangle([x + 1, y + (24 if x < 430 else 0), x + 3, y + (26 if x < 430 else 1)], fill=hexc('#ffe0a0')); g.rectangle([x + 10, y + (24 if x < 430 else 0), x + 12, y + (26 if x < 430 else 1)], fill=hexc('#ffe0a0'))
    [g.ellipse([x, y, x + 3, y + 3], fill=hexc('#d8c8b8')) for x, y in ((380, 150), (384, 320), (498, 90), (500, 260), (380, 500))]
    for x0, x1, c, k in ((232, a, '#5c4650', 1), (620, b, '#4c4a60', 1)):  # paredes em perspectiva
        n = 9; m = h / 2
        for i in range(n):
            t0, t1 = 1 - (1 - i / n) ** 1.5, 1 - (1 - (i + 1) / n) ** 1.5; A0, A1 = x0 + (x1 - x0) * t0, x0 + (x1 - x0) * t1; e0, e1 = 1.5 - .5 * t0, 1.5 - .5 * t1; co = mist(hexc(c), hexc('#1c1828'), t0 * .75); g.polygon([(A0, m - m * 1.6 * e0), (A1, m - m * 1.6 * e1), (A1, m + m * 1.6 * e1), (A0, m + m * 1.6 * e0)], fill=co); g.line([(A0, 0), (A0, h)], fill=mist(co, (240, 170, 130), .25))
            for q in range(-9, 10):
                Y0, Y1 = m + q * 46 * e0, m + q * 46 * e1; d0, d1 = 24 * e0, 24 * e1; f = .2; g.polygon([(A0 + (A1 - A0) * f, Y0 + 6), (A0 + (A1 - A0) * .8, Y1 + 6), (A0 + (A1 - A0) * .8, Y1 + d1), (A0 + (A1 - A0) * f, Y0 + d0)], fill=mist(hexc('#e8b068' if r.random() < .3 else '#34324a'), hexc('#1c1828'), t0 * .5))
    for x0, x1, c, e in ((0, 232, '#6c6070', 232), (620, w, '#5c586c', 620)):
        g.rectangle([x0, 0, x1, h], fill=hexc(c)); [g.line([(x0, y), (x1, y)], fill=hexc('#5e5364' if x0 == 0 else '#504c60')) for y in range(0, h, 40)]; [g.line([(x, 0), (x, h)], fill=hexc('#5e5364' if x0 == 0 else '#504c60')) for x in range(x0 + 20, x1, 40)]; q = e - 18 if x0 == 0 else e; g.rectangle([q, 0, q + 18, h], fill=hexc('#a08480')); g.line([(q, 0), (q, h)], fill=hexc('#dcb8a4'), width=2); g.line([(q + 17, 0), (q + 17, h)], fill=hexc('#4c404c'), width=2)
    g.rectangle([60, 90, 130, 150], fill=hexc('#7c8090')); g.ellipse([74, 98, 116, 140], fill=hexc('#34363f')); g.rectangle([740, 380, 820, 470], fill=hexc('#7c8090')); g.ellipse([754, 396, 806, 448], fill=hexc('#34363f')); return im
# ---- o percurso ----
def percurso():
    w, h = 3420, 430; r = random.Random(21); im, g = tela(w, h, '#3c3c48'); S = [[0, 0, w, 150], [0, h - 8, w, h]]; R = lambda x, y, a, b, c: R_(g, x, y, a, b, c)
    # rua de apartamentos
    R(0, 150, 1000, 100, '#7c7680'); [g.line([(x, 150), (x, 250)], fill=hexc('#6c6672')) for x in range(0, 1000, 34)]; [g.line([(0, y), (1000, y)], fill=hexc('#6c6672')) for y in (184, 218)]; R(0, 248, 1000, 5, '#a8a0a4'); R(0, 253, 1000, 6, '#2c2a36'); R(0, 259, 1000, 126, '#403f4c'); [R(x, 320, 46, 4, '#b8a878') for x in range(10, 1000, 92)]; R(0, 385, 1000, 5, '#a8a0a4'); R(0, 390, 1000, 40, '#6c6672'); [R(520 + k * 14, 262, 8, 120, '#b8b0b0') for k in range(6)]
    for _ in range(1500): g.point((r.randrange(1000), r.randrange(260, 384)), fill=hexc(r.choice(['#4a4956', '#363542'])))
    def fachada(x0, x1, c, ce, tol=None):
        R(x0, 0, x1 - x0, 150, c); [R(x0, y, x1 - x0, 1, ce) for y in range(4, 146, 6)]; [g.line([(x + (y // 6 % 2) * 7, y), (x + (y // 6 % 2) * 7, y + 5)], fill=hexc(ce)) for y in range(4, 140, 6) for x in range(x0, x1 - 8, 14)]; R(x1 - 3, 0, 3, 150, ce); R(x0, 142, x1 - x0, 8, '#2c2832')
        n = (x1 - x0) // 70; q = (x1 - x0 - n * 70) // 2
        for i in range(n):
            x = x0 + q + i * 70 + 18
            for y in (10,): on = r.random() < .5; R(x - 3, y - 3, 40, 46, '#2a2430'); R(x, y, 34, 40, '#e0ac68' if on else '#3c4260'); R(x + 16, y, 2, 40, '#2a2430'); R(x, y + 18, 34, 2, '#2a2430'); R(x - 5, y + 42, 44, 4, '#a89c9c'); (R(x + 2, y + 2, 10, 36, '#b87c50') if on else None); R(x - 2, y + 34, 38, 3, '#28242e') if r.random() < .5 else None
            if i == n // 2: R(x - 6, 74, 46, 76, '#241e28'); R(x - 2, 78, 38, 72, '#6c3c34'); R(x + 3, 84, 28, 26, '#e8c080'); R(x + 16, 78, 2, 72, '#4c2a26'); R(x - 12, 66, 58, 8, tol or '#7c2c3c'); R(x - 12, 66, 58, 2, '#d8a090'); R(x - 8, 146, 50, 6, '#a8a0a4'); R(x + 27, 118, 3, 6, '#f0d890')
            else: R(x - 1, 82, 36, 42, '#2a2430'); R(x + 2, 85, 30, 36, '#3c4260' if r.random() < .6 else '#e0ac68'); [R(x + 2 + k * 7, 85, 1, 36, '#1c1a24') for k in range(5)]
    fachada(0, 260, '#6c4c48', '#5a3e3c'); fachada(260, 560, '#5c6070', '#4e5262', '#34506c'); fachada(560, 800, '#74624e', '#625240'); fachada(800, 1000, '#584858', '#4a3c4a', '#3c5c4c')
    # beco
    R(1000, 0, 450, 190, '#443a42'); [R(1000, y, 450, 1, '#372f36') for y in range(4, 188, 6)]; [g.line([(x + (y // 6 % 2) * 7, y), (x + (y // 6 % 2) * 7, y + 5)], fill=hexc('#372f36')) for y in range(4, 184, 6) for x in range(1000, 1444, 14)]; R(1000, 182, 450, 8, '#241f28'); R(1000, 190, 450, 150, '#34333e'); [g.line([(x, 190), (x + 10, 340)], fill=hexc('#2c2b35')) for x in range(1010, 1440, 60)]; R(1000, 340, 450, 90, '#241f28'); R(1000, 338, 450, 4, '#5c4e58'); [R(x, 30, 4, 152, '#5c5460') for x in (1080, 1300)]; [(R(x, 60, 40, 30, '#1c1a24'), R(x + 3, 63, 34, 24, '#c89858' if k else '#343850')) for k, x in enumerate((1130, 1220, 1360))]; S += [[1000, 0, 1450, 190], [1000, 340, 1450, h]]; [g.ellipse([x - 26, y - 6, x + 26, y + 6], fill=hexc('#46465a')) for x, y in ((1110, 300), (1330, 230))]
    # corredores do prédio
    R(1450, 0, 900, 180, '#7c6a5c'); [R(x, 0, 9, 180, '#746254') for x in range(1450, 2350, 18)]; R(1450, 124, 900, 4, '#4c3830'); R(1450, 128, 900, 52, '#5c4438'); [R(x, 132, 26, 40, '#50392f') for x in range(1456, 2340, 32)]; R(1450, 176, 900, 4, '#2c201e'); R(1450, 180, 900, 160, '#6c5444'); [(R(x, y, 48, 1, '#5a4538'), R(x + (y // 10 % 2) * 24, y, 1, 10, '#5a4538')) for y in range(180, 340, 10) for x in range(1450, 2350, 48)]; R(1450, 214, 900, 92, '#5c2c38'); R(1450, 214, 900, 3, '#b08858'); R(1450, 303, 900, 3, '#b08858'); [g.polygon([(x, 260), (x + 9, 252), (x + 18, 260), (x + 9, 268)], fill=hexc('#74404a')) for x in range(1470, 2340, 60)]; R(1450, 340, 900, 90, '#2a2226'); R(1450, 338, 900, 4, '#7c6a5c'); S += [[1450, 0, 2350, 180], [1450, 340, 2350, h]]
    for i, x in enumerate(range(1500, 2330, 118)):
        if abs(x - 1760) < 40 or abs(x - 2060) < 40: continue
        R(x - 4, 82, 52, 98, '#2c1c1a'); R(x, 86, 44, 94, '#8c5a40'); R(x + 5, 92, 34, 34, '#7a4c36'); R(x + 5, 134, 34, 38, '#7a4c36'); R(x + 36, 130, 4, 6, '#e8c878'); R(x + 14, 98, 16, 9, '#d8c8a0'); f = r.randrange(3); f == 0 and R(x + 2, 176, 40, 5, '#4c5c4c')
    for x in range(1476, 2340, 200): R(x, 60, 10, 16, '#4c3830'); R(x + 1, 52, 8, 12, '#ffe8b0')
    for x, y0, y1 in ((1760, 262, 338), (2060, 184, 258)):  # portas que obrigam a costurar
        for a, b in ((60, y0), (y1, h)):
            if b - a < 10: continue
            R(x, a, 16, b - a, '#3c2c2a'); R(x, a, 2, b - a, '#7c6458'); S.append([x, a if a > 60 else 0, x + 16, b])
        R(x, y0 - 40, 16, 40, '#6c584c'); R(x - 3, y0, 3, y1 - y0, '#b08858'); R(x + 16, y0, 3, y1 - y0, '#b08858')
    # pátio
    R(2350, 0, 550, 150, '#54505c'); [R(2350, y, 550, 1, '#474350') for y in range(6, 148, 8)]; [(R(x - 3, 24, 42, 52, '#2a2430'), R(x, 27, 36, 46, '#e0ac68' if k % 3 == 0 else '#3c4260'), R(x - 6, 78, 48, 5, '#a89c9c'), R(x - 6, 84, 48, 16, '#34303c'), [R(x - 4 + q * 7, 84, 1, 16, '#8c8490') for q in range(7)]) for k, x in enumerate(range(2380, 2880, 84))]; R(2350, 142, 550, 8, '#2c2832'); R(2350, 150, 550, 280, '#6c6864'); [R(x, y, 32, 32, r.choice(['#74706a', '#66625e', '#6e6a65'])) for x in range(2350, 2900, 33) for y in range(150, 430, 33)]
    for x, y, a, b in ((2560, 210, 110, 60), (2700, 330, 130, 56)): R(x - 4, y - 4, a + 8, b + 8, '#a09488'); R(x, y, a, b, '#3c4a38'); [g.line([(x + r.randrange(a), y + r.randrange(6, b)), (x + r.randrange(a), y + r.randrange(6, b))], fill=hexc('#4e5e46')) for _ in range(20)]; S.append([x, y, x + a, y + b])
    for x in (2350, 2890): R(x, 0, 14, 196, '#3c343c'); R(x, 326, 14, 110, '#3c343c'); R(x, 156, 14, 40, '#5c505c'); S += [[x, 0, x + 14, 196], [x, 326, x + 14, h]]
    # saguão
    R(2904, 0, 516, 170, '#6c6458'); R(2904, 0, 516, 12, '#3c3630'); [R(x, 12, 3, 158, '#5c554a') for x in range(2930, 3420, 56)]; R(2904, 120, 516, 50, '#4c4038'); R(2904, 118, 516, 3, '#b08858'); R(2904, 166, 516, 4, '#241c1c'); xadrez(g, 2904, 170, 3420, 422, '#8c8478', '#544e4c', 30); [(R(2960 + k * 22, 60, 18, 14, '#8c8c98'), R(2960 + k * 22, 78, 18, 14, '#8c8c98'), R(2966 + k * 22, 66, 6, 2, '#2c2c34'), R(2966 + k * 22, 84, 6, 2, '#2c2c34')) for k in range(5)]
    X = 3300; R(X - 34, 64, 68, 106, '#1c161a'); R(X - 28, 70, 56, 100, '#14101a'); [R(X - 28 + k * 2, 162 - k * 11, 56 - k * 4, 10, '#%02x%02x%02x' % tuple(int(v * (1 - k * .1)) for v in (124, 112, 104))) for k in range(8)]; R(X - 30, 46, 60, 14, '#24583c'); f = ImageFont.truetype(TTF[0], 14); g.fontmode = '1'; g.text((X - 24, 45), 'ESCADAS', font=f, fill=hexc('#c8f0d0')); S += [[2904, 0, X - 24, 170], [X + 24, 0, w, 170], [w - 10, 0, w, h]]; R(w - 10, 0, 10, h, '#2c2628')
    A = np.asarray(im).astype(float); xx = np.arange(w); fora = ((xx < 1450) | ((xx > 2360) & (xx < 2892)))[None, :, None]; k = np.where(fora, 1., 0.); A = A * (1 - k * .12) + np.array([228, 130, 88]) * k * .12; return Image.fromarray(np.clip(A, 0, 255).astype('uint8')), dict(w=w, h=h, s=[q for q in S if q[:2] != [0, 0] or q[2] != w] + [[0, 0, 1000, 150], [2350, 0, 2904, 150]])
def escadaria():
    w, h = 460, 1130; im, g = tela(w, h, '#2a2428'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); S = [[0, 0, 40, h], [w - 40, 0, w, h], [0, h - 20, w, h]]; R(0, 0, w, h, '#54483f'); [R(0, y, w, 1, '#4a3f38') for y in range(0, h, 7)]
    for k in range(5):
        y = 1010 - k * 220; R(40, y, 380, 96, '#7c7268'); [R(40 + a * 32, y, 1, 96, '#6a6158') for a in range(12)]; R(40, y + 47, 380, 1, '#6a6158'); R(40, y + 90, 380, 6, '#3c342f'); dire = k % 2 == 0; x = 250 if dire else 60; o = 60 if dire else 250
        if k < 4:
            R(40, y - 124, 380, 124, '#6c5c50'); [R(40, v, 380, 1, '#605146') for v in range(y - 120, y, 6)]; R(40, y - 8, 380, 8, '#2c2420'); R(o + 34, y - 92, 44, 84, '#241a18'); R(o + 38, y - 88, 36, 80, '#7c4c38'); R(o + 66, y - 50, 4, 6, '#e8c878'); R(o + 48, y - 80, 16, 10, '#d8c8a0'); f = ImageFont.truetype(TTF[0], 12); g.fontmode = '1'; g.text((o + 50, y - 82), f'{k + 1}0{1 if dire else 2}', font=f, fill=hexc('#2c2020')); R(o + 112, y - 100, 12, 10, '#ffe8b0')
            for i in range(14): v = y - 9 - i * 9.2; t = .55 + i * .032; c = '#%02x%02x%02x' % tuple(int(q * t) for q in (176, 164, 150)); R(x, int(v), 150, 10, c); R(x, int(v), 150, 2, '#%02x%02x%02x' % tuple(min(255, int(q * t * 1.3)) for q in (176, 164, 150)))
            for a in (x - 6, x + 150): R(a, y - 134, 6, 140, '#3c2c28'); R(a, y - 134, 2, 140, '#a07858')
            S += [[40, y - 124, x - 2, y - 2], [x + 152, y - 124, w - 40, y - 2]]
    y = 130; R(40, 0, 380, y, '#6c5c50'); [R(40, v, 380, 1, '#605146') for v in range(4, y, 6)]; R(40, y - 8, 380, 8, '#2c2420'); R(196, 26, 68, 104, '#1c1418'); R(202, 32, 56, 98, '#e0a068'); R(202, 32, 56, 40, '#f4c890'); R(228, 32, 3, 98, '#7c4c38'); R(186, 8, 88, 14, '#24583c'); f = ImageFont.truetype(TTF[0], 14); g.text((200, 7), 'COBERTURA', font=f, fill=hexc('#c8f0d0')); S += [[40, 0, 204, y], [256, 0, w - 40, y]]; [R(a, 0, 40, h, '#2c2428') for a in (0, w - 40)]; R(38, 0, 2, h, '#8c7868'); R(w - 40, 0, 2, h, '#1c1618'); return im, dict(w=w, h=h, s=S)
def objetos5():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None, alto=0): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s, alto)
    Q('cacamba', lambda s: (s.ret(ax - 40, ay - 32, 80, 32, '#3c5c50'), s.pol([(ax - 42, ay - 32), (ax + 42, ay - 32), (ax + 38, ay - 50), (ax - 38, ay - 50)], '#2c4840'), s.lin([(ax, ay - 49), (ax, ay - 33)], 1.4, '#1c2c28', linha=0), [s.ret(ax - 34 + k * 24, ay - 27, 4, 22, '#2e4a40', linha=0) for k in range(3)], s.ret(ax - 14, ay - 22, 28, 9, '#d8d0b8', linha=0), [s.eli(ax + d, ay, 4, 3, '#1c1c22') for d in (-32, 32)]), [-41, -24, 41, 0], 1)
    Q('banco5', lambda s: ([s.ret(ax - 30, ay - 22 + k * 5, 60, 4, '#8c6244') for k in range(2)], s.ret(ax - 32, ay - 11, 64, 7, '#a4754f'), [s.lin([(ax + d, ay - 6), (ax + d, ay)], 3, '#2c2c34') for d in (-26, 26)]), [-31, -11, 31, 0])
    Q('hidrante', lambda s: (s.ret(ax - 5, ay - 19, 10, 19, '#a83840'), s.eli(ax, ay - 20, 6, 4, '#c04c50'), s.lin([(ax - 9, ay - 12), (ax + 9, ay - 12)], 5, '#a83840'), s.ret(ax - 7, ay - 3, 14, 4, '#7c2830')), [-9, -9, 9, 0])
    Q('carrinho5', lambda s: (s.pol([(ax - 24, ay - 26), (ax + 24, ay - 26), (ax + 20, ay - 6), (ax - 20, ay - 6)], '#8c94a4'), [s.lin([(ax - 18 + k * 9, ay - 24), (ax - 16 + k * 8, ay - 7)], 1, '#5c6474', linha=0) for k in range(5)], s.pol([(ax - 22, ay - 26), (ax - 14, ay - 36), (ax + 2, ay - 31), (ax + 12, ay - 37), (ax + 22, ay - 26)], '#e4dcd4', suave=1), s.lin([(ax + 24, ay - 26), (ax + 29, ay - 36)], 2.4, '#5c6474'), [s.eli(ax + d, ay - 2, 3.4, 3.4, '#1c1c22') for d in (-16, 16)]), [-23, -13, 23, 0])
    Q('cerca5', lambda s: ([s.ret(ax - 40 + k * 10, ay - 26, 6, 26, '#7c5c48') for k in range(8)], s.ret(ax - 42, ay - 21, 84, 4, '#94705a'), s.ret(ax - 42, ay - 9, 84, 4, '#94705a')), [-42, -7, 42, 0])
    Q('planta5', lambda s: (s.pol([(ax - 9, ay - 14), (ax + 9, ay - 14), (ax + 7, ay), (ax - 7, ay)], '#8c4c3c'), [s.pol([(ax, ay - 12), (ax + d * 9, ay - 22 - abs(d) * 2), (ax + d * 15, ay - 32 + abs(d - .5) * 6), (ax + d * 5, ay - 24)], '#3c5c40', suave=1) for d in (-1, -.4, .5, 1)]), [-9, -9, 9, 0])
    Q('bici', lambda s: ([(s.eli(ax + d, ay - 10, 10, 10, '#24242c'), s.eli(ax + d, ay - 10, 7.4, 7.4, '#8c848c', linha=0)) for d in (-18, 18)], s.lin([(ax - 18, ay - 10), (ax - 4, ay - 12), (ax + 10, ay - 25), (ax - 9, ay - 24), (ax - 4, ay - 12)], 2.4, '#a03c40'), s.lin([(ax + 18, ay - 10), (ax + 9, ay - 30), (ax + 15, ay - 32)], 2.4, '#a03c40'), s.lin([(ax - 13, ay - 29), (ax - 5, ay - 29)], 3.4, '#24242c')), [-26, -7, 26, 0])
    Q('pilha5', lambda s: (s.ret(ax - 24, ay - 22, 26, 22, '#a07c58'), s.ret(ax + 2, ay - 20, 22, 20, '#8c6a4a'), s.ret(ax - 13, ay - 44, 26, 22, '#b08c66'), [s.ret(ax + a, ay + b, 6, 3, '#e0d0b0', linha=0) for a, b in ((-14, -20), (10, -18), (-3, -42))]), [-24, -14, 24, 0], 1)
    Q('tomba5', lambda s: (s.pol([(ax - 34, ay - 16), (ax - 12, ay - 20), (ax - 8, ay), (ax - 32, ay)], '#a07c58'), s.ret(ax - 4, ay - 15, 22, 15, '#8c6a4a'), s.pol([(ax + 22, ay - 12), (ax + 38, ay - 17), (ax + 42, ay - 2), (ax + 26, ay)], '#b08c66')), [-34, -10, 40, 0])
    Q('mesa5', lambda s: (s.eli(ax, ay - 22, 20, 8, '#c8b8a4'), s.lin([(ax, ay - 16), (ax, ay)], 3.4, '#34343e'), s.lin([(ax - 9, ay), (ax + 9, ay)], 3, '#34343e'), s.ret(ax - 7, ay - 29, 5, 6, '#f0ece4'), s.eli(ax + 7, ay - 24, 4, 2, '#f0ece4')), [-16, -10, 16, 0])
    Q('lencol', lambda s: (s.lin([(ax - 58, ay - 62), (ax + 58, ay - 62)], 1.2, '#d8d0c8'), [s.lin([(ax + d, ay - 64), (ax + d, ay)], 3, '#5c545c') for d in (-58, 58)], s.pol([(ax - 46, ay - 62), (ax - 8, ay - 62), (ax - 6, ay - 22), (ax - 28, ay - 18), (ax - 47, ay - 23)], '#d8d4dc'), s.pol([(ax + 4, ay - 62), (ax + 44, ay - 62), (ax + 46, ay - 26), (ax + 24, ay - 21), (ax + 3, ay - 26)], '#9ca8c0'), [s.ret(ax + d, ay - 65, 3, 6, '#a83840', linha=0) for d in (-42, -14, 8, 38)]))
    folha([v[0] for v in L.values()], 8, '../img/objetos5.png', OW, OH); return {n: v[1] for n, v in L.items()}, [n for n, v in L.items() if v[2]]
CT, CT2, TD, PD, CB, MC = '#8c7054', '#a48664', '#38445e', '#e2b492', '#33292a', '#d8d4dc'
def ladodet(tx=0, tr=0, cb=0, pn=((0, 0), (0, 0)), br=((0, 0), (0, 0)), hy=128, hx=104, vento=0, radio=0):  # o detetive de lado, com o sobretudo aberto para trás
    s = Des(SW, SH); s.lim = 120; u = F_(tr); om = (hx + u[0] * 53, hy - u[1] * 53)
    def perna(k, b):
        a, c = pn[k]; A, C = F_(a), F_(c); j = (hx + A[0] * 41, hy + A[1] * 41); p = (j[0] + C[0] * 38, j[1] + C[1] * 38); n = (C[1], -C[0])
        s.lin([(hx, hy), j], [23, 19], TD, base=b); s.lin([j, p], [18.6, 15], TD, base=b, linha=0); s.lin([(j[0] + n[0] * 5, j[1] + n[1] * 5), (p[0] + n[0] * 4, p[1] + n[1] * 4)], 1.1, '#5c6c8c', linha=0)
        q = lambda x, y: (p[0] + n[0] * x + C[0] * y, p[1] + n[1] * x + C[1] * y); s.pol([q(-7, -1), q(6, -2), q(16, 4), q(18, 9.4), q(-7, 9.4), q(-8, 4)], '#4c2e26', base=b + .06); s.lin([q(-7, 9), q(17, 9)], 1.8, '#1c1418', linha=0)
    def braco(k, b):
        a, c = br[k]; A, C = F_(a), F_(c); o = (om[0] - u[0] * 6, om[1] + u[1] * 6); j = (o[0] + A[0] * 28, o[1] + A[1] * 28); p = (j[0] + C[0] * 25, j[1] + C[1] * 25); s.lin([o, j], [20, 16.4], CT, base=b); s.lin([j, p], [16.4, 13], CT, base=b, linha=0); n = (C[1], -C[0]); s.lin([(j[0] - n[0] * 4, j[1] - n[1] * 4), (j[0] + n[0] * 5, j[1] + n[1] * 5)], 1, '#5c4838', linha=0)
        s.lin([(p[0] - n[0] * 4.4 + C[0], p[1] - n[1] * 4.4 + C[1]), (p[0] + n[0] * 4.4 + C[0], p[1] + n[1] * 4.4 + C[1])], 3, '#ece8e2'); h = (p[0] + C[0] * 7, p[1] + C[1] * 7); s.eli(h[0], h[1], 5.8, 6, PD, base=b)
        if radio and k == 0: s.pol([(h[0] - 3, h[1] - 16), (h[0] + 6, h[1] - 15), (h[0] + 5, h[1] + 6), (h[0] - 4, h[1] + 5)], '#24262e'); s.lin([(h[0] - 2, h[1] - 16), (h[0] - 3, h[1] - 27)], 2, '#14161c'); s.eli(h[0], h[1], 5.4, 4.4, PD); s.px(h[0] + 4, h[1] - 13, '#e04848')
    R = lambda P: [(hx + a * u[1] - b * u[0], hy + a * u[0] + b * u[1]) for a, b in P]; v = vento
    s.pol(R([(-15, -46), (-17, -16)]) + [(hx - 20 - v * .5, hy + 14 - v * .12), (hx - 24 - v * 1.25, hy + 46 - v * .5), (hx - 12 - v, hy + 56 - v * .42), (hx + 4 - v * .5, hy + 46 - v * .2), (hx + 8, hy + 6)], '#6c5440', base=-.1)
    braco(1, -.3); perna(1, -.26); perna(0, .02)
    s.pol(R([(-12, -58), (-19, -48), (-18, -22), (-16, 4), (12, 4), (16, -24), (16, -46), (10, -58)]), CT); s.pol(R([(7, -57), (14, -46), (15.4, -24), (12.4, 5), (5, 5), (4, -30)]), '#2f3a52', linha=0); s.pol(R([(9, -57), (14.6, -45), (15, -34), (10, -34)]), '#ece8e2', linha=0); s.lin(R([(12.6, -52), (15.6, -34)]), 3.4, '#8c2638', linha=0)
    s.pol(R([(-15, -2), (3, -2), (5, 6)]) + [(hx + 2 - v * .3, hy + 40 - v * .16), (hx - 10 - v * .8, hy + 52 - v * .36), (hx - 22 - v, hy + 44 - v * .42), (hx - 18 - v * .4, hy + 14)], CT, linha=0); s.lin([(hx - 12, hy + 6), (hx - 15 - v * .7, hy + 44 - v * .34)], 1.2, '#6c5440', linha=0); s.lin(R([(5, -56), (4, -30), (4, 4)]), 1.6, CT2, linha=0); s.pol(R([(2, -62), (9, -58), (8, -42), (2, -36), (-3, -50)]), CT2)
    ca = tr * .5 + cb; w = F_(ca); nx, ny = om[0] + u[0] * 4, om[1] - u[1] * 4; H = lambda P: [(nx + a * w[1] - b * w[0], ny + a * w[0] + b * w[1]) for a, b in P]
    s.pol(H([(-7, 6), (-7, -10), (8, -10), (8, 6)]), '#c4967a', linha=0); s.pol(H([(-13, -34), (4, -39), (14, -34), (16.4, -25), (16, -21.6), (20.6, -14.4), (17.4, -12.6), (17.6, -8), (16.4, -2.6), (11, 1), (3, -1), (-6, -8), (-12, -14)]), PD); s.pol(H([(-10, -3), (8, 1), (10, 6), (-10, 6)]), '#ece8e2')
    s.pol(H([(15, -31), (12, -35), (6, -31), (3, -24), (2, -16), (-3, -13), (-5, -5), (-12, -7), (-18, -16), (-19, -29), (-12, -39), (0, -44), (11, -42), (17, -36)]), CB); s.lin(H([(14, -38), (4, -41), (-7, -37), (-14, -28)]), 3, MC, linha=0); s.lin(H([(1, -20), (0, -13)]), 2.4, '#8c8890', linha=0); s.eli(*H([(-1, -16.5)])[0], 3, 4.4, '#d49c7c')
    s.lin(H([(8, -25.4), (15.4, -24)]), 2.2, '#2c2224', linha=0); s.lin(H([(10.4, -20.6), (15, -20.6)]), 1.5, '#201a20', linha=0); s.lin(H([(12.6, -18.8), (14.6, -18.8)]), 2, '#5c7484', linha=0); s.lin(H([(10, -9.4), (17.6, -9.8)]), 3.2, '#40302e', linha=0); s.lin(H([(12, -6), (16.6, -6)]), 1, '#8c4c44', linha=0)
    braco(0, .05); return s.fim(cor='#120c12')
def corredet(i):
    p = i / 8 * math.tau; L = lambda q: (38 * math.sin(q) + 6, 38 * math.sin(q) + 6 - 20 - 44 * max(0, math.cos(q + .5))); B = lambda q: (-44 * math.sin(q) - 4, -44 * math.sin(q) + 66); return ladodet(tr=11, cb=-4, pn=(L(p), L(p + math.pi)), br=(B(p), B(p + math.pi)), hy=128 - 3.6 * abs(math.sin(p + .5)), vento=16 + 5 * math.sin(p * 2))
PDET = dict(para=dict(tr=-6, cb=4, pn=((30, 16), (-14, -26)), br=((-24, 4), (30, 60)), hy=132, vento=20), cansa=dict(tr=30, cb=-22, pn=((20, -8), (-6, -22)), br=((-6, 24), (6, 30)), hy=132, vento=3), fica=dict(tr=2, pn=((5, 0), (-6, -8)), br=((-4, 10), (6, 18)), vento=6), fica2=dict(tr=2, pn=((5, 0), (-6, -8)), br=((-4, 10), (6, 18)), vento=11), passo=dict(tr=4, pn=((22, 10), (-16, -28)), br=((-14, 4), (16, 34)), hy=130, vento=9), estica=dict(tr=9, cb=-4, pn=((24, 6), (-14, -26)), br=((72, 88), (-18, 0)), hy=131, vento=12), radio=dict(tr=1, cb=2, pn=((5, 0), (-6, -8)), br=((24, 142), (6, 18)), vento=8, radio=1))
OD = list(PDET)
def costas_ac(p):  # de costas em ação: dois passos de corrida e o salto
    s = Des(W7, H7); s.lim = 120; x = X; u = 1 if p == 0 else -1
    if p == 2: P = [((x - 11, 158), (x - 30, 190), (x - 16, 226)), ((x + 11, 158), (x + 26, 196), (x + 34, 236))]; B = [((x - 30, 96), (x - 56, 84), (x - 72, 58)), ((x + 30, 96), (x + 58, 90), (x + 76, 66))]
    else: P = [((x - 11, 158), (x - 14, 200 - 8 * u), (x - 11, 246 - 26 * max(0, u))), ((x + 11, 158), (x + 14, 200 + 8 * u), (x + 11, 246 - 26 * max(0, -u)))]; B = [((x - 31, 96), (x - 45, 122 + 6 * u), (x - 32 - 6 * u, 146 - 20 * max(0, -u))), ((x + 31, 96), (x + 45, 122 - 6 * u), (x + 32 - 6 * u, 146 - 20 * max(0, u)))]
    for a, b, c in B: s.lin([a, b], [20, 17], J7, linha=0); s.lin([b, c], [16.6, 12.6], J7, linha=0); s.eli(c[0] + (c[0] - b[0]) * .24, c[1] + (c[1] - b[1]) * .24, 7, 7, LV)
    for a, b, c in P: s.lin([a, b], [24, 18.6], C7); s.lin([b, c], [18, 14], C7, linha=0); s.pol([(c[0] - 8, c[1] - 4), (c[0] + 8, c[1] - 4), (c[0] + 9, c[1] + 10), (c[0] - 9, c[1] + 10)], BT, suave=1); s.lin([(c[0] - 7, c[1] + 8), (c[0] + 7, c[1] + 8)], 2, '#3e3c48', linha=0)
    s.pol([(x - 18, 80), (x - 35, 88), (x - 37, 104), (x - 30, 134), (x - 28, 166), (x + 28, 166), (x + 30, 134), (x + 37, 104), (x + 35, 88), (x + 18, 80)], J7); s.pol([(x - 27, 150), (x + 27, 150), (x + 28.4, 167), (x - 28.4, 167)], J8, linha=0); s.lin([(x, 100), (x, 149)], 1, '#14141a', linha=0); s.lin([(x - 28, 104), (x + 28, 104)], 1, '#393c49', linha=0); s.pol([(x - 25, 74), (x + 25, 74), (x + 22, 92), (x, 102), (x - 22, 92)], J8); return s.fim(cor='#0c0a12')
def cima17(p):  # visto de cima, no ar: 0 aberto, 1 encolhido
    s = Des(150, 150); s.lim = 120; x = y = 75
    if p == 0:
        for a, b, c, e, k in (((-6, 10), (-26, 26), (-50, 24), 14, C7), ((-6, -10), (-32, -16), (-44, -34), 14, C7), ((12, 17), (30, 38), (52, 44), 11, J7), ((12, -17), (32, -34), (56, -30), 11, J7)): s.lin([(x + a[0], y + a[1]), (x + b[0], y + b[1]), (x + c[0], y + c[1])], [e, e * .74], k); s.eli(x + c[0] * 1.08, y + c[1] * 1.08, 6, 5.4, BT if k == C7 else LV)
        s.pol([(x - 20, y - 12), (x + 6, y - 20), (x + 20, y - 17), (x + 22, y + 17), (x + 6, y + 20), (x - 20, y + 12)], J7, suave=1); s.lin([(x - 16, y), (x + 14, y)], 1, '#14141a', linha=0); s.eli(x + 24, y, 15, 13, J7); s.lin([(x + 14, y), (x + 36, y)], 1.2, '#14141a', linha=0)
    else: s.eli(x - 14, y - 9, 14, 7.4, C7); s.eli(x - 14, y + 9, 14, 7.4, C7); s.eli(x, y, 24, 20, J7); s.eli(x + 14, y - 16, 10, 6, J7); s.eli(x + 14, y + 16, 10, 6, J7); s.eli(x + 14, y, 14, 12.6, J7); s.lin([(x - 16, y), (x + 26, y)], 1.2, '#14141a', linha=0)
    return s.fim(cor='#0c0a12')
def sapato():  # o passo do detetive, de perto
    s = Des(240, 170); s.lim = 120; c = '#38445e'; s.pol([(70, -6), (136, -6), (132, 96), (124, 112), (84, 112), (76, 96)], c); s.lin([(104, -4), (105, 104)], 1.6, '#5c6c8c', linha=0); s.lin([(82, 60), (88, 100)], 1.4, '#28324a', linha=0); s.lin([(124, 40), (120, 98)], 1.4, '#28324a', linha=0); s.pol([(84, 106), (122, 106), (124, 118), (84, 118)], '#1c1a24')
    s.pol([(80, 112), (126, 112), (150, 124), (182, 130), (200, 140), (201, 150), (78, 150), (75, 132)], '#4c2e26', suave=0); s.pol([(150, 125), (180, 131), (198, 140), (199, 147), (160, 146), (146, 134)], '#5e3a2e', suave=1, linha=0); s.lin([(152, 128), (178, 134), (190, 140)], 1.8, '#a8785c', linha=0); s.lin([(132, 118), (146, 126)], 1.4, '#2c1a18', linha=0); [s.lin([(128 + q * 7, 120 + q * 2.6), (134 + q * 7, 115 + q * 3)], 1.6, '#d8c0a8', linha=0) for q in range(3)]; s.pol([(76, 149), (202, 149), (202, 156), (112, 157), (110, 161), (76, 161)], '#18121a'); return Image.fromarray(s.fim(cor='#0c0a12'))
OW, OH = 128, 104
if __name__ == '__main__':
    q = lambda im, n, c=200: im.quantize(c, dither=0).save(f'../img/{n}.png', optimize=True)
    LD = [corredet(i) for i in range(8)] + [ladodet(**PDET[k]) for k in OD]; folha(LD, 8, '../img/ladodet.png', SW, SH); BD = [int(np.where(a[..., 3].any(1))[0][-1]) for a in LD]; L7 = [corrida(i) for i in range(8)] + [lado17(**POSE[k]) for k in ORD]; folha(L7, 8, '../img/lado17.png', SW, SH); fr = [corpo_pe(costas=1)] + [corpo_pe(k) for k in (0, .3, .62, 1)] + [corpo_pe(1, o) for o in (-1, 1)] + [costas_ac(p) for p in range(3)]; folha(fr, 10, '../img/gesto17.png', W7, H7); cb = rostos() + [nuca(0), nuca(1)]; folha(cb, 7, '../img/cabecas17.png', W7, 110)
    folha([cima17(0), cima17(1)], 2, '../img/cima17.png', 150, 150); sapato().save('../img/sapato.png', optimize=True); B17 = [int(np.where(a[..., 3].any(1))[0][-1]) for a in L7]
    q(poente(), 'poente'); pf = perfil(); pf.save('../img/perfil.png', optimize=True); tl = telhados(); tl.save('../img/telhados.png', optimize=True); qd = queda(); q(qd, 'queda'); pc, m1 = percurso(); m2_ = dict(w=1866, h=430, s=[[0, 422, 1866, 430]]); p2 = Image.new('RGB', (1866, 430))
    for a, b, de, tom in ((1000, 1450, 1000, (.86, .98, 1.12)), (1450, 2350, 1000, (.74, .96, 1.08)), (2904, 3420, 1554, (1, 1, 1))):  # segundo trecho: outro beco, outro corredor e o saguão
        p2.paste(Image.fromarray(np.clip(np.asarray(pc.crop((a, 0, b, 430))).astype(float) * np.array(tom), 0, 255).astype('uint8')), (a - de, 0)); m2_['s'] += [[max(s[0], a) - de, s[1], min(s[2], b) - de, s[3]] for s in m1['s'] if s[0] >= a and s[2] <= b]
    R_(ImageDraw.Draw(p2), 1346, 0, 8, 180, '#2c2628'); pinteiro = pc; pc = pc.crop((0, 0, 2904, 430)); m1 = dict(w=2904, h=430, s=[[s[0], s[1], min(s[2], 2904), s[3]] for s in m1['s'] if s[0] < 2904]); q(pc, 'percurso'); q(p2, 'percurso2'); es, m2 = escadaria(); q(es, 'escadaria', 128); ob, alto = objetos5(); fr2 = pc.crop((380, 20, 1020, 340)).filter(ImageFilter.GaussianBlur(9)).resize((160, 80)); fr2.save('../img/fundorua.png', optimize=True)
    open('../temporada-1/ep-05-caca-ao-fantasma/dados.js', 'w').write('// Gerado por atelie/ep05.py: poses de 17, mapas e objetos do EP 05.\nconst L17 = ' + json.dumps({k: i + 8 for i, k in enumerate(ORD)}) + ', B17 = ' + json.dumps(B17) + ', LDET = ' + json.dumps({k: i + 8 for i, k in enumerate(OD)}) + ', BDET = ' + json.dumps(BD) + ', OB5 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + ', ALTO5 = ' + json.dumps(alto) + '; Object.assign(OB.s, OB5.s); Object.assign(MP, ' + json.dumps(dict(percurso=m1, percurso2=m2_, escadaria=m2)) + ');\n')
    Z = Image.new('RGB', (1840, 1780), (120, 100, 110)); a = Image.open('../img/lado17.png').convert('RGBA'); Z.paste(a, (0, 0), a); b = Image.open('../img/gesto17.png').convert('RGBA'); c = Image.open('../img/cabecas17.png').convert('RGBA'); Z.paste(b, (0, 700), b); [Z.paste(c.crop((k * 160, 0, k * 160 + 160, 110)), (i * 160, 700), c.crop((k * 160, 0, k * 160 + 160, 110))) for i, k in enumerate((5, 0, 0, 2, 4, 0, 3))]; [Z.paste(c.crop((k * 160, 0, k * 160 + 160, 110)), (1180 + (k % 4) * 160, 700 + k // 4 * 120), c.crop((k * 160, 0, k * 160 + 160, 110))) for k in range(7)]
    t = Image.new('RGBA', (1560, 900)); t.paste(poente().resize((1560, 624)), (0, 0)); t.alpha_composite(pf, (100, 240)); t.alpha_composite(tl); Z.paste(t.convert('RGB').resize((1014, 585)), (0, 1000)); Z.paste(qd.resize((630, 392)), (1030, 1000)); o = Image.open('../img/objetos5.png').convert('RGBA'); Z.paste(o, (816, 1560), o); Z.save(O + 'e5.png')
    Z = Image.new('RGB', (1000, 480), (120, 100, 110)); b = Image.open('../img/gesto17.png').convert('RGBA'); d = Image.open('../img/cima17.png').convert('RGBA'); e = Image.open('../img/sapato.png').convert('RGBA'); f_ = Image.open('../img/policia.png').convert('RGBA'); Z.paste(b.crop((1120, 0, 1600, 280)), (0, 0), b.crop((1120, 0, 1600, 280))); Z.paste(d, (480, 0), d); Z.paste(e, (480, 160), e); i = 39; Z.paste(f_.crop((i % 8 * 190, i // 8 * 170, i % 8 * 190 + 190, i // 8 * 170 + 170)), (780, 150), f_.crop((i % 8 * 190, i // 8 * 170, i % 8 * 190 + 190, i // 8 * 170 + 170))); Z.save(O + 'e5b.png')
    e = Image.open('../img/ladodet.png').convert('RGBA'); Z = Image.new('RGB', e.size, (120, 100, 110)); Z.paste(e, (0, 0), e); Z.save(O + 'e5d.png')
    M = Image.new('RGB', (1710, 1100)); M.paste(pc.crop((0, 0, 1710, 430)), (0, 0)); M.paste(p2.crop((0, 0, 1710, 430)), (0, 434)); M.paste(es.resize((230, 565)).crop((0, 0, 230, 230)), (0, 868)); M.paste(es.rotate(90, expand=1).resize((560, 230)), (240, 868)); M.save(O + 'e5m.png')
