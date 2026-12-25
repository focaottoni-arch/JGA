# General Breu e o exército de porcelana rachada: soldados, cavaleiros, gigante e portais.
from pixel import *; import chibi, random
class DZ(Des):  # mesmo desenho em outra escala, com contorno sempre de 1 pixel
    def __init__(s, w, h, z): super().__init__(round(w * z), round(h * z)); s.z = z
    def pol(s, P, c, suave=0, **k): return super().pol([(x * s.z, y * s.z) for x, y in P], c, suave, **k)
    def eli(s, x, y, rx, ry, c, **k): return super().eli(x * s.z, y * s.z, rx * s.z, ry * s.z, c, **k)
    def lin(s, P, e, c, **k): return super().lin([(x * s.z, y * s.z) for x, y in P], [max(1, v * s.z) for v in e] if isinstance(e, (list, tuple)) else max(1, e * s.z), c, **k)
    def px(s, x, y, c, a=255): super().px(x * s.z, y * s.z, c, a)
    def brilho(s, x, y, r, c, f=.5): super().brilho(x * s.z, y * s.z, r * s.z, c, f)
TAU = math.pi * 2; PO = '#dedad2'; P2 = '#a8a4a4'; BZ = '#8c6c40'; B2 = '#5c4a38'; TQ = '#30dcc8'; TC = '#d0fff6'; VE = '#2c4c3e'; PT = '#1a1820'; CZ = '#90909c'; VI = '#a070f0'; AC = '#c8ccd4'
R = math.radians; V = lambda P, a, L: (P[0] + math.sin(R(a)) * L, P[1] + math.cos(R(a)) * L)
def racha(s, P, w=1, c=TQ): s.lin(P, w, c, linha=0, sobre=1, chapado=1)
def anda(q): f = q * TAU / 4; a, b = math.sin(f), math.cos(f); return dict(inc=7, lf=27 * a, kf=8 + 26 * max(0, b), lb=-27 * a, kb=8 + 26 * max(0, -b), af=8 - 20 * a, ef=48, ab=6 + 20 * a, eb=44, w=128)
ERGUE = dict(inc=-9, lf=24, kf=18, lb=-20, kb=12, af=138, ef=34, ab=-24, eb=30, w=232); BATE = dict(inc=20, lf=46, kf=46, lb=-34, kb=10, af=66, ef=12, ab=-34, eb=30, w=78)
def guerreiro(s, X, Y, z, p, n, g=0, monta=0, arma='espada'):
    lw = 1.5 if g else 1; perna = lambda h, a, k: (V(h, a, 10 * z), V(V(h, a, 10 * z), a - k, 10 * z)); fy = max(perna((X, 0), p['l' + c], p['k' + c])[1][1] for c in 'fb'); h = (X, Y) if monta else (X, Y - fy - 2 * z)
    i = R(p['inc']); u = np.array([math.sin(i), -math.cos(i)]); v = np.array([math.cos(i), math.sin(i)]); T = lambda x, y: tuple(np.array(h) + v * x * z + u * y * z); c = T(1, 22.4)
    def membro(a, e, ombro, frente):
        q = T(*ombro); m = V(q, a, 8 * z); d = V(m, a + e, 8 * z); cor = PO if frente else P2; s.lin([q, m], [4.4 * z * lw, 3.6 * z * lw], cor); s.lin([m, d], [3.6 * z * lw, 3 * z * lw], cor); racha(s, [q, m], max(1, z * .5)) if frente and g else 0
        if n: s.lin([((m[0] * 2 + d[0]) / 3, (m[1] * 2 + d[1]) / 3), d], 4.2 * z * lw, BZ if frente else B2)
        s.eli(*m, 1.7 * z * lw, 1.7 * z * lw, B2); s.eli(*d, 1.9 * z * lw, 1.9 * z * lw, PT if n else cor); return q, d
    def base(a, k, frente):
        m, d = perna(h, a, k); cor = PO if frente else P2; s.lin([h, m], [5.4 * z * lw, 4.4 * z * lw], cor); s.lin([m, d], [4.4 * z * lw, 3.2 * z * lw], cor)
        if n: s.lin([((m[0] * 3 + d[0]) / 4, (m[1] * 3 + d[1]) / 4), d], [5 * z * lw, 3.8 * z * lw], BZ if frente else B2)
        else: racha(s, [((m[0] + d[0]) / 2 - z, (m[1] + d[1]) / 2 - z), ((m[0] + d[0]) / 2 + z, (m[1] + d[1]) / 2 + z)])
        s.eli(*m, 2 * z * lw, 2 * z * lw, B2); x, y = d; s.pol([(x - 2.2 * z * lw, y - 1.4 * z), (x + 1.8 * z, y - 1.4 * z), (x + 4.6 * z * lw, y + 1 * z), (x + 4.6 * z * lw, y + 2 * z), (x - 2.2 * z * lw, y + 2 * z)], B2 if n else cor)
    if n == 2 and not g: s.pol([T(-3, 16), T(3, 16), T(-3, -3), (T(-11, -6)[0], T(-11, -6)[1]), T(-9, 4)], VE)  # manto curto
    if g: s.pol([T(-6, 17), T(4, 17), T(-2, -8), T(-16, -13), T(-19, -6), T(-13, 6)], VE); s.pol([T(-16, -13), T(-19, -6), T(-14, -3), T(-11, -9)], PT, linha=0, sobre=1)
    _, me = membro(p['ab'], p['eb'], (-5 * lw, 14), 0)
    if n == 2 and not g and not monta: s.pol([(me[0] + math.cos(a) * 6.4 * z, me[1] + math.sin(a) * 7.6 * z) for a in np.arange(0, TAU, TAU / 6)], B2, luz=1.2); s.eli(*me, 1.8 * z, 1.8 * z, TQ, linha=0)
    if not monta: base(p['lb'], p['kb'], 0)
    base(p['lf'], p['kf'], 1)
    s.pol([T(-4.8 * lw, 3), T(5 * lw, 3), T(6.4 * lw, -6), T(2, -7.6), T(-1, -5.6), T(-6 * lw, -7)], VE if n else PT, luz=.9)
    if n: [s.pol([T(x - 1.9 * lw, 2.4), T(x + 1.9 * lw, 2.4), T(x + 2.2 * lw, -3.6), T(x, -5), T(x - 2.2 * lw, -3.6)], BZ) for x in (-3.4 * lw, 3.6 * lw)]
    s.pol([T(-4 * lw, 1), T(-6.2 * lw, 12), T(-4 * lw, 16.6), T(4 * lw, 16.6), T(6.4 * lw, 12), T(4.2 * lw, 1)], PO, luz=1.1)
    if n: s.pol([T(-4 * lw, 5), T(-6.2 * lw, 12), T(-3.4 * lw, 15.6), T(3.4 * lw, 15.6), T(6.4 * lw, 12), T(4.4 * lw, 5), T(0, 3)], BZ, luz=1.2); s.pol([T(.6, 13.4), T(2.8 * lw, 10.6), T(.6, 7.4), T(-1.6 * lw, 10.6)], TQ, linha=0, luz=.4); g and [s.lin([T(-5.6 * lw, y), T(0, y - 2), T(5.8 * lw, y)], z * .8, B2, linha=0, sobre=1) for y in (6.4,)]
    else: s.lin([T(-5, 14), T(4, 3)], 2 * z, B2); racha(s, [T(4, 14), T(1.4, 11), T(3, 8), T(1, 5)]); racha(s, [T(-4, 8), T(-1.4, 6)])
    s.lin([T(-4.4 * lw, 2), T(4.6 * lw, 2)], 2 * z, B2); s.lin([T(0, 16), c], 3 * z * lw, PT)
    k = z * (1.06 if g else 1); C = lambda x, y: (c[0] + x * k, c[1] + y * k); s.pol([C(-4.2, -2), C(-3.6, 3), C(.4, 5.4), C(3.6, 4), C(4.4, -1), C(2.4, -5), C(-2.4, -5)], PO, 1, luz=.9)
    s.lin([C(1, .1), C(3.8, -.1)], max(1, z * .9), PT, linha=0, chapado=1); s.lin([C(1.8, .1), C(3.4, 0)], max(1, z * .6), TQ, linha=0, chapado=1); s.brilho(*C(3, 0), 5 * z, TQ, .3); racha(s, [C(-1, -4.6), C(-.4, -1.6), C(-2, .4), C(-1, 3.4)], max(1, z * .45)); s.lin([C(1.8, 3.2), C(3.4, 3)], max(1, z * .3), '#5c5058', linha=0, chapado=1)
    if n:
        s.pol([C(-5, 1.6), C(-5.2, -2.6), C(-2.6, -6.2), C(1.4, -6.6), C(4.6, -4), C(5.2, -.8), C(2.8, -1.6), C(1, -1.2), C(-1.6, -.6), C(-2.6, 3.4)], BZ, luz=1.2); s.lin([C(1.6, -6), C(3.4, -1.4)], max(1, z * .6), B2, linha=0, sobre=1)
        if n == 2 or g: s.pol([C(2, -6), C(-1, -10), C(-7, -9.4), C(-10, -3), C(-8, 1.6), C(-6, -3.6), C(-3, -6)], VE if not g else PT, luz=1.2)
        if g: [s.pol([C(a, -4), C(a + d * 5, -8), C(a + d * 5.4, -13), C(a + d * 2, -8.6)], BZ, luz=1.3) for a, d in ((-3, -1), (3, 1))]
    q, d = membro(p['af'], p['ef'], (4.6 * lw, 14), 1); w = p['w']; r = np.array(V((0, 0), w, 1)); t = np.array([-r[1], r[0]]); D = np.array(d); L = lambda a, b=0: tuple(D + r * a * z + t * b * z)
    if arma == 'lanca': s.lin([L(-13), L(25)], 1.6 * z, B2); s.pol([L(24, -2), L(33), L(24, 2)], AC, luz=1.3); s.pol([L(22, -1.6), L(25, -1.6), L(25, 1.6), L(22, 1.6)], TQ, linha=0)
    elif arma == 'martelo': s.lin([L(-7), L(15)], 1.9 * z, B2); s.pol([L(13, -8), L(14.6, -9), L(20.4, -9), L(22, -8), L(22, 8), L(20.4, 9), L(14.6, 9), L(13, 8)], BZ, luz=1.4); [s.pol([L(13, b - .9), L(22, b - .9), L(22, b + .9), L(13, b + .9)], B2, linha=0, sobre=1) for b in (-5, 5)]; s.pol([L(14.4, 0), L(17.5, -3), L(20.6, 0), L(17.5, 3)], TQ, luz=.5); s.brilho(*L(17), 13 * z, TQ, .35)
    elif n: s.lin([L(0), L(3)], 1.6 * z, B2); s.lin([L(2.4, -2.4), L(2.4, 2.4)], 1.4 * z, BZ); s.pol([L(3, -1.3), L(14, -1.1), L(17, 0), L(14, 1.1), L(3, 1.3)], AC, luz=1.3); s.lin([L(4), L(13)], 1, TQ, linha=0, chapado=1)
    else: s.lin([L(-1), L(3)], 1.6 * z, B2); s.pol([L(3, -1.4), L(9, -1.4), L(11, .4), L(9, 1.4), L(3, 1.4)], AC)
    s.eli(*d, 1.9 * z * lw, 1.9 * z * lw, PT if n else PO)
    if n or p.get('omb'): x, y = q; m = z * (2.05 if g else 1); s.pol([(x - 4 * m, y + 2.4 * m), (x - 3.4 * m, y - 1.8 * m), (x + .4 * m, y - 3.4 * m), (x + 3.8 * m, y - 1 * m), (x + 4.2 * m, y + 3 * m), (x, y + 1.6 * m)], BZ, luz=1.3); g and (s.pol([(x - 3 * m, y + 2.6 * m), (x + 4 * m, y + 3 * m), (x + 3.6 * m, y + 5.2 * m), (x - 2 * m, y + 4.6 * m)], B2), s.lin([(x - 2.6 * m, y - .2 * m), (x + .6 * m, y - 1.6 * m), (x + 3 * m, y + .4 * m)], 2, TQ, linha=0, chapado=1))
