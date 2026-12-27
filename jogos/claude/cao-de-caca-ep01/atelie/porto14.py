# Temporada 2 · EP 01 — o litoral, o porto, o barco e Daniel Ottoni. Rode: python porto14.py previa.png
import json, os, random, sys, math
import bustos6, rig6
from bustos6 import *
from arte14 import nova, janela
from ep06 import *
from PIL import ImageFilter
from lutadores13 import AND, G, W as SW, H as SH, figura, folha, interp
CX, CY, W, H, novo = bustos6.CX, bustos6.CY, bustos6.W, bustos6.H, bustos6.novo
D = '../img/'; AM, AME, LI = '#f2cc14', '#b8921c', '#fffaf0'
# ---- bonecos ----
_c0 = rig6.cabeca
def cabeca_v(s, x, y, sp, vis, ro, ex):  # o vento mexe nas pontas do cabelo; o Daniel tem os cachos e o chapéu
    if not sp.get('mar'): return _c0(s, x, y, sp, vis, ro, ex)
    v = sp['v']; m = -1 if vis == 'e' else 1; c, n = rig6.cs(ro), rig6.sn(ro); P = lambda l: [(x + a * m * c - b * n, y + a * m * n + b * c) for a, b in l]; h = sp['h']
    if not sp.get('bucket'):
        _c0(s, x, y, sp, vis, ro, ex)
        for a, b in ((-4, -7), (-1, -8), (3, -8), (5.4, -6)): s.lin(P([(a, b + 1), (a - 1.4 - v * 1.6, b - 2.2 + v * 1.4)]), [2.2, .8], h, linha=0)
        return
    _c0(s, x, y, {**sp, 'h': None, 'tipo': None}, vis, ro, ex); R = 6.7
    B = {'b': [(d * a, b) for d in (-1, 1) for a, b in ((7.4, -2.6), (8.8, .4), (8.6, 3.4), (7.2, 5.8), (6.6, 1.4))] + [(-4.6, -2.6), (-1.8, -1.8), (1.2, -2.6), (4.2, -1.8)], 'c': [(a, b) for a in (-6, -3, 0, 3, 6) for b in (-1, 2, 5)] + [(-8.8, 1), (8.8, 1), (8.4, 4), (-8.4, 4)], 'l': [(-7.6, -2), (-8.8, 1.4), (-8.2, 4.6), (-5, 2.6), (-4, -1), (-4.6, 5.8), (-2, 1.6), (1, -2.4), (4, -1.8), (6.4, -1.8), (-6.4, .6)]}['l' if vis == 'e' else vis]
    for k, (a, b) in enumerate(B): s.eli(*P([(a - (v * 1.1 if b > 0 else 0), b)])[0], 2.3, 2.2, cla(h, .12) if k % 3 == 1 else h, linha=0)
    if vis != 'c':
        K = '#241420'
        for e in ((-2.7, 2.7) if vis == 'b' else (3.6,)): [s.px(*P([(e, q)])[0], k) for q, k in ((0, K), (1, sp['olho']))]; s.px(*P([(e + 1, 0)])[0], '#f4f0ec')
    s.pol(P([(-R - 3, -2.4), (-R + 1, -5.6), (R - 1, -5.6), (R + 3, -2.4), (R, -1.8), (-R, -1.8)]), AM); s.pol(P([(-R + .8, -4.6), (-R + 2, -11), (-2, -12.4), (2, -12.4), (R - 2, -11), (R - .8, -4.6)]), AM)
    s.lin(P([(-R + 1.4, -6.4), (R - 1.4, -6.4)]), 1.5, LI, linha=0); s.lin(P([(-R + 2.2, -9.4), (R - 2.2, -9.4)]), 1.5, LI, linha=0)
