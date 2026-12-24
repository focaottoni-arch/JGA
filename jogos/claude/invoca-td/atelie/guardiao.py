# O kraken do Kaizen: cresce a cada melhoria e mexe os braços. Também a baleia, a onda e os bichinhos de luz.
from pixel import *
AG = '#2484a4'; AE = '#1c5c84'; LZ = '#5cf0e0'; VT = '#ffb0c0'; CO = '#ff7c8c'; OU = '#e8b04c'; FE = '#8c9cc0'; W, H = 144, 132; X0, Y0 = 72, 124
def tent(s, x, y, L, inc, curva_, fase, e0, c=AG, lado=1, onda=.34, vent=1):
    n = 13; P = [(x, y)]; A = []
    for i in range(1, n + 1): t = i / n; a = inc + curva_ * t ** 1.6 + onda * math.sin(fase + t * 3.6) * t; P.append((P[-1][0] + math.sin(a) * L / n, P[-1][1] - math.cos(a) * L / n)); A.append(a)
    s.lin(P, [e0, 1.8], c, luz=1.2)
    if vent:
        for i in range(2, n, 2): e = (e0 + (1.8 - e0) * i / n) * .28; a = A[i - 1]; s.eli(P[i][0] + math.cos(a) * e * lado, P[i][1] + math.sin(a) * e * lado, max(.7, e * .62), max(.7, e * .62), VT, linha=0)
    return P[-1]
def ancora(s, x, y, ang, k):
    a = math.radians(ang); d = np.array([math.sin(a), math.cos(a)]); n = np.array([d[1], -d[0]]); C = np.array([x, y], float); f = lambda u, v: tuple(C + d * u * k + n * v * k)
    s.lin([f(-20, 0), f(14, 0)], 4 * k, FE); s.lin([f(-11, -8), f(-11, 8)], 3 * k, OU); s.lin([f(2, -15), f(9, -12), f(15, -5), f(16, 0), f(15, 5), f(9, 12), f(2, 15)], 4.4 * k, FE); [s.pol([f(-3, q * 15), f(6, q * 10), f(7, q * 18)], FE) for q in (-1, 1)]; s.eli(*f(-23, 0), 4 * k, 4 * k, OU); s.eli(*f(-23, 0), 1.9 * k, 1.9 * k, '#1c2c5c', linha=0); return f