def soldado(n, p): s = Des(56, 52); guerreiro(s, 20, 47, .72, p, n); return s.fim()
def pedacos(im, t, sem=3):  # monta (ou desmancha) o sprite em cacos
    random.seed(sem); o = np.zeros_like(im); H, W = im.shape[:2]
    for y in range(0, H, 6):
        for x in range(0, W, 6):
            a = random.uniform(0, TAU); k = (1 - t) * random.uniform(6, 20); dx, dy = int(math.cos(a) * k), int(math.sin(a) * k - (1 - t) * 6)
            if random.random() > t * .5 + .5: continue
            for j in range(6):
                for i in range(6):
                    Y, X = y + j, x + i
                    if Y < H and X < W and im[Y, X, 3] > 250 and 0 <= Y + dy < H and 0 <= X + dx < W: o[Y + dy, X + dx] = im[Y, X]
    return o
def fragmentos():
    s = Des(64, 60); random.seed(8)
    for k in range(6): a = k * 1.05; x, y = 30 + math.cos(a) * 16, 32 + math.sin(a) * 14; r = 3 + k % 3; s.pol([(x + math.cos(a * 2 + g) * r * m, y + math.sin(a * 2 + g) * r * m) for g, m in ((0, 1.3), (1.9, .8), (3.3, 1.1), (4.8, .7))], PO if k % 3 else BZ, luz=1.2); s.brilho(x, y, 7, TQ, .4); racha(s, [(x - 1, y - 1), (x + 1, y + 1)])
    s.brilho(30, 32, 12, TQ, .5); s.pol([(30, 26), (34, 32), (30, 38), (26, 32)], TQ, luz=.6); return s.fim()