rig6.cabeca = cabeca_v; figura.__globals__['cabeca'] = cabeca_v
import ep14
F17 = {**ep14.FANTASMA, 'mar': 1}; DAN = dict(pele='#b87c54', h='#1c1416', tipo=None, olho='#3a2418', sob='#17141a', c='#1b1b22', manga='#16161c', ante='#22222a', pn='#17171d', sap='#0e0e12', luva='#121217', mao=.68, bota=True, cargo='#22222a', punho='#34343e', aba=True, amas=True, gola_alta='#26262e', boca=4.8, mar=1, bucket=1)
SP = {f'{n}{v or ""}': {**sp, 'v': v} for n, sp in (('l14m', F17), ('dan', DAN)) for v in (0, 1)}
ID = G(pd=(12, 8, 8), pe=(-9, 9, 6), bd=(-7, 12, 20), be=(17, 12, 28)); M = lambda **k: {**ID, **k}
PO = {'id': ID, 'id2': M(bd=(3, 13, 20), be=(5, 13, 20), hd=-2), 'olha': M(hd=-12), **{f'w{i}': p for i, p in enumerate(AND)},
  'sent': G(ln=8, pd=(78, 8, 70), pe=(82, 8, 74), bd=(52, 9, 34), be=(52, 9, 34)), 'sai0': G(ln=26, pd=(70, 12, 74), pe=(40, 10, 52), bd=(30, 26, 26), be=(48, 12, 30)), 'sai1': G(ln=30, pd=(44, 10, 62), pe=(18, 10, 40), bd=(24, 30, 20), be=(36, 14, 40)), 'sai2': G(ln=12, pd=(16, 8, 26), pe=(2, 9, 16), bd=(18, 26, 18), be=(14, 12, 24)),
  'porta0': G(ln=6, bd=(60, 18, 30), be=(8, 12, 20), pd=(8, 8, 10), pe=(-4, 9, 8)), 'porta1': G(ln=16, bd=(86, 10, 8), be=(6, 12, 22), pd=(18, 8, 22), pe=(-14, 9, 8)),
  'ac0': M(bd=(150, 34, 40), hd=-6), 'ac1': M(bd=(160, 6, 24), hd=-6), 'ac2': M(bd=(152, 20, 60), be=(150, 24, 40), hd=-8), 'abre': M(bd=(48, 58, 26), be=(48, 58, 26), hd=-4), 'quad': M(bd=(-12, 44, 88), be=(6, 11, 18)), 'pol': M(bd=(62, 14, 74), be=(4, 11, 18)),
  'aponta': M(bd=(6, 11, 17), be=(88, 26, 6), hd=-3), 'chap': M(bd=(112, 24, 92), hd=6), 'riso': M(ln=-7, hd=-16, bd=(30, 22, 92), be=(30, 22, 92)), 'corda0': G(ln=34, pd=(20, 9, 30), pe=(8, 10, 24), bd=(48, 10, 24), be=(38, 10, 40)), 'corda1': G(ln=28, pd=(20, 9, 30), pe=(8, 10, 24), bd=(38, 10, 54), be=(52, 10, 24)),
  'pula0': G(ln=22, pd=(62, 6, 58), pe=(-6, 8, 18), bd=(-24, 16, 30), be=(40, 14, 40)), 'pula1': G(ln=14, pd=(50, 8, 44), pe=(-34, 8, 50), bd=(50, 30, 24), be=(-30, 26, 30), ar=6), 'cai': G(ln=24, pd=(44, 10, 66), pe=(30, 10, 58), bd=(36, 34, 20), be=(20, 34, 20)),
  'leme': G(ln=5, pd=(10, 14, 14), pe=(-4, 14, 8), bd=(58, 6, 24), be=(52, 6, 34)), 'leme2': G(ln=9, pd=(14, 14, 20), pe=(-6, 14, 12), bd=(64, 6, 14), be=(46, 6, 44)), 'cruza': M(bd=(48, -4, 84), be=(44, -4, 88)), 'cab': M(hd=14)}
# ---- rostos ----
_cab, _olh, _boc, _cor, _sob = bustos6.cabeca6, bustos6.olhos6, bustos6.boca6, bustos6.corpo6, bustos6.sobr6
mist_ = lambda a, b, k: '#%02x%02x%02x' % tuple(int(p + (q - p) * k) for p, q in zip(hexc(a), hexc(b)))
def cab_d(sp, v):
    if not sp.get('bucket'): return _cab(sp, v)
    s = _cab({**sp, 'cab': None, 'h': None}, v); D_ = sp['D']; x, y = CX, CY; f = D_ * v * 5.6; e = x + f * .4; w = sp['w']; h = sp['h']; R = np.random.RandomState(11)
    # cachos: volume dos lados e caindo na testa, por baixo da aba
    # rosto das fotos: nariz mais largo, lábio cheio e um bigodinho ralo
    pl = sp['pele']; nx = x + f; s.lin([(nx - 5.4, y + 8.4), (nx - 3.4, y + 10), (nx, y + 10.4), (nx + 3.4, y + 10), (nx + 5.4, y + 8.4)], 1.4, esc(pl, .3), linha=0); [s.px(nx + q, y + 9, esc(pl, .55)) for q in (-3, -2, 2, 3)]; [s.px(nx + q, y + 7, cla(pl, .28)) for q in (-1, 0)]
    [s.px(nx + q, y + 12 + (abs(q) > 5), mist_(pl, '#2a1818', .34)) for q in range(-8, 9) if q % 3]
    for d in (-1, 1):  # cabelo enorme, até o queixo
        for i in range(44): a = R.uniform(0, 1); lx = 4 + 11.5 * math.sin(.35 + a * 2.5); s.eli(x + f * .2 + d * (w - 2.4 + R.uniform(0, 1) * lx), y - 17 + a * 35, R.uniform(2.4, 3.5), R.uniform(2.3, 3.3), ('#3a2822', h, h)[i % 3], linha=1 if i % 2 else 0)
    for i in range(24): a = i / 23 * 2 - 1; s.eli(e + a * (w - 1), y - 13 + R.uniform(-2, 2.4) + abs(a) * 1.5, 3.1, 3, ('#3a2822', h, h)[i % 3], linha=1 if i % 2 else 0)
    for a, b in ((-13, -8.2), (-8.6, -7), (-3.4, -8), (1, -6.6), (5.6, -7.8), (9.6, -6.8), (14, -8)): s.eli(e + a, y + b, 2.1, 2.1, h); s.lin([(e + a - 1, y + b), (e + a, y + b - 1), (e + a + 1, y + b)], .8, '#5c4438', linha=0)
    # chapéu bucket: copa, listras brancas, aba caída e costura
    T = lambda l: [(e + a, y + b) for a, b in l]
    s.pol(T([(-w - 1, -21), (-w + 1.4, -35), (-w + 5, -43), (-6, -46.4), (6, -46.4), (w - 5, -43), (w - 1.4, -35), (w + 1, -21)]), AM)
    for a, b, q in ((-26.4, 5, .8), (-36.4, 4.6, 2.6)): s.lin(T([(-w + q, a), (-6, a + 1.8), (6, a + 1.8), (w - q, a)]), b, LI, linha=0)
    s.pol(T([(-w - .6, -23.6), (-w - 11, -13.4), (-w - 9.6, -10.8), (-9, -14.6), (9, -14.6), (w + 9.6, -10.8), (w + 11, -13.4), (w + .6, -23.6), (8, -21), (-8, -21)]), AM); s.lin(T([(-w - .4, -23.2), (-8, -20.8), (8, -20.8), (w + .4, -23.2)]), 1, AME, linha=0)
    [s.lin(T([(q, -45.4), (q * 1.25, -39.6)]), .8, AME, linha=0) for q in (-6, 0, 6)]
    return s
