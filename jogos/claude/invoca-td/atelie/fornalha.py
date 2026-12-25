# Pavio: mecânico da fornalha. O fogo é calculado como calor e vira cinco cores chapadas.
from pixel import *; import chibi
TAU = math.pi * 2; F5 = ['#7c1420', '#c82c1c', '#f4681c', '#ffb02c', '#fff0a0']; LI = (0, .16, .36, .6, .84); BG = '#c0a47c'; PR = '#1c1a20'; MA = '#5c4030'; CB = '#7c1c28'; PT = '#f07428'; CO = '#6c4a34'; FE = '#4c3c3c'
def ruido(h, w, e, sem, oy=0., ox=0.):  # ruído suave que se repete
    g = np.random.RandomState(sem).rand(16, 16); Y, X = np.mgrid[0:h, 0:w]; y = (Y + oy) / e % 16; x = (X + ox) / e % 16; i, j = y.astype(int), x.astype(int); f = lambda t: t * t * (3 - 2 * t); a, b = f(y - i), f(x - j); k, l = (i + 1) % 16, (j + 1) % 16; return (g[i, j] * (1 - b) + g[i, l] * b) * (1 - a) + (g[k, j] * (1 - b) + g[k, l] * b) * a
def pinta(s, C, atras=0, dentro=None):
    livre = s.c[:, :, 3] == 0
    for t, c in zip(LI, F5):
        m = C > t; m = m & livre if atras else m; m = m & dentro if dentro is not None else m; s.c[m, :3] = hexc(c); s.c[m, 3] = 255
def pluma(s, x, y, w, h, ang=0., q=0, sem=0, atras=0, calor=0.):  # labareda: base em (x, y), sobe na direção ang
    Y, X = np.mgrid[0:s.h, 0:s.w]; a = math.radians(ang); dx, dy = X - x - s.ox, Y - y - s.oy; u = (dx * math.sin(a) - dy * math.cos(a)) / h; v = dx * math.cos(a) + dy * math.sin(a); v = v + np.sin(u * 6 - q * TAU / 4 + sem) * w * .34 * np.clip(u, 0, 1); hw = w * np.sqrt(np.clip(u * 5 + .7, 0, 1)) * np.clip(1 - u, 0, 1) ** .75 + .01
    C = 1.05 - np.abs(v) / hw - np.clip(u, 0, 1) * .42 + (ruido(s.h, s.w, max(3, w * .5), sem + 1, q * 5) - .5) * .5 + calor; C[(u < -.14) | (u > 1)] = -1; pinta(s, C, atras)
