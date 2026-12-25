# Chronos: viajante do deserto do tempo, o Titã das Areias e o relógio partido.
from pixel import *; import chibi
TAU = math.pi * 2; NO = '#3c3c94'; NC = '#5c64c8'; TU = '#4ce8d0'; CO = '#e08c5c'; AR = '#ffd8a0'; VI = '#9c3458'
def numeral(s, x, y, k, c, z=1.):  # algarismo romano de mostrador
    for dx in [(0,), (-1.6, 1.6), (-2.6, 0, 2.6), (-2, 2)][k % 4]: s.lin([(x + dx * z, y - 3 * z), (x + (dx * .2 if k % 4 == 3 else dx) * z, y + 3 * z)], 1.7 * z, c)
def ampul(s, x, y, w, h, q, vidro='#c8fff4'):  # ampulheta com a areia caindo
    s.pol([(x - w, y - h), (x + w, y - h), (x + w * .16, y), (x + w, y + h), (x - w, y + h), (x - w * .16, y)], vidro, luz=1.1); t = (q % 4) / 4; s.pol([(x - w * .7 * (1 - t * .5), y - h * (.75 - t * .3)), (x + w * .7 * (1 - t * .5), y - h * (.75 - t * .3)), (x, y - 1)], CO, linha=0, sobre=1); s.pol([(x - w * .8, y + h - 1), (x + w * .8, y + h - 1), (x, y + h * (.72 - t * .4))], CO, linha=0, sobre=1); s.lin([(x, y - 1), (x, y + h - 2)], 1, AR, linha=0, sobre=1); [s.lin([(x - w - 1, y + k * h), (x + w + 1, y + k * h)], 2.4, CO) for k in (-1, 1)]
def chronos(s, e):
    c = VI if not e else '#28285c'; h = '#2ca89c' if not e else '#5cf0dc'; cr = '#fff0d8'; o = -s.P['x'] - s.t; s.brilho(s.bx, 27, 19 + e * 4, AR, .16 + e * .14)
    if e:  # algarismos flutuando em volta, no lugar de coroa
        for k in range(6): a = -math.pi * .98 + k * math.pi * .192 + (s.i % 2) * .05; numeral(s, s.hx + math.cos(a) * 19.4, s.hy + 3 + math.sin(a) * 17.4, k, [TU, AR][k % 2], .85)
        s.pol([(s.bx - 5, s.ty), (s.bx + 4, s.ty), (s.bx + 7 + o, 34), (s.bx + 1 + o, 37), (s.bx - 6 + o, 35), (s.bx - 13 + o * 1.3, 38), (s.bx - 12 + o, 30)], AR, luz=.9)
    [s.mecha(x, 1, L, h, (4.4, 2.6), 1.4, dx) for x, L, dx in ((-8, 19, -4), (-5, 21, -1.6), (7.4, 17, 2.4))]; [s.eli(s.hx + x + o * .7, s.hy + y, 1.6, 1.4, CO) for x, y in ((-12, 17), (-7, 19.6), (9.8, 15.4))]
    s.braco(c, 0, 3.4, luva=s.pele, manga=1.4); s.pernas('#4c3850' if not e else '#1c1c44', '#6c4030' if not e else CO, cano=4.4); s.tronco(c, 5.4, saia=3.4, h=11.4); s.pol([(s.bx - 1.4, s.ty), (s.bx + 2, s.ty), (s.bx + 2.6, s.ty + 11), (s.bx - 2, s.ty + 11)], cr, linha=0); s.ret(s.bx - 5.4, s.ty + 6, 11, 2, CO); ampul(s, s.bx + .4, s.ty + 7.2, 1.9, 2.5, s.i)
    if e: [s.px(s.bx + x, s.ty + y, cr) for x, y in ((-4, 3), (4, 4), (-5, 9), (5, 10), (-3, 11))]; [s.eli(s.bx + k * 5.6, s.ty + 1.4, 3, 2.3, CO) for k in (-1, 1)]
    s.cabeca(); s.rosto('#ffac2c', 'normal', 'gato' if s.i != 3 else 'grito', sobr='#1c6c68'); s.topo(h); s.franja(h, 'lado'); s.brilhocab('#a0fff0', -5.8)
    s.cab([(-10, -6.6), (0, -8.6), (10, -6.6), (10, -4.2), (0, -6), (-10, -4.2)], cr if not e else CO); s.eli(s.hx + 5, s.hy - 7, 2.6, 2.6, CO); s.lin([(s.hx + 5, s.hy - 7), (s.hx + 5, s.hy - 8.6)], 1, '#3c2030', linha=0); s.cachecol(cr if not e else AR, 8, 0); s.lin([(s.bx - 3, s.ty + 1), (s.bx - 4.4 + o * .4, s.ty + 5), (s.bx - 3.6 + o * .8, s.ty + 9)], [3, 2.2], cr if not e else AR)
    X, Y = s.braco(c, 1, 3.4, luva=s.pele, manga=1.4); s.eli((X + s.bx + 4) / 2 + 1.4, (Y + 31.4) / 2, 2, 1.8, CO)
    if s.i in (2, 3): s.brilho(X + 2, Y - 2, 9, AR, .6); s.eli(X + 2.4, Y - 2.4, 1.6, 1.6, '#ffffff', linha=0)
    [s.px(s.bx + x, y - (s.i % 3) * 1.8, AR) for x, y in ((-16, 34), (15, 22), (-18, 22), (17, 36))]
