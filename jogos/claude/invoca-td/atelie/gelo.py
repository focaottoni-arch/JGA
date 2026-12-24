# As esculturas do Kryon: urso colossal, lobos de neve, boneco de neve, iglu, espinhos e as roupas de cada melhoria.
from pixel import *
import herois, chibi
TAU = math.pi * 2; NE = '#f4f8ff'; GE = '#a4dcff'; GF = '#6ca4f0'; AR = '#8c6ce0'; VE = '#4cf0a8'; RO = '#ff7cc8'
def urso(q):
    s = Des(144, 132); X = 72; f = q % 4 * TAU / 4 if q < 4 else 0; b = math.sin(f) * 1.6; at = q - 4; dy = {-1: b, 0: -4, 1: -7, 2: 7, 3: 4}[at if q >= 4 else -1]; Y = 62 + dy
    s.brilho(X, 62, 62, '#7ce8d8', .15)
    [s.lin([(X + k * 20, 112), (X + k * 25, 124)], [22, 24], GE) for k in (-1, 1)]; [s.eli(X + k * 26, 125, 14, 6, NE) for k in (-1, 1)]
    s.pol([(X - 26, 114), (X - 38, 88 + dy), (X - 36, 66 + dy), (X - 18, 54 + dy), (X + 18, 54 + dy), (X + 36, 66 + dy), (X + 38, 88 + dy), (X + 26, 114)], GE, 1, luz=1.3); s.pol([(X - 17, 110), (X - 21, 90 + dy), (X, 78 + dy), (X + 21, 90 + dy), (X + 17, 110)], NE, 1, linha=0)
    s.pol([(X, 74 + dy), (X + 8, 86 + dy), (X, 100 + dy), (X - 8, 86 + dy)], VE, luz=1.3); s.brilho(X, 87 + dy, 20, VE, .5)
    # cabeça
    [(s.eli(X + k * 19, Y - 34, 8, 8, GE), s.eli(X + k * 19, Y - 33, 4, 4, RO, linha=0)) for k in (-1, 1)]; s.pol([(X - 24, Y - 14), (X - 22, Y - 32), (X - 8, Y - 41), (X + 8, Y - 41), (X + 22, Y - 32), (X + 24, Y - 14), (X + 12, Y - 1), (X - 12, Y - 1)], NE, 1, luz=1.2); s.pol([(X - 12, Y - 41), (X - 5, Y - 54), (X, Y - 43), (X + 6, Y - 57), (X + 12, Y - 41), (X, Y - 35)], '#8ce8ff', luz=1.3)
    [(s.pol([(X + k * 6, Y - 20), (X + k * 16, Y - 26), (X + k * 16, Y - 18), (X + k * 8, Y - 16)], VE, luz=.5), s.lin([(X + k * 5, Y - 24), (X + k * 18, Y - 29)], 3, GF)) for k in (-1, 1)]; s.eli(X, Y - 9, 11, 8, '#ffffff'); s.eli(X, Y - 13, 4.6, 3, '#3c3868')
    if at in (1, 2): s.pol([(X - 6, Y - 6), (X + 6, Y - 6), (X + 4, Y + 1), (X - 4, Y + 1)], '#6c2c5c'); [s.pol([(X + k * 4.6, Y - 6), (X + k * 2.4, Y - 6), (X + k * 3.4, Y - 2.6)], '#ffffff', linha=0) for k in (-1, 1)]
    else: s.lin([(X - 5, Y - 5), (X, Y - 7), (X + 5, Y - 5)], 1.4, '#3c3868', linha=0)
    # braços enormes com armadura
    for k in (-1, 1):
        S = (X + k * 36, 66 + dy); M = {-1: (X + k * 50, 104 + b * 2 * k), 0: (X + k * 52, 40), 1: (X + k * 40, 16), 2: (X + k * 40, 114), 3: (X + k * 42, 112)}[at if q >= 4 else -1]; E = ((S[0] + M[0]) / 2 + k * 8, (S[1] + M[1]) / 2); s.lin([S, E, M], [19, 17], GE, luz=1.2); s.eli(*M, 14, 13, NE, luz=1.2); [s.pol([(M[0] + u - 2.6, M[1] + 8), (M[0] + u + 2.6, M[1] + 8), (M[0] + u, M[1] + 16)], '#d8f8ff') for u in (-8, 0, 8)]
        s.pol([(S[0] - k * 12, S[1] - 10), (S[0] + k * 4, S[1] - 17), (S[0] + k * 14, S[1] - 6), (S[0] + k * 13, S[1] + 8), (S[0] - k * 5, S[1] + 6)], AR, luz=1.3); s.pol([(S[0] - k * 2, S[1] - 14), (S[0] + k * 9, S[1] - 27), (S[0] + k * 10, S[1] - 9)], '#d8f8ff')
    [s.px(X + x, y + (q % 4) * 2, '#ffffff') for x, y in ((-60, 20), (58, 30), (-52, 60), (64, 74), (-66, 90), (40, 8))]; return s.fim()