def brasas(s, L, q=0): [(s.brilho(x, y, 3.4, PT, .4), s.px(x, y, F5[4]), s.px(x, y + 1, F5[2])) for x, y in L]
def fumaca(s, L): [s.eli(x, y, r, r * .8, '#3c3438', a=120, linha=0, chapado=1) for x, y, r in L]
def pavio(s, n, q=0, bota=0):  # n: 0 normal, 1 evoluído, 2 fornalha ambulante, 3 antebraços em chamas
    e = n in (1, 2); f = n == 2; o = -s.P['x'] - s.t; k0 = s.i + q; s.brilho(s.bx, 28, 18 + 3 * e, PT, .12 + .08 * e); JQ = BG if not e else '#4c3c34'
    if e: [pluma(s, s.bx + k * 8, s.ty + 5, 4.4, 17, k * 24, k0, 3 + k, atras=1) for k in (-1, 1)]
    X, Y, a = 0, 0, math.radians(s.P['bt'])
    def braco(fr):
        x, y, X, Y = s.mao(fr); m = ((x + X) / 2, (y + Y) / 2); s.lin([m, (X, Y)], 3, s.pele); s.lin([(x, y), m], [3.8, 4.2], JQ); s.lin([(m[0] - (Y - y) * .3, m[1] + (X - x) * .3), (m[0] + (Y - y) * .3, m[1] - (X - x) * .3)], 1.6, '#e0c8a0' if not e else PT, linha=0)
        if n == 3 or f: pluma(s, m[0], m[1], 4.2, 11 + 3 * f, math.degrees(math.atan2(X - x, -(Y - y))), k0, 7 + fr); pluma(s, X, Y + 2, 3.4, 9, -20 * o, k0, 9 + fr, atras=1)
        s.eli(X + (X - x) * .14, Y + (Y - y) * .14, 2.8, 2.7, CO if not e else F5[2]); s.lin([(X - (Y - y) * .34, Y + (X - x) * .34), (X + (Y - y) * .34, Y - (X - x) * .34)], 1.8, FE); e and s.eli(X + (X - x) * .14, Y + (Y - y) * .14, 1.4, 1.3, F5[4], linha=0); return X, Y
    braco(0); s.pernas(MA, '#2c2428', cano=3.4)
    [s.pol([(s.bx + k * 3.4 - 1.4, s.y0 - 6.4), (s.bx + k * 3.4 + 1.6, s.y0 - 6.4), (s.bx + k * 3.6 + 1.6, s.y0 - 3.8), (s.bx + k * 3.6 - 1.4, s.y0 - 3.8)], '#74543c') for k in (-1, 1)]
    if f: [pluma(s, s.bx + k * 3.4, s.y0 + 1, 3.6, 11, k * -8, k0, 12 + k) for k in (-1, 1)]
    [pluma(s, s.bx + k * 3.4, s.y0 + .4, 2.6 + bota * 1.2, 4 + bota * 11, 180 + k * -8 * (bota > 0), k0, 5 + k, atras=1) for k in (-1, 1)]
    s.tronco(PR, 4.8, h=9.4); [s.pol([(s.bx + k * 2, s.ty - .2), (s.bx + k * 6, s.ty + .8), (s.bx + k * 6.4, s.ty + 7), (s.bx + k * 2.8, s.ty + 7.4)], JQ, luz=1.1) for k in (-1, 1)]; [s.lin([(s.bx + k * 2, s.ty), (s.bx + k * 3.6, s.ty + 2.6)], 1.8, '#d8bc90' if not e else '#6c5040', linha=0) for k in (-1, 1)]; s.lin([(s.bx - 4.6, s.ty + 9), (s.bx + 4.8, s.ty + 9)], 1.4, '#3c2c24')
    if e: [s.lin([(s.bx + k * 5, s.ty + 2), (s.bx + k * 4, s.ty + 4.4), (s.bx + k * 5.4, s.ty + 6.6)], 1, F5[3], linha=0, chapado=1) for k in (-1, 1)]
    if f: s.pol([(s.bx - 2.6, s.ty + 1.4), (s.bx + 2.8, s.ty + 1.4), (s.bx + 2.8, s.ty + 7), (s.bx - 2.6, s.ty + 7)], F5[3]); [s.lin([(s.bx + x, s.ty + 1.6), (s.bx + x, s.ty + 6.8)], 1, FE, linha=0, chapado=1) for x in (-1.4, .4, 2.2)]
    E = ((-84, 9.4, 3), (-52, 11, 3.2), (-22, 10.4, 3.2), (12, 11, 3.2), (44, 10.4, 3), (76, 9, 2.6))
    if e: [pluma(s, s.hx + math.sin(math.radians(b)) * 8, s.hy - 2 - math.cos(math.radians(b)) * 8, 3.4, 11 + 2 * f, b * .6, k0, 20 + j, atras=1) for j, (b, _, _) in enumerate(E)]
    s.espetos(CB, E, 6); [s.cab([(math.sin(math.radians(b)) * (4 + L) + d * 1.6 * math.cos(math.radians(b)), -1.5 - math.cos(math.radians(b)) * (4 + L) + d * 1.6 * math.sin(math.radians(b))) for d in (-1, 1)] + [(math.sin(math.radians(b)) * (6.4 + L), -1.5 - math.cos(math.radians(b)) * (6.4 + L))], PT, linha=0, sobre=1) for b, L, _ in E]
    s.cabeca(); s.rosto('#d87c2c', 'normal' if s.i != 3 else 'bravo', 'sorriso' if s.i != 3 else 'grito', sobr='#5c1820', blush=0); s.topo(CB, 1.2); s.franja(CB, 'pontas'); [s.px(s.hx + x, s.hy + y, PT) for x, y in ((-8, 2), (-4, 0), (0, 0), (5, 0), (8, 2))]
    s.cab([(-9.8, -5.4), (9.8, -5.4), (9.8, -3.6), (-9.8, -3.6)], '#3c2c24'); [(s.eli(s.hx + k * 3.6 + .4, s.hy - 4.8, 3.2, 2.7, '#9c8468'), s.eli(s.hx + k * 3.6 + .4, s.hy - 4.8, 2, 1.6, '#3c5058' if not e else F5[2]), s.px(s.hx + k * 3.6 - .4, s.hy - 5.6, '#d8e8e8' if not e else F5[4])) for k in (-1, 1)]
    X, Y = braco(1); s.px(s.hx - 1, s.hy + 6, '#a83c50')
    if e or n == 3: brasas(s, ((s.bx + 16, 30 - s.i), (s.bx - 17, 24 + s.i), (s.bx + 13, 10 + s.i)))
    return X, Y