def olho(s, x, y, r, f): s.eli(x, y, r, r * 1.05, '#fff4b0', linha=1); s.eli(x + 1, y + .4, r * .34, r * .8, '#1c1c3c', linha=0, chapado=1); s.px(x - r * .3, y - r * .4, '#ffffff'); s.pol([(x - r * 1.2, y - r * 1.2), (x + r * 1.2, y - r * (1.2 if f < 0 else .4)), (x + r * 1.2, y - r * 1.4), (x - r * 1.2, y - r * 1.5)], AE, linha=0) if 0 else None
def guarda(n, q):
    s = Des(W, H); f = q % 4 * TAU / 4 if q < 4 else 0; at = [0, 1, 2, 3][q - 4] if q >= 4 else -1; b = math.sin(f); sobe = [0, 3, -2, -1][at] if at >= 0 else b * 1.4
    giro = {-1: -.15 + b * .1, 0: -.75, 1: .5, 2: 1.15, 3: .4}[at]
    if n >= 4:  # nadadeiras que batem e braços de trás
        s.brilho(X0, 58, 62, '#3ce0d8', .16); v = b * 7 if at < 0 else [-10, 6, 12, 2][at]
        for k in (-1, 1): s.pol([(X0 + k * 22, 62), (X0 + k * 44, 24 + v), (X0 + k * 62, 14 + v * 1.6), (X0 + k * 58, 34 + v), (X0 + k * 67, 42 + v), (X0 + k * 54, 52 + v * .6), (X0 + k * 56, 64 + v * .4), (X0 + k * 30, 76)], AE, luz=1.2); [s.lin([(X0 + k * 26, 64), (X0 + k * u, w + v * m)], 1.4, LZ, linha=0) for u, w, m in ((57, 20, 1.5), (60, 42, 1), (50, 58, .5))]
        for k, x, L, i in ((-1, 34, 62, -.95), (1, 34, 62, .95), (-1, 22, 50, -1.35), (1, 22, 50, 1.35)): tent(s, X0 + k * x * .5, 118, L, i, k * 1.7, f + k + L, 9, AE, -k)
    if n >= 2:
        L = [0, 0, 56, 60, 66][n]; tent(s, X0 - 17, Y0 - 3, L, -.7 + (giro * .3), -1.3, f + 1, 10 + n * .6, AG, 1); tent(s, X0 + 17, Y0 - 3, L, .7 + max(0, giro) * .4, 1.3, f + 3, 10 + n * .6, AG, -1)
        cy = [0, 0, 74, 60, 50][n] - sobe; rx = [0, 0, 17, 22, 28][n]; ry = [0, 0, 19, 25, 30][n]; s.pol([(X0 - rx * .72, cy + ry), (X0 - rx, cy + ry * .3), (X0 - rx * .96, cy - ry * .4), (X0 - rx * .5, cy - ry * .95), (X0 + 2, cy - ry * 1.12), (X0 + rx * .6, cy - ry * .9), (X0 + rx, cy - ry * .35), (X0 + rx, cy + ry * .3), (X0 + rx * .72, cy + ry)], AG, 1, luz=1.3)
        [s.eli(X0 + rx * u, cy - ry * w, r, r * .8, LZ, linha=0, luz=.3) for u, w, r in ((-.55, .55, 2), (-.2, .8, 1.6), (.35, .72, 2.2), (.7, .4, 1.5), (-.75, .15, 1.4))]
        if n >= 3:  # armadura de concha
            s.pol([(X0 - rx * 1.06, cy - ry * .12), (X0 - rx * .9, cy - ry * .8), (X0, cy - ry * 1.26), (X0 + rx * .9, cy - ry * .8), (X0 + rx * 1.06, cy - ry * .12), (X0 + rx * .5, cy - ry * .28), (X0, cy - ry * .1), (X0 - rx * .5, cy - ry * .28)], '#f0dcb8', luz=1.2); [s.lin([(X0, cy - ry * 1.2), (X0 + u * rx, cy - ry * w)], 1.2, '#b88c6c', linha=0) for u, w in ((-.8, .3), (-.4, .32), (0, .16), (.4, .32), (.8, .3))]; [s.pol([(X0 + k * rx * .86, cy - ry * .7), (X0 + k * rx * 1.5, cy - ry * 1.3), (X0 + k * rx * 1.04, cy - ry * .25)], '#f0dcb8') for k in (-1, 1)]; s.eli(X0, cy - ry * .66, 3.4 + (n - 3), 3.4 + (n - 3), LZ)
        ex = [0, 0, 7, 9, 12][n]; er = [0, 0, 4, 4.8, 6][n]; ey = cy + ry * [0, 0, .05, .2, .2][n]; [olho(s, X0 + k * ex, ey, er, k) for k in (-1, 1)]; [s.lin([(X0 + k * (ex + er), ey - er * (1.5 if k * 1 else 1)), (X0 + k * (ex - er), ey - er * .9)], 2.4, AE) for k in (-1, 1)]
        if n >= 4:  # coroa de coral
            for x, dx, l in ((-14, -5, 14), (-7, -2, 19), (0, 0, 24), (7, 2, 19), (14, 5, 14)): y = cy - ry * 1.16 + abs(x) * .32; s.lin([(X0 + x, y + 3), (X0 + x + dx, y - l)], [4.4, 2], CO); s.lin([(X0 + x + dx * .5, y - l * .4), (X0 + x + dx * .5 + (4 if x >= 0 else -4), y - l * .75)], [2.6, 1.6], CO)
    if n >= 3:  # braços da frente com a âncora gigante
        k = .86 if n == 3 else 1.12; S = (X0 + 18, 86); M = {-1: (S[0] + 20, 74 + b * 2, 8), 0: (S[0] + 4, 40, -150), 1: (S[0] + 24, 48, 120), 2: (S[0] + 26, 92, 62), 3: (S[0] + 24, 82, 34)}[at]; ancora(s, M[0] + (4 if n == 4 else 0), M[1], M[2], k); r = math.radians(M[2]); hx, hy = M[0] + (4 if n == 4 else 0) - math.sin(r) * 9 * k, M[1] - math.cos(r) * 9 * k; mx_, my_ = (S[0] + hx) / 2, (S[1] + hy) / 2 + 12; s.lin([S, (mx_, my_), (hx, hy)], [11, 6], AG, luz=1.2); [s.eli(S[0] + (mx_ - S[0]) * t, S[1] + (my_ - S[1]) * t + 2, 1.5, 1.5, VT, linha=0) for t in (.35, .7)]
        Sx = X0 - 18; hy = {-1: 72 + b * 3, 0: 60, 1: 84, 2: 96, 3: 80}[at]; s.lin([(Sx, 86), (Sx - 14, 96), (Sx - 26, hy)], [11, 6], AG, luz=1.2)
        if n == 4: s.eli(Sx - 27, hy - 6, 7, 7, '#c8fff8'); s.eli(Sx - 27, hy - 6, 3.4, 3.4, '#ffffff', linha=0, luz=0, base=.6); s.brilho(Sx - 27, hy - 6, 17, '#8cfff0', .6)
    tent(s, X0 - 20, Y0 + 3, 42 + n * 2, -.25 + b * .05, .9 if at < 0 else [.2, 1.2, 1.6, 1][at], f, 8.4, AG, 1); g = tent(s, X0 + 22, Y0 + 3, 44 + n * 2, .2 + giro, -1.1 if at < 1 else .9, f + 2, 9, AG, -1); s.brilho(g[0], g[1], 9, LZ, .4)
    return s.fim()