def lobo(q):
    s = Des(48, 32); f = q * TAU / 4; b = math.sin(f) * 1.6; A = [9, 2, -8, -1][q]; y = 15 + b; s.brilho(24, 16, 20, '#9ce8ff', .22)
    [s.lin([(x, y + 3), (x + a * .5, y + 8), (x + a, 27)], [4.4, 2.6], c) for x, a, c in ((16, -A, GF), (31, A * .9, GF), (18, A, GE), (33, -A * .9, GE))]
    s.pol([(12, y - 1), (4, y - 5 - b), (-1, y - 3 - b * 1.6), (3, y + 2 - b), (12, y + 4)], VE, luz=.9); s.pol([(10, y - 3), (20, y - 6), (31, y - 6.4), (36, y - 1), (34, y + 5), (24, y + 5.6), (13, y + 5)], NE, 1, luz=1.2)
    s.pol([(29, y - 5), (31, y - 11), (33, y - 16), (36, y - 11.6), (40, y - 9.4), (46, y - 5.6), (45, y - 2.6), (38, y - 1.4), (34, y + 2)], NE, luz=1.1); s.pol([(29, y - 7), (29, y - 14), (33, y - 10)], GE); s.mapa(38, y - 8, ['vv'], dict(v='#2cd890')); s.px(46, y - 5, '#3c3868'); s.lin([(41, y - 2.6), (45, y - 3)], 1, '#7c6cb0', linha=0); return s.fim()
def boneco(q):
    s = Des(32, 40); r = q % 2; s.eli(16, 29, 9.4, 7.6, NE, luz=1.2); s.eli(16, 18 + r * .5, 7.2, 6.4, NE, luz=1.2); [s.lin([(16 + k * 8, 26), (16 + k * 13, 21 - r * 2)], 1.6, '#8c5c3c') for k in (-1, 1)]
    [(s.eli(16 + k * 5.6, 11.4 + r * .5, 2.6, 2.6, NE), s.eli(16 + k * 5.6, 11.6 + r * .5, 1.2, 1.2, RO, linha=0)) for k in (-1, 1)]; s.lin([(10, 23), (16, 24.4), (22, 23)], 3, AR); s.lin([(20, 24), (22, 30 + r)], 2.6, AR); s.mapa(13, 16 + r * .5, ['k...k', 'k...k'], dict(k='#2a1430')); s.pol([(16, 18), (22.4, 19.4), (16, 20.4)], '#ff9c3c'); [s.px(16, y, '#4c3c6c') for y in (27, 30)]; return s.fim()
def iglu(q):
    s = Des(72, 52); h = [.5, 1, 1][q]; B = 46; s.brilho(36, 34, 32, '#a8f0ff', .25); s.pol([(6, B), (8, B - 18 * h), (18, B - 32 * h), (36, B - 38 * h), (54, B - 32 * h), (64, B - 18 * h), (66, B)], '#c4eaff', luz=1.3, a=236)
    for y in (10, 20, 29): w = [30, 28, 21][(y - 10) // 9]; s.lin([(36 - w, B - y * h), (36, B - y * h - 2), (36 + w, B - y * h)], 1, '#7cb4f0', linha=0, sobre=1)
    for x, y in ((18, 0), (36, 0), (54, 0), (12, 10), (27, 10), (46, 10), (20, 20), (36, 20), (52, 20), (36, 30)): s.lin([(x, B - y * h), (x + (36 - x) * .12, B - (y + 10) * h)], 1, '#7cb4f0', linha=0, sobre=1)
    s.pol([(27, B), (27, B - 11 * h), (36, B - 17 * h), (45, B - 11 * h), (45, B)], '#3c3c84', luz=.4); s.pol([(30, B - 34 * h), (36, B - 48 * h if h == 1 else B - 26), (42, B - 34 * h)], VE)
    if q == 2: [s.lin(P, 1.6, '#ffffff', linha=0) for P in ([(20, 18), (26, 26), (22, 32), (30, 42)], [(52, 16), (46, 24), (52, 30), (46, 40)], [(36, 10), (34, 18), (40, 24)])]
    return s.fim()
def espinho(q):
    s = Des(88, 56); k = [.4, .8, 1, .75][q]; s.brilho(44, 34, 38, '#8ce8ff', .3)
    for x, d, L, w, c in ((14, -8, 26, 6, GF), (74, 8, 26, 6, GF), (28, -5, 36, 7, GE), (60, 5, 38, 7, GE), (44, 0, 50, 8.4, NE), (20, -3, 16, 5, NE), (68, 4, 18, 5, NE), (36, -2, 22, 5, '#8ce8ff'), (52, 2, 24, 5, '#8ce8ff')): s.pol([(x - w, 52), (x + d * k, 52 - L * k), (x + w, 52), (x, 54)], c, luz=1.4)
    return s.fim()
def exporta():
    folha([urso(q) for q in range(8)], 8, '../img/urso.png', 144, 132); folha([lobo(q) for q in range(4)], 4, '../img/lobo.png', 48, 32); folha([boneco(q) for q in range(2)], 2, '../img/boneco.png', 32, 40); folha([iglu(q) for q in range(3)], 3, '../img/iglu.png', 72, 52); folha([espinho(q) for q in range(4)], 4, '../img/espinho.png', 88, 56); L = []
    for e, k in ((0, dict(luva=1)), (0, dict(luva=1, pic=1)), (1, dict(luva=1)), (1, dict(luva=1, pic=1)), (1, dict(luva=1, zero=1))):  # roupas do Kryon por melhoria
        for i in range(5): s = chibi.Chibi(i, '#c08058'); herois.G['kryon'](s, e, **k); L.append(s.fim())
    folha(L, 5, '../img/kryonx.png', 56, 56)
if __name__ == '__main__': exporta()
