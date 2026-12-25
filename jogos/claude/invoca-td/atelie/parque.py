# Capitão Caos: dono do parque sombrio. Quem estica e amassa são os brinquedos.
from pixel import *; import chibi; from porcelana import DZ
TAU = math.pi * 2; RO = '#54387c'; AM = '#c89c48'; LA = '#a8582c'; TU = '#30b8b0'; RS = '#702c3c'; BR = '#dcd4c8'; K = '#181424'; N2 = '#2c2444'; CR = [RO, N2, '#235c68', '#3c2c5c', AM]
def estrela(s, x, y, r, c, a=-1.57): s.pol([(x + math.cos(a + k * TAU / 10) * (r if k % 2 == 0 else r * .46), y + math.sin(a + k * TAU / 10) * (r if k % 2 == 0 else r * .46)) for k in range(10)], c, luz=1.2)
def capitao(s, e):
    h = TU; j = RO; ou = AM if not e else '#e8c470'; o = -s.P['x'] - s.t; s.brilho(s.bx, 27, 18 + e * 5, TU if e else AM, .13 + e * .13)
    # chave de corda gigante nas costas: a marca dele
    a = [0, .5, 1.1, 1.7, 2.3][s.i]; w = abs(math.cos(a)) * 5 + 2; x, y = s.bx - 12, s.ty + 3; s.lin([(s.bx - 4, y), (x, y)], 2.4, '#b8b0d0'); [s.eli(x - .6, y + k * w, 3, max(2, w * .72), ou) for k in (-1, 1)]; [s.eli(x - .6, y + k * w, 1.1, max(.8, w * .3), K, linha=0) for k in (-1, 1)]
    if e: s.pol([(s.bx - 4, s.ty), (s.bx + 4, s.ty), (s.bx + 8 + o, 36), (s.bx + 3 + o, 34), (s.bx + o, 38), (s.bx - 4 + o, 34), (s.bx - 10 + o, 37)], N2)
    s.braco(j, 0, 3.6, luva=BR, manga=1)
    s.tronco(BR, 4.6, h=7.4)
    for k in (-1, 1): s.pol([(s.bx, s.ty + 6.4), (s.bx + k * 5, s.ty + 6.4), (s.bx + k * 8, s.y0 - 2.6), (s.bx + k * 1, s.y0 - 2.6)], LA, luz=1.2); s.pol([(s.bx + k * 4.4 - 3, s.y0 - 2.6), (s.bx + k * 4.4 + 3, s.y0 - 2.6), (s.bx + k * 4.4 + 3.8, s.y0 + .6), (s.bx + k * 4.4 - 3, s.y0 + .6)], BR)
    [s.pol([(s.bx + k * 1.6, s.ty), (s.bx + k * 6, s.ty + 1), (s.bx + k * 6.6, s.ty + 7.6), (s.bx + k * 2.2, s.ty + 7.4)], j) for k in (-1, 1)]; [s.lin([(s.bx + k * 1.8, s.ty + .6), (s.bx + k * 2.4, s.ty + 7)], 1.4, ou, linha=0) for k in (-1, 1)]; [s.px(s.bx + k * 4.8, s.ty + y, ou) for k in (-1, 1) for y in (3, 5)]
    if e: [(s.eli(s.bx + k * 6, s.ty + .8, 3.4, 2.2, ou), [s.px(s.bx + k * (4 + d), s.ty + 3.4, AM) for d in (0, 2, 4)]) for k in (-1, 1)]
    [s.cab([(x * 1.0 - r, y), (x, y - r), (x + r, y), (x, y + r)], h, 1, luz=1.2) for x, y, r in ((-10, 2 + s.t, 4.6), (10, 1 - s.t, 4.4), (-10.6, -5, 5), (10.6, -5.4, 5), (-6.6, -11 - s.t * .5, 5.4), (7, -11.4 + s.t * .5, 5.2), (0, -13 - s.t * .6, 5.8))]
    s.cabeca(); s.rosto('#d87c2c', 'normal' if s.i != 1 else 'feliz', 'nada', sobr='#1c6c70', blush=0); s.topo(h, 1.6 + e * 1.2); [s.espetos(h, ((-62, 12, 3), (62, 12, 3), (-28, 11, 3), (28, 11, 3)), 9) for _ in range(e)]; s.franja(h, 'pontas'); s.brilhocab('#c8fff8', -6)
    s.mapa(round(s.hx) - 2, round(s.hy) + 5, ['kkkkkk', 'kWWWWk', '.kkkk.'], dict(k='#701c38', W='#ffffff')); estrela(s, s.hx - 6.4, s.hy + 4.6, 1.9, AM)
    X, Y = s.braco(j, 1, 3.6, luva=BR, manga=1); x, y = (X * 2 + s.bx + 4.2) / 3, (Y * 2 + 31.4) / 3; s.eli(x, y, 2.8, 2.6, TU); s.eli(x, y, 1.4, 1.3, LA, linha=0)
    if e: [s.lin([(x + math.cos(a) * R, y + math.sin(a) * R * .5) for a in np.arange(0, TAU + .2, .4)], 1.3, c, linha=0) for R, c in (((5.4, AM), (7.6, TU)) if s.i not in (2, 3) else ((3.9, AM),))]
    if s.i in (2, 3): estrela(s, X + 4.4, Y - 3, 4.4, AM); s.brilho(X + 4, Y - 3, 9, AM, .5)
    [estrela(s, s.bx + x, y - (s.i % 2) * 1.4, 2.2, c) for x, y, c in ((17, 28, AM), (-19, 16, AM))]
    if e: [s.eli(s.bx + x + d, 39 - (d % 3 == 0) * 1.4, 2.6, 2, c) for x, c in ((-17, '#7c7094'), (15, '#7c7094')) for d in (0, 3)]
