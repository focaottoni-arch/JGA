# Boneco chibi de anime: corpo, rosto e cabelos prontos para montar qualquer personagem.
from pixel import *
POSES = [dict(dy=0, x=0, br=22, bt=-14, q=0), dict(dy=1, x=0, br=27, bt=-18, q=1), dict(dy=1, x=-2, br=-62, bt=30, q=0), dict(dy=1, x=3, br=98, bt=-52, q=2), dict(dy=0, x=1, br=58, bt=-30, q=0)]
PELE = '#ffdcc0'; PELE2 = '#c88860'; PELE3 = '#f4c8a4'
class Chibi(Des):
    def __init__(s, i, pele=PELE, w=48):
        super().__init__(56, 56); s.ox, s.oy = 4., 7.; s.i = i; s.P = POSES[i]; s.pele = pele; s.bx = 24 + (w - 48) / 2 + s.P['x'] * .5; s.y0 = 44 + (w - 48); s.hx = s.bx + s.P['x'] * .5; s.hy = s.y0 - 23 + s.P['dy']; s.t = [0, .5, 1, -1, -.4][i]; s.ty = s.y0 - 14.5 + s.P['dy'] * .6
    # ---- corpo ----
    def pernas(s, c, bota='#3a2c48', larg=2.9, cano=0, meia=None):
        y = s.y0; b = s.bx; a = [0, 0, -1, 2, 1][s.i]
        for k, x in [(0, b - 3.1 - max(0, a) * .6), (1, b + 2.7 + max(0, a) * .8)]:
            s.lin([(x * .5 + b * .5 + (-.8 if k == 0 else .8), y - 7.5), (x, y - 2)], larg, c)
            if meia: s.ret(x - larg / 2, y - 4.6, larg, 2.4, meia, linha=0)
            if cano: s.ret(x - larg / 2 - .3, y - 2 - cano, larg + .6, cano + 1, bota, linha=0)
            s.pol([(x - 1.9, y - 2.4), (x + 1.6, y - 2.4), (x + 2.9, y - .6), (x + 2.9, y + .5), (x - 1.9, y + .5)], bota)
    def tronco(s, c, w=5., h=9., saia=0, **k):
        b = s.bx; y = s.ty; s.pol([(b - w + 1, y), (b + w - 1, y), (b + w, y + 3), (b + w - .6 + saia, y + h), (b - w + .6 - saia, y + h), (b - w, y + 3)], c, **k)
    def saia(s, c, w=7, h=5, y=6, pregas=None):
        b = s.bx; Y = s.ty + y; s.pol([(b - 4.2, Y), (b + 4.2, Y), (b + w, Y + h), (b - w, Y + h)], c)
        if pregas:
            for k in range(-2, 3): s.lin([(b + k * 1.7, Y + 1.5), (b + k * w / 2.6, Y + h - 1)], 1, pregas, linha=0, sobre=1, chapado=1)
    def vestido(s, c, w=8.5, h=15, on=1.2, c2=None):
        b = s.bx; Y = s.ty; o = s.t * on; P = [(b - 3.6, Y), (b + 3.6, Y), (b + 4.2, Y + 5), (b + w - o, Y + h), (b, Y + h + .8), (b - w - o, Y + h), (b - 4.2, Y + 5)]; s.pol(P, c)
        if c2: s.pol([(b + w - o - .4, Y + h - 2), (b + w - o, Y + h + 1), (b - w - o, Y + h + 1), (b - w - o + .4, Y + h - 2)], c2, linha=0, sobre=1)
    def capa(s, c, w=9, h=17, c2=None):
        b = s.bx; Y = s.y0 - 14.5 + s.P['dy'] * .6; o = -s.P['x'] * 1.3 - s.t * .8; s.pol([(b - 5, Y), (b + 5, Y), (b + w * .55 + o, Y + h - 1), (b + o * 1.4 - 2, Y + h), (b - w + o * 1.6, Y + h - 1.5)], c)
    def mao(s, frente=1, L=6.2, an=None):
        a = math.radians((s.P['br'] if frente else s.P['bt']) if an is None else an); x = s.bx + (4.2 if frente else -4.4); y = s.y0 - 12.6 + s.P['dy'] * .6; return x, y, x + math.sin(a) * L, y + math.cos(a) * L * .95
    def braco(s, c, frente=1, e=3.2, L=6.2, luva=None, an=None, manga=0):
        x, y, X, Y = s.mao(frente, L, an); s.lin([(x, y), (X, Y)], [e, e + manga], c); s.eli(X + (X - x) * .12, Y + (Y - y) * .12, 1.7, 1.7, luva or s.pele); return X, Y
    def arma(s, X, Y, ang, L, e, c, tras=2.5, **k): a = math.radians(ang); dx, dy = math.sin(a), math.cos(a); s.lin([(X - dx * tras, Y - dy * tras), (X + dx * L, Y + dy * L)], e, c, **k); return X + dx * L, Y + dy * L
    # ---- cabeça ----
    def cabeca(s, orelha=1):
        x, y = s.hx, s.hy; s.ret(x - 1.6, y + 6.5, 3.4, 3.6, s.pele, base=-.5)
        if orelha: s.eli(x - 8.6, y + 1.8, 1.7, 2.2, s.pele)
        s.pol([(x - 8.8, y - 3), (x - 8.6, y + 2.6), (x - 5.8, y + 7), (x + .8, y + 9), (x + 6.6, y + 6.8), (x + 8.8, y + 2.4), (x + 8.9, y - 3), (x + 4, y - 8.4), (x - 4, y - 8.4)], s.pele, 1, luz=.5, base=.05)
    def rosto(s, iris, ex='normal', boca='sorriso', sobr=None, blush=1, br='#ffffff'):
        x, y = int(round(s.hx)), int(round(s.hy)); K = '#2a1430'; r = rampa(iris); hx = lambda c: '#%02x%02x%02x' % tuple(int(v) for v in c); c = dict(k=K, W=br, d=hx(mist(r[2], (30, 8, 50), .55)), m=hx(r[2]), l=hx(r[0]), b='#fff4f0')
        if s.i == 3 and ex == 'normal': ex = 'bravo'; boca = 'grito'
        M = {'normal': ['.kkk', 'kWdk', 'kddk', 'kmmk', '.lW.'], 'bravo': ['kk..', '.kkk', 'kWdk', 'kmmk', '.lW.'], 'feliz': ['....', '.kk.', 'k..k', 'k..k'], 'serio': ['....', 'kkkk', 'kWdk', 'kmmk', '.lW.'], 'vazio': ['.kkk', 'kWWk', 'kWWk', '.WW.'], 'fecha': ['....', '....', '....', 'kkkk', '.kk.']}[ex]; N = {'normal': ['kkk.', 'kWdk', 'kddk', 'kmmk', '.lW.'], 'bravo': ['..kk', 'kkk.', 'kWdk', 'kmmk', '.lW.'], 'vazio': ['kkk.', 'kWWk', 'kWWk', '.WW.']}.get(ex, M)
        s.mapa(x - 5, y, M, c); s.mapa(x + 3, y, N, c)
        if sobr and ex != 'feliz': [s.px(x - 4 + i, y - 2 + (i // 2 if ex == 'bravo' else 0), sobr) for i in range(3)]; [s.px(x + 3 + i, y - 1 - (i // 2 if ex == 'bravo' else 1), sobr) for i in range(3)]
        if blush: [s.px(x + a, y + 5, '#ff9c94') for a in (-6, -5, 6, 7)]
        B = {'sorriso': [(0, 6), (1, 6)], 'reta': [(0, 6), (1, 6)], 'grito': [], 'gato': [(-1, 5), (0, 6), (1, 5), (2, 6)], 'nada': []}[boca]; [s.px(x + a, y + b, '#a83c50') for a, b in B]
        if boca == 'sorriso': s.px(x - 1, y + 5, '#a83c50'); s.px(x + 2, y + 5, '#a83c50')
        if boca == 'grito': s.mapa(x - 1, y + 5, ['kkkk', 'krpk', '.kk.'], dict(k='#701c38', r='#c83c54', p='#ff8c94'))
    # ---- cabelo (coordenadas a partir do centro da cabeça) ----
    def cab(s, P, c, suave=0, **k): return s.pol([(s.hx + x, s.hy + y) for x, y in P], c, suave, **k)
    def topo(s, c, vol=1.2, y=-1.):
        v = vol; s.cab([(-9 - v * .7, y + 1), (-9.6 - v * .6, -4), (-7 - v * .5, -8.2 - v * .7), (-2, -10 - v), (3, -10 - v), (7.4 + v * .4, -8 - v * .7), (9.6 + v * .5, -4), (9.2 + v * .6, y + 1), (7, y - 3), (0, y - 4.4), (-6, y - 3)], c, luz=1.15)
    def franja(s, c, tipo='pontas', v=0):
        F = {'pontas': [(-9.8, -4), (-9.4, 4.4), (-7.2, 1.2), (-6.2, -1.2), (-4.2, .8), (-2.4, -2.2), (.2, .6), (2, -2.6), (4.6, .2), (6.4, -2), (8.4, 3.6), (9.6, -3), (7, -8.6), (0, -10.2), (-7, -8.8)],
             'reta': [(-9.8, -4), (-9.6, 5.4), (-7.4, 5), (-7, -.6), (-3.4, -1), (-3, -1.8), (-2.4, -.8), (2.2, -.8), (2.8, -1.8), (3.4, -1), (7.4, -.6), (7.8, 5), (9.6, 5.4), (9.8, -4), (7, -8.6), (0, -10.2), (-7, -8.8)],
             'lado': [(-9.8, -4), (-9.6, 4.6), (-7.6, 2.6), (-7, -1), (-3, -.6), (2, -2.8), (6, -5.4), (8, -1.4), (9.2, 3.6), (9.8, -3), (7, -8.6), (0, -10.2), (-7, -8.8)],
             'meio': [(-9.8, -4), (-9.8, 5.6), (-7.6, 3.6), (-6, -1), (-1.4, -5.6), (.6, -6.6), (2.6, -5.4), (6.8, -1), (8, 3.4), (9.8, 5.2), (9.8, -4), (7, -8.6), (0, -10.2), (-7, -8.8)],
             'selv': [(-10.4, -4), (-11, 3.6), (-8, 1), (-7.4, 4), (-5.6, -1.8), (-3.2, .6), (-1.8, -2.8), (1.4, .2), (2.4, -3), (5.4, .2), (6, -2.6), (8.6, 3), (8.6, -.4), (10.6, 1.4), (10, -5), (7, -9), (0, -10.4), (-7, -9)]}[tipo]; s.cab(F, c, luz=1.1)
    def brilhocab(s, c, y=-6.4): [s.px(s.hx + x, s.hy + y + (abs(x + .5) > 3.2) * 1, c) for x in (-5, -4, -3, -2, 0, 1, 2)]
    def espetos(s, c, L, base=6.):  # L: (ângulo, comprimento, largura); 0 = para cima, positivo = direita
        for a, n, w in L:
            r = math.radians(a + s.t * 2.5); dx, dy = math.sin(r), -math.cos(r); X, Y = dx * base, dy * base - 1.5; s.cab([(X - dy * w, Y + dx * w), (X + dx * n * .55 - dy * w * .75, Y + dy * n * .55 + dx * w * .75), (X + dx * n, Y + dy * n), (X + dx * n * .5 + dy * w * .55, Y + dy * n * .5 - dx * w * .55), (X + dy * w, Y - dx * w)], c)
    def mecha(s, x, y, L, c, e=(4, 1), onda=1.5, dx=-2):  # mecha comprida que balança
        o = s.t * onda - s.P['x'] * .8; X, Y = s.hx + x, s.hy + y; s.lin([(X, Y), (X + dx * .5 + o * .3, Y + L * .35), (X + dx + o * .8, Y + L * .7), (X + dx * .8 + o * 1.3, Y + L)], list(e), c)
    def longo(s, c, L=16, w=9.5, pont=1): o = s.t * 1.3 - s.P['x']; s.cab([(-w, -4), (-w - 1, 4), (-w - 1.6 + o, L - 2), (-w + 1.4 + o, L - 3.4), (-w + 3 + o, L + 1), (-3 + o * .6, L - 2), (0 + o * .6, L + .6), (4 + o * .5, L - 2.4), (w - 2 + o, L + .6), (w + o * .6, L - 3), (w + .6, 4), (w, -4), (0, -9)], c, base=-.22)
    def rabo(s, c, laco, lado=1, x=8.5, y=-6, L=14, e=7):  # rabo de cavalo de lado: a marca da protagonista
        o = s.t * 1.2 - s.P['x'] * .7; k = lado; s.cab([(k * x, y - 2), (k * (x + e * .7), y - 2.4), (k * (x + e) + o * .4, y + 2), (k * (x + e * .9) + o, y + L * .6), (k * (x + e * .55) + o * 1.4, y + L), (k * (x + e * .35) + o, y + L * .62), (k * (x + 1), y + L * .5), (k * (x - 1), y + 3)], c); s.cab([(k * (x - 1.6), y - 1.6), (k * (x + .8), y - 2.6), (k * (x + 1.2), y + 1.8), (k * (x - 1.2), y + 2.4)], laco)
    def orelhas(s, c, d, h=7, x=6, w=3.4):
        for k in (-1, 1): s.cab([(k * (x - w), -7.4), (k * (x + 1.6), -8.6 - h), (k * (x + w), -5.6)], c); s.cab([(k * (x - w * .4), -8), (k * (x + 1.3), -6 - h), (k * (x + w * .55), -7)], d, linha=0, luz=.3)
    def chifres(s, c, L=6, x=6, ab=3): [s.lin([(s.hx + k * x, s.hy - 7), (s.hx + k * (x + ab * .7), s.hy - 7 - L * .5), (s.hx + k * (x + ab * .5), s.hy - 7 - L)], [3.2, 1], c) for k in (-1, 1)]
    def cachecol(s, c, L=9, pontas=1):
        b = s.bx; Y = s.y0 - 14.6 + s.P['dy']; o = s.t * 1.5 - s.P['x'] * 1.2
        if pontas: [s.lin([(b - 3, Y + .6), (b - 8 + o * .5, Y + 1 + k * 2.4), (b - 7 - L * .7 + o, Y - .5 + k * 4)], [3, 1.6], c) for k in (0, 1)[:pontas]]
        s.lin([(b - 4.4, Y + .2), (b, Y + 1.6), (b + 4.4, Y + .2)], 3.4, c)
    def coroa(s, c, joia='#ff4c6c', y=-9.4, w=5): s.cab([(-w, y + 2.4), (-w - .8, y - 2.4), (-w * .5, y - .2), (0, y - 4), (w * .5, y - .2), (w + .8, y - 2.4), (w, y + 2.4)], c); s.px(s.hx, s.hy + y, joia); s.px(s.hx, s.hy + y + 1, joia)