def olh_d(sp, v, m):
    if not sp.get('feliz') or m not in ('fecha', 'meio'): return _olh(sp, v, m)
    s = novo(); f = sp['D'] * v * 5.6
    for d in (-1, 1): X = CX + f + d * (8.6 - (.8 if d == sp['D'] else 0) * v); s.lin([(X - 4.6, CY + 2.6), (X - 2.4, CY - .6), (X, CY - 1.4), (X + 2.4, CY - .6), (X + 4.6, CY + 2.6)], 1.7, '#1c1218', linha=0)
    return s
def boc_d(sp, v, m):
    if not sp.get('feliz'): return _boc(sp, v, m)
    s = novo(); x = CX + sp['D'] * v * 6.2; y = CY + 15; w, a = {'fecha': (7, 4), 'pouco': (7, 4.4), 'abre': (7.4, 6.4), 'larga': (8, 5.4), 'redonda': (6, 6)}[m]; s.pol([(x - w, y - 2.4), (x, y - .8), (x + w, y - 2.4), (x + w * .6, y + a * .8), (x, y + a), (x - w * .6, y + a * .8)], '#5c1c28', linha=0); s.pol([(x - w + 1, y - 2), (x, y - .6), (x + w - 1, y - 2), (x + w * .7, y + .8), (x, y + 1.8), (x - w * .7, y + .8)], '#f8f2ec', linha=0); s.lin([(x - w - 1.4, y - 3.4), (x - w, y - 2.2)], 1.1, esc(sp['pele'], .34), linha=0); s.lin([(x + w + 1.4, y - 3.4), (x + w, y - 2.2)], 1.1, esc(sp['pele'], .34), linha=0); return s
def cor_d(sp):
    s = _cor(sp); x, y = CX, CY
    if sp.get('gola_alta'): s.pol([(x - 14, y + 24), (x + 14, y + 24), (x + 18, y + 43), (x + 8, y + 51), (x - 8, y + 51), (x - 18, y + 43)], '#202027', linha=0); s.lin([(x - 13, y + 25), (x, y + 28), (x + 13, y + 25)], 1.4, '#3a3a46', linha=0); s.lin([(x, y + 30), (x, y + 84)], 1.3, '#4a4a58', linha=0)
    if sp.get('bucket'):  # correia do coldre, bolso e fone: traje de agente
        s.lin([(x - 30, y + 42), (x - 6, y + 96)], 3.4, '#2e2e38', linha=0); s.lin([(x + 30, y + 42), (x + 8, y + 96)], 3.4, '#2e2e38', linha=0); s.ret(x + 20, y + 62, 17, 13, '#24242c'); s.lin([(x + 21, y + 65), (x + 36, y + 65)], 1.2, '#444452', linha=0); s.ret(x - 24, y + 60, 6, 5, '#5c5c6c', linha=0)
    return s
