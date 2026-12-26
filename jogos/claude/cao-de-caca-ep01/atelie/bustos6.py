# EP 06 — rostos grandes em camadas (corpo, cabeça em 3 giros, cabelo de trás, olhos, sobrancelhas e bocas), no mesmo formato da polícia do EP 04.
from jornal import *
from rig6 import esc, cla
BU = {
  'mar': dict(pele='#74462f', D=-1, w=20.4, qx=14, b='nu', forte=1.16, olho='#3c2418', sob='#1c100c', gsob=3.4, luva=1, sor=1, orl=1.1),
  'ver': dict(pele='#e8bf98', D=-1, w=19, qx=12, b='gi', gi='#eceae8', gola='#2c5cb0', olho='#2c2024', sob='#1a1a24', gsob=3, cab='rabo', h='#1c1c28', fino=1, forte=1.02),
  'man': dict(pele='#b47a50', D=-1, w=18.8, qx=11, b='nu', olho='#5c3418', sob='#2c1a14', gsob=2.6, cab='crespo', h='#33211c', sor=1, forte=.98, cord=1),
  'tit': dict(pele='#e6bc9e', D=-1, w=20.2, qx=13, b='gi', gi='#2a2a33', gola='#8c909c', olho='#4c7060', sob='#4c3428', gsob=3, cab='curto', h='#5c4030', barba='#5c4030', forte=1.2),
  'imp': dict(pele='#c08a5c', D=-1, w=19, qx=12, b='nu', olho='#2c1c18', sob='#17161c', gsob=2.8, cab='alto', h='#1a1920', forte=1.04, braca='#e0b040', cic=1),
  'org': dict(pele='#d8a67c', D=-1, w=19, qx=11.4, b='terno', c='#5c2432', lap='#7c3444', cam='#e8e0d4', grav='#1c1a24', olho='#5c4c3c', sob='#8c8890', gsob=2.6, cab='tras', h='#a8a4ac', cava='#8c8890', forte=.98, anel=1),
  'bal': dict(pele='#e8c0a0', D=-1, w=17.6, qx=8.6, b='colete', olho='#3c6c64', sob='#5c2c28', gsob=1.7, cab='bob', h='#7c3430', fem=1, forte=.84),
  'l17': dict(pele='#ecd2c0', D=1, w=17.8, qx=8.8, b='terno', c='#2a2c38', lap='#3c4052', cam='#17171f', grav='#0e0e14', olho='#5c7494', sob='#1f2029', gsob=2, cab='franja', h='#22232d', oculos=1, forte=.96, frio=1),
  'l17c': dict(pele='#ecd2c0', D=1, w=17.8, qx=8.8, b='camisa', cam='#1c1c26', olho='#6c88a8', sob='#1f2029', gsob=2, cab='franja', h='#22232d', forte=.96, frio=1)}