def besta(q, p):  # criatura de cerâmica articulada + cavaleiro
    s = DZ(116, 96, .66); f = q * TAU / 4; a = math.sin(f); y = 56 - abs(math.cos(f)) * 2.4
    def pata(x, y0, g, frente, tras): cor = PO if frente else P2; m = V((x, y0), g, 14); d = V(m, g + (-34 if not tras else 30) * (.5 + .5 * abs(math.cos(f + x))) + (24 if not tras else -26), 14); s.lin([(x, y0), m], [7, 4.6], cor); s.lin([m, d], [4.4, 3], cor); s.eli(*m, 2.6, 2.6, B2); s.lin([((m[0] + d[0]) / 2, (m[1] + d[1]) / 2), d], 4, BZ if frente else B2); s.pol([(d[0] - 2.6, d[1] - 1), (d[0] + 2.2, d[1] - 1), (d[0] + 4.4, d[1] + 3), (d[0] - 2.6, d[1] + 3)], PT)
    [s.lin([(12 - k * 2, y + 14 + k * 7), (24 - k * 3, y + 14 + k * 7)], 1.3, TQ, linha=0, a=150) for k in (0, 1)]
    pata(30, y + 4, -26 * a, 0, 1); pata(62, y + 4, 28 * a, 0, 0); [s.eli(24 - k * 5, y - 2 + k * k * 1.6 - a * k, 3.6 - k * .7, 3 - k * .5, PO if k % 2 else B2) for k in (3, 2, 1)]
    s.lin([(30, y), (62, y)], 11, '#1c5c58'); [s.eli(x, y + d, rx, ry, PO, luz=1.2) for x, d, rx, ry in ((32, 0, 10, 10.4), (46.6, .6, 6.4, 8.6), (62, -1, 11, 11.6))]; [racha(s, P, 1) for P in ([(28, y - 6), (31, y - 1), (28, y + 3), (32, y + 8)], [(58, y + 8), (62, y + 3), (59, y)], [(62, y + 3), (68, y + 5)])]
    pata(30, y + 5, 26 * a, 1, 1); pata(64, y + 5, -28 * a, 1, 0); s.pol([(56, y - 10), (68, y - 11), (74, y - 1), (70, y + 8), (62, y + 3)], BZ, luz=1.2); s.eli(66.6, y - 2, 2.2, 2.6, TQ, linha=0)
    n = [(70, y - 11), (75, y - 18), (79, y - 25)]; s.lin([(66, y - 6), (81, y - 28)], 6, '#1c5c58'); [s.eli(x, b, 6.4 - k * .8, 5 - k * .5, PO) for k, (x, b) in enumerate(n)]
    s.pol([(77, y - 33), (84, y - 36), (90, y - 32), (101, y - 23), (99, y - 19), (90, y - 20), (81, y - 24)], PO, luz=1.2); s.pol([(80, y - 35), (86, y - 36.6), (97, y - 27), (92, y - 26.6), (84, y - 30)], BZ, luz=1.3); s.lin([(87, y - 28), (90, y - 27)], 2, PT, linha=0); s.px(88, y - 28, TQ); s.px(89, y - 28, TC); s.px(89, y - 27, TQ); s.brilho(89, y - 28, 6, TQ, .5); racha(s, [(94, y - 22), (90, y - 24), (88, y - 21)])
    s.lin([(82, y - 35), (74, y - 43), (64, y - 44), (57, y - 39)], [4.6, 1.2], BZ); s.pol([(38, y - 9), (54, y - 9), (56, y + 4), (47, y + 7), (37, y + 4)], VE); s.lin([(37.6, y + 3), (47, y + 6), (55.6, y + 3)], 1.2, BZ, linha=0)
    guerreiro(s, 46, y - 9, .88, p, 2, monta=1, arma='lanca'); return s.fim()