def boneco(i, n, P=None, **k):
    v = chibi.POSES[0]
    if P: chibi.POSES[0] = P; i = 0
    s = chibi.Chibi(i, chibi.PELE3); chibi.POSES[0] = v; pavio(s, n, **k); return s.fim()
def punho(q, g=1.):  # punho de fornalha: dedos, polegar, soqueira de ferro e rastro
    W, H = 156, 104; s = Des(W, H); Y, X = np.mgrid[0:H, 0:W].astype(float); n = (ruido(H, W, 9, 3, 0, q * 9) - .5) + (ruido(H, W, 5, 8, 0, q * 14) - .5) * .6; C = np.full((H, W), -1.); cx, cy = 104, 52
    def bolha(x, y, rx, ry, a=0., k=1.24): c, d = math.cos(a), math.sin(a); u = ((X - x) * c + (Y - y) * d) / rx; v = (-(X - x) * d + (Y - y) * c) / ry; return k - (np.abs(u) ** 2.6 + np.abs(v) ** 2.6) ** (1 / 2.6)
    u = np.clip((cx - X) / 96, 0, 1); hw = 36 * (1 - u) ** .55 + 2; r = 1.0 - np.abs(Y - cy + np.sin(X * .09 + q * 1.6) * 7 * u) / hw - u * .55 + n * 1.1 * (.3 + u); r[(X > cx) | (X < 6)] = -1; C = np.maximum(C, r)
    C = np.maximum(C, bolha(cx - 6, cy, 34, 35, 0, 1.12) + n * .3); pinta(s, C)
    for k, (dx, dy, rx, ry) in enumerate(((24, -26, 19, 9), (28, -9, 20, 9.4), (27, 8, 19, 9), (22, 24, 17, 8))): m = bolha(cx + dx, cy + dy, rx, ry); pinta(s, np.where(m > -.02, m + n * .16, -1))
    m = bolha(cx + 6, cy + 23, 24, 8.4, -.42); pinta(s, np.where(m > 0, m + n * .16, -1))
    s.pol([(cx - 34, cy - 27), (cx - 22, cy - 32), (cx - 19, cy + 30), (cx - 31, cy + 27)], '#6c342c', luz=1.4); [s.eli(cx - 27 + k * .6, cy + y, 2, 2, F5[3], linha=0) for k, y in ((0, -20), (0, -4), (1, 12), (2, 24))]; Q = [(cx + 33, cy - 35), (cx + 43, cy - 33), (cx + 47, cy - 10), (cx + 46, cy + 10), (cx + 40, cy + 31), (cx + 31, cy + 31), (cx + 37, cy + 9), (cx + 38, cy - 10)]; s.pol(Q, '#6c342c', luz=1.4); [s.pol([(cx + a, cy + b - 4), (cx + a + 9, cy + b), (cx + a, cy + b + 4)], '#8c4c38', luz=1.5) for a, b in ((42, -26), (46, -9), (45, 8), (40, 23))]; [s.eli(cx + a, cy + b, 1.6, 1.6, F5[3], linha=0) for a, b in ((38, -26), (42, -9), (41, 8), (36, 23))]
    s.brilho(cx, cy, 52, PT, .35); brasas(s, ((30, 22), (18, 60), (44, 82), (58, 14), (12, 40))); return s.fim(cor='#4c0c14')