B17 = {**ep14.BU13['l13'], 'cab': 'solto', 'h': '#211e25', 'b': 'jaqueta', 'c': '#232323', 'cam': '#191919', 'mask': '#1b1b1b', 'gola_alta': True, 'ziper': '#3a3a3a', 'lap': '#282828'}
BD = dict(pele='#bc8058', D=-1, w=18.8, qx=10.4, b='jaqueta', c='#1d1d25', cam='#17171d', lap='#25252e', ziper='#4a4a58', gola_alta=True, olho='#5c3a24', sob='#17141a', gsob=2.9, cab=None, h='#1c1416', bucket=1, forte=.94, sor=1)
BU14 = {'dan': BD, 'danr': {**BD, 'feliz': 1}, 'dans': {**BD, 'sor': 0}}
def costas(q, k):  # de costas, olhando o mar; k é o quadro do vento
    s = novo(); x, y = CX, CY; dan = q == 'dan'; c = '#1d1d25' if dan else '#232326'; h = '#1c1416' if dan else '#211e25'; v = (0, 1.8, 3.4)[k]; T = lambda l: [(x + a, y + b) for a, b in l]
    s.pol(T([(-15, 24), (-34, 33), (-50, 44), (-59, 70), (-64, 116), (64 + v, 116), (59, 70), (50, 44), (34, 33), (15, 24)]), c); [s.lin(T([(d * 44, 58), (d * 42, 84), (d * 46, 116)]), 1.3, esc(c, .4), linha=0) for d in (-1, 1)]; s.lin(T([(-34, 50), (0, 56), (34, 50)]), 1.2, cla(c, .16), linha=0); s.lin(T([(0, 56), (1, 86), (-1, 116)]), 1.2, esc(c, .35), linha=0)
    for a, b in ((22, 70), (-26, 78)): s.lin(T([(a, b), (a + 5 + v, b + 14), (a + 1 + v, b + 30)]), 1.2, esc(c, .3), linha=0)
    s.pol(T([(-19, 12), (19, 12), (24 + v * .6, 34), (12, 42), (-12, 42), (-24, 34)]), cla(c, .05)); s.lin(T([(-18, 15), (0, 18), (18, 15)]), 1.3, cla(c, .3), linha=0)
    for d in (-1, 1): s.eli(x + d * 18.6, y + 1, 3, 5, '#bc8058' if dan else B17['pele'])
    if dan:
        R = np.random.RandomState(5); s.eli(x, y - 2, 19, 19, h)
        for i in range(84): b = R.uniform(-14, 21); a = R.uniform(-1, 1) * (1.05 + .35 * math.sin((b + 14) / 35 * 3.1)); s.eli(x + a * 21 + (v if b > 6 else v * .4), y + b, R.uniform(3, 4.4), R.uniform(2.8, 4), cla(h, .15) if i % 4 == 0 else h, linha=1 if i % 2 else 0)
        w = 18.6; s.pol(T([(-w - 1, -21), (-w + 1.4, -35), (-w + 5, -43), (-6, -46.4), (6, -46.4), (w - 5, -43), (w - 1.4, -35), (w + 1, -21)]), AM); [s.lin(T([(-w + q, a), (0, a + 2.4), (w - q, a)]), b, LI, linha=0) for a, b, q in ((-26.4, 5, .8), (-36.4, 4.6, 2.6))]; s.pol(T([(-w - .6, -23.6), (-w - 11, -12.4 + v * .4), (-w - 9, -9.6), (0, -8.4), (w + 9, -9.6 - v * .4), (w + 11, -12.4 - v * .8), (w + .6, -23.6), (0, -19.6)]), AM); s.lin(T([(-w, -23), (0, -19.4), (w, -23)]), 1, AME, linha=0)
    else:
        s.lin(T([(-19, 5), (0, 9), (19, 5)]), 2.4, '#1b1b1b')
        s.pol(T([(-18, 12), (-21, -6), (-23, -20), (-19, -29), (-14, -39), (-6 + v, -36.6), (1 + v * 1.4, -43), (8 + v, -37.4), (16 + v * 1.6, -38), (19, -29), (24 + v, -20), (21, -6), (18, 12), (13 + v * .4, 18), (9, 11), (4 + v * .4, 20), (-1, 12), (-6, 20), (-10, 12), (-14, 18)]), h); [s.lin(T(q), 1.2, cla(h, .22) if i % 2 else esc(h, .3), linha=0) for i, q in enumerate(([(-2, -38), (-10, -20), (-13, 4)], [(2, -38), (0, -18), (-3, 8)], [(6 + v, -35), (10, -16), (8, 6)], [(13 + v, -33), (18, -16), (16, 6)], [(-12, -34), (-18, -16), (-18, 4)]))]
    return s.fim(cor='#120e18')
