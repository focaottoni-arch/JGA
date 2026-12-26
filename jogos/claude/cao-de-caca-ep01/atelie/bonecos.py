# Bonecos vistos de cima (3/4), em três lados: b baixo, c cima, l lado. A esquerda é o lado espelhado.
from pixel import *
W, H = 84, 80; CX, PE = 42, 70
PO = ['id', 'w0', 'w1', 'w2', 'w3', 'p1', 'p2', 'k1', 'ro', 'ro2', 'bl', 'hu', 'ca', 'wi', 'sw', 'fa', 'av', 'si', 'jo', 'gl', 'r0', 'r1', 'r2', 'r3', 'bo', 'ce', 'ou']
esc = lambda c, k: '#%02x%02x%02x' % tuple(int(v) for v in mist(hexc(c), (16, 10, 28), k)); cla = lambda c, k: '#%02x%02x%02x' % tuple(int(v) for v in mist(hexc(c), (255, 246, 230), k))
def arma(s, t, x, y, a, z=1):
    ux, uy = math.sin(math.radians(a)), -math.cos(math.radians(a))
    if t == 'panela': s.lin([(x, y), (x + ux * 6 * z, y + uy * 6 * z)], 2, '#3c2c28'); s.eli(x + ux * 11 * z, y + uy * 11 * z, 5.6 * z, 5 * z, '#5c6070'); s.eli(x + ux * 11 * z, y + uy * 11 * z, 3.6 * z, 3.2 * z, '#363842', linha=0)
    if t == 'rolo': s.lin([(x - ux * 2, y - uy * 2), (x + ux * 15, y + uy * 15)], 2, '#7c5438'); s.lin([(x + ux * 2, y + uy * 2), (x + ux * 12, y + uy * 12)], 4, '#c4986c')
    if t == 'bastao': s.lin([(x - ux * 3, y - uy * 3), (x + ux * 15, y + uy * 15)], 2.4, '#26262e')
PO3 = PO + ['t1', 't2', 'ga', 'gb', 'gc', 'up', 'mp', 'ch', 'md', 'me']  # EP 03: duas pistolas, guarda de luta, gancho, subida, mão erguida, provocação, medo
def pistola(s, x, y, a, z=1):
    ux, uy = math.sin(math.radians(a)), -math.cos(math.radians(a)); s.lin([(x, y), (x + ux * 7 * z, y + uy * 7 * z)], 2.6, '#d8a838'); s.lin([(x + ux * 2, y + uy * 2), (x + ux * 6, y + uy * 6)], .9, '#fff0b0', linha=0)
