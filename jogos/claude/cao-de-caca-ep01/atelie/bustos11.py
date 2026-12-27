# EP 11 — Samurai (#05-6): rosto grande, com quimono e haori, espada nas costas e o braço que segura o telefone.
# O rabo de cavalo não está aqui: ele é desenhado no jogo (temporada-1/ep-11-samurai/pecas.js), elo por elo, para o vento mexer nele.
from bustos7 import *
import bustos6
_cab, _cor, _boc = bustos6.cabeca6, bustos6.corpo6, bustos6.boca6
HAO, HA2, QUI, GOL, OURO, CAB, PEL = '#38414e', '#262d38', '#d6d0c0', '#8c8676', '#c49a48', '#4a3428', '#eccbb2'
def espada(s, x0, y0, x1, y1):  # cabo trançado, guarda e boca da bainha, de (x0,y0) no pomo até (x1,y1) no ombro
    d = np.array([x1 - x0, y1 - y0], float); L = np.hypot(*d); d /= L; n = np.array([-d[1], d[0]]); P = lambda a, b: tuple(np.array([x0, y0]) + d * a + n * b); q = lambda a, b, r: [P(a, -r), P(b, -r), P(b, r), P(a, r)]
    s.pol(q(L - 13, L + 14, 5.2), '#1c1a22'); s.pol(q(L - 13, L - 9, 5.8), OURO); s.pol(q(L - 18, L - 14, 10.4), '#8c6c34'); s.lin([P(L - 16, -8), P(L - 16, 8)], 1, '#ecc878', linha=0)
    s.pol(q(0, L - 18, 4.6), '#e4dcc8'); [s.lin([P(a, -4.4), P(a + 7, 4.4)], 2, '#2c3a40', linha=0) is None or s.lin([P(a + 7, -4.4), P(a, 4.4)], 2, '#22303a', linha=0) for a in np.arange(3, L - 26, 7)]; s.pol(q(-3, 3, 5.4), OURO)
def corpo11(sp):
    if sp.get('b') != 'sam': return _cor(sp)
    s = novo(); x, y = CX, CY; F = lambda P: [(x + a, y + b) for a, b in P]; pl = sp['pele']; so = esc(pl, .3)
    espada(s, x - 71, y - 36, x - 41, y + 50)
    # haori de ombros caídos
    s.pol(F([(-14, 31), (-28, 38), (-46, 46), (-60, 58), (-70, 80), (-76, H), (76, H), (70, 80), (60, 58), (46, 46), (28, 38), (14, 31)]), HAO, suave=1)
    s.pol(F([(-11, 14), (11, 14), (13, 36), (3, 74), (-3, 74), (-13, 36)]), pl, base=-.22); [s.lin(F([(d * 9, 25), (d * 3, 47)]), 1.2, so, linha=0) for d in (-1, 1)]; [s.lin(F([(d * 2.4, 51), (d * 12, 46)]), 1.2, so, linha=0) for d in (-1, 1)]
    # quimono claro por dentro, cruzado
    s.pol(F([(13, 29), (24, 37), (17, 74), (2, H), (-20, H), (-5, 78), (5, 58)]), QUI); s.pol(F([(-13, 29), (-24, 37), (-18, 72), (-2, H), (24, H), (8, 86), (-4, 62)]), QUI, base=.05)
    s.lin(F([(12, 32), (4, 60), (-6, 80), (-13, 100)]), 4.4, GOL, linha=0); s.lin(F([(-12, 32), (-3, 62), (8, 86), (17, H)]), 4.6, GOL); s.lin(F([(-13.4, 34), (-4.6, 63), (6, 87)]), 1, cla(GOL, .4), linha=0)
    for d in (-1, 1):  # gola larga do haori e pregas
        s.pol(F([(d * 13, 27), (d * 24, 31), (d * 35, 44), (d * 34, 76), (d * 28, H), (d * 15, H), (d * 21, 72), (d * 20, 46)]), HA2, base=.05 if d < 0 else -.08); s.lin(F([(d * 21, 34), (d * 27, 50), (d * 25, 80)]), 1.2, cla(HA2, .2), linha=0)
        [s.lin(F(q), 1.4, esc(HAO, .3), linha=0) for q in ([(d * 50, 58), (d * 46, 78), (d * 50, H)], [(d * 40, 56), (d * 39, 74)], [(d * 64, 74), (d * 60, 98)])]; s.lin(F([(d * 42, 48), (d * 56, 58)]), 1.4, cla(HAO, .24), linha=0)
    # tira da espada, atravessada no peito, com o nó
    s.pol(F([(-45, 47), (-37, 43), (36, H), (22, H)]), '#1f1d24'); s.lin(F([(-39, 47), (29, H - 0)]), 1, '#54505c', linha=0); s.eli(x - 13, y + 73, 4.6, 4, OURO); s.eli(x - 13, y + 73, 1.8, 1.6, '#1f1d24', linha=0)
    return s