def mola(s, P0, P1, e, n=9, amp=5, c='#c8c0e0'):  # mola em zigue-zague
    a = np.array(P0, float); b = np.array(P1, float); d = b - a; L = np.linalg.norm(d) + .01; u = d / L; v = np.array([-u[1], u[0]]); s.lin([tuple(a + d * i / (n * 2) + v * amp * (0 if i in (0, n * 2) else 1 if i % 2 else -1)) for i in range(n * 2 + 1)], e, c)
def caixa(q):  # caixa-surpresa com luva de mola: 0 fechada, 1 abre, 2 estica, 3 amassa no alvo
    s = Des(170, 72); x, y = 22, 58; am = [1, 1.14, .94, 1][q]; w = 14 / am; h = 26 * am; ab = [0, 1, 1, 1][q]
    if q: gx = [0, 46, 124, 142][q]; gy = [0, 30, 28, 30][q]; mola(s, (x + 2, y - h + 4), (gx - 6, gy), 2.4, [0, 5, 9, 9][q], [0, 7, 4.4, 3.4][q]); k, m = [(1, 1), (1, 1), (1.24, .84), (.62, 1.34)][q]; s.eli(gx + 3, gy, 13 * k, 12 * m, RS, luz=1.3); s.eli(gx - 1 * k, gy - 9 * m, 7 * k, 5 * m, RS); s.pol([(gx - 14 * k, gy - 7 * m), (gx - 7 * k, gy - 8 * m), (gx - 7 * k, gy + 8 * m), (gx - 14 * k, gy + 7 * m)], AM); estrela(s, gx + 4, gy + 1, 5, AM)
    if q == 3: [s.lin([(159 + math.cos(a) * 6 - 4, 30 + math.sin(a) * 20), (159 + math.cos(a) * 9 - 2, 30 + math.sin(a) * 29)], 2, AM) for a in (-1.4, -.8, .8, 1.4)]
    s.pol([(x - w, y - h), (x + w, y - h), (x + w, y), (x - w, y)], RO, luz=1.2); s.pol([(x - w, y - h), (x + w, y - h), (x + w, y - h + 4), (x - w, y - h + 4)], AM, linha=0, sobre=1); estrela(s, x, y - h * .42, 7, AM); s.pol([(x - w - 1, y - h - 3), (x + w + 1, y - h - 3), (x + w + 1, y - h + 1), (x - w - 1, y - h + 1)] if not ab else [(x - w - 1, y - h), (x - w - 12, y - h - 14), (x - w - 9, y - h - 17), (x - w + 2, y - h - 2)], LA); return s.fim()