def ponteiro(s, x, y, ang, L, z=1.):  # ponteiro de relógio gigante: a arma do titã
    a = math.radians(ang); d = np.array([math.sin(a), -math.cos(a)]); n = np.array([-d[1], d[0]]); f = lambda u, v: tuple(np.array([x, y], float) + d * u + n * v * z); s.lin([f(-9, 0), f(L * .55, 0)], 3 * z, CO); s.eli(*f(L * .5, 0), 5.4 * z, 5.4 * z, CO); s.eli(*f(L * .5, 0), 2.6 * z, 2.6 * z, NO, linha=0); s.pol([f(L * .56, -4.4), f(L * .8, -5.4), f(L, 0), f(L * .8, 5.4), f(L * .56, 4.4)], TU, luz=1.3); s.eli(*f(-10, 0), 2.8 * z, 2.8 * z, CO); return f(L * .8, 0)
def tita(n, q):  # n 0..4 = melhoria; q 0-3 parado, 4-7 atacando
    s = Des(184, 164); X, B = 88, 154; f = q % 4 * TAU / 4; b = math.sin(f) if q < 4 else 0; at = q - 4; z = [.74, .8, .86, .94, 1.02][n]; P = lambda x, y: (X + x * z + (0 if at < 0 else [-3, 4, 7, 2][at]), B - y * z + b * 1.6)
    s.brilho(X, 88, 54 + n * 5, '#5c7cf0', .12 + n * .03)
    if n >= 4:  # mostradores girando atrás das costas
        for R, w, c in ((62, 2.4, CO), (48, 1.4, TU)): s.lin([(X + math.cos(a) * R, 78 + math.sin(a) * R) for a in np.arange(0, TAU + .1, .12)], w, c, linha=0)
        for k in range(12): a = k * TAU / 12 + f * .083 * 2; numeral(s, X + math.cos(a) * 55, 78 + math.sin(a) * 55, k, AR if k % 3 else TU, 1.25)
    # manto que vira areia embaixo, com pernas e tronco humanos
    [s.lin([P(k * 9, 50), P(k * 12, 28), P(k * 13, 6)], [13 * z, 8 * z], NO) for k in (-1, 1)]; [s.pol([P(k * 6, 6), P(k * 19, 6), P(k * 21, 0), P(k * 6, 0)], CO) for k in (-1, 1)]
    s.pol([P(-15, 62), P(15, 62), P(24 + b * 2, 22), P(15, 27), P(8 + b, 15), P(0, 25), P(-8 + b, 15), P(-15, 27), P(-24 + b * 2, 22)], NC); s.pol([P(-20, 92), P(-14, 97), P(14, 97), P(20, 92), P(15, 58), P(-15, 58)], NO, luz=1.2); [s.px(*P(x, y), '#e8f0ff') for x, y in ((-12, 86), (12, 88), (-10, 66), (11, 70), (-17, 34), (17, 38), (-8, 44), (7, 36), (15, 80), (-14, 76))]
    s.lin([P(-15, 60), P(0, 57), P(15, 60)], 4 * z, CO)
    if n >= 2: ampul(s, *P(0, 77), 6.4 * z, 10 * z, q); s.brilho(*P(0, 77), 20, AR, .35)
    else: s.lin([P(-12, 92), P(0, 80), P(12, 92)], 2.4, CO)
    # cabeça serena, barba e cabelo de areia ao vento
    if n >= 3: s.lin([(P(0, 113)[0] + math.cos(a) * 22 * z, P(0, 113)[1] + math.sin(a) * 22 * z) for a in np.arange(math.pi * .92, math.pi * 2.09, .1)], 3, CO); [numeral(s, P(0, 113)[0] + math.cos(a) * 22 * z, P(0, 113)[1] + math.sin(a) * 22 * z, i, TU, 1.) for i, a in enumerate((3.4, 4.05, 4.71, 5.37, 6.0))]
    s.pol([P(-11, 114), P(-20, 118 + b * 2), P(-27, 110 + b * 3), P(-19, 109), P(-24, 101 + b * 2), P(-11, 104)], AR); s.eli(*P(0, 96), 5 * z, 5 * z, NC, linha=0); s.pol([P(-10, 120), P(10, 120), P(11.6, 109), P(7, 99), P(-7, 99), P(-11.6, 109)], NC, 1, luz=1.1); s.pol([P(-9, 106), P(-4, 104), P(0, 106), P(4, 104), P(9, 106), P(8, 95), P(3 + b * 1.4, 84), P(-1 + b * 2, 80), P(-5 + b, 88), P(-8, 95)], AR); s.pol([P(-12.4, 113), P(-11, 122), P(0, 127), P(11, 122), P(12.4, 113), P(5, 118), P(-5, 118)], AR)
    [s.lin([P(k * 7.6, 111), P(k * 3, 110)], 1.7 if at < 1 else 2.8, '#ffffff', linha=0) for k in (-1, 1)]; [s.brilho(*P(k * 5, 110), 5, '#ffffff', .4) for k in (-1, 1)]
    # braços de mangas largas com os dois ponteiros
    A = {-1: ((30, 62 + b * 2, 18 + b * 3), (-30, 60 - b * 2, -24 - b * 3)), 0: ((6, 112, -52), (-34, 84, -70)), 1: ((38, 88, 66), (-20, 104, -10)), 2: ((36, 58, 122), (30, 92, 78)), 3: ((34, 60, 60), (12, 64, 118))}[at if q >= 4 else -1]; L = [34, 42, 44, 50, 54][n]
    for k, (x, y, g), l in ((-1, A[1], L * .74), (1, A[0], L)):
        S = P(k * 17, 90); M = P(x, y); E = ((S[0] + M[0]) / 2 + k * 5 * z, (S[1] + M[1]) / 2 + 5 * z); pt = ponteiro(s, *M, g, l * z, z); s.lin([S, E, M], [9 * z, 12 * z], NO, luz=1.2); s.eli(*M, 4.8 * z, 4.6 * z, NC); s.lin([((E[0] + M[0] * 2) / 3 - 4 * z, (E[1] + M[1] * 2) / 3), ((E[0] + M[0] * 2) / 3 + 4 * z, (E[1] + M[1] * 2) / 3)], (2.6 + (n > 0) * 1.4) * z, CO)
        if n and at in (1, 2): s.brilho(*pt, 15, TU, .6)
        if n >= 3: s.pol([(S[0] - k * 9 * z, S[1] - 6 * z), (S[0] + k * 5 * z, S[1] - 13 * z), (S[0] + k * 17 * z, S[1] - 3 * z), (S[0] + k * 12 * z, S[1] + 7 * z), (S[0] - k * 4 * z, S[1] + 4 * z)], CO, luz=1.2); s.eli(S[0] + k * 5 * z, S[1] - 3 * z, 2.8 * z, 2.8 * z, TU)
    if at in (1, 2):  # rastro de areia em arco
        c0 = P(17, 90); R = (L + 26) * z
        for r, w, c in ((R, 5, AR), (R - 7, 2.4, TU)): s.lin([(c0[0] + math.cos(a) * r, c0[1] + math.sin(a) * r) for a in np.arange(-1.25 + at * .45, .1 + at * .42, .12)], [1, w], c, linha=0)
    [s.eli(X + x, B - 3 - ((i * 7 + q * 5) % 26), 1.5, 1.3, AR, linha=0) for i, x in enumerate((-34, -22, 26, 37, -44, 47))]; m = s.fim()
    if n == 0: m[..., 3] = (m[..., 3] * .72).astype(np.uint8)
    return m