def cabeca11(sp, v):
    if sp.get('cab') != 'sam': return _cab(sp, v)
    s = _cab({**sp, 'cab': None, 'h': None}, v); D = sp['D']; x, y = CX, CY; dx = D * v; f = dx * 5.6; e = x + f * .4; w = sp['w']; h = sp['h']; hc = cla(h, .3); T = lambda P: [(x + a, y + b) for a, b in P]
    # cabelo todo puxado para trás, risca de lado
    s.pol(T([(-w - .2, 1), (-w - 1.6, -12), (-w + 1, -26), (-10, -35), (2, -37.6), (12, -34.6), (w - .4, -26), (w + 1.2, -12), (w + .2, 1), (w - 2.4, -9)]) + [(e + 12.4, y - 18), (e + 6, y - 23.4), (e - 1, y - 21), (e - 9, y - 20.6), (e - 14, y - 15)] + T([(-w + 2.2, -8)]), h, suave=0)
    [s.lin([(e + a, y - 22.6 - (4 - abs(a) * .2)), (e + a * .74 - dx * 4, y - 35 + abs(a) * .16)], 1.2, hc if i % 2 else esc(h, .3), linha=0) for i, a in enumerate((-13, -9, -5, 0, 5, 9, 13))]
    # duas mechas soltas na frente
    s.lin([(e + D * 4, y - 22), (e + D * 13, y - 18), (x + D * (w + .6), y - 8), (x + D * (w + 1.4), y + 3), (x + D * (w - .8), y + 13)], [3, 1.1], h); s.lin([(e - D * 4, y - 23), (e - D * 13, y - 16), (e - D * 17, y - 3), (e - D * 15.6, y + 14)], [3.8, 1.2], h); s.lin([(e - D * 13.6, y - 14), (e - D * 16.6, y - 2)], 1, hc, linha=0)
    return s
def tras11(sp, v):
    if sp.get('cab') != 'sam': return None
    s = novo(); D = sp['D']; dx = D * v; x, y = CX - dx * 17 - (0 if v else 0), CY - 31 - (3 if not v else 0); s.eli(x + dx * 3, y, 8, 6.4, sp['h']); s.pol([(x - 3.4, y - 6), (x + 2.6, y - 7), (x + 3.4, y + 5), (x - 2.6, y + 6)], '#a83a3c'); return s
def boca11(sp, v, m):
    s = _boc(sp, v, m)
    if m == 'fecha' and sp.get('leve'):  # meio sorriso
        s = novo(); D = sp['D']; x = CX + D * v * 6.2; y = CY + 15.8; r = esc(sp['pele'], .38); s.lin([(x - 5.4, y + .4), (x - 1, y + .5), (x + 3, y - .2), (x + 6, y - 2.2)] if D > 0 else [(x + 5.4, y + .4), (x + 1, y + .5), (x - 3, y - .2), (x - 6, y - 2.2)], 1.4, r, linha=0); s.lin([(x - 2.8, y + 2.9), (x + 2.8, y + 2.7)], 1.4, '#c88c80', linha=0)
    return s