ORB = list(BU)
k0 = lambda sp: sp.get('forte', 1); k9 = lambda v: v
L9 = {'#': '101111101111101', '1': '010110010010111', '2': '111001111100111', '-': '000000111000000', '7': '111001010010010', 'C': '111100100100111', 'A': '010101111101101'}
def letra9(s, t, x, y, c, z=2):  # letras miúdas de identificação
    for q in t:
        w = 5 if q == '#' else 3; m = '0101011111010101111101010' if q == '#' else L9[q]
        for j, b in enumerate(m):
            if b == '1': [s.px(x + (j % w) * (1 if q == '#' and z > 1 else z) + e, y + (j // w) * z + d, c) for e in range(1 if q == '#' and z > 1 else z) for d in range(z if q != '#' or j // w % 2 == 0 else 1)]
        x += (w if q == '#' and z > 1 else w * z) + (2 if z > 1 else 1)
def corpo6(sp):
    s = novo(); x, y = CX, CY; g = sp.get; k = g('forte', 1); pl = g('pele'); so = esc(pl, .3); F = lambda P: [(x + a * k, y + b) for a, b in P]
    nu = g('b') == 'nu'; c = pl if nu else {'gi': g('gi'), 'terno': g('c'), 'colete': '#efece6', 'camisa': g('cam'), 'jaqueta': g('c'), 'camiseta': g('c'), 'cca9': g('c')}[g('b')]
    if g('b') == 'cca9':  # fuzil fictício atravessado nas costas: aparece por cima do ombro
        s.lin([(x - 40, y + 60), (x - 57, y + 2)], 8, '#3a404e'); s.lin([(x - 57, y + 4), (x - 63, y - 16)], 4, '#454c5c'); s.lin([(x - 50, y + 26), (x - 54, y + 12)], 2, '#c03850', linha=0); s.pol([(x - 58, y + 4), (x - 47, y + 1), (x - 44, y + 12), (x - 55, y + 15)], '#2a2e3a')
    s.pol(F([(-15, 30), (-27, 39), (-44, 45), (-54, 54), (-59, 76), (-61, H), (61, H), (59, 76), (54, 54), (44, 45), (27, 39), (15, 30)]), c, suave=1); P = (12.6 if g('w') > 19.5 else 9 if g('fem') else 11)
    if nu:
        s.pol([(x - P, y + 14), (x + P, y + 14), (x + P + 2, y + 34), (x + 24 * k, y + 41), (x, y + 48), (x - 24 * k, y + 41), (x - P - 2, y + 34)], pl, base=-.22, linha=0)
        for d in (-1, 1):  # clavícula, peito e ombro
            s.lin(F([(d * 6, 47), (d * 20, 44), (d * 38, 47)]), 1.4, so, linha=0); s.lin(F([(d * 7, 49.6), (d * 20, 46.6), (d * 34, 49)]), 1.2, cla(pl, .24), linha=0); s.lin(F([(d * 1.6, 78), (d * 5, 87), (d * 20, 91), (d * 34, 86), (d * 41, 74)]), 1.6, so, linha=0); s.lin(F([(d * 42, 60), (d * 41, 74), (d * 45, 92)]), 1.5, so, linha=0); s.eli(x + d * 21 * k, y + 66, 9 * k, 6, cla(pl, .12), linha=0, chapado=1); s.eli(x + d * 51 * k, y + 60, 4.4, 5.4, cla(pl, .14), linha=0, chapado=1); s.lin(F([(d * 4, 95), (d * 5, H)]), 1, so, linha=0)
        s.lin([(x, y + 56), (x, H)], 1.5, so, linha=0); [s.lin(F([(d * 2, 101), (d * 15, 99)]), 1.2, so, linha=0) for d in (-1, 1)]; [s.lin([(x + d * P * .72, y + 25), (x + d * 3, y + 46)], 1.2, so, linha=0) for d in (-1, 1)]
        if g('braca'): [s.pol(F([(d * 47, 76), (d * 61, 72), (d * 61.6, 81), (d * 47.4, 85)]), g('braca')) for d in (-1, 1)]; [s.lin(F([(d * 48, 82), (d * 61, 78)]), 1.2, '#8c6420', linha=0) for d in (-1, 1)]
        if g('cord'): s.lin(F([(-13, 40), (-8, 52), (0, 60), (8, 52), (13, 40)]), 1.8, '#3c2c24', linha=0); s.eli(x, y + 62, 3.4, 4, '#2f9450')
    else:
        s.pol([(x - P, y + 14), (x + P, y + 14), (x + P + 1, y + 36), (x, y + 60 if g('b') == 'gi' else y + 46), (x - P - 1, y + 36)], pl, base=-.24)
        if g('b') == 'gi':
            [s.lin([(x + d * 2, y + 48), (x + d * 13, y + 41)], 1.3, so, linha=0) for d in (-1, 1)]; o = g('gola')
            s.pol(F([(14, 31), (22, 35), (6, 80), (-10, H), (-20, H), (-4, 76)]), o); s.pol(F([(-14, 31), (-22, 35), (-4, 84), (4, 92), (8, 80), (-1, 62)]), o); [s.lin(F(q), 1.1, cla(o, .3), linha=0) for q in ([(17, 34), (2, 74), (-13, H)], [(-17, 34), (-1, 78)])]; [s.lin(F([(d * 45, 60), (d * 43, 78), (d * 47, 100)]), 1.3, esc(c, .22), linha=0) for d in (-1, 1)]; [s.lin(F(q), 1.1, esc(c, .16), linha=0) for q in ([(24, 58), (30, 74)], [(-26, 62), (-22, 82)], [(20, 92), (34, 88)])]
        if g('b') == 'camiseta':  # camiseta amassada
            s.lin([(x - P - 3, y + 34), (x - 8, y + 44), (x, y + 47.6), (x + 8, y + 44), (x + P + 3, y + 34)], 3.6, esc(c, .2), linha=0); [s.lin(F(q), 1.4, esc(c, k), linha=0) for q, k in (([(-40, 60), (-24, 72), (-30, 84)], .26), ([(-18, 66), (-4, 76), (-10, 90)], .2), ([(30, 58), (16, 70), (24, 80)], .24), ([(38, 78), (22, 90), (28, 104)], .26), ([(-44, 88), (-30, 98)], .2), ([(6, 84), (14, 100)], .18), ([(-46, 56), (-43, 78), (-46, 100)], .32), ([(46, 56), (43, 78), (46, 100)], .32))]; [s.lin(F(q), 1.2, cla(c, .18), linha=0) for q in ([(-36, 57), (-20, 69)], [(28, 62), (18, 74)], [(-8, 80), (-4, 92)])]
            if g('mancha'): s.eli(x + 15 * k, y + 74, 8, 5.4, esc(c, .26), linha=0, chapado=1); s.eli(x + 20 * k, y + 83, 3, 4, esc(c, .26), linha=0, chapado=1); s.eli(x - 25 * k, y + 92, 5, 3.4, esc(c, .22), linha=0, chapado=1)
            if g('texto'): s.lin(F([(-19, 78), (19, 78)]), 5, g('texto'), linha=0); s.lin(F([(-12, 86), (12, 86)]), 2.6, g('texto'), linha=0)
        if g('b') == 'jaqueta':  # jaqueta aberta por cima da camiseta
            cm = g('cam'); s.pol(F([(-15, 34), (15, 34), (19, 62), (15, H), (-15, H), (-19, 62)]), cm, linha=0); s.pol([(x - P - 1, y + 30), (x + P + 1, y + 30), (x + 7, y + 43), (x, y + 46.4), (x - 7, y + 43)], pl, base=-.2, linha=0); s.lin([(x - P - 1, y + 35), (x - 7, y + 44), (x, y + 47.4), (x + 7, y + 44), (x + P + 1, y + 35)], 2.4, esc(cm, .16), linha=0); [s.lin(F(q), 1.2, esc(cm, .18), linha=0) for q in ([(-10, 60), (-2, 70), (-6, 84)], [(9, 66), (4, 80)])]
            for d in (-1, 1): s.pol(F([(d * 13, 28), (d * 22, 29), (d * 33, 40), (d * 34, 55), (d * 27, 60), (d * 21, H), (d * 11, H), (d * 15, 66), (d * 12, 46)]), g('lap'), base=.05 if d < 0 else -.08); s.lin(F([(d * 16, 40), (d * 17.4, 64), (d * 14, H)]), 1.5, g('ziper', '#b8a888'), linha=0); [s.lin(F(q), 1.3, esc(c, .3), linha=0) for q in ([(d * 45, 60), (d * 42, 82), (d * 45, H)], [(d * 36, 64), (d * 31, 78)])]; s.lin(F([(d * 40, 50), (d * 52, 58)]), 1.4, cla(c, .3), linha=0)
            if g('cord'): s.lin([(x - 9, y + 40), (x - 4, y + 54), (x, y + 58), (x + 4, y + 54), (x + 9, y + 40)], 1.3, '#c8ccd4', linha=0); s.ret(x - 2.4, y + 57, 5, 8, '#aab0bc')
        if g('b') == 'cca9':  # uniforme preto e colete de agente da CCA (EP 09)
            kc = g('col'); s.pol([(x - P - 3, y + 26), (x + P + 3, y + 26), (x + P + 7, y + 40), (x, y + 49), (x - P - 7, y + 40)], c, base=.06); s.lin([(x, y + 32), (x, y + 60)], 1.6, '#5c6478', linha=0)
            for d in (-1, 1): s.pol(F([(d * 15, 38), (d * 27, 41), (d * 31, 62), (d * 14, 62)]), esc(kc, .2)); s.lin(F([(d * 21, 42), (d * 22, 60)]), 1.4, cla(kc, .2), linha=0); [s.lin(F(q), 1.3, cla(c, .13), linha=0) for q in ([(d * 47, 60), (d * 45, 80), (d * 48, 104)], [(d * 40, 50), (d * 52, 58)])]
            s.pol(F([(-33, 60), (33, 60), (37, 72), (36, H), (-36, H), (-37, 72)]), kc, base=.04); s.lin(F([(-34, 63), (34, 63)]), 1.4, cla(kc, .28), linha=0); [s.lin(F([(-35, q), (35, q)]), 1, esc(kc, .34), linha=0) for q in (84, 98)]
            [s.pol(F([(a, 88), (a + 15, 88), (a + 15, H), (a, H)]), cla(kc, .08)) for a in (-33, -8, 18)]; [s.lin(F([(a + 1, 93), (a + 14, 93)]), 1.4, esc(kc, .4), linha=0) for a in (-33, -8, 18)]
            X0, Y0 = int(x - 31 * k), y + 68; s.ret(X0, Y0, 43, 13, '#c4c8d2'); letra9(s, '#12-7', X0 + 3, Y0 + 2, '#16171f'); s.ret(int(x + 15 * g('forte', 1)), Y0 + 1, 17, 10, '#a02c40'); letra9(s, 'CCA', int(x + 15 * g('forte', 1)) + 2, Y0 + 3, '#f4ecec', 1)
            if g('masb'): s.pol([(x - P - 5, y + 25), (x + P + 5, y + 25), (x + P + 4, y + 36), (x, y + 43), (x - P - 4, y + 36)], g('masb')); [s.lin([(x - P, y + 30 + q), (x, y + 34 + q), (x + P, y + 30 + q)], 1.1, cla(g('masb'), .2), linha=0) for q in (0, 4)]
        if g('b') in ('terno', 'camisa', 'colete'):
            cm = g('cam', '#efece6'); s.pol(F([(-13, 33), (13, 33), (17, 60), (12, H), (-12, H), (-17, 60)]), cm, linha=0) if g('b') != 'camisa' else None
            if g('b') == 'camisa': s.pol([(x - 8, y + 36), (x + 8, y + 36), (x + 1, y + 66), (x - 1, y + 66)], pl, base=-.18); s.lin([(x, y + 64), (x, H)], 1.6, '#0f0f16', linha=0); [s.eli(x + 2.6, y + 72 + q * 12, 1.4, 1.4, '#5c6078', linha=0) for q in range(4)]; [s.lin(F(q), 1.1, '#2e2f3c', linha=0) for q in ([(26, 56), (22, 80)], [(-28, 58), (-22, 84)], [(-46, 64), (-43, 90)], [(46, 64), (43, 90)])]
            elif g('grav') : s.pol([(x - 4.4, y + 41), (x + 4.4, y + 41), (x + 3, y + 49), (x - 3, y + 49)], g('grav')); s.pol([(x - 3, y + 48), (x + 3, y + 48), (x + 6, H), (x - 6, H)], g('grav')); s.lin([(x - 1.4, y + 52), (x - 2.6, y + 88)], 1, cla(g('grav'), .2), linha=0)
            else: s.pol([(x - 9, y + 41), (x - 9, y + 50), (x, y + 46), (x + 9, y + 50), (x + 9, y + 41), (x, y + 45)], '#1c1a24'); s.eli(x, y + 45.6, 2.4, 2.4, '#2c2a36')
            for d in (-1, 1): s.pol([(x + d * (P - 1), y + 31), (x + d * (P + 6), y + 37), (x + d * 10, y + 52), (x + d * 1.4, y + 43)] if g('b') != 'camisa' else [(x + d * (P - 1), y + 30), (x + d * (P + 7), y + 37), (x + d * 14, y + 54), (x + d * 6, y + 44)], cm, base=.12 if d < 0 else -.05)
            if g('b') == 'terno':
                for d in (-1, 1): s.pol(F([(d * 17, 34), (d * 27, 39), (d * 31, 56), (d * 25, 59), (d * 28, 64), (d * 9, H), (d * 4, H), (d * 13, 70)]), g('lap'), base=.05 if d < 0 else -.08)
                s.lin(F([(36, 74), (47, 71)]), 3, cla(g('lap'), .1) if not g('anel') else '#e8e0d4', linha=0); [s.lin(F([(d * 45, 62), (d * 43, 84), (d * 46, H)]), 1.2, esc(c, .3), linha=0) for d in (-1, 1)]
            if g('b') == 'colete':
                for d in (-1, 1): s.pol(F([(d * 20, 37), (d * 40, 46), (d * 38, 70), (d * 37, H), (0, H), (0, 86)]), '#26242e', base=.05 if d < 0 else -.08)
                [s.eli(x, y + 92 + q * 11, 1.5, 1.5, '#c8a860', linha=0) for q in range(2)]; s.lin(F([(20, 84), (31, 82)]), 1.4, '#c8a860', linha=0)
    return s
def cabeca6(sp, v):
    s = novo(); g = sp.get; D = g('D'); x, y = CX, CY; dx = D * v; f = dx * 5.6; w = g('w'); q = g('qx'); pl = g('pele'); so = esc(pl, .28); T = lambda P: [(x + a, y + b) for a, b in P]; h = g('h'); hc = cla(h, .3) if h else None
    if g('cab') != 'bob':
        for d in (-1, 1):
            if d == D and v == 1: continue
            ex = x + d * (w + .6) + (dx * 5 if d != D else -dx * 2); s.pol([(ex - 3, y - 4), (ex + 3, y - 4.6), (ex + 3.8 * d, y + 2), (ex + 1.4 * d, y + 8.6), (ex - 2.4 * d, y + 8.6)], pl, suave=1); s.lin([(ex + d, y - 1), (ex + .6 * d, y + 4)], 1.1, so, linha=0)
    fi = 1.6 if g('fino') or g('fem') or g('frio') else 0
    s.pol(cab([(-w + .8, -12), (-w * .74, -26), (0, -31), (w * .74, -26), (w - .8, -12), (w, 2), (w - 2.4 - fi, 13), (q, 22.6), (q * .42, 27), (-q * .42, 27), (-q, 22.6), (-w + 2.4 + fi, 13), (-w, 2)], v, D), pl, suave=1); n = x + dx * 7.6
    if g('barba'):
        b = g('barba'); s.pol(cab([(-w + .6, -3), (-w + 4, 8), (-7.4, 11), (0, 9.6), (7.4, 11), (w - 4, 8), (w - .6, -3), (w - .4, 6), (w - 2.4, 15), (q, 24), (q * .42, 28.6), (-q * .42, 28.6), (-q, 24), (-w + 2.4, 15), (-w + .4, 6)], v, D), b, suave=0, linha=0); s.pol([(x + f - 6.4, y + 13), (x + f + 6.4, y + 13), (x + f + 5, y + 19.4), (x + f - 5, y + 19.4)], pl, linha=0, suave=1); [s.lin([(x + f * .8 + a, y + 21), (x + f * .7 + a * .9, y + 25)], .9, cla(b, .18), linha=0) for a in (-9, -4, 1, 6, 10)]
    if g('desa'): [s.lin([(x + f * .8 + a, y + 20), (x + f * .7 + a * 1.14 + (1.6 if i % 2 else -1), y + 28 + (i % 3) * 1.8)], [2.8, .9], g('barba') if i % 2 else cla(g('barba'), .16), linha=0) for i, a in enumerate((-13, -9.6, -6, -2, 2, 5.4, 9, 12.6))]; [s.lin([(x + f * .7 + d * (w - 3), y + 4 + q * 5), (x + f * .7 + d * (w + 1.6), y + 7 + q * 5)], [2.2, .8], g('barba'), linha=0) for d in (-1, 1) for q in (0, 1, 2)]
    if g('corado'): [s.eli(x + f + d * 10, y + 7.4, 4.2, 2.4, '#cc7c6a', linha=0, chapado=1) for d in (-1, 1)]; s.eli(x + dx * 7.6, y + 8, 2.8, 2.2, '#d0705e', linha=0, chapado=1)
    if g('cava'): s.pol([(x + f * .8 - 5, y + 20.6), (x + f * .8 + 5, y + 20.6), (x + f * .7 + 3, y + 28), (x + f * .7 - 3, y + 28)], g('cava'), suave=1, linha=0); s.lin([(x + f - 6.4, y + 11.4), (x + f, y + 10.4), (x + f + 6.4, y + 11.4)], 1.9, g('cava'), linha=0)
    if not g('fem'): s.lin([(n - D * 1.6, y - 1), (n - D * 3, y + 6)], 1, so, linha=0)
    z = 2.6 if g('fem') or g('fino') or g('frio') else 3.8 if g('orl') else 3.3; s.pol([(n - z, y + 8.6), (n, y + 5), (n + z, y + 8.6), (n, y + 10)], cla(pl, .12), linha=0, suave=1); s.px(n - z * .6, y + 9.2, esc(pl, .5)); s.px(n + z * .6, y + 9.2, esc(pl, .5))
    if not g('fem') and not g('barba'): [s.lin([(x + d * (w - 4.4) + f * .7, y + 8), (x + d * (w - 8) + f * .8, y + 13)], 1.1, esc(pl, .14), linha=0) for d in (-1, 1)]
    if g('mask'):
        k = g('mask'); s.pol(cab([(-w + .4, 2), (-w * .5, 4.6), (0, 3.4), (w * .5, 4.6), (w - .4, 2), (w - 1.6, 14), (q, 23.8), (q * .42, 28.4), (-q * .42, 28.4), (-q, 23.8), (-w + 1.6, 14)], v, D), k, suave=0); s.lin([(n, y + 4), (n + D * .6, y + 10)], 1.8, cla(k, .24), linha=0)
        for P_ in ([(-w + 3, 9), (-6, 13), (0, 14)], [(w - 3, 9), (6, 13), (0, 14)], [(-w + 5, 17), (0, 21), (w - 5, 17)]): s.lin([(x + f * .9 + a, y + b) for a, b in P_], 1.1, cla(k, .13), linha=0)
    if g('fem'): [s.pol([(x + f + d * 9.6 - 3.6, y + 7), (x + f + d * 9.6 + 3.6, y + 7), (x + f + d * 9 + 3, y + 10), (x + f + d * 9 - 3, y + 10)], '#e8a894', linha=0, chapado=1, suave=1) for d in (-1, 1)]
    if g('cic'): s.lin([(x + f + D * 9, y - 10.6), (x + f + D * 11, y - 4.8)], 1.1, cla(pl, .4), linha=0)
    c = g('cab'); e = x + f * .4
    if not c: s.eli(e - D * -5, y - 22, 5, 3.2, cla(pl, .34), linha=0, chapado=1); s.eli(e + D * 6, y - 23, 2, 1.4, '#ffffff', linha=0, chapado=1)
    if c == 'curto': s.pol(T([(-w - .6, 1), (-w - 2.4, -12), (-w + 1, -26), (-9, -35), (4, -37), (15, -32), (w + 1.6, -22), (w + 1.6, -8), (w + .4, 1), (w - 2.6, -8)]) + [(e + 12, y - 17), (e + 5, y - 19.4), (e, y - 17.6), (e - 7, y - 19.6), (e - 13, y - 16.4)] + T([(-w + 2.6, -7)]), h, suave=0); [s.lin([(e + a, y - 33 + abs(a) * .3), (e + a * 1.24, y - 21)], 1.2, hc if i % 2 else esc(h, .3), linha=0) for i, a in enumerate((-13, -8, -3, 2, 7, 12))]
    if c == 'solto':
        s.pol(T([(-w - .4, 1), (-w - 2.4, -11), (-w - 4, -21), (-w + .4, -28), (-13, -39), (-6, -36.6), (1, -42.4), (7, -37.4), (15, -38), (w, -29), (w + 4, -20.4), (w + 2.2, -9), (w + .2, 1), (w - 2.8, -8)]) + [(e + 13, y - 18), (e + 11, y - 9.6), (e + 6.6, y - 19), (e + 2, y - 9), (e - 1.6, y - 18), (e - 6.4, y - 7.6), (e - 9, y - 16), (e - 13.8, y - 9)] + T([(-w + 2.8, -7)]), h, suave=0)
        [s.lin(q, 1.2, hc if i % 2 else esc(h, .26), linha=0) for i, q in enumerate(([(e - 4, y - 36), (e - 9, y - 25), (e - 8, y - 14)], [(e + 1, y - 38), (e - 2, y - 26), (e - 5, y - 12)], [(e + 4, y - 35), (e + 5, y - 24), (e + 2, y - 13)], [(e + 10, y - 34), (e + 12, y - 24), (e + 10, y - 14)], [(e - 12, y - 33), (e - 16, y - 23), (e - 17, y - 10)], [(e + 14, y - 30), (e + 18, y - 21), (e + 18, y - 9)]))]
    if c == 'moica':
        ra = '#%02x%02x%02x' % mist(hexc(pl), hexc(h), .46)
        for d in (-1, 1): s.pol(T([(d * (w - .4), -2), (d * (w + .2), -15), (d * (w - 2.6), -25), (d * 11, -31.4), (d * 7, -30), (d * 10, -21), (d * 14, -17), (d * (w - 3), -8)]), ra, linha=0); [s.lin([(x + d * (w - 2.2 - q), y - 9 - q * 4), (x + d * (w - 5 - q), y - 13 - q * 4)], .9, esc(ra, .2), linha=0) for q in (0, 1, 2)]
        s.pol([(e - 11, y - 20), (e - 12.4, y - 30), (e - 11, y - 37), (e - 7.4, y - 35.6), (e - 5.4, y - 41.6), (e - 1.4, y - 37.4), (e + 2, y - 42.6), (e + 5, y - 37.2), (e + 9, y - 40), (e + 11.4, y - 34.4), (e + 12, y - 28), (e + 10.4, y - 20), (e + 7, y - 17.4), (e + 3.4, y - 22), (e - .6, y - 17), (e - 4.4, y - 22), (e - 8, y - 17.6)], h, suave=0); [s.lin([(e + a, y - 38 + abs(a) * .16), (e + a * .8 + D, y - 29), (e + a * .9, y - 22)], 1.2, hc if i % 2 else esc(h, .3), linha=0) for i, a in enumerate((-9, -5, -1, 3, 7))]
    if c == 'alto': s.pol(T([(-w + .2, -4), (-w - .4, -16), (-w + 3, -29), (-10, -37), (2, -39.6), (13, -36), (w - 1, -27), (w + .2, -15), (w - .4, -4), (w - 3, -13)]) + [(e + 11, y - 18.6), (e, y - 20.4), (e - 11, y - 18.6)] + T([(-w + 3, -13)]), h, suave=0); [s.lin([(e + a, y - 36 + abs(a) * .34), (e + a * 1.1 + 1, y - 25)], 1.1, hc, linha=0) for a in (-10, -5, 0, 5, 10)]; [s.lin([(x + d * (w - .8), y - 12), (x + d * (w - .6), y - 5)], 1.4, esc(pl, .4), linha=0) for d in (-1, 1)]
    if c == 'tras': s.pol(T([(-w - .4, 2), (-w - 2, -12), (-w + 1, -27), (-10, -36), (2, -38), (13, -34), (w + 1, -24), (w + 1.6, -10), (w + .2, 2), (w - 2.6, -9)]) + [(e + 13, y - 20), (e + 4, y - 25.6), (e - 8, y - 23.4), (e - 14, y - 17)] + T([(-w + 2.6, -8)]), h, suave=0); [s.lin([(e + a, y - 24 - (3 - abs(a) * .2)), (e + a * 1.05 - D * 3, y - 34 + abs(a) * .3)], 1.2, hc if i % 2 else esc(h, .24), linha=0) for i, a in enumerate((-13, -9, -4, 1, 6, 11))]
    if c == 'rabo':
        s.pol(T([(-w - .2, 0), (-w - 1.6, -13), (-w + 2, -27), (-9, -35), (2, -36.6), (12, -33), (w - .6, -25), (w + 1, -12), (w + .2, 0), (w - 2, -10)]) + [(e + 10, y - 21.6), (e + 1, y - 25), (e - 10, y - 21.6)] + T([(-w + 2, -10)]), h, suave=0); [s.lin([(e + a, y - 24), (e + a * .7 - dx * 3, y - 34)], 1.1, hc, linha=0) for a in (-11, -6, 0, 6, 11)]
        for d in (-1, 1): a = e + d * 12; s.lin([(e + d * 5, y - 25), (a + d * 2, y - 17), (a + d * 4.6 - f * .1, y - 4), (a + d * 3.6, y + 8)], [2.6, 1.1], h)
    if c == 'crespo':
        s.pol(T([(-w, 0), (-w - 1.8, -13), (-w + 1, -27), (-9, -36), (3, -38), (13, -34), (w, -26), (w + 1.8, -12), (w, 0), (w - 2, -10)]) + [(e + 11, y - 19), (e, y - 21.6), (e - 11, y - 19)] + T([(-w + 2, -10)]), h, suave=0); R = np.random.RandomState(7)
        for i in range(34): a = R.uniform(math.pi * 1.02, math.pi * 1.98); r = R.uniform(.8, 1.05); s.eli(e + math.cos(a) * (w + .6) * r, y - 8 + math.sin(a) * 28 * r, R.uniform(2.4, 3.6), R.uniform(2.2, 3.2), cla(h, .1) if i % 3 == 0 else h, linha=1 if i % 2 else 0)
        for d, a, b in ((-1, 13, -8), (1, 14, -10), (-1, 15.6, -1), (1, 16, -3)): s.eli(e + d * (a + 1.6), y + b, 2.2, 2.6, h)
    if c == 'bob':
        s.pol(T([(-w - 3, 18), (-w - 5, 2), (-w - 4, -16), (-14, -33), (0, -39), (14, -33), (w + 4, -16), (w + 5, 2), (w + 3, 18), (w - 3, 20), (w - 1, 4), (w - 2.6, -7)]) + [(e + 12, y - 13), (e + 5, y - 20), (e - 3, y - 14.4), (e - 12, y - 7)] + T([(-w + 2.4, -6), (-w + 1, 4), (-w + 3, 20)]), h, suave=0); [s.lin(P, 1.2, hc, linha=0) for P in ([(e - 3, y - 35), (e - 12, y - 28), (e - 17, y - 14)], [(e + 4, y - 35), (e + 13, y - 27), (e + 18, y - 12)], [(x - w - 2, y - 4), (x - w - 1, y + 14)], [(x + w + 2, y - 4), (x + w + 1, y + 14)])]
        [s.eli(x + d * (w + .4) - (dx * 2 if d == D else 0), y + 14.6, 1.6, 1.6, '#e8c060', linha=0) for d in (-1, 1) if not (d == D and v == 1)]
    if c == 'franja':
        s.pol(T([(-w - 1, 3), (-w - 3.4, -11), (-w, -27), (-9, -37), (4, -39), (15, -34), (w + 3, -22), (w + 2.8, -8), (w + .8, 4), (w - 2.4, -5)]) + [(e + 12.4, y - 8), (e + 10, y - 13), (e + 6, y - 5.4), (e + 2, y - 12.6), (e - 3, y - 4.4), (e - 7, y - 11), (e - 12.6, y - 3)] + T([(-w + 2.6, -5)]), h, suave=0); [s.lin(P, 1.2, hc, linha=0) for P in ([(e - 4, y - 34), (e - 10, y - 22), (e - 11, y - 11)], [(e + 1, y - 36), (e - 2, y - 24), (e - 2.4, y - 12)], [(e + 7, y - 34), (e + 9, y - 22), (e + 7, y - 13)])]
    return s
def tras6(sp, v):
    s = novo(); g = sp.get; D = g('D'); x, y = CX, CY; dx = D * v; h = g('h'); c = g('cab')
    if c == 'rabo': s.pol([(x - dx * 15 - 4, y - 32), (x - dx * 20 - 9, y - 26), (x - dx * 25 - 7, y), (x - dx * 24 - 5, y + 40), (x - dx * 21 + 2, y + 62), (x - dx * 18 + 5, y + 36), (x - dx * 13 + 7, y)], h, suave=1); s.lin([(x - dx * 20, y - 18), (x - dx * 23, y + 40)], 1.3, cla(h, .3), linha=0); s.eli(x - dx * 14, y - 31, 5, 4, '#2c5cb0')
    if c == 'crespo':
        R = np.random.RandomState(3); X = x - dx * 13; s.eli(X, y - 40, 15, 13, h)
        for i in range(26): a = R.uniform(0, 6.28); r = R.uniform(.5, 1.05); s.eli(X + math.cos(a) * 14 * r, y - 40 + math.sin(a) * 12 * r, R.uniform(2.6, 4), R.uniform(2.4, 3.6), cla(h, .12) if i % 3 == 0 else h, linha=i % 2)
        s.lin([(X - 8, y - 29), (X + 8, y - 29)], 3, '#2f9450')
    if c == 'bob': s.pol([(x - 20, y - 14), (x - 22, y + 20), (x - 12, y + 27), (x + 12, y + 27), (x + 22, y + 20), (x + 20, y - 14)], esc(h, .3))
    return s
def olhos6(sp, v, m):
    s = novo(); g = sp.get; D = g('D'); f = D * v * 5.6
    if g('oculos'):
        X = CX + f; k = '#14141c'
        for d in (-1, 1): a = X + d * (8.6 - (.8 if d == D else 0) * v); s.pol([(a - 8, CY - 5.4), (a + 8, CY - 5.4), (a + 7, CY + 3.4), (a + 3, CY + 6), (a - 3, CY + 6), (a - 7, CY + 3.4)], k, linha=0, chapado=1); s.lin([(a - 8, CY - 5), (a + 8, CY - 5)], 1.3, '#3c4052', linha=0); s.lin([(a - 5, CY + 2), (a - .6, CY - 3)], 1.6 if m != 'firme' else 2.4, '#5c6480' if m != 'firme' else '#c8d4f0', linha=0); s.lin([(a - 1.6, CY + 3), (a + 1.6, CY - .6)], .9, '#444a60', linha=0)
        s.lin([(X - 1.6, CY - 4), (X + 1.6, CY - 4)], 1.6, '#3c4052', linha=0); [s.lin([(X + d * 16 - (d == D) * dq(D, v), CY - 4.4), (CX + d * 17.6, CY - 3.6)], 1.3, '#3c4052', linha=0) for d in (-1, 1)]; return s
    [olho(s, CX + f + d * ((8.4 if g('w') < 19.5 else 9) - (.8 if d == D else 0) * v), CY, m, g('olho'), D, *((1, d) if g('fem') else ())) for d in (-1, 1)]
    if g('arr') and m in ('frente', 'lado'):  # olhos arregalados
        for d in (-1, 1): X_, o_ = CX + f + d * (8.4 - (.8 if d == D else 0) * v), CY - 1; s.px(X_, o_, '#120c12'); [olho(s, X_, CY + 1, m, g('olho'), D), olho(s, X_, CY, m, g('olho'), D)]
    if g('olheira'): [s.lin([(CX + f + d * 8.6 - 4.6, CY + 6.2), (CX + f + d * 8.6, CY + 7.6), (CX + f + d * 8.6 + 4.6, CY + 6.2)], 1.3, esc(g('pele'), .3), linha=0) for d in (-1, 1)]
    if g('fino') or (g('imp')): [s.lin([(CX + f + d * 13, CY - 1.6), (CX + f + d * 14.4, CY - 2.8)], 1, '#1c1218', linha=0) for d in (-1, 1)]
    return s
dq = lambda D, v: 0
def sobr6(sp, v, m):
    s = novo(); g = sp.get; D = g('D'); f = D * v * 5.6; e = g('gsob', 2.4)
    for d in (-1, 1): a = CX + f + d * 3.4; b = CX + f + d * (14 - (1.4 if d == D else 0) * v); y = CY - 7.6 - (1 if g('oculos') or g('fem') else 0); i, j = {'calma': (0, -.6), 'ergue': (-2, -2.4), 'franze': (2, -1.8)}[m if not (g('ir') and m == 'ergue' and d == -D) else 'franze']; s.lin([(a, y + i), ((a + b) / 2, y + (i + j) / 2 - 1), (b, y + j + .8)], [e, e * .6], g('sob'), linha=0)
    return s
def boca6(sp, v, m):
    s = novo(); g = sp.get; D = g('D'); x = CX + D * v * 6.2; y = CY + 15.8; pl = g('pele'); r = esc(pl, .36) if not g('fem') else '#b03c48'
    if g('mask'):  # com a máscara só o pano mexe
        a = dict(fecha=0, pouco=.6, abre=2, larga=1.4, redonda=1.6)[m]; k = g('mask'); s.lin([(x - 6, y - .4 - a * .3), (x, y + .6 - a * .3), (x + 6, y - .4 - a * .3)], 1.1, cla(k, .22), linha=0); (s.lin([(x - 5, y + 3 + a), (x, y + 4 + a), (x + 5, y + 3 + a)], 1.3, esc(k, .5), linha=0) if a else None); return s
    l2 = '#' + ''.join('%02x' % q for q in mist(hexc(pl), (170, 70, 70), .42))
    if m == 'fecha' and g('dente'): s.eli(x, y + .8, 6.6, 3, l2, linha=0, chapado=1); s.eli(x, y + .8, 6, 2.4, '#f2ece6', linha=0, chapado=1); s.lin([(x - 5.4, y + .9), (x + 5.4, y + .9)], .8, '#8c7470', linha=0); [s.lin([(x + q, y - .8), (x + q, y + 2.4)], .7, '#b8a49c', linha=0) for q in (-3, 0, 3)]; return s
    if m == 'fecha':
        if g('meia'): s.lin([(x - 5, y + .8), (x, y + .6), (x + 4, y - .8), (x + 6.6, y - 3)] if D > 0 else [(x - 6.6, y - 3), (x - 4, y - .8), (x, y + .6), (x + 5, y + .8)], 1.4, r, linha=0); s.lin([(x - 2.6, y + 3), (x + 2.6, y + 2.8)], 1.4, l2, linha=0); return s
        if g('sor'): s.lin([(x - 6.4, y - 1.8), (x - 3, y + .4), (x + 3, y + .4), (x + 6.4, y - 1.8)], 1.4, r, linha=0); s.lin([(x - 2.6, y + 3), (x + 2.6, y + 3)], 1.4, l2, linha=0); return s
        s.lin([(x - 5.2, y + .3), (x - 1.4, y - .2), (x + 1.4, y - .2), (x + 5.2, y + .3)], 1.3, r, linha=0); s.lin([(x - 2.8, y + 2.6), (x + 2.8, y + 2.6)], 1.5, l2, linha=0); return s
    w, a = {'pouco': (4.8, 1.4), 'abre': (5.2, 3.4), 'larga': (6.8, 2.7), 'redonda': (3.4, 2.9)}[m]; s.eli(x, y + a * .5, w + .6, a + .8, l2, linha=0, chapado=1); s.eli(x, y + a * .5, w, a, '#4c1820', linha=0, chapado=1); s.lin([(x - w * .6, y - a * .25), (x + w * .6, y - a * .25)], 1.6, '#f6f0ea', linha=0) if m != 'redonda' else None; return s
def luva6():  # luva de boxe grande, de lado
    s = Des(170, 130); s.lim = 120; c = '#c8303a'; s.pol([(6, 40), (52, 30), (56, 96), (8, 90)], '#ece6de'); [s.lin([(14 + q * 11, 40 - q * 2), (15 + q * 11, 90 + q)], 1.6, '#a8a0a0', linha=0) for q in range(4)]; s.pol([(46, 26), (74, 14), (118, 12), (148, 28), (158, 56), (150, 88), (120, 108), (78, 110), (48, 98)], c, suave=1); s.pol([(58, 84), (92, 78), (120, 92), (116, 114), (84, 124), (58, 112)], '#b0262f', suave=1); s.lin([(76, 30), (110, 24), (136, 38)], 5, '#e8626a', linha=0); s.lin([(86, 34), (108, 30)], 3, '#ffc8c4', linha=0); s.lin([(150, 50), (146, 78)], 2, '#8c1c26', linha=0); s.pol([(64, 50), (104, 46), (106, 62), (66, 66)], '#f0ece4', linha=0); s.lin([(72, 57), (98, 54.4)], 3, '#1c1b22', linha=0); return Image.fromarray(s.fim(cor='#120c12'))
def oculos6():
    s = Des(220, 90); s.lim = 120
    for x in (62, 158): s.pol([(x - 42, 20), (x + 42, 20), (x + 38, 52), (x + 18, 68), (x - 18, 68), (x - 38, 52)], '#14141c', suave=0); s.lin([(x - 42, 21), (x + 42, 21)], 5, '#3c4052'); s.pol([(x - 26, 58), (x - 6, 27), (x + 4, 27), (x - 16, 62)], '#3c4460', linha=0, chapado=1); s.pol([(x + 2, 60), (x + 18, 32), (x + 21, 32), (x + 5, 61)], '#2c3246', linha=0, chapado=1)
    s.lin([(100, 28), (110, 24), (120, 28)], 5, '#3c4052'); [s.lin([(a, 22), (b, 26)], 5, '#2c3040') for a, b in ((22, 6), (198, 214))]; return Image.fromarray(s.fim(cor='#08080e'))
def mascara6():
    s = Des(180, 110); s.lim = 120; s.pol([(20, 40), (56, 24), (96, 28), (138, 20), (164, 38), (158, 74), (128, 92), (84, 86), (44, 96), (16, 72)], '#1c1b24', suave=1); [s.lin(P, 2, '#34343f', linha=0) for P in ([(34, 46), (70, 40), (104, 46)], [(40, 78), (84, 70), (134, 78)], [(110, 34), (146, 44)], [(56, 58), (92, 56), (142, 60)])]; s.lin([(20, 50), (4, 62), (12, 88)], 3, '#2c2c36'); s.lin([(160, 50), (176, 66), (170, 90)], 3, '#2c2c36'); return Image.fromarray(s.fim(cor='#08080e'))
def sapato6():
    s = Des(240, 170); s.lim = 120; c = '#262833'; s.pol([(70, -6), (136, -6), (132, 96), (124, 112), (84, 112), (76, 96)], c); s.lin([(104, -4), (105, 104)], 1.6, '#4c5064', linha=0); s.lin([(82, 60), (88, 100)], 1.4, '#181a22', linha=0); s.pol([(84, 106), (122, 106), (124, 118), (84, 118)], '#14141a')
    s.pol([(80, 112), (126, 112), (150, 124), (182, 130), (204, 141), (206, 150), (78, 150), (75, 132)], '#1a1a22', suave=0); s.pol([(150, 125), (180, 131), (200, 140), (201, 147), (160, 146), (146, 134)], '#2c2e3a', suave=1, linha=0); s.lin([(152, 128), (178, 134), (192, 140)], 2.2, '#8c94b0', linha=0); s.lin([(158, 132), (174, 136)], 1.4, '#d8e0f4', linha=0); [s.lin([(128 + q * 7, 120 + q * 2.6), (134 + q * 7, 115 + q * 3)], 1.6, '#4c5064', linha=0) for q in range(3)]; s.pol([(76, 149), (207, 149), (207, 155), (112, 156), (110, 162), (76, 162)], '#0c0c12'); return Image.fromarray(s.fim(cor='#08080e'))
def punho6():  # ajeitando o punho: antebraço de terno e a outra mão
    s = Des(300, 170); s.lim = 120; P = '#ecd2c0'; s.pol([(-6, 60), (150, 74), (152, 122), (-6, 128)], '#2a2c38'); s.lin([(0, 84), (140, 92)], 1.6, '#454a5e', linha=0); [s.eli(120 + q * 11, 112, 3, 3, '#5c6078') for q in range(3)]; s.pol([(150, 78), (166, 80), (167, 118), (151, 119)], '#17171f'); s.pol([(165, 82), (196, 78), (222, 84), (240, 98), (236, 112), (206, 120), (168, 116)], P, suave=1); [s.lin([(204, 88 + q * 8), (244 - q * 5, 92 + q * 8)], [9, 7], P) for q in range(4)]; s.lin([(188, 84), (206, 70), (218, 66)], [10, 7], P); return Image.fromarray(s.fim(cor='#08080e'))
def mao6():  # a outra mão, que puxa o punho
    s = Des(170, 150); s.lim = 120; P = '#ecd2c0'; s.pol([(60, 158), (84, 84), (128, 92), (124, 158)], '#2a2c38'); s.pol([(80, 88), (86, 74), (128, 82), (128, 96)], '#17171f'); s.pol([(84, 78), (78, 50), (92, 32), (122, 34), (132, 56), (126, 86)], P, suave=1); [s.lin([(92 + q * 9, 44), (74 + q * 8, 26 + abs(q - 1) * 3), (60 + q * 8, 34 + q * 2)], [10, 7.6], P) for q in range(4)]; s.lin([(84, 66), (64, 62), (52, 50)], [11, 8], P); return Image.fromarray(s.fim(cor='#08080e'))
def grava(BU=BU, nome='bustos6'):
    ORB = list(BU); K = '#120e18'; r = lambda s: s.fim(cor=K); R = lambda s: s.fim(contorno=0)[FY:FY + FH, FX:FX + FW]; G = []; F = []
    for e in ORB: sp = BU[e]; G += [r(corpo6(sp))] + [r(cabeca6(sp, v)) for v in VI] + [r(novo())] + [r(tras6(sp, v)) for v in VI]; F += [R(olhos6(sp, v, m)) for v in VI for m in OLHOS] + [R(sobr6(sp, v, m)) for v in VI for m in SOBR] + [R(boca6(sp, v, m)) for v in VI for m in BOCA]
    folha(G, 8, f'../img/{nome}.png', W, H); folha(F, 13, f'../img/{nome}r.png', FW, FH)
    if nome != 'bustos6': return G, F
    [f().save(f'../img/{n}.png', optimize=True) for n, f in (('luva6', luva6), ('oculos6', oculos6), ('mascara6', mascara6), ('sapato6', sapato6), ('punho6', punho6), ('mao6', mao6))]; return G, F
if __name__ == '__main__':
    G, F = grava(); Z = Image.new('RGBA', (190 * 5, 170 * 4), (110, 100, 108, 255))
    for i, e in enumerate(ORB):
        v = [1, 1, 1, 1, 1, 1, 1, 0, 1][i]
        for j, (v, ol, so, bo) in enumerate(((1, 1, 0, 0), (2, 4, 2, 3))):
            X, Y = (i % 5) * 190, (i // 5 * 2 + j) * 170; b = i * 8; fb = i * 39; [Z.alpha_composite(Image.fromarray(q), (X, Y)) for q in (G[b + 5 + v], G[b], G[b + 1 + v])]; [Z.alpha_composite(Image.fromarray(F[k]), (X + FX, Y + FY)) for k in (fb + v * 5 + ol, fb + 15 + v * 3 + so, fb + 24 + v * 5 + bo)]
    Z = Z.resize((Z.width * 2, Z.height * 2), 0); [Z.alpha_composite(Image.open(f'../img/{n}.png').convert('RGBA'), (1520 + (k % 2) * 190, 700 + k // 2 * 190)) for k, n in enumerate(('luva6', 'oculos6', 'mascara6', 'sapato6', 'punho6', 'mao6'))]; Z.convert('RGB').save(O + 't12/bu.png')