def joao(q, z=1.):  # joão-bobo inflável: em pé, deita para trás, bate amassando, pula esticado
    s = DZ(168, 150, .8); X, Y = 78, 138; inc, sx, sy, dy = [(0, 1, 1, 0), (-.5, .95, 1.06, 0), (1.05, 1.2, .82, 0), (.12, .8, 1.24, -16)][q]; c, d = math.cos(inc), math.sin(inc); P = lambda x, y: (X + (x * sx * c + y * sy * d) * z, Y + dy - (y * sy * c - x * sx * d) * z - (0 if q != 2 else 10)); El = lambda x, y, rx, ry, cor, **k: s.pol([P(x + math.cos(a) * rx, y + math.sin(a) * ry) for a in np.arange(0, TAU, .2)], cor, **k)
    s.eli(X + (18 if q == 2 else 0), 141, 40 if q != 3 else 26, 5, '#2c2448', linha=0, a=90); C = [P(math.cos(a) * 32 * (1 - .16 * math.sin(a)), 48 + math.sin(a) * 48) for a in np.arange(0, TAU, .12)]; s.pol(C, RO, luz=1.4)
    for y0, y1, cor in ((1, 18, N2), (18, 21, AM), (21, 36, '#3c2c5c'), (36, 39, AM)):
        w = lambda y: 32 * (1 - .16 * (y - 48) / 48) * math.sqrt(max(0, 1 - ((y - 48) / 48) ** 2)) - 1; Q = [(-w(y), y) for y in np.linspace(y0, y1, 6)] + [(w(y), y) for y in np.linspace(y1, y0, 6)]; s.pol([P(*v) for v in Q], cor, linha=0, sobre=1)
    [(s.pol([P(k * 4, 64), P(k * 8, 71), P(k * 21, 77), P(k * 19, 67), P(k * 11, 62)], K), s.pol([P(k * 8, 66), P(k * 11, 70), P(k * 18, 73.4), P(k * 16, 67.4), P(k * 11, 65)], TU, linha=0, luz=.6)) for k in (-1, 1)]; s.pol([P(-20, 58), P(-9, 53), P(9, 53), P(20, 58), P(12, 45), P(0, 42), P(-12, 45)], K)
    s.lin([P(-17, 55), P(-13, 50.5), P(-9, 53), P(-5, 48), P(0, 52), P(5, 48), P(9, 53), P(13, 50.5), P(17, 55)], 2, BR, linha=0); [(s.pol([P(k * 2, 92), P(k * 14, 88), P(k * 32, 100), P(k * 38, 92), P(k * 30, 112), P(k * 10, 106)], c, luz=1.2), El(k * 38, 91, 3.4, 3.4, AM)) for k, c in ((-1, N2), (1, RS))]
    if q == 2: [estrela(s, x, y, r, c) for x, y, r, c in ((150, 118, 8, AM), (134, 134, 6, BR), (158, 96, 5, AM))]
    return s.fim()