def gigante(p, onda=0):
    s = DZ(270, 256, .46); X, Y = 112, 244; s.eli(X + 6, Y + 1, 58, 8, '#14101c', linha=0, a=110)
    if onda: [s.lin([(X + 104 + math.cos(k * TAU / 6) * r, Y - 2 + math.sin(k * TAU / 6) * r * .26) for k in range(7)], e, c, linha=0) for r, e, c in ((44, 3.4, TQ), (44, 1.2, TC), (27, 2.4, TQ))]
    guerreiro(s, X, Y, 3.3, p, 1, g=1, arma='martelo')
    if onda: [s.pol([(X + 104 + x, Y - 8 - h), (X + 104 + x + 4, Y - 14 - h), (X + 104 + x + 7, Y - 6 - h)], P2) for x, h in ((-40, 6), (30, 10), (-18, 24), (40, 26))]
    return s.fim()
def portal(q):
    s = DZ(76, 92, .8); X, Y = 38, 46; k = [.3, .72, 1][q]; s.brilho(X, Y, 42 * k, TQ, .4); s.eli(X, Y, 28 * k, 36 * k, TQ, luz=.5); s.eli(X, Y, 23.4 * k, 31 * k, '#08080c', linha=0, chapado=1)
    for i in range(6 if q else 0): a0 = i * TAU / 6 + .12 + (1 - k) * 2; a1 = a0 + .8; g = lambda a, r: (X + math.cos(a) * 29 * r * k, Y + math.sin(a) * 37 * r * k); s.pol([g(a0, .93), g(a0, 1.1), g((a0 + a1) / 2, 1.16), g(a1, 1.1), g(a1, .93), g((a0 + a1) / 2, .97)], BZ if i % 2 else PO, luz=1.2)
    if q: [s.pol([(X + x, Y + y - 3), (X + x + 2, Y + y), (X + x, Y + y + 3), (X + x - 2, Y + y)], c, linha=0) for x, y, c in ((-9, 14, TQ), (7, 3, P2), (-3, -12, TQ), (11, -18, P2), (3, 22, TQ))]
    return s.fim()