def boneco(sp, L, p):
    s = Des(W, H); s.lim = 100; g = sp.get; pl = g('pele', '#f0d0b8'); c = sp['c']; pn = g('pn', c); h = sp['h']; z = g('z', 1.); alt = g('alt', 0); lado = L == 'l'; b = p in ('w1', 'w3'); co = int(p[1]) if p in ('r0', 'r1', 'r2', 'r3') else -1; y0 = PE - (1 if b else 0); ar_ = 3 if co in (0, 2) else 0  # ar_ = altura do salto na corrida
    baixo = {'ro': 15, 'ro2': 16, 'jo': 8, 'si': 6, 'ga': 1.6, 'gb': 3, 'gc': 2, 'md': 2, 'me': 2.6}.get(p, 0); inc = {'hu': -3.5, 'p1': 2.5, 'p2': 3, 'k1': -3, 'sw': 3, 'wi': -1.5, 'ro': 4, 'ro2': 7, 'av': 1, 't1': 1.5, 'ga': 1.6, 'gb': 2.6, 'gc': 4, 'up': 1, 'mp': -.5, 'ch': 1, 'md': -4, 'me': -3}.get(p, 0) if lado else 0
    if co >= 0 and lado: inc = 5
    hip = y0 - ar_ + (1 if co in (1, 3) else 0) - 14 - alt * .5 + baixo * .72; omb = hip - 12 - alt * .5 + baixo * .12; cab = omb - 7.6 + (1 if p == 'hu' else 0); lx = 5.2 * z; X = CX + inc * .4; XO = CX + inc; XH = CX + inc * 1.5
    if not lado and p in ('p1', 'p2', 'k1', 'sw'): d = 1.6 if L == 'b' else -1.6; omb += d; cab += d
    if co >= 0 and not lado: omb += .8; cab += 1.8 if L == 'b' else .4
    if p == 'ce': cab += 1.2
    # pernas
    q = {'w0': (6, -6), 'w1': (2, -1), 'w2': (-6, 6), 'w3': (-1, 2), 'p1': (6, -6), 'p2': (7, -7), 'sw': (7, -7), 'wi': (4, -5), 'hu': (3, -5), 't1': (4, -4), 't2': (4, -4), 'ga': (5, -5), 'gb': (5, -5), 'gc': (7, -6), 'up': (3, -4), 'ch': (3, -3), 'md': (6, -7), 'me': (5, -7)}.get(p, (0, 0)); sap = g('sap', '#1c1a22')
    def perna(k, w=4.8 * z):
        fr_ = co >= 0 and (k == 0) == (co < 2)
        if co >= 0 and lado:
            if co in (0, 2): j, f = ((X + 7, hip + 5), (X + 12, y0 - 4)) if fr_ else ((X - 4, hip + 7), (X - 12.5, y0 - 9))
            else: j, f = ((X + 2.5, hip + 7), (X - 2, y0 - 1.6)) if fr_ else ((X + 5.5, hip + 5), (X - 1.5, y0 - 7))
            s.lin([(X, hip), j, f], [w, w * .85], pn); u = 1 if fr_ else -.2; s.lin([(f[0] - .6, f[1] + 1.2 + (0 if fr_ else -1.6)), (f[0] + 2.8, f[1] + (.6 if fr_ else 2.4))], 3.2, sap); return
        if co >= 0:
            m = 1 if k == 0 else -1; x = X + m * 2.8 * z; up = (0 if co in (1, 3) else 2) if fr_ else (8 if co in (0, 2) else 5)
            if fr_ or L == 'b': s.lin([(x, hip), (x + m * .4, y0 - 2 - up)], [w, w * .85], pn); s.lin([(x - .8, y0 - .4 - up), (x + 1, y0 - .4 - up)], 3.4, sap)
            else: s.lin([(x, hip), (x, y0 - 3 - up)], [w, w * .9], pn); s.eli(x, y0 - 2 - up, 2.5, 2.9, sap)
            return
        if lado:
            f = q[k]; x = X + (1.4 if k == 0 else -1.4) + f; yy = y0 - (abs(f) > 5) * .6 - ((p == 'w1' and k == 1) or (p == 'w3' and k == 0)) * 3
            if p == 'k1' and k == 0: s.lin([(X + 1, hip), (X + 9, hip - 1), (X + 17, hip - 3)], [w, w * .85], pn); s.lin([(X + 17, hip - 5), (X + 18.4, hip - 1)], 3.6, sap); return
            if p == 'si': s.lin([(X, hip), (X + 8, hip + 1), (X + 8.4, y0 - 1)], [w, w * .85], pn); s.lin([(X + 8, y0), (X + 11, y0)], 3, sap); return
            if p == 'jo' or p[:2] == 'ro': s.lin([(X, hip), (X + 6 - k * 8, y0 - 3), (X - 2 - k * 5, y0 - 1)], [w, w * .8], pn); s.lin([(X - 3 - k * 5, y0), (X - 1 - k * 5, y0)], 3, sap); return
            s.lin([(X + (1 if k == 0 else -1), hip), (X + f * .5 + 1, (hip + yy) / 2), (x, yy - 2)], [w, w * .85], pn); s.lin([(x - .6, yy - .6), (x + 2.6, yy - .4)], 3.2, sap)
        else:
            m = 1 if k == 0 else -1; x = X + m * 3 * z; ab = {'p1': 1.6, 'p2': 1.6, 'sw': 2, 'wi': 1.4, 'bl': 1, 'k1': .6, 'ga': 2, 'gb': 2, 'gc': 2, 'md': 1.8, 'me': 1.8, 't1': 1.4, 't2': 1.4}.get(p, 0) * m; up = {('w0', 0): 4, ('w1', 0): 1.6, ('w2', 1): 4, ('w3', 1): 1.6}.get((p, k), 0); fr = -up if L == 'b' else -up
            if p == 'k1' and k == 0:
                if L == 'b': s.lin([(x, hip), (x + 1, y0 + 1)], [w, w * 1.15], pn); s.eli(x + 1, y0 + 4, 3.4, 3.2, sap); return
                s.lin([(x, hip), (x + 3, hip - 8), (x + 3, hip - 18)], [w, w * .7], pn); s.eli(x + 3, hip - 20, 2.4, 2.6, sap); return
            if p == 'si' and L == 'b': s.lin([(x, hip), (x, hip + 4), (x, y0 - 2)], [w, w * .9], pn); s.lin([(x - 1, y0), (x + 1, y0)], 3.2, sap); return
            s.lin([(x, hip), (x + ab, y0 - 2 + fr)], [w, w * .85], pn); s.lin([(x + ab - 1, y0 - .4 + fr), (x + ab + 1, y0 - .4 + fr)], 3.4, sap)
    # braços: mão alvo por pose. k=0 direita da tela / frente no lado
    w = 3.9 * z; mao = g('luva', pl); feito = []
    def braco(k):
        m = 1 if k == 0 else -1; ox, oy = (XO + (0 if lado else m * 6.6 * z), omb + 2); hx, hy, a = None, None, None; ar = g('arma') if k == 0 else None
        if lado:
            sw = q[k]; hx, hy = XO - sw * .9 + (1 if k == 0 else 0), omb + 12.6; a = 150
            if p in ('p1', 'wi') and k == 0: hx, hy = (XO + 16, omb + 2.6) if p == 'p1' else (XO - 5, omb - 9); a = 80 if p == 'p1' else -50
            if p == 'p2' and k == 1: hx, hy = XO + 16.6, omb + 1.6
            if p in ('p1', 'p2') and (p == 'p1') == (k == 1): hx, hy = XO + 5, omb + 2
            if p == 'sw' and k == 0: hx, hy, a = XO + 13, omb + 5, 98
            if p == 'k1': hx, hy = XO + 4 - k * 9, omb + 4
            if p == 'bl': hx, hy = XO + 7 + k * 1.5, omb - 3 + k * 4
            if p == 'fa' and k == 0: hx, hy, a = XO + 9, omb + 6, 40
            if p == 'av' and k == 0: hx, hy, a = XO + 14, omb + 1.6, 70
            if p == 'gl' and k == 0: hx, hy = XO + 6.4, omb - 6
            if p == 'hu': hx, hy = XO + 6 - k * 12, omb + 6
            if p == 'si': hx, hy = XO + 9, omb + 9
            if p in ('t1', 't2'): hx, hy, a = XO + 13 - k * 2 - (p == 't2') * 3, omb + 2.4 + k * 1.6 - (p == 't2') * 2, 90 - (p == 't2') * 16
            if p in ('ga', 'gb'): hx, hy = XO + 9.4 - k * 3, omb - 1.4 + k * 1.4 + (p == 'gb') * 1.4
            if p == 'gc': hx, hy = (XO + 14.6, omb - 3) if k == 0 else (XO + 5, omb)
            if p == 'up': hx, hy = (XO + 9, omb - 13) if k == 0 else (XO + 4, omb + 4)
            if p == 'mp' and k == 0: hx, hy = XO + 6, omb - 14
            if p == 'ch' and k == 0: hx, hy = XO + 13, omb + 1
            if p in ('md', 'me'): hx, hy = XO + 10 - k * 1.6, omb - (2 if p == 'md' else 4) + k * 3
            if p in ('jo', 'ro', 'ro2'): hx, hy = XO + 7, omb + 11 - (p != 'jo') * 2
        else:
            v = 1 if L == 'b' else -1; hx, hy = ox + m * 1.8, omb + 13 - {'w0': m * 2, 'w2': -m * 2}.get(p, 0); a = 180 - m * 12
            if (p == 'p1' and k == 0) or (p == 'p2' and k == 1): hx, hy = (X + m * 2, omb + 17) if v > 0 else (X + m * 5, omb - 13)
            elif p in ('p1', 'p2'): hx, hy = X + m * 5, omb + 6
            if p == 'wi' and k == 0: hx, hy, a = ox + 3, omb - 11, 20
            if p == 'sw' and k == 0: hx, hy, a = (X + 2, omb + 14, 186) if v > 0 else (X + 5, omb - 10, 4)
            if p == 'bl': hx, hy = X - m * 1.6, omb - 1 + k * 3
            if p == 'fa' and k == 0: hx, hy, a = ox + 5, omb + 6, 40
            if p in ('t1', 't2'): hx, hy, a = (X + m * 5, omb + 11 - (p == 't2') * 3, 180) if v > 0 else (X + m * 6, omb - 6 + (p == 't2') * 3, 0)
            if p in ('ga', 'gb'): hx, hy = X + m * 4.4, omb + .4 + (p == 'gb') * 1.4
            if p == 'gc': hx, hy = (X - 3, omb + 10 * v if v > 0 else omb - 8) if k == 0 else (X - 5, omb + 1)
            if p == 'up': hx, hy = (X + 3, omb - 12) if k == 0 else (X - 4, omb + 4)
            if p == 'mp' and k == 0: hx, hy = ox + 4, omb - 15
            if p == 'ch' and k == 0: hx, hy = ox + 6, omb + 9
            if p in ('md', 'me'): hx, hy = X + m * 7, omb - (0 if p == 'md' else 3)
            if p == 'av': hx, hy, a = ox + m * 5, omb + 3, 60 * m
            if p == 'gl' and k == 0: hx, hy = X + 5, omb - 7
            if p == 'hu': hx, hy = ox + m * 5, omb + 6
            if p in ('jo', 'ro', 'ro2', 'si'): hx, hy = X + m * 4, omb + 11
        if p in ('bo', 'ce') and k == 0: hx, hy = (XO + (3 if p == 'bo' else 8), omb + (5 if p == 'bo' else 4)) if lado else (X + (1 if p == 'bo' else 2.4), omb + (5.4 if p == 'bo' else 4.6) * (1 if L == 'b' else 1))
        if p == 'ou' and k == 0: hx, hy = (XO + 3.6, omb - 6) if lado else (X + 8, omb - 6)
        cot = None
        if co >= 0:
            fr_ = (k == 0) != (co < 2)  # braço contrário à perna da frente
            if lado: cot, hx, hy = ((XO + 3, omb + 8), XO + 9.5, omb + 3) if fr_ else ((XO - 7, omb + 5), XO - 5.4, omb + 11); a = 60 if fr_ else 200
            else: cot, hx, hy = ((ox + m * 3, omb + 7), X + m * 4.6, omb + 4.4) if fr_ else ((ox + m * 3.4, omb + 5.6), ox + m * 2.6, omb + 11); a = 30 * m if fr_ else 180 - m * 20
        mx_, my = cot or ((ox + hx) / 2 + (0 if lado else m * 1.6), (oy + hy) / 2 + (1 if lado else .5)); mgc = pl if g('nu') else c
        s.lin([(ox, oy), (mx_, my), (hx, hy)], [w, w * .86], mgc); s.eli(hx, hy, 2.1 * z, 2.1 * z, mao)
        if p == 'ou' and k == 0: s.lin([(hx - .6, hy - 4), (hx - .2, hy + 1.6)], 2.2, '#7c8cac')
        if p == 'ce' and k == 0 and L != 'c': (s.pol([(hx + .4, hy - 6), (hx + 2.4, hy - 6.4), (hx + 1.4, hy + 1), (hx - .6, hy + 1)], '#7c8cac') if lado else s.pol([(hx - 3.4, hy - 5), (hx + 1.6, hy - 5), (hx + 1.6, hy + 1.4), (hx - 3.4, hy + 1.4)], '#7c8cac')); s.px(hx - 2.4 if not lado else hx + 1, hy - 4, '#90b8f0')
        if ar: arma(s, ar, hx, hy, a, z)
        if g('duas'): pistola(s, hx, hy, a if a is not None else (150 if lado else 180))
        if g('escudo') and k == 0 and p != 'ca':
            if lado: s.pol([(hx + 2, hy - 13), (hx + 6, hy - 12), (hx + 6, hy + 11), (hx + 2, hy + 12)], '#6c7884')
            elif L == 'b': s.pol([(X - 9, omb), (X + 9, omb), (X + 9, omb + 15), (X, omb + 19), (X - 9, omb + 15)], '#6c7884'); s.lin([(X - 5, omb + 6), (X + 5, omb + 6)], 1.6, '#20242c', linha=0)
    def tronco():
        T = (4.6 if lado else 6.8) * z; bt = (4.2 if lado else 5.4) * z * g('cin', 1)
        s.pol([(XO - T, omb + 1.4), (XO - T + 2, omb), (XO + T - 2, omb), (XO + T, omb + 1.4), (X + bt, hip + 1.6), (X - bt, hip + 1.6)], c)
        if L == 'b' or lado:
            fx = XO + (2.6 if lado else 0); e = 1.8 if lado else 2.6
            if g('cam'): s.pol([(fx - e, omb), (fx + e, omb), (fx + .2, omb + 8), (fx - .2, omb + 8)], g('cam'), linha=0)
            if g('grav'): s.lin([(fx, omb + 1), (fx, omb + 7)], 1.3, g('grav'), linha=0)
            if g('lap'): s.lin([(fx - e - .4, omb), (fx - .4, omb + 8), (fx - .2, hip)], .8, g('lap'), linha=0); (None if lado else s.lin([(fx + e + .4, omb), (fx + .4, omb + 8)], .8, g('lap'), linha=0))
            if g('careca'): s.lin([(fx - 3.4, omb + 4.6), (fx + 3.4, omb + 4.6)] if not lado else [(fx - 1.4, omb + 4.6), (fx + 1.6, omb + 4.6)], .9, '#a87054', linha=0); s.lin([(X - 4 * z, hip + .6), (X + 4 * z, hip + .6)], 1.4, '#20201e', linha=0); s.lin([(fx, omb + 2), (fx, hip - 1)], .8, '#b07c60', linha=0)
            if g('num'): s.ret(fx + .5, omb + 3.4, 3, 2.2, '#e8e8e8', linha=0)
            if g('mancha'): s.pol([(fx - 3, omb + 5), (fx + 3, omb + 4), (fx + 3.4, hip + 2), (fx + 1, hip + 9), (fx - 1, hip + 2), (fx - 3, hip + 6)], '#7c2450', linha=0)
        if g('saia'):
            r = 3 if p[:1] == 'w' or co >= 0 else 2; s.pol([(X - bt, hip - 1), (X + bt, hip - 1), (X + bt + r, y0 - 4), (X - bt - r, y0 - 4)] if p != 'si' else [(X - bt, hip - 1), (X + bt + (6 if lado else 0), hip - 1), (X + bt + (6 if lado else 1), hip + 6), (X - bt, hip + 6)], c)
            if g('mancha') and L != 'c': s.pol([(X - 2, hip - 1), (X + 3, hip - 1), (X + 3, hip + 5), (X + 1, hip + 9), (X - .5, hip + 4), (X - 2, hip + 6)], '#7c2450', linha=0)
        if g('av') and p[:2] != 'ro': s.pol([(X - bt - .4, hip - 2), (X + bt + .4, hip - 2), (X + bt + .6, hip + 8), (X - bt - .6, hip + 8)] if p not in ('si', 'jo') else [(X - bt, hip - 2), (X + bt, hip - 2), (X + bt, hip + 4), (X - bt, hip + 4)], g('av')) if L != 'c' else s.lin([(X - bt, hip - 1), (X + bt, hip - 1)], 1.4, g('av'), linha=0)
        if g('len'): s.lin([(XO - 3, omb + .4), (XO + 3, omb + .4)], 2.4, g('len'), linha=0)
    def capa():  # sobretudo jogado nos ombros
        k = g('capa')
        if L == 'c': s.pol([(XO - 9.6 * z, omb + 2.4), (XO - 4, omb - .6), (XO + 4, omb - .6), (XO + 9.6 * z, omb + 2.4), (X + 9.4 * z, hip + 8), (X - 9.4 * z, hip + 8)], k); s.lin([(X, hip - 2), (X, hip + 7)], .9, esc(k, .4), linha=0)
        elif lado and co >= 0: v_ = (0, 3, 1, 4)[co]; s.pol([(XO - 5, omb), (XO, omb - .4), (XO + 1, omb + 3), (X - 3, hip + 4), (X - 13, hip + 3 - v_), (X - 17, hip - 3 - v_), (X - 10, omb + 8)], k)  # correndo, o sobretudo abre para trás
        elif lado: s.pol([(XO - 6, omb + 1), (XO, omb - .4), (XO + 1.6, omb + 2), (X + .4, hip + 8), (X - 7.6, hip + 8.4)], k)
        else: [s.pol([(XO + m * 9.8 * z, omb + 2.6), (XO + m * 4.4, omb - .4), (XO + m * 5.2, omb + 6), (X + m * 6, hip + 8), (X + m * 10 * z, hip + 8)], k) for m in (-1, 1)]
    def cabeca():
        if g('capa') and not feito: feito.append(1); capa()
        x, y = XH, cab; R = 7.4 * (1 + (z - 1) * .4)
        if g('longo') and lado: s.pol([(x - R - 1, y - 3), (x + 1, y - 3), (x - 2, y + g('longo')), (x - R - 1.4, y + g('longo') - 1)], h)
        s.eli(x, y, R, R * .96, pl)
        medo = g('medo') or p in ('md', 'me'); fe = p == 'hu'; gr = p in ('hu', 'av', 'sw', 'wi', 'gc', 'up', 'me') ; fl = p == 'fa'; K = '#281828'; olho = g('olho', '#506078')
        if L == 'b':
            for m in (-1, 1):
                ex = round(x + m * 3.2 - .5)
                if fe: [s.px(ex + i, y + 2, K) for i in (-1, 0, 1)]
                else: [s.px(ex + i * m, y - 1 + (gr and i == -1 and 1 or 0), K) for i in (-1, 0, 1)]; s.px(ex, y, K); s.px(ex, y + 1, olho); s.px(ex + m, y, '#ffffff'); s.px(ex + m, y + 1, cla(olho, .4)); s.px(ex, y + 2, cla(olho, .5))
            bx = round(x - .5); (([s.px(bx + i, y + 4, '#701c38') for i in (-1, 0, 1)], s.px(bx, y + 5, '#c84858')) if gr or fl else [s.px(bx + i, y + 4.4, '#b06058') for i in (0, 1)])
        if lado:
            ex = round(x + 4)
            if fe: [s.px(ex + i, y + 2, K) for i in (-1, 0, 1)]
            else: [s.px(ex + i, y - 1, K) for i in (-1, 0, 1)]; s.px(ex, y, K); s.px(ex, y + 1, olho); s.px(ex + 1, y, '#ffffff'); s.px(ex + 1, y + 1, cla(olho, .4)); s.px(ex, y + 2, cla(olho, .5))
            s.px(x + 5.4, y + 4.4, '#701c38' if gr or fl else '#b06058'); (gr or fl) and s.px(x + 4.4, y + 4.4, '#701c38')
        if g('barba') and L != 'c': s.pol([(x - R + .4, y + 1), (x - 3, y + 2.6), (x + 3, y + 2.6), (x + R - .4, y + 1), (x + 5, y + 8), (x, y + 10), (x - 5, y + 8)] if not lado else [(x - 3, y + 1), (x + 3, y + 3), (x + R + .2, y + 2.6), (x + R - 1, y + 9), (x + 1, y + 9)], g('barba'))
        if g('bigode') and L != 'c':
            k = g('bigode'); b_ = round(x - .5) if L == 'b' else round(x + 4.6); [s.px(b_ + i, y + 3 + (abs(i) > 2) * .0, k) for i in range(-3, 4 if L == 'b' else 3)]; [s.px(b_ + i, y + 4, k) for i in ((-4, -3, -2, 2, 3, 4) if L == 'b' else (-4, -3, -2, 1, 2))]; [s.px(b_ + i, y + 3, k) for i in ((-4, 4) if L == 'b' else (-4,))]
        if g('oculos') and L != 'c': (s.lin([(x - R, y - .2), (x + R - .4, y - .2)], 1, '#101018', linha=0), [s.pol([(x + a, y - 1), (x + a + 5.2, y - 1), (x + a + 4.6, y + 2.6), (x + a + .8, y + 2.6)], '#14141c', linha=0) for a in (-6, .8)], [s.px(x + a, y, '#8894b0') for a in (-4.6, 2.2)]) if not lado else (s.lin([(x - 4, y - .2), (x + R, y - .2)], 1, '#101018', linha=0), s.pol([(x + 1.4, y - 1), (x + 7.4, y - 1), (x + 6.8, y + 2.6), (x + 2, y + 2.6)], '#14141c', linha=0), s.px(x + 3, y, '#8894b0'))
        if g('masc') and L != 'c': s.pol([(x - R + .4, y + 2.4), (x, y + 3), (x + R - .4, y + 2.4), (x + 5, y + 6.6), (x, y + 7.6), (x - 5, y + 6.6)] if not lado else [(x - 3, y + 2.4), (x + R + .4, y + 2.4), (x + R - .6, y + 5.4), (x + 3, y + 7.4), (x - 2.4, y + 6)], '#1a1b22', linha=0)
        if g('careca'):
            if L != 'c':
                for m in ((-1, 1) if L == 'b' else (1,)):
                    ex = round(x + m * 3.2 - .5) if L == 'b' else round(x + 4); [s.px(ex + i * m, y - (4 if medo else 3.4) - (i * .7 if not medo else -i * .7), '#6c4c38') for i in (-1, 0, 1)]
                if medo: s.px(x + 6, y - 3, '#a8d8f0'); s.px(x + 6, y - 2, '#a8d8f0'); s.px(x - (5 if L == 'b' else 1), y - 1, '#a8d8f0')
            s.px(x - 2, y - 6, '#fff4e4'); s.px(x - 3, y - 6, '#fff4e4'); s.px(x - 3, y - 5, '#fff4e4'); return
        # cabelo
        v = g('vol', 1.4)
        if L == 'c': s.pol([(x - R - v * .5, y), (x - R - v * .4, y - 5), (x - 4, y - R - v), (x + 4, y - R - v), (x + R + v * .4, y - 5), (x + R + v * .5, y), (x + 6, y + 5 + g('longo', 0)), (x, y + 6.6 + g('longo', 0)), (x - 6, y + 5 + g('longo', 0))], h, luz=1.1)
        elif lado: s.pol([(x + R + .4, y - 1.4), (x + R + .6, y - 5), (x + 3, y - R - v), (x - 4, y - R - v), (x - R - v * .5, y - 5), (x - R - v * .5, y + 2), (x - 5, y + 6), (x - 2.4, y + 4), (x - 1.6, y - .6), (x + 1.4, y - 2.6), (x + 4, y - 2), (x + 5.6, y - 3.4)], h, luz=1.1)
        else:
            F = {'lado': [(6.4, -1.4), (3, -3.4), (-1, -2), (-4, -.6), (-6.2, 1.8)], 'meio': [(6.4, .4), (3.4, -2.6), (.2, -4.6), (-3, -2.6), (-6.2, .8)], 'reta': [(6.2, -1.6), (2, -1.8), (-2, -1.8), (-6, -1.4)], 'curto': [(6.2, -4), (0, -4.6), (-6.2, -4)]}[g('fr', 'lado')]
            s.pol([(x - R - v * .4, y + 2.4), (x - R - v * .5, y - 4), (x - 4.4, y - R - v), (x + 4, y - R - v), (x + R + v * .5, y - 4), (x + R + v * .4, y + 2.4)] + [(x + a, y + b) for a, b in F], h, luz=1.1)
        [s.px(x + i, y - 5.4, cla(h, .32)) for i in (-4, -3, -2, -1, 1)] if not g('chapeu') else None
        if g('mecha'): [s.px(x + a, y + b_, g('mecha')) for a, b_ in ({'b': [(-3, -5), (-2, -6), (-2, -7), (-1, -8)], 'l': [(2, -7), (1, -8)], 'c': [(0, -8), (0, -7), (0, -6), (-1, -7)]}[L])]; [s.px(x + m * 6.6, y - 1 + q_, '#8c8890') for m in (-1, 1) for q_ in range(3) if L == 'b']
        if g('chapeu') == 'mestre': s.pol([(x - R - .6, y - 3), (x + R + .6, y - 3), (x + R + .6, y - 7), (x - R - .6, y - 7)], '#f4f0ec'); s.pol([(x - R, y - 6.6), (x - R - 3, y - 11), (x - 5, y - 16), (x, y - 15), (x + 5, y - 16.4), (x + R + 3, y - 11), (x + R, y - 6.6)], '#f4f0ec', 1)
        elif g('chapeu'): s.pol([(x - R - .4, y - 3), (x + R + .4, y - 3), (x + R, y - 7), (x + 3, y - 10.4), (x - 4, y - 10.4), (x - R, y - 7)], g('chapeu'))
    if L == 'c':  # de costas: braço que bate vai por trás da cabeça
        braco(0); braco(1); perna(1); perna(0); tronco(); [braco(k) for k in (0, 1) if p not in ('p1', 'p2', 'sw', 'bl', 'wi', 'gl', 't1', 't2', 'ga', 'gb', 'gc', 'up', 'md', 'me')]; cabeca()
    elif lado: braco(1); perna(1); perna(0); tronco(); cabeca() if p not in ('bl', 'gl', 'ou', 'p1', 'sw') else None; (cabeca() if p in ('p1', 'sw') else None); braco(0); 
    else:
        if g('longo'): s.pol([(X - 8.6, cab - 2), (X + 8.6, cab - 2), (X + 8.4, cab + g('longo')), (X - 8.4, cab + g('longo'))], esc(h, .25))
        perna(1); perna(0); tronco(); braco(1); braco(0) if p not in ('gl', 'bl', 'ou', 'ga', 'gb', 'gc', 'up', 'md', 'me') else None; cabeca(); (braco(0), p in ('bl', 'ga', 'gb', 'md', 'me') and braco(1)) if p in ('gl', 'bl', 'ou', 'ga', 'gb', 'gc', 'up', 'md', 'me') else None
        if g('longo'): [s.pol([(X + m * 5.8, cab - 1), (X + m * 8.6, cab - 1), (X + m * 8.2, cab + g('longo') - 2), (X + m * 6.4, cab + g('longo') - 3)], h) for m in (-1, 1)]
    if lado and p in ('bl', 'gl', 'ou', 'ga', 'gb', 'up', 'md', 'me'): cabeca(); braco(0)
    A = s.fim(cor='#14101c')
    if p == 'ca': im = Image.fromarray(A).rotate(90 if lado else -90 if L == 'b' else 90, center=(CX, 50)); o = Image.new('RGBA', (W, H)); o.alpha_composite(im.crop((0, 0, W, H - 12)), (0, 12)); A = np.array(o)
    return A