# ---- cenários (cada ponto vale 2 na tela) ----
def degrade(R, w, y0, y1, C):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0) * (len(C) - 1); i = min(len(C) - 2, int(t)); k = t - i; a, b = hexc(C[i]), hexc(C[i + 1]); k = math.floor(k * 7) / 7; c = mist(a, b, k); R(0, y, w, 1, '#%02x%02x%02x' % tuple(c))
def ceu14():  # amanhecer
    im, g, R = nova(1000, 120); r = random.Random(3); degrade(R, 1000, 0, 120, ['#1a2044', '#343468', '#6c4c80', '#b86a80', '#ec9c7c', '#ffd49c'])
    for i in range(60): x, y = r.randrange(1000), r.randrange(34); R(x, y, 1, 1, '#c8cce8')
    for i in range(26):
        x, y = r.randrange(-60, 1000), r.randrange(14, 104); w = r.randrange(50, 170); c = '#4c3e70' if y < 40 else '#9c5c80' if y < 72 else '#d88480'; l = '#6c5488' if y < 40 else '#dc8c88' if y < 72 else '#ffc89c'
        for j in range(r.randrange(2, 5)): o = r.randrange(0, 26); R(x + o, y + j * 2, max(8, w - o * 2), 2, c); R(x + o + 3, y + j * 2 + 2 if j == 0 else y + j * 2 + 1, max(4, w - o * 2 - 14), 1, l)
    return im
def mirante14():  # calçada, mureta e estrada (640x92); o mar aparece por cima
    im, g, R = nova(640, 92); r = random.Random(8); R(0, 12, 640, 80, '#5c5668'); g.polygon([(0, 12)] + [(x, 12 - r.randrange(0, 5)) for x in range(0, 641, 9)] + [(640, 22), (0, 22)], fill='#34463e')
    for _ in range(420): x = r.randrange(640); y = r.randrange(7, 22); R(x, y, 1, r.randrange(2, 5), r.choice(('#46604c', '#2a3a36', '#587458', '#8c8458')))
    R(0, 22, 640, 18, '#8c7c84'); [R(x, 22, 1, 18, '#74666f') for x in range(0, 640, 22)]; R(0, 30, 640, 1, '#7c6e77'); R(0, 22, 640, 1, '#c4a098'); R(0, 40, 640, 4, '#a89498'); R(0, 40, 640, 1, '#d8b8a8'); R(0, 43, 640, 1, '#4c4454')
    R(0, 44, 640, 48, '#3a3648'); [R(r.randrange(640), r.randrange(45, 92), r.randrange(2, 9), 1, r.choice(('#44405a', '#322e40'))) for _ in range(300)]; R(0, 46, 640, 1, '#c8a878'); [R(x, 82, 34, 2, '#c8b078') for x in range(8, 640, 62)]
    for x in range(10, 640, 46): R(x, 4, 5, 20, '#1c1824'); R(x + 1, 5, 3, 18, '#b8a0a0'); R(x + 1, 5, 1, 18, '#f0ccb0')
    for y in (8, 15): R(0, y, 640, 4, '#1c1824'); R(0, y + 1, 640, 2, '#c4a8a4'); R(0, y + 1, 640, 1, '#f8d4b0')
    return im
def carlado14():  # carro de lado, virado para a esquerda: porta fechada, entreaberta e aberta (3 x 170x58)
    im, g, R = nova(510, 58); K = '#0a0910'
    for i in range(3):
        X = i * 170; q = lambda l: [(X + a, b) for a, b in l]
        g.polygon(q([(4, 44), (5, 30), (16, 25), (48, 22), (70, 7), (78, 5), (118, 5), (126, 8), (146, 21), (162, 23), (166, 30), (165, 44)]), fill=K); g.polygon(q([(6, 42), (7, 31), (17, 27), (50, 24), (72, 9), (79, 7), (117, 7), (124, 10), (144, 23), (160, 25), (164, 31), (163, 42)]), fill='#2a2a38'); g.polygon(q([(6, 42), (7, 36), (163, 35), (163, 42)]), fill='#15151d'); g.line(q([(8, 30), (18, 27), (50, 24), (72, 9), (79, 7), (117, 7), (124, 10), (144, 23), (160, 25)]), fill='#8c7488'); g.line(q([(8, 32), (162, 31)]), fill='#5c5c74')
        g.polygon(q([(56, 23), (74, 11), (80, 10), (96, 10), (96, 23)]), fill='#1c2440'); g.polygon(q([(99, 10), (116, 10), (122, 13), (134, 23), (99, 23)]), fill='#1c2440'); g.polygon(q([(68, 22), (80, 11), (86, 11), (74, 22)]), fill='#8c6c8c'); g.polygon(q([(106, 22), (113, 11), (117, 11), (111, 22)]), fill='#6c587c')
        R(X + 146, 17, 20, 3, K); R(X + 148, 20, 3, 4, K); R(X + 161, 28, 4, 5, '#ff4c5c'); R(X + 5, 31, 5, 4, '#ffe8b0'); R(X + 6, 42, 158, 4, K); R(X + 52, 42, 66, 2, '#8c1c30')
        for x in (32, 138):
            g.ellipse((X + x - 13, 31, X + x + 13, 57), fill=K); g.ellipse((X + x - 11, 33, X + x + 11, 55), fill='#1c1b24')
        if i == 0: g.line(q([(54, 24), (55, 41), (97, 41), (97, 10)]), fill='#101018'); R(X + 86, 28, 8, 2, '#8c8ca0')
        else:  # vão da porta: banco e painel; a folha abre para a câmera, presa na frente
            g.polygon(q([(56, 23), (74, 11), (80, 9), (97, 9), (97, 42), (56, 42)]), fill='#08070c'); g.polygon(q([(82, 42), (80, 34), (88, 32), (90, 16), (95, 16), (96, 42)]), fill='#3a2028'); g.polygon(q([(84, 34), (89, 32), (91, 18), (93, 18), (93, 40), (84, 40)]), fill='#5c303c'); g.line(q([(60, 28), (68, 25), (70, 32)]), fill='#5c5c74', width=2); R(X + 58, 30, 8, 3, '#58c8e8')
            a, b, e = ((34, 30, 5), (46, 14, 9))[i - 1]; x0 = 55; x1 = x0 - (4 if i == 1 else 20); y = 6 if i == 1 else 9
            P = [(x0, 23), (x1, 23 + y * .5), (x1, 46 + y * .7), (x0, 42)]; g.polygon(q([(x0 + 1, 21), (x1 - 2, 21 + y * .5), (x1 - 2, 48 + y * .7), (x0 + 1, 44)]), fill=K); g.polygon(q(P), fill='#34343f'); g.line(q([(x1, 24 + y * .5), (x0, 24)]), fill='#8c7488')
            if i == 2: g.polygon(q([(x0, 22), (x1, 26), (x1 + 4, 15), (x0, 10)]), fill=K); g.polygon(q([(x0 - 2, 21), (x1 + 2, 25), (x1 + 6, 17), (x0 - 2, 12)]), fill='#2a3454'); R(X + x1 + 3, 37, 8, 2, '#8c8ca0'); R(X + x1 + 2, 42, 14, 4, '#22222c')
    return im