def castelo(q):  # castelo inflável: cai esticado, bate amassado
    s = DZ(168, 150, .9); X, Y = 84, 134; sx, sy, dy = [(.84, 1.16, -22), (1.22, .66, 0), (.96, 1.06, -4)][q]; P = lambda x, y: (X + x * sx, Y + dy - y * sy); R = lambda x0, x1, y0, y1, c, **k: s.pol([P(x0, y0), P(x0 - 1.5, (y0 + y1) / 2), P(x0, y1), P(x1, y1), P(x1 + 1.5, (y0 + y1) / 2), P(x1, y0)], c, 1, **k)
    s.eli(X, 137, 58 * sx, 6, '#2c2448', linha=0, a=90)
    for k, c in ((-1, N2), (1, N2)):
        R(k * 40 - 12, k * 40 + 12, 0, 66, c, luz=1.3); [s.eli(*P(k * 40 + d, 68), 5.4 * sx, 6 * sy, AM) for d in (-9, 0, 9)]; s.pol([P(k * 40 - 1, 74), P(k * 40 - 1, 94), P(k * 40 + 13, 87), P(k * 40, 82)], RS)
    R(-30, 30, 0, 46, RO, luz=1.2); [s.eli(*P(d, 48), 6 * sx, 6.4 * sy, AM) for d in (-22, -11, 0, 11, 22)]; s.pol([P(-11, 0), P(-12, 18), P(-6, 29), P(6, 29), P(12, 18), P(11, 0)], K); [(s.pol([P(k * 13, 27), P(k * 24, 34), P(k * 23, 25)], K), s.pol([P(k * 15.6, 27.4), P(k * 22.4, 31.6), P(k * 21.8, 26.4)], TU, linha=0)) for k in (-1, 1)]; [s.pol([P(x - 2.4, 27 - abs(x) * .5), P(x + 2.4, 27 - abs(x) * .5), P(x, 19)], BR, linha=0) for x in (-6, 0, 6)]; [s.lin([P(x, 4), P(x, 40)], 1, '#7c5ca8', linha=0, sobre=1) for x in (-26, 26)]
    if q == 1: [(s.pol([(X + k * 70, 138), (X + k * 82, 118), (X + k * 78, 138)], AM), s.lin([(X + k * 58, 144), (X + k * 82, 142)], 2.4, BR)) for k in (-1, 1)]
    return s.fim()
def chao(q, n):  # n 1 pula-pula sob o caminho; n 4 parque inteiro com o chão ondulando
    s = Des(200, 130); X, Y = 100, 78; R = [0, 62, 0, 0, 92][n]; f = q * TAU / 4; on = lambda r: math.sin(r * .13 - f) * (4 if n > 1 else 3) * (1 if r > 6 else .4)
    if n == 1:
        s.pol([(X + math.cos(a) * (R + 6), Y + 9 + math.sin(a) * (R + 6) * .46) for a in np.arange(0, TAU, .1)], RO); [s.lin([(X + math.cos(a) * (R + 3), Y + 7 + math.sin(a) * (R + 3) * .46), (X + math.cos(a) * R * .86, Y + on(R * .86) + math.sin(a) * R * .4)], 1.4, '#d8d0f0', linha=0) for a in np.arange(0, TAU, .22)]
    M = 6 if n > 1 else 4; N = 16 if n > 1 else 10
    for i in range(M, 0, -1):
        r1 = R * (1 if n > 1 else .86) * i / M
        for k in range(N): a0, a1 = k * TAU / N, (k + 1) * TAU / N; r0 = R * (1 if n > 1 else .86) * (i - 1) / M; g = lambda a, r: (X + math.cos(a) * r, Y + math.sin(a) * r * .46 + on(r)); s.pol([g(a0, r0), g(a0, r1), g((a0 + a1) / 2, r1), g(a1, r1), g(a1, r0)], CR[(i + k) % (5 if n > 1 else 2) + (0 if n > 1 else 2)], linha=0, luz=.9, a=235)
    if n > 1:
        for x, y, c in ((-66, 6, RS), (62, -10, N2), (30, 24, RO), (-34, -22, RS)): r = math.hypot(x, y * 2); yy = Y + y + on(r) - 9 - max(0, math.sin(f + x)) * 12; k = 1 + math.sin(f + x) * .16; s.eli(X + x, yy, 7 / k, 7 * k, c, luz=1.3); s.lin([(X + x - 5 / k, yy + 1), (X + x + 5 / k, yy + 1)], 2, BR, linha=0, sobre=1)
    return s.fim()