def onda(q):  # ondas geométricas das manoplas
    s = Des(96, 76); X, Y = 14, 38
    def meia(X, Y, r, a, e): P = [(X + math.cos(R(b + a)) * r, Y + math.sin(R(b + a)) * r) for b in (-66, -40, 0, 40, 66)]; s.lin(P, [e * .5, e, e, e, e * .5] if 0 else e, TQ, linha=0); s.lin(P, max(1, e * .36), TC, linha=0)
    if q == 0: [meia(X - 2, Y, r, 0, e) for r, e in ((26, 2.6), (46, 3.8), (70, 5))]; s.brilho(X + 60, Y, 30, TQ, .35); [s.pol([(x, y - 3), (x + 5, y), (x, y + 3)], TQ, linha=0) for x, y in ((36, 38), (56, 28), (58, 48))]
    else: [(s.lin(P, 6, TQ, linha=0), s.lin(P, 2.2, TC, linha=0)) for P in ([(10, 10), (36, 22), (48, 38), (62, 54), (88, 66)], [(10, 66), (36, 54), (48, 38), (62, 22), (88, 10)])]; s.brilho(48, 38, 36, TQ, .4); s.lin([(48 + math.cos(k * TAU / 6) * 17, 38 + math.sin(k * TAU / 6) * 17) for k in range(7)], 2.4, TQ, linha=0)
    return s.fim()