def roda14():
    im, g, R = nova(22, 22); g.ellipse((1, 1, 20, 20), fill='#5c5c70'); g.ellipse((3, 3, 18, 18), fill='#24242e'); [g.line((10.5, 10.5, 10.5 + 8 * math.cos(a), 10.5 + 8 * math.sin(a)), fill='#8c8ca4', width=2) for a in [k * math.tau / 5 for k in range(5)]]; g.ellipse((8, 8, 13, 13), fill='#b43c48'); return im
def porto14():  # 760x180: cais de tábuas na frente; o mar aparece no vão de trás
    im, g, R = nova(760, 180); r = random.Random(21); K = '#14121c'
    # ao fundo, à esquerda: galpão, contêineres e guindaste contra o céu
    for x, a, h, c in ((330, 60, 13, '#3a3258'), (388, 40, 9, '#463a60'), (426, 90, 6, '#54446a')): R(x, 62 - h, a, h, c)
    g.line([(292, 84), (292, 14)], fill='#2c2644', width=5); g.line([(240, 24), (376, 20)], fill='#2c2644', width=4); g.line([(292, 8), (244, 22)], fill='#2c2644', width=1); g.line([(292, 8), (370, 19)], fill='#2c2644', width=1); [g.line([(290, y), (295, y + 7)], fill='#54446c') for y in range(26, 84, 10)]; g.line([(362, 21), (362, 46)], fill='#2c2644'); R(357, 46, 11, 6, '#2c2644'); R(284, 24, 14, 10, '#3c3458'); R(287, 27, 5, 4, '#ffd48c'); R(291, 6, 3, 3, '#ff5c5c')
    for x, y, c in ((176, 66, '#7c3a40'), (176, 44, '#3c5068'), (228, 66, '#8c6a38')):
        R(x - 1, y - 1, 54, 24, K); R(x, y, 52, 22, c); R(x, y, 52, 2, cla(c, .3)); [R(x + q, y + 3, 1, 17, esc(c, .28)) for q in range(4, 52, 5)]; R(x, y + 20, 52, 2, esc(c, .45))
    R(-1, 14, 160, 78, K); R(0, 22, 157, 70, '#4a4462'); [R(x, 24, 1, 68, '#3e3954') for x in range(5, 157, 8)]; g.polygon([(0, 8), (150, 8), (164, 24), (0, 24)], fill=K); g.polygon([(0, 10), (149, 10), (160, 22), (0, 22)], fill='#6c4a60'); [g.line([(x, 10), (x + 8, 22)], fill='#583c50') for x in range(0, 150, 12)]; R(0, 10, 149, 1, '#e09c84')
    R(26, 42, 66, 50, K); [R(28, y, 62, 4, '#5c5874') for y in range(44, 90, 5)]; R(108, 48, 26, 44, K); R(110, 50, 22, 42, '#6c4038'); R(127, 70, 3, 4, '#e8c070'); R(108, 32, 28, 10, K); R(112, 34, 20, 6, '#ffd48c'); letra9_(R, 38, 29, 'PORTO')
    # tábuas do cais
    R(0, 92, 760, 88, '#7c5a50')
    for j, y in enumerate((92, 101, 111, 123, 137, 153, 171)):
        h = (101, 111, 123, 137, 153, 171, 180)[j] - y; c = ('#8c665a', '#84604f', '#906a5a')[j % 3]; R(0, y, 760, h, c); R(0, y, 760, 1, '#c08c74'); R(0, y + h - 1, 760, 1, '#4c3438'); x = r.randrange(40, 90) - 90
        while x < 760: R(x, y, 1, h, '#4c3438'); [R(x + q, y + h // 2, 1, 1, '#3c2830') for q in (-3, 4)]; [R(x + r.randrange(4, 60), y + r.randrange(2, max(3, h - 2)), r.randrange(8, 26), 1, '#74503f') for _ in range(2)]; x += r.randrange(70, 120)
    R(330, 88, 430, 5, K); R(330, 89, 430, 3, '#5c4040'); R(330, 89, 430, 1, '#d8a080')
    for x in (352, 540, 700): R(x - 1, 79, 14, 17, K); R(x, 80, 12, 14, '#4c4a5c'); R(x - 2, 78, 16, 5, K); R(x - 1, 79, 14, 3, '#8c8498'); R(x, 80, 3, 13, '#8c8498')
    for x in (318, 640): R(x, 18, 4, 78, K); R(x + 1, 19, 1, 76, '#6c6480'); R(x - 6, 14, 16, 6, K); R(x - 4, 18, 12, 3, '#ffe0a0')
    for x, y, a, b in ((196, 96, 30, 24), (222, 104, 24, 20), (204, 80, 24, 18)): R(x - 1, y - 1, a + 2, b + 2, K); R(x, y, a, b, '#9c7450'); R(x, y, a, 2, '#d8a878'); [R(x, y + q, a, 1, '#6c4c38') for q in range(6, b, 6)]; g.line([(x + 1, y + b - 2), (x + a - 2, y + 2)], fill='#7c5a40')
    g.ellipse((262, 112, 292, 126), fill=K); g.ellipse((264, 112, 290, 123), fill='#c8a878'); g.ellipse((269, 114, 285, 120), fill='#7c5c44'); g.arc((266, 113, 288, 122), 0, 360, fill='#8c6c50')
    return im
def letra9_(R, x, y, t):
    from arte14 import letras14
    letras14(R, x, y - 2, t.replace('P', 'R') if 0 else t, '#ffd48c')
def barco14():  # lancha de lado, virada para a direita: fundo (0) e frente (1), 190x74 cada
    im, g, R = nova(190, 148); K = '#0e0c16'
    q = lambda l, d=0: [(a, b + d) for a, b in l]
    g.polygon([(12, 38), (150, 36), (176, 34), (150, 48), (14, 50)], fill=K); g.polygon([(15, 40), (150, 38), (168, 36), (148, 47), (16, 48)], fill='#4c4458'); R(34, 28, 22, 18, K); R(35, 29, 20, 5, '#5c303c'); R(35, 34, 20, 12, '#3a2028'); R(14, 26, 14, 20, K); R(15, 27, 12, 8, '#34343f'); R(15, 27, 12, 2, '#8c8ca0'); R(17, 35, 8, 12, '#22222c')
    d = 74; g.polygon(q([(84, 44), (88, 24), (104, 22), (112, 44)], d), fill=K); g.polygon(q([(87, 44), (90, 26), (103, 24), (109, 44)], d), fill='#d8d4dc'); g.polygon(q([(98, 23), (112, 8), (115, 9), (108, 25)], d), fill=K); g.polygon(q([(101, 22), (112, 10), (107, 23)], d), fill='#7c9cc4'); g.ellipse((82, 26 + d, 90, 34 + d), outline='#34343f', width=2); R(92, 30 + d, 6, 4, '#58c8e8')
    g.polygon(q([(8, 44), (110, 42), (150, 38), (184, 32), (170, 54), (152, 64), (20, 65), (10, 58)], d), fill=K); g.polygon(q([(11, 46), (110, 44), (151, 40), (179, 35), (168, 52), (151, 61), (22, 62), (13, 56)], d), fill='#ece6ea'); g.polygon(q([(12, 53), (120, 51), (171, 46), (167, 53), (151, 61), (22, 62), (14, 57)], d), fill='#24304c'); g.polygon(q([(12, 52), (120, 50), (172, 45), (171, 47), (120, 53), (12, 55)], d), fill='#c02c44'); g.line(q([(11, 46), (110, 44), (151, 40), (179, 35)], d), fill='#ffffff'); g.line(q([(128, 38), (128, 30), (168, 27), (172, 34)], d), fill='#b8b4c4', width=1); g.line(q([(148, 38), (148, 28)], d), fill='#b8b4c4')
    return im
def popa14():  # lancha vista por trás, com o 17 ao leme (70x64)
    im, g, R = nova(70, 64); K = '#0e0c16'; g.polygon([(6, 34), (64, 34), (60, 56), (50, 62), (20, 62), (10, 56)], fill=K); g.polygon([(9, 36), (61, 36), (57, 54), (49, 59), (21, 59), (13, 54)], fill='#ece6ea'); g.polygon([(11, 46), (59, 46), (57, 54), (49, 59), (21, 59), (13, 54)], fill='#24304c'); R(11, 44, 48, 2, '#c02c44'); g.polygon([(20, 34), (23, 22), (47, 22), (50, 34)], fill=K); g.polygon([(23, 22), (26, 15), (44, 15), (47, 22)], fill='#7c9cc4')
    R(27, 14, 16, 22, K); R(28, 16, 14, 20, '#24242a'); R(25, 18, 4, 10, '#1c1c20'); R(41, 18, 4, 10, '#1c1c20'); R(29, 4, 12, 12, K); g.polygon([(28, 14), (28, 6), (31, 3), (34, 5), (37, 2), (40, 4), (43, 7), (42, 14)], fill='#211e25'); R(27, 38, 16, 20, K); R(29, 39, 12, 12, '#34343f'); R(29, 39, 12, 2, '#8c8ca0'); R(32, 51, 6, 9, '#22222c'); return im
def gaivota14():
    im, g, R = nova(36, 8)
    for i, l in enumerate(([(0, 1), (3, 3), (5, 5), (7, 3), (10, 1)], [(0, 4), (3, 3), (5, 4), (7, 3), (10, 4)], [(0, 6), (3, 4), (5, 3), (7, 4), (10, 6)])): g.line([(a + i * 12, b) for a, b in l], fill='#f4e8ec'); R(5 + i * 12, l[2][1], 1, 2, '#3c3850')
    return im
def tudo():
    A = dict(ceu14=ceu14(), mirante14=mirante14(), carlado14=carlado14(), roda14=roda14(), porto14=porto14(), barco14=barco14(), popa14=popa14(), gaivota14=gaivota14())
    folha([figura(sp, l, PO[p]) for sp in SP.values() for l in 'bcl' for p in PO], len(PO), D + 'gente14m.png', SW, SH)
    folha([costas(q, k) for q in ('l17', 'dan') for k in range(3)], 3, D + 'costas14.png', 190, 170)
    bustos6.cabeca6, bustos6.olhos6, bustos6.boca6, bustos6.corpo6 = cab_d, olh_d, boc_d, cor_d
    try: bustos6.grava(BU14, 'bustosdan')
    finally: bustos6.cabeca6, bustos6.olhos6, bustos6.boca6, bustos6.corpo6 = _cab, _olh, _boc, _cor
    im = Image.new('RGB', (480, 240)); im.paste(A['ceu14'].convert('RGB').crop((200, 0, 680, 120)), (0, 0)); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: g.rectangle((x, y, x + a - 1, y + b - 1), fill=c); [R(0, 120 + y, 480, 1, '#%02x%02x%02x' % tuple(mist((214, 132, 128), (24, 44, 84), min(1, y / 70)))) for y in range(120)]; im.filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(D + 'fundomar14.png', optimize=True)
    p = im.copy(); q = A['porto14'].resize((760, 180)); p.paste(q.crop((90, 0, 570, 180)), (0, 50), q.crop((90, 0, 570, 180))); p.filter(ImageFilter.GaussianBlur(6)).resize((160, 80)).save(D + 'fundoporto14.png', optimize=True)
    for n, i in A.items(): i.save(D + n + '.png', optimize=True)
    open('../temporada-2/ep-01-introducao/dados-porto.js', 'w').write('// Gerado por atelie/porto14.py.\nF14.push(' + json.dumps([{'p': list(PO), 'e': list(SP)}, 'gente14m']) + ');\n'); return A
if __name__ == '__main__':
    A = tudo()
    if len(sys.argv) > 1:
        Z = Image.new('RGB', (1540, 1900), '#667'); y = 0
        def c(n, x, y, k, box=None): i = Image.open(D + n + '.png').convert('RGBA'); i = i.crop(box) if box else i; i = i.resize((i.width * k, i.height * k), 0); Z.paste(i, (x, y), i)
        c('ceu14', 0, 0, 1); c('mirante14', 0, 130, 2); c('carlado14', 0, 320, 3); c('porto14', 0, 500, 2); c('barco14', 0, 870, 3); c('popa14', 600, 870, 3); c('roda14', 850, 870, 3); c('costas14', 960, 860, 1)
        c('bustosdan', 0, 1320, 1); G_ = Image.open(D + 'gente14m.png'); n = len(PO); [Z.paste(G_.crop((k * 84, l * 80, k * 84 + 84, l * 80 + 80)), ((k % 18) * 84, 1660 + 0 * l + (k // 18) * 80), G_.crop((k * 84, l * 80, k * 84 + 84, l * 80 + 80))) for l in (8,) for k in range(n)]
        Z.save(sys.argv[1]); print(n, G_.size)