def ioio(q):  # ioiô elétrico: o fio dobra e ondula
    s = Des(170, 72); f = q * TAU / 4; P = [(8 + t * 132, 40 + math.sin(t * 7 - f) * 15 * (1 - t * .4)) for t in np.linspace(0, 1, 26)]; s.lin(P, 5.4, '#1c7ca8', linha=0); s.lin(P, 3.2, TU, linha=0); s.lin(P, 1.2, '#ffffff', linha=0); [s.lin([(P[i][0], P[i][1]), (P[i][0] + 3, P[i][1] - 7 * k), (P[i][0] + 7, P[i][1] - 4 * k), (P[i][0] + 9, P[i][1] - 11 * k)], 1.3, '#a0fff8', linha=0) for i, k in ((5, 1), (11, -1), (17, 1), (22, -1))]
    x, y = P[-1]; s.brilho(x + 6, y, 24, TU, .5); s.eli(x + 8, y, 14, 14, RO, luz=1.3); s.eli(x + 8, y, 9, 9, AM); estrela(s, x + 8, y, 6.4, BR, f); return s.fim()
def luva(q):  # luva de boxe da mola: normal, esticada, amassada
    s = Des(44, 40); k, m = [(1, 1), (1.24, .84), (.66, 1.34)][q]; gx, gy = 20, 20; z = .86; s.eli(gx + 3, gy, 13 * k * z, 12 * m * z, RS, luz=1.3); s.eli(gx - k, gy - 9 * m * z, 7 * k * z, 5 * m * z, RS); s.pol([(gx - 14 * k * z, gy - 7 * m * z), (gx - 7 * k * z, gy - 8 * m * z), (gx - 7 * k * z, gy + 8 * m * z), (gx - 14 * k * z, gy + 7 * m * z)], AM); estrela(s, gx + 4, gy + 1, 4.4, AM); return s.fim()
def caixinha(q):
    s = Des(40, 36); x, y, w, h = 22, 33, 8.4, 15; q and s.pol([(x - w, y - h), (x - w - 7, y - h - 9), (x - w - 5, y - h - 11), (x - w + 2, y - h - 1)], LA); s.pol([(x - w, y - h), (x + w, y - h), (x + w, y), (x - w, y)], RO, luz=1.2); s.pol([(x - w, y - h), (x + w, y - h), (x + w, y - h + 3), (x - w, y - h + 3)], AM, linha=0, sobre=1); estrela(s, x, y - h * .4, 4.4, AM); q or s.pol([(x - w - 1, y - h - 2), (x + w + 1, y - h - 2), (x + w + 1, y - h + 1), (x - w - 1, y - h + 1)], LA); return s.fim()
def disco(q): s = Des(32, 32); s.brilho(16, 16, 15, TU, .5); s.eli(16, 16, 10, 10, RO, luz=1.3); s.eli(16, 16, 6.6, 6.6, AM); estrela(s, 16, 16, 4.8, BR, q * .63); return s.fim()
def exporta():
    folha([luva(q) for q in range(3)], 3, '../img/luva.png', 44, 40); folha([caixinha(q) for q in range(2)], 2, '../img/caixinha.png', 40, 36); folha([disco(q) for q in range(2)], 2, '../img/ioio.png', 32, 32); folha([chao(q, n) for n in (1, 4) for q in range(4)], 4, '../img/chao.png', 200, 130)
    for f, m, a in ((joao, 4, 'bobo'), (castelo, 3, 'castelo')): L = [f(q) for q in range(m)]; folha(L, m, '../img/' + a + '.png', L[0].shape[1], L[0].shape[0])