def luz(n, q):  # bichinhos de luz da rota 2 (64x64, pés em 32,58)
    s = Des(64, 64); f = q * TAU / 4; b = math.sin(f)
    if n >= 4: s.brilho(32, 36, 31, '#5cb8ff', .22); [s.pol([(32 + k * 2, 14), (32 + k * 12, 3 + b * k), (32 + k * 25, 5 + b * k * 2), (32 + k * 19, 12), (32 + k * 9, 19)], '#8ce8ff', a=215) for k in (-1, 1)]
    if n >= 3: [s.lin([(32 + math.cos(a + f * .5 + o) * R, 56 + math.sin(a + f * .5 + o) * R * .32) for a in np.arange(0, 2.4, .3)], [1, 3], c, linha=0) for R, o, c in ((25, 0, '#5cf0e0'), (25, 3.14, '#5cf0e0'), (18, 1.6, '#c8fff8'), (18, 4.7, '#c8fff8'))]
    if n >= 2: [medusa(s, 32 + math.cos(f / 4 + o) * 24, 30 + math.sin(f / 4 + o) * 6 + b * 1.4, q) for o in (.5, 3.4)]
    x, y = 12, 22 + b * 1.6; s.pol([(x - 7, y), (x - 12, y - 4), (x - 11, y + 4)], '#3c5c9c'); s.eli(x, y, 7.4, 6, '#3c5c9c'); s.mapa(x + 1, y - 3, ['WW', 'Wk', 'Wk'], dict(W='#ffffff', k='#141c30')); s.mapa(x + 1, y + 2, ['W.W.W', 'kkkkk'], dict(W='#ffffff', k='#141c30')); s.lin([(x, y - 5), (x + 4, y - 12), (x + 10, y - 10)], 1.2, '#3c5c9c'); s.eli(x + 11, y - 8, 2.8, 2.8, '#fff48c'); s.brilho(x + 11, y - 8, 12, '#fff48c', .6); return s.fim()
