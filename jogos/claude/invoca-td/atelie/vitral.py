# Razek: mestre do vitral, janelas que estouram, vidro derretido e o território de prismas.
from pixel import *; import chibi, random
TAU = math.pi * 2; PR = '#1c1824'; VM = '#d42844'; AM = '#ffb43c'; AZ = '#4c485c'; VD = '#e4e0e8'; RX = '#8c1c38'; CR = [VM, AZ, RX, VD, '#2c2838']; CH = '#4c4460'
def caco(s, x, y, r, a, c): s.pol([(x + math.cos(a + g) * r * k, y + math.sin(a + g) * r * k) for g, k in ((0, 1.2), (2.2, .8), (3.9, .9))], c, luz=1.4)
def razek(s, e):
    h = '#f6f4ff'; pt = '#e8384c'; o = -s.P['x'] - s.t; s.brilho(s.bx, 27, 19 + e * 4, AM, .14 + e * .12)
    if e:  # meia rosácea de vitral nas costas
        for k in range(7): a0 = math.pi * (1.02 + k * .137); a1 = a0 + math.pi * .13; c0 = (s.hx, s.hy + 4); f = lambda a, R: (c0[0] + math.cos(a) * R, c0[1] + math.sin(a) * R); s.pol([f(a0, 11), f(a0, 19.5), f((a0 + a1) / 2, 21.5 + s.i % 2), f(a1, 19.5), f(a1, 11)], CR[k % 5], luz=1.2)
    s.longo(h, 19, 9.8); [s.cab([(x - 2, 14 + d), (x + 2, 14 + d), (x + .6 + o, 20 + d), (x - 1.4 + o, 18 + d)], pt, linha=0, sobre=1) for x, d in ((-8, 0), (-4, 1), (7.6, 0))]
    if e: s.pol([(s.bx - 5, s.ty), (s.bx + 1, s.ty), (s.bx - 3 + o, 41), (s.bx - 9 + o, 37), (s.bx - 14 + o, 42)], VM); s.lin([(s.bx - 4, s.ty + 2), (s.bx - 9 + o, 38)], 1.2, AM, linha=0)
    s.braco(PR, 0, 3.4, luva='#5c3c34', manga=.6); s.pernas(PR, '#14101c' if not e else AM, cano=4); s.tronco(PR, 5.4, saia=1.6, h=10); s.pol([(s.bx - 4.6, s.ty + 6.4), (s.bx + 5, s.ty + 6.4), (s.bx + 4.4, s.ty + 13), (s.bx - 3.6, s.ty + 13)], '#38222c'); s.lin([(s.bx - 5, s.ty + 6.4), (s.bx + 5.2, s.ty + 6.4)], 1.8, VM)
    for (x, y), c in zip(((-2.8, 2.6), (.6, 1.8), (-1, 4.8), (3, 4)), CR): s.pol([(s.bx + x - 1.7, s.ty + y), (s.bx + x, s.ty + y - 1.7), (s.bx + x + 1.7, s.ty + y), (s.bx + x, s.ty + y + 1.7)], c, linha=0)
    s.cabeca(); s.rosto('#d83c3c', 'serio' if s.i != 3 else 'bravo', 'reta' if s.i != 3 else 'grito', sobr='#a8a0c0', blush=0); s.topo(h); s.franja(h, 'meio'); s.brilhocab('#ffffff', -6); [s.cab([(x - 1.4, 2), (x + 1.4, 2), (x, 6)], pt, linha=0, sobre=1) for x in (-8.6, 8.6)]
    [s.px(round(s.hx) + 5 + round(math.cos(k * TAU / 20) * 4 - .5), round(s.hy) + 2 + round(math.sin(k * TAU / 20) * 4), AM) for k in range(20)]; s.lin([(s.hx + 8.4, s.hy + 3), (s.hx + 9, s.hy + 8)], 1, AM, linha=0)
    if e: [caco(s, s.hx + x, s.hy - y - (s.i % 2), 2.6, a, c) for x, y, a, c in ((-5, 12.6, 1.6, VD), (0, 14.4, 1.6, VM), (5, 12.6, 1.6, AZ))]
    # ombreira de vitral de um lado só
    x, y = s.bx - 6.4, s.ty + 1.4; s.pol([(x - 5, y + 3.4), (x - 4, y - 2.4), (x + 1, y - 4), (x + 4, y - 1), (x + 3, y + 3.4)], AZ, luz=1.2); s.pol([(x - 4, y - 2.4), (x + 1, y - 4), (x, y + 3.4), (x - 2, y + 3.4)], VM, linha=0, sobre=1); s.pol([(x + 1, y - 4), (x + 4, y - 1), (x + 3, y + 3.4), (x + 1, y + 3.4)], VD, linha=0, sobre=1)
    X, Y = s.braco(PR, 1, 3.4, luva='#5c3c34', manga=.6); a = s.P['br'] + 52; x, y = s.arma(X, Y, a, 11, 1.8, '#c8c0d8', tras=6); r = [2.8, 3.1, 4.2, 5.2, 3.4][s.i]; s.eli(x, y, r, r, '#ff8c2c', luz=1.3); s.eli(x - .6, y - .6, r * .5, r * .5, '#fff4b0', linha=0); s.brilho(x, y, r * 2.6, AM, .6)
    [caco(s, s.bx + x, y - (s.i % 3) * 1.4, 1.9, a, c) for x, y, a, c in ((-17, 30, 1, VD), (16, 33, 2.4, RX), (-18, 18, 4, AM))]