def explosao():
    s = Des(80, 80); Y, X = np.mgrid[0:80, 0:80]; r = np.hypot(X - 40, Y - 40) / 34; a = np.arctan2(Y - 40, X - 40); C = 1.02 - r + np.sin(a * 9) * .1 + (ruido(80, 80, 7, 4) - .5) * .6; C[r < .34] -= .0; pinta(s, C); s.brilho(40, 40, 39, PT, .4); return s.fim(cor='#4c0c14')
def fagulhas():
    s = Des(110, 76)
    for k, (x, y, a) in enumerate(((26, 34, 82), (44, 20, 70), (52, 42, 92), (76, 12, 66), (82, 36, 88), (74, 58, 108), (100, 24, 76), (44, 60, 110))): pluma(s, x, y, 3.6, 17, a + 180, k, k); s.eli(x, y, 1.4, 1.4, '#ffffff', linha=0); s.brilho(x, y, 7, PT, .4)
    return s.fim(cor='#4c0c14')
def espiral(q):
    W, H = 150, 96; s = Des(W, H); Y, X = np.mgrid[0:H, 0:W]; dx, dy = (X - 75) / 1., (Y - 48) / .52; r = np.hypot(dx, dy); a = np.arctan2(dy, dx); n = ruido(H, W, 6, 2, q * 5) - .5; f = (r / 21 - a / TAU * 1. + q * .25) % 1; C = .95 - np.abs(f - .5) * 3.1 + n * .7; C[(r > 70) | (r < 17)] = -1; C -= np.clip((r - 48) / 30, 0, 1) * .6; pinta(s, C); s.brilho(75, 48, 60, PT, .3); return s.fim(cor='#4c0c14')
def aneis(q):  # 0 carrega, 1 abre, 2 estoura
    W, H = 232, 140; s = Des(W, H); Y, X = np.mgrid[0:H, 0:W]; cx, cy = 116, 88
    for i, R0 in enumerate([(26, 40, 54), (34, 58, 80), (52, 80, 106)][q]):
        C = np.full((H, W), -1.)
        for h in range(0, [9, 13, 20][q]): r = np.hypot(X - cx, (Y + h - cy) / .42); a = np.arctan2((Y + h - cy) / .42, X - cx); gap = np.sin(a * 3 + (q * .9 + i) * (1 if i % 2 else -1)) ; C = np.maximum(C, np.where((np.abs(r - R0) < 5) & (gap > -.62 if q < 2 else r > 0), .98 - np.abs(r - R0) / 9 - h / [9, 13, 20][q] * .75 + (ruido(H, W, 5, i + 2, h * 0 + q * 7) - .5) * .9, -1))
        pinta(s, C)
    s.brilho(cx, cy, 60 + q * 20, PT, .22); return s.fim(cor='#4c0c14')
def jato(q): s = Des(40, 40); [pluma(s, 20 + k * 5, 4, 5, 30, 180 - k * 5, k + 1 + q, k + 2) for k in (-1, 1)]; s.brilho(20, 12, 16, PT, .35); return s.fim(cor='#4c0c14')
def coluna(q, W=56, H=116):  # prepara, cresce, estoura, some
    s = Des(W, H); x, y = W / 2, H - 14; s.eli(x, y, 18, 6, F5[0]); s.eli(x, y, 13, 4, F5[2 if q else 1], linha=0); s.eli(x, y, 8, 2.4, F5[4], linha=0)
    if q == 0: pluma(s, x - 5, y, 3, 14, -6, 0, 2); pluma(s, x + 6, y, 3, 10, 6, 1, 3)
    if q == 1: pluma(s, x, y + 2, 13, 58, 0, 1, 4, calor=.1)
    if q == 2: pluma(s, x, y + 3, 22, 108, 0, 2, 5, calor=.3); pluma(s, x - 11, y + 2, 8, 40, -14, 1, 6); pluma(s, x + 11, y + 2, 8, 44, 14, 3, 7)
    if q == 3: fumaca(s, ((x - 4, y - 34, 8), (x + 6, y - 50, 7), (x - 1, y - 66, 5))); pluma(s, x, y - 8, 6, 26, 6, 3, 8)
    s.brilho(x, y - 10 * q, 22 + 6 * (q == 2), PT, .35); brasas(s, ((x - 14, y - 26), (x + 15, y - 44), (x + 9, y - 70))[:q]); return s.fim(cor='#4c0c14')