def relogio(n, q):  # rota 2: relógio de areia partido, algarismos soltos
    s = Des(112, 112); X = 56; Y = 52; f = q * TAU / 4; R = [0, 27, 30, 34, 43][n]; s.brilho(X, Y, R + 9, AR, .25); falta = [(), (3, 4), (3, 4, 9), (3, 4, 9, 10), (1, 4, 7, 10)][n]
    for k in range(12):
        if k in falta: continue
        a0 = k * TAU / 12 - (f * .04 if n > 3 else 0); d = 3 + math.sin(f + k) * 1.6 if n > 3 and k % 3 == 0 else 0; s.lin([(X + math.cos(a) * (R + d), Y + math.sin(a) * (R + d)) for a in np.linspace(a0, a0 + TAU / 13, 5)], 3.4, CO)
    [numeral(s, X + math.cos(k * TAU / 8 - f * .1) * (R - 8), Y + math.sin(k * TAU / 8 - f * .1) * (R - 8), k, TU if k % 2 else AR, .95) for k in range(8)]; [s.lin([(X, Y), (X + math.cos(-f + g) * l, Y + math.sin(-f + g) * l)], [2.6, 1.4], c) for l, g, c in ((R * .62, 0, TU), (R * .42, 2.1, AR))]
    if n >= 2: [numeral(s, X + math.cos(k * TAU / 6 + f / 6) * (R + 10), Y + 6 + math.sin(k * TAU / 6 + f / 6) * (R * .62), k, '#ffffff', 1.3) for k in range(6)]
    m = s.fim(); m[..., 3] = (m[..., 3] * .82).astype(np.uint8); return m
def numeros():
    L = []
    for c in (TU, AR):
        for k in range(4): s = Des(16, 16); numeral(s, 8, 8, k, c, 1.5); L.append(s.fim())
    return L
def exporta(): folha([tita(n, q) for n in range(5) for q in range(8)], 8, '../img/tita.png', 184, 164); folha([relogio(n, q) for n in (1, 2, 3, 4) for q in range(4)], 4, '../img/relogio.png', 112, 112); folha(numeros(), 4, '../img/numeros.png', 16, 16)