def janela(q):  # vitral que aparece sobre o caminho, racha e estoura
    s = Des(96, 96); random.seed(4); X, Y = 48, 46; P = [(X + math.cos(k * TAU / 10 + .3) * (36 if k % 2 else 40), Y + math.sin(k * TAU / 10 + .3) * (36 if k % 2 else 40)) for k in range(10)]; M = [(X + math.cos(k * TAU / 5) * 16, Y + math.sin(k * TAU / 5) * 16) for k in range(5)]; F = []
    for k in range(10): m0, m1 = M[(k // 2) % 5], M[((k + 1) // 2) % 5]; F.append([P[k], P[(k + 1) % 10], m1] + ([m0] if m0 != m1 else []))
    F.append(M); s.brilho(X, Y, 44, AM, .3); d = [0, 2.4, 13][q]
    for i, Q in enumerate(F):
        c = np.mean(Q, 0); v = c - (X, Y); n = np.linalg.norm(v) + .01; g = gira(Q, [0, 0, 26 * (1 if i % 2 else -1)][q], c) if q == 2 else np.array(Q); g = c + (g - c) * [1, .95, .62][q] + v / n * d * (1 + .5 * (i % 3) * (q == 2)); s.pol([tuple(p) for p in g], CR[i % 5], luz=1.2, a=225)
    if q == 1: [s.lin(L, 1.8, '#ffffff', linha=0) for L in ([(6, 60), (30, 50), (44, 54), (66, 38), (92, 30)], [(44, 54), (40, 74), (48, 90)], [(66, 38), (62, 18), (70, 6)])]
    return s.fim()
def fio(q):  # trinco no ar: ataque básico
    s = Des(96, 40); L = [(4, 26), (24, 20), (36, 24), (58, 14), (72, 18), (92, 10)]; [s.lin(L, w, c, linha=0) for w, c in ((5, VM), (3, AM), (1.4, '#ffffff'))]; [caco(s, x, y, 3.6, x, CR[i % 5]) for i, (x, y) in enumerate(((22, 12), (40, 32), (58, 26), (74, 8), (12, 32)))]; s.brilho(48, 20, 40, VM, .3); return s.fim()
def bolha(q):  # vidro soprado: cresce e estoura
    s = Des(72, 64); r = [9, 16, 0][q]
    if r: s.eli(36, 32, r, r, '#ff8c2c', luz=1.3, a=235); s.eli(36 - r * .3, 32 - r * .35, r * .4, r * .32, '#fff4b0', linha=0); s.eli(36 + r * .2, 32 + r * .3, r * .5, r * .3, VM, linha=0, sobre=1); s.brilho(36, 32, r * 1.9, AM, .55)
    else: s.brilho(36, 32, 33, AM, .8); s.pol([(36 + math.cos(k * TAU / 20) * (28 if k % 2 else 17), 32 + math.sin(k * TAU / 20) * (28 if k % 2 else 17)) for k in range(20)], '#ff8c2c', luz=1.2); s.eli(36, 32, 12, 12, '#fff4b0', linha=0); [caco(s, 36 + math.cos(k * 1.05) * 27, 32 + math.sin(k * 1.05) * 24, 4, k, CR[k % 5]) for k in range(6)]
    return s.fim()
def terr(n, q):  # território: rosácea no chão e quatro prismas (n 3 ou 4)
    s = Des(200, 150); X, Y = 100, 92; R = [78, 92][n - 3]; k0 = q * .131; el = lambda a, r: (X + math.cos(a) * r, Y + math.sin(a) * r * .5)
    if n == 4: s.pol([el(a, R + 4) for a in np.arange(0, TAU, .13)], '#1c1430', a=215)
    for r0, r1, m, d in ((.7, 1, 16, 0), (.38, .7, 8, 2)):
        for k in range(m): a0 = k * TAU / m + k0 * (1 if m == 16 else -1); a1 = a0 + TAU / m * .9; s.pol([el(a0, R * r0), el(a0, R * r1), el((a0 + a1) / 2, R * r1), el(a1, R * r1), el(a1, R * r0)], CR[(k + d) % 5], a=150 if n == 3 else 215, luz=.8)
    A = [math.pi * .25 + k * math.pi / 2 for k in range(4)]; T = [el(a, R * .97) for a in A]; up = 20 if n == 3 else 32 + math.sin(q * TAU / 4) * 2
    for i, j, c in ((0, 2, VM), (1, 3, AZ), (0, 1, AM), (2, 3, AM), (1, 2, VD), (3, 0, RX)):
        if (i + j + q) % 2 or n == 4: a, b = (T[i][0], T[i][1] - up), (T[j][0], T[j][1] - up); s.lin([a, b], 3.4, c, linha=0); s.lin([a, b], 1.2, '#ffffff', linha=0)
    for i in (2, 3, 1, 0): x, y = T[i]; h = 34 if n == 3 else 48; y -= 0 if n == 3 else 9 + math.sin(q * TAU / 4 + i) * 2; w = 7 if n == 3 else 9; s.pol([(x - w, y - 3), (x - w, y - h * .72), (x, y - h), (x, y)], CR[i], luz=1.3); s.pol([(x + w, y - 3), (x + w, y - h * .72), (x, y - h), (x, y)], CR[(i + 2) % 5], luz=.9); s.brilho(x, y - h * .55, 15, '#ffffff', .3)
    return s.fim()
def exporta(): J = [janela(q) for q in range(3)]; folha([encolhe(m, .5, 96, 96, 24, 23) for m in J] + [encolhe(m, .75, 96, 96, 12, 11) for m in J] + J, 3, '../img/janela.png', 96, 96); folha([bolha(q) for q in range(3)], 3, '../img/bolha.png', 72, 64); folha([terr(n, q) for n in (3, 4) for q in range(4)], 4, '../img/terr.png', 200, 150)