E_ = dict(novo=dict(c='#8c9098', pn='#6c7078', h='#23242f', num=1, vol=1.2), moca=dict(c='#34686c', pn='#c88c68', pele='#c88c68', h='#2c2430', fr='reta', longo=9, saia=1, nu=1, olho='#6c4830'), senhor=dict(c='#64504a', h='#c8c4c0', cam='#e4e0dc', grav='#44586c', lap='#907868', fr='meio'), d17=dict(c='#2a2c38', h='#1f2029', cam='#14141c', lap='#666c88', oculos=1, vol=1.5, pele='#ecd2c0'), mulher=dict(c='#f0e8e4', pn='#f0d0b8', h='#74382c', longo=13, saia=1, nu=1, cin=.86, olho='#488c68', sap='#a88458'), mancha=dict(c='#f0e8e4', pn='#f0d0b8', h='#74382c', longo=13, saia=1, nu=1, cin=.86, olho='#488c68', sap='#a88458', mancha=1), homem=dict(c='#4c5870', h='#b89058', cam='#e4e0dc', grav='#8c2c38', lap='#7c88a0', fr='meio', olho='#5078a8', sap='#3c2c24'), garcom=dict(c='#e4e0dc', pn='#24222c', pele='#c08c68', h='#3c2c28', av='#ece8e4', len='#8c2c38', fr='meio', olho='#6c4830', cam='#3c2430'),
  chefe=dict(c='#ece8e4', pn='#4c5060', h='#4c3830', barba='#4c3830', chapeu='mestre', av='#7c2430', len='#7c2430', z=1.32, alt=3, arma='panela', olho='#a87030', fr='curto'), coz1=dict(c='#d8d8d8', pn='#5c6070', h='#34303c', av='#3c4454', len='#a83c40', chapeu='#f0ece8', arma='panela'), coz2=dict(c='#9ca4b0', pn='#3c4050', pele='#b88058', h='#8c5038', av='#c8c4bc', len='#3c4454', chapeu='#3c4454', arma='rolo', olho='#5c3820'), seg1=dict(c='#48505c', pn='#2c3038', pele='#a87450', h='#2c2420', cam='#dcd8d8', grav='#24262e', lap='#808c9c', fr='curto', vol=.3, z=1.14, alt=1), seg2=dict(c='#483a4c', pn='#2c2834', h='#c8b088', cam='#dcd8d8', grav='#24262e', lap='#8c7490', fr='meio', arma='bastao'))
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool() as po: A = po.starmap(boneco, [(sp, L, p) for sp in E_.values() for L in 'bcl' for p in PO], 16)
    folha(A, len(PO), '../img/bonecos.png', W, H); F = Image.open('../img/bonecos.png').convert('RGBA'); R = Image.new('RGBA', (20 * 44, 9 * 60), (150, 128, 104, 255))
    for l in range(3): [R.alpha_composite(F.crop((i * W + 20, (9 + l) * H + 18, i * W + 64, (9 + l) * H + 78)), (i * 44, l * 60)) for i in range(20)]
    R = Image.new('RGBA', (12 * 60, 4 * 66), (150, 128, 104, 255))
    for n, e in enumerate([3, 11, 12, 9]):
        for l in range(3): [R.alpha_composite(F.crop(((20 + k) * W + 12, (e * 3 + l) * H + 12, (20 + k) * W + 72, (e * 3 + l) * H + 78)), ((l * 4 + k) * 60, n * 66)) for k in range(4)]
    for k, (l, p) in enumerate([(0, 24), (0, 25), (2, 24), (2, 25), (1, 25)]): R.alpha_composite(F.crop((p * W + 12, (9 + l) * H + 12, p * W + 72, (9 + l) * H + 78)), (k * 60, 66))
    R.resize((1440, 528), 0).save('/tmp/claude-0/s/517855248896/scratchpad/n11.png')