def carvao():
    s = Des(150, 84); X, Y = 14, 60; T = [[(X, Y), (34, 54), (50, 60), (74, 52), (98, 58), (138, 50)], [(50, 60), (62, 70), (86, 74), (106, 70)], [(74, 52), (84, 42), (104, 38)], [(34, 54), (42, 44), (58, 40)]]
    for e, c in ((8, '#241814'), (4.6, F5[1]), (2.4, F5[3]), (1, F5[4])): [s.lin(P, [e, e * .6], c, linha=0, chapado=1) for P in T]
    [pluma(s, x, y, w, h, 0, k, k + 2) for k, (x, y, w, h) in enumerate(((50, 59, 6, 32), (98, 57, 7, 40), (86, 74, 4, 18), (58, 41, 3.4, 16), (130, 51, 4, 20)))]; s.brilho(76, 54, 46, PT, .25); brasas(s, ((70, 22), (112, 18), (36, 28))); return s.fim(cor='#4c0c14')
def tornado(q):
    W, H = 96, 124; s = Des(W, H); Y, X = np.mgrid[0:H, 0:W]; u = np.clip((112 - Y) / 104, 0, 1); cx = 48 + np.sin(u * 5 + q * 1.57) * 5 * u; hw = 7 + 32 * u ** 1.25; v = (X - cx) / hw; n = ruido(H, W, 6, 5, q * 6, q * 4) - .5; b = np.sin((Y + np.sqrt(np.clip(1 - v * v, 0, 1)) * hw * .4 + v * hw * .3) * .42 - q * 1.57); C = .74 - np.abs(v) ** 2 * .6 + b * .32 + n * .5; C[(np.abs(v) > 1 + n * .3) | (Y > 112) | (Y < 8 + n * 8)] = -1; s.eli(48, 113, 24, 6, F5[0]); s.eli(48, 113, 16, 3.6, F5[3], linha=0); pinta(s, C); s.brilho(48, 62, 46, PT, .25); brasas(s, ((8, 40), (88, 58), (14, 78), (80, 90), (90, 24))); return s.fim(cor='#4c0c14')
def bairro():
    s = Des(232, 140); P = [(40, 62), (116, 38), (194, 60), (170, 112), (62, 114)]; s.pol(P, '#38181c', a=150, linha=0, chapado=1)
    for e, c in ((6, F5[0]), (3.4, F5[2]), (1.2, F5[4])): [s.lin([P[i], P[j]], e, c, linha=0, chapado=1) for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 3), (2, 4))]
    for k in (1, 0, 2, 3, 4): x, y = P[k]; s.eli(x, y, 10, 4, F5[1]); pluma(s, x, y + 2, 9, 50 if k > 0 else 46, 0, k, k + 3, calor=.12)
    s.brilho(116, 80, 78, PT, .16); return s.fim(cor='#4c0c14')
def solto(): s = Des(40, 40); [pluma(s, 20, 24, 6, 16, a, k, k) for k, a in enumerate((-20, 20, 0))]; s.brilho(20, 18, 17, PT, .4); return s.fim(cor='#4c0c14')
AR = dict(dy=-1, x=0, br=100, bt=-100, q=0); BA = dict(dy=4, x=3, br=26, bt=24, q=0); CI = dict(dy=0, x=0, br=152, bt=-150, q=0); DE = dict(dy=1, x=2, br=88, bt=70, q=0)
def exporta():
    folha([boneco(i, 3) for i in range(5)] + [boneco(i, 2) for i in range(5)] + [boneco(0, 3, AR), boneco(0, 3, BA), boneco(0, 3, CI), boneco(0, 2, AR), boneco(0, 2, CI)], 5, '../img/paviox.png', 56, 56)
    for L, a in (([encolhe(punho(q), .5) for q in range(2)], 'punho'), ([explosao()], 'explosao'), ([espiral(q) for q in range(4)], 'espiral'), ([aneis(q) for q in range(3)], 'aneis'), ([encolhe(tornado(q), .645) for q in range(4)], 'tornado'), ([jato(q) for q in range(2)], 'jato')): folha(L, len(L), '../img/' + a + '.png', L[0].shape[1], L[0].shape[0])
    L = [coluna(q) for q in range(4)]; folha(L + [encolhe(m, .55, 56, 116, 13, 46) for m in L], 4, '../img/coluna.png', 56, 116)