def manopla(s, X, Y, r, a=0.): G = lambda P: [tuple(p) for p in gira([(X + x * r, Y + y * r) for x, y in P], a, (X, Y))]; s.pol(G([(-1.5, -.7), (-.5, -1), (.9, -.9), (1.3, 0), (.9, .9), (-.5, 1), (-1.5, .7)]), BZ, luz=1.4); s.pol(G([(-1.5, -.8), (-1, -1.1), (-.8, 1.1), (-1.5, .8)]), B2); s.lin(G([(-.3, 0), (.2, -.5), (.7, 0), (.2, .5), (-.3, 0)]), 1, TQ, linha=0, chapado=1)
def general(s, n):  # n: 0 normal, 1 evoluído, 2 armadura dos mil, 3 último general
    e = n > 0; o = -s.P['x'] - s.t; s.brilho(s.bx, 28, 17 + 3 * n, TQ, .1 + .05 * n)
    if e:  # estandarte rasgado
        w = math.sin(s.i * 1.4) * 1.6; x = s.bx - 11; s.lin([(x, 42), (x, -3)], 1.6, B2); s.pol([(x - 1.6, -2.6), (x, -6), (x + 1.6, -2.6)], BZ); s.pol([(x, -1), (x - 6, -1 + w * .4), (x - 13, w), (x - 11.6, 8 + w), (x - 14, 17 + w), (x - 9.6, 13.6 + w), (x - 7, 21 + w * .6), (x - 4, 15), (x, 18)], PT, luz=1.4); s.lin([(x - 6.4, 3 + w * .4), (x - 3.4, 6.6 + w * .3), (x - 6.4, 10.4 + w * .4), (x - 9.6, 6.8 + w * .6), (x - 6.4, 3 + w * .4)], 1, TQ, linha=0, chapado=1)
    s.pol([(s.bx - 5, s.ty), (s.bx + 5, s.ty), (s.bx + 7 + o * .6, 41), (s.bx + 1 + o, 39.4), (s.bx - 4 + o, 42), (s.bx - 10 - (n > 2) * 4 + o, 40)], VE if n < 3 else PT); s.pol([(s.bx - 3, s.ty + 5), (s.bx + 3, s.ty + 5), (s.bx + 5 + o * .4, 39), (s.bx - 5 + o * .6, 39)], PT, linha=0, sobre=1)
    X, Y = s.braco(VE, 0, 3.6, luva=PT, manga=1); manopla(s, X, Y, 2.7, 90 - s.P['bt']); s.pernas(PT, '#28242c' if n < 2 else BZ, cano=3.6)
    s.tronco(PT, 4.8, h=9); [s.pol([(s.bx + k * 1.2, s.ty), (s.bx + k * 6, s.ty + .6), (s.bx + k * 7, s.ty + 11.4), (s.bx + k * 2.6, s.ty + 11)], VE, luz=1.1) for k in (-1, 1)]; [s.lin([(s.bx + k * 1.4, s.ty + .4), (s.bx + k * 3, s.ty + 4)], 1.8, '#3c6454', linha=0) for k in (-1, 1)]; [s.px(s.bx + k * 3.8, s.ty + y, BZ if not e else '#c09858') for k in (-1, 1) for y in (5, 8)]; s.lin([(s.bx - 5.4, s.ty + 7), (s.bx + 5.6, s.ty + 7)], 1.6, B2)
    if n > 1:
        s.pol([(s.bx - 5.4, s.ty), (s.bx + 5.4, s.ty), (s.bx + 6, s.ty + 5), (s.bx + 3, s.ty + 8.6), (s.bx - 3, s.ty + 8.6), (s.bx - 6, s.ty + 5)], PO, luz=1.1); s.pol([(s.bx - 5.4, s.ty), (s.bx + 5.4, s.ty), (s.bx, s.ty + 4)], BZ); racha(s, [(s.bx - 3, s.ty + 3), (s.bx - .6, s.ty + 5), (s.bx - 2, s.ty + 8)]); racha(s, [(s.bx - .6, s.ty + 5), (s.bx + 4, s.ty + 6)])
        if n > 2: [s.pol([(s.bx + k * 1, s.ty + 8), (s.bx + k * 6, s.ty + 7), (s.bx + k * 7.6, s.ty + 13), (s.bx + k * 2, s.ty + 13)], PO if k > 0 else BZ) for k in (-1, 1)]
    [s.pol([(s.bx + k * 3.6, s.ty - .8), (s.bx + k * (7.4 + n), s.ty - .2), (s.bx + k * (8 + n), s.ty + 2.8), (s.bx + k * 4, s.ty + 2)], BZ if e else B2) for k in (-1, 1)]
    s.espetos(CZ, ((-78, 9.6, 3.2), (-50, 9, 3.4), (-20, 9.4, 3), (14, 8.8, 3.4), (46, 9.6, 3), (74, 9, 3)), 5.4); s.cabeca(); s.rosto(VI, 'serio' if s.i != 3 else 'bravo', 'reta', sobr='#54545f', blush=0); s.topo(CZ, .8); s.franja(CZ, 'selv')
    x, y = int(round(s.hx)), int(round(s.hy)); s.pol([(x + 1.4, y - 2.4), (x + 8.8, y - 2.6), (x + 8.8, y + 2.8), (x + 6.4, y + 6.8), (x + 2.6, y + 7.6), (x + 1.4, y + 4)], '#ece8e0', luz=.7); s.mapa(x + 3, y + 1, ['kkkk', '.VV.'], dict(k='#2a1430', V='#d8b8ff')); [s.px(x + a, y + b, '#6c6470' if not e else TQ) for a, b in ((4, -2), (5, -1), (4, 4), (5, 5), (4, 6), (7, 3))]
    if n > 2: s.cab([(-9.8, -3), (-9, -8.4), (-4, -11.4), (4, -11.4), (9, -8.4), (9.8, -3), (5, -6), (0, -5), (-5, -6)], BZ, luz=1.2); s.cab([(-1.6, -5), (0, -12.6), (1.6, -5)], TQ, linha=0)
    if e: [s.pol([(s.bx + k * (11 + n) + a, s.ty - 5 + b + (s.i + (k > 0)) % 2) for a, b in ((-2.4, 0), (.6, -2.6), (2.6, .6), (-.4, 2.6))], PO if k > 0 else BZ) for k in (-1, 1)]
    X, Y = s.braco(VE, 1, 3.6, luva=PT, manga=1); manopla(s, X, Y, 3.2, 90 - s.P['br']); s.i in (2, 3) and s.brilho(X, Y, 9, TQ, .6)