_tr = bustos6.tras6; bustos6.tras6 = lambda sp, v: tras11(sp, v) or _tr(sp, v)
bustos6.cabeca6, bustos6.corpo6, bustos6.boca6 = cabeca11, corpo11, boca11
SAM = dict(pele=PEL, D=1, w=18.4, qx=10.4, b='sam', olho='#6c7c78', sob='#3a281f', gsob=2.5, cab='sam', h=CAB, forte=1)
BU11 = {'sam': SAM, 'samr': {**SAM, 'leve': 1}}
def braco_fone(k):  # k de 0 a 3: a manga larga sobe com o telefone até a orelha
    s = novo(); x, y = CX, CY; t = k / 3; mx, my = x + 40 - 14.5 * t, y + 98 - 90 * t; cx_, cy_ = x + 64 - 2 * t, y + 104 - 14 * t
    s.pol([(x + 50, y + 56), (x + 66, y + 68), (cx_ + 12, cy_ + 6), (cx_ + 6, H), (x + 34, H), (cx_ - 14, cy_ - 6)], HAO, suave=1)
    if k: a = np.array([cx_, cy_]); b = np.array([mx + 5, my + 11]); d = b - a; L = np.hypot(*d); d /= max(L, 1); n = np.array([-d[1], d[0]]); q = lambda u, r: tuple(a + d * u + n * r); s.pol([q(L * .3, -6.2), q(L, -4.6), q(L, 4.6), q(L * .3, 6.2)], PEL); s.pol([q(-10, -12), q(L * .52, -11), q(L * .6, 0), q(L * .5, 15), q(L * .2, 24), q(-8, 16)], HAO, suave=0); s.lin([q(L * .5, -11), q(L * .59, 0), q(L * .49, 15)], 2, HA2, linha=0); [s.lin([q(-4, r), q(L * .42, r * 1.1)], 1.2, esc(HAO, .3), linha=0) for r in (-4, 6)]
    else: return s
    s.pol([(mx - 5.4, my - 14), (mx + 1.4, my - 15), (mx + 3.4, my + 12), (mx - 3.4, my + 13)], '#1a1c26'); s.lin([(mx + .4, my - 12), (mx + 1.8, my + 8)], 1, '#4c5468', linha=0); s.eli(mx + 4.6, my + 7, 6, 7.4, PEL); [s.lin([(mx + 6, my - 1 + q * 4.2), (mx - 2.6, my - 3 + q * 4.2)], [4.2, 3.4], PEL) for q in range(4)]
    return s
def grava11():
    K = '#120e18'; G, F = bustos6.grava(BU11, 'bustos11'); G = G + [braco_fone(k).fim(cor=K) for k in range(4)]; folha(G, 8, '../img/bustos11.png', W, H); return G, F
if __name__ == '__main__':
    G, F = grava11(); Z = Image.new('RGBA', (190 * 6, 170), (118, 128, 140, 255))
    for i, (e, v, ol, so, bo, br) in enumerate(((0, 1, 1, 0, 0, -1), (0, 2, 1, 0, 1, 3), (1, 2, 2, 1, 0, 3), (0, 0, 0, 0, 0, -1), (1, 1, 3, 0, 0, -1), (0, 2, 4, 2, 3, 1))):
        b = e * 8; fb = e * 39; L = [G[b + 5 + v], G[b], G[b + 1 + v]]; [Z.alpha_composite(Image.fromarray(q), (i * 190, 0)) for q in L]; [Z.alpha_composite(Image.fromarray(F[k]), (i * 190 + FX, FY)) for k in (fb + v * 5 + ol, fb + 15 + v * 3 + so, fb + 24 + v * 5 + bo)]
        if br >= 0: Z.alpha_composite(Image.fromarray(G[16 + br]), (i * 190, 0))
    a = Z.resize((Z.width * 2, Z.height * 2), 0); a.convert('RGB').save('/tmp/claude-0/s/517855248896/scratchpad/t16/bu.png')