def medusa(s, x, y, q): [s.lin([(x + d, y + 1), (x + d + math.sin(q * 1.57 + d) * 1.6, y + 5), (x + d - math.sin(q * 1.57 + d) * 1.4, y + 8)], 1, '#ffc0e0', linha=0) for d in (-2.4, 0, 2.4)]; s.pol([(x - 5, y + 2), (x - 4.6, y - 2), (x, y - 5 - q % 2 * .6), (x + 4.6, y - 2), (x + 5, y + 2)], '#ff78b8', luz=1.3); s.px(x - 2, y - 2, '#ffffff')
def baleia(q):
    s = Des(176, 104); c = '#2c74b4'; b = [-1, 1][q]; s.brilho(92, 54, 80, '#5cd8ff', .14); s.pol([(38, 56), (22, 50 + b * 4), (6, 30 + b * 9), (4, 44 + b * 7), (14, 56 + b * 3), (2, 72 + b * 5), (10, 80 + b * 3), (26, 66)], c); s.pol([(28, 58), (52, 40), (92, 26), (132, 28), (160, 42), (168, 58), (156, 72), (120, 82), (80, 80), (50, 70)], c, 1, luz=1.3); s.pol([(166, 60), (156, 73), (120, 83), (84, 81), (104, 70), (140, 64)], '#d8f8f8', linha=0, sobre=1); [s.lin([(162 - i * 3, 63 + i * 1.4), (104 + i * 2, 72 + i * 2.6)], 1.2, '#8cc0dc', linha=0, sobre=1) for i in range(4)]
    s.pol([(104, 70), (92, 92 + b * 5), (78, 99 + b * 6), (84, 76)], '#245c98'); s.lin([(164, 58), (146, 61), (136, 57)], 1.4, '#143c6c', linha=0); s.eli(140, 51, 3.6, 3.6, '#fff48c'); s.eli(141, 51, 1.7, 2, '#141c30', linha=0, chapado=1); [s.eli(x, y, r, r, LZ, linha=0, luz=.3) for x, y, r in ((120, 38, 2.6), (106, 35, 2), (92, 38, 2.6), (78, 43, 2), (66, 49, 2.4), (54, 54, 1.8), (110, 46, 1.6), (84, 53, 1.8))]; return s.fim()
def mare(q):
    s = Des(72, 76); b = math.sin(q * TAU / 4) * 2; s.brilho(34, 44, 34, '#5cd8ff', .25); s.pol([(66, 72), (58, 40), (46, 16 + b), (26, 5 + b), (8, 13 + b), (3, 27 + b), (12, 21 + b), (22, 24 + b), (25, 38), (17, 56), (4, 72)], '#2494cc', 1, luz=1.3); s.pol([(52, 70), (46, 42), (36, 20 + b), (24, 13 + b), (32, 30), (32, 50), (24, 70)], '#5cd8f0', linha=0, sobre=1); [s.eli(x, y + b, r, r, '#f4ffff') for x, y, r in ((6, 26, 4), (4, 32, 2.6), (12, 15, 5), (23, 7, 5.4), (35, 8, 4))]; [s.eli(x, y, 4 + (q + x) % 2, 3.4, '#e0fcff') for x in range(4, 70, 9) for y in (71,)]; return s.fim()
TAU = math.pi * 2
def exporta():
    folha([guarda(n, q) for n in (1, 2, 3, 4) for q in range(8)], 8, '../img/guardiao.png', W, H); folha([luz(n, q) for n in (1, 2, 3, 4) for q in range(4)], 4, '../img/luz.png', 64, 64); folha([baleia(0), baleia(1)], 2, '../img/baleia.png', 176, 104); s = Des(56, 60); ancora(s, 28, 30, 0, .95); folha([s.fim()], 1, '../img/ancora.png', 56, 60); folha([mare(q) for q in range(4)], 4, '../img/mare.png', 72, 76); L = []
    for q in range(4): s = Des(16, 20); medusa(s, 8, 8, q); L.append(s.fim())
    folha(L, 4, '../img/medusa.png', 16, 20)