def copia(i):  # versão de porcelana do general (rota 2)
    s = chibi.Chibi(i, chibi.PELE3); general(s, 0); a = np.array(s.fim()).astype(float); rgb = a[..., :3]; l = rgb.mean(-1, keepdims=True) / 255; tq = (rgb[..., 1] - rgb[..., 0] > 60)[..., None] | ((rgb[..., 2] - rgb[..., 1] > 50) & (rgb[..., 2] > 170))[..., None]; c0, c1 = np.array(hexc('#54525c'), float), np.array(hexc('#f0ece4'), float); k = np.clip(l * 1.25 + .1, 0, 1); novo = np.where(l < .16, rgb, c0 + (c1 - c0) * k); a[..., :3] = np.where(tq, np.array(hexc(TQ), float), novo)
    P = [(20, 24), (21, 25), (21, 26), (22, 27), (21, 28), (30, 39), (31, 40), (31, 41), (32, 42), (26, 45), (27, 46)]
    for x, y in P:
        if a[y, x, 3] > 250: a[y, x, :3] = hexc(TQ)
    return a.astype(np.uint8)
def solta(): s = DZ(32, 28, .7); s.brilho(16, 14, 13, TQ, .4); manopla(s, 16, 14, 6, 0); return s.fim()
def caquinho(): s = Des(12, 12); s.pol([(6, 1), (10, 5), (7, 11), (2, 7)], PO, luz=1.2); racha(s, [(6, 2), (5, 6), (7, 9)]); return s.fim()
def exporta():
    L = []
    for n in (2, 3):
        for i in range(5): s = chibi.Chibi(i, chibi.PELE3); general(s, n); L.append(s.fim())
    folha(L + [copia(i) for i in range(5)], 5, '../img/breux.png', 56, 56); L = []
    for n in range(3): W = [soldado(n, anda(q)) for q in range(4)]; L += W + [soldado(n, ERGUE), soldado(n, BATE), pedacos(W[1], .3), pedacos(W[1], .75)]
    folha(L, 8, '../img/soldado.png', 56, 52); SE = dict(inc=9, lf=52, kf=66, lb=0, kb=0, af=30, ef=52, ab=40, eb=40, w=94); L = [besta(q, SE) for q in range(4)]; folha(L, 4, '../img/besta.png', L[0].shape[1], L[0].shape[0])
    GB = dict(inc=30, lf=56, kf=74, lb=-36, kb=26, af=52, ef=8, ab=-30, eb=40, w=42); L = [gigante(dict(anda(q), w=150, af=24, ef=60)) for q in range(4)] + [gigante(ERGUE), gigante(GB, 1)]; folha(L, 6, '../img/gigante.png', L[0].shape[1], L[0].shape[0])
    L = [portal(q) for q in range(3)]; folha(L, 3, '../img/portal.png', L[0].shape[1], L[0].shape[0]); L = [solta()]; folha(L, 1, '../img/solta.png', L[0].shape[1], L[0].shape[0]); folha([caquinho()], 1, '../img/caquinho.png', 12, 12)
