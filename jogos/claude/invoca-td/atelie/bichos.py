# Inimigos (os Grudes), chefes e ícones.
from pixel import *; import sys
K = '#24123c'; W = '#ffffff'
def olhos(s, x, y, d=5, ex=0, t=1, iris=K):  # carinha olhando para a direita
    if ex == 1: s.mapa(x - d // 2 - 1, y, ['k..', '.kk', 'k..'], dict(k=K)); s.mapa(x + d // 2, y, ['..k', 'kk.', '..k'], dict(k=K)); return
    for q in (-1, 1): X = x + q * d / 2; s.mapa(X - 1, y - 1, ['WWW', 'WkW', 'WkW', '.W.'] if t else ['kk', 'kk'], dict(W=W, k=iris))
class Bicho(Des):
    def __init__(s, i, w=36): super().__init__(w, w); s.i = i; s.q = [(1.0, 1.0, 0), (1.10, .88, 0), (.92, 1.12, 3), (1.04, .97, 1)][i]; s.x = w / 2; s.b = w - 4
    def corpo(s, r, h, c, x=0, **k):  # gota que estica e amassa
        w, a, p = s.q; r *= w; h *= a; b = s.b - p; x += s.x; s.top = b - h; s.cy = b - h * .48; s.r = r; return s.pol([(x - r, b - h * .22), (x - r * .92, b - h * .58), (x - r * .5, b - h * .94), (x + r * .1, b - h), (x + r * .62, b - h * .88), (x + r * .96, b - h * .52), (x + r, b - h * .2), (x + r * .7, b), (x - r * .7, b)], c, 1, luz=1.1, **k)
    def luz(s, r=.5): X = s.x - s.r * r; s.px(X, s.top + 3, W); s.px(X + 1, s.top + 2, W); s.px(X - 1, s.top + 4, W)
B = {}
def bicho(f): B[f.__name__] = f; return f
CORG = ['#4cc87c', '#ffa04c', '#ff5cb0', '#5cb4ff', '#ff6c3c', '#9c6cf0']
def _gota(k):
    def f(s): s.corpo(8.6, 13, CORG[k]); s.luz(); olhos(s, s.x + 2, s.cy - 1); s.px(s.x + 2, s.cy + 4, K); s.px(s.x + 3, s.cy + 4, K); s.lin([(s.x + 1, s.top + 1), (s.x - 1, s.top - 3)], [2.4, 1.2], CORG[k])
    return f
for k in range(6): B['gota%d' % k] = _gota(k)
@bicho
def ligeiro(s): c = '#ffd03c'; o = s.x; [s.lin([(o - 9 - k * 3, s.b - 5 - k * 4), (o - 12 - k * 3, s.b - 5 - k * 4)], 1.2, '#ffffff', linha=0) for k in range(2)]; s.corpo(7.4, 11, c, 1); s.pol([(o - 5, s.top + 3), (o - 11, s.top - 2), (o - 3, s.top + 1)], '#ff7c3c'); s.pol([(o - 2, s.top + 1), (o - 7, s.top - 5), (o + 1, s.top)], '#ff7c3c'); s.luz(.3); olhos(s, o + 3, s.cy - 1); [s.pol([(o + q - 2, s.b - 1), (o + q + 3, s.b - 1), (o + q + 3.6, s.b + 1), (o + q - 2, s.b + 1)], '#e83c5c') for q in (-3, 4)]
@bicho
def casca(s): o = s.x; s.corpo(9, 9, '#8cd8a0', 2); s.eli(o - 3, s.b - 9 - s.q[2], 8.6, 8, '#a87c5c'); s.lin([(o - 3 + math.cos(a) * r, s.b - 9 - s.q[2] + math.sin(a) * r) for a, r in [(q * .6, 6.4 - q * .5) for q in range(12)]], 1.2, '#6c4430', linha=0); s.eli(o - 6, s.b - 13 - s.q[2], 1.6, 1.2, '#e8c8a0', linha=0); [s.lin([(o + 6 + q * 2.4, s.b - 7), (o + 7 + q * 3, s.b - 13 - s.q[2])], 1.6, '#8cd8a0') for q in (0, 1)]; olhos(s, o + 9, s.b - 14 - s.q[2], 5)
@bicho
def duplo(s): c = '#c86cf0'; o = s.x; s.corpo(10, 10, c); p = s.q[2]; [s.eli(o + q * 5, s.b - 10 - p - (q > 0) * 1.4, 5.6, 5.8, d) for q, d in ((-1, '#a84cd8'), (1, c))]; s.mapa(o - 6, s.b - 12 - p, ['WW', 'Wk', 'Wk'], dict(W=W, k=K)); s.mapa(o - 3, s.b - 12 - p, ['WW', 'Wk', 'Wk'], dict(W=W, k=K)); s.mapa(o + 5, s.b - 13 - p, ['WW', 'Wk', 'Wk'], dict(W=W, k=K)); s.mapa(o + 8, s.b - 13 - p, ['WW', 'Wk', 'Wk'], dict(W=W, k=K)); s.lin([(o, s.b - 3), (o, s.b - 8)], 1.2, '#7c2ca8', linha=0)
@bicho
def sumido(s):
    c = '#d0dcff'; o = s.x; b = s.b - 3 - s.q[2]; s.pol([(o - 7, b - 6), (o - 6, b - 13), (o, b - 17), (o + 6, b - 13), (o + 7.4, b - 5), (o + 8, b), (o + 4.6, b - 2), (o + 1, b + 1), (o - 3, b - 2), (o - 9, b + 2)], c, 1); s.mapa(o - 1, b - 12, ['kk..kk', 'kk..kk', '......', '..kk..', '..kk..'], dict(k='#4c4c9c')); [s.lin([(o + q * 7, b - 7), (o + q * 10, b - 10 + s.i % 2 * 2)], [2.4, 1.6], c) for q in (-1, 1)]
@bicho
def maezona(s): c = '#ff8ca0'; o = s.x; s.corpo(12.4, 19, c); s.luz(.55); olhos(s, o + 4, s.cy - 5, 6); [s.px(o + 3 + q, s.cy, K) for q in range(3)]; s.pol([(o - 8, s.b - 8), (o + 10, s.b - 8), (o + 8, s.b - 1), (o - 6, s.b - 1)], '#fff0d8'); [s.eli(o - 4 + q * 5, s.b - 7.6, 2.6, 2.6, '#ffd03c') for q in range(3)]; [s.px(o - 4 + q * 5 + d, s.b - 8, K) for q in range(3) for d in (0, 2)]; s.pol([(o - 4, s.top + 1), (o - 7, s.top - 3), (o - 1, s.top - 1), (o + 5, s.top - 3), (o + 2, s.top + 1)], '#e8486c')
@bicho
def curador(s): c = '#7ce8c8'; o = s.x; s.corpo(8.4, 13, c); s.luz(); olhos(s, o + 2, s.cy); s.pol([(o - 7, s.top + 3), (o - 5, s.top - 3), (o + 6, s.top - 3), (o + 8, s.top + 3)], '#ffffff'); s.mapa(o - 1, s.top - 2, ['r.r', 'rrr', '.r.'], dict(r='#ff4c7c')); s.lin([(o + 8, s.b - 4), (o + 11, s.b - 14 - s.q[2])], 1.6, '#b87c4c'); s.pol([(o + 8, s.b - 15 - s.q[2]), (o + 11, s.b - 20 - s.q[2]), (o + 14, s.b - 15 - s.q[2]), (o + 11, s.b - 12 - s.q[2])], '#8cff6c')
@bicho
def guarda(s): c = '#6c8ce0'; o = s.x; p = s.q[2]; s.corpo(9, 14, c); s.pol([(o - 8, s.top + 5), (o - 6, s.top - 1), (o, s.top - 3), (o + 6, s.top - 1), (o + 8, s.top + 5)], '#b8c0d0'); s.lin([(o, s.top - 2), (o - 2, s.top - 6)], [3, 1.6], '#ff5c5c'); olhos(s, o + 2, s.cy); s.eli(o + 9, s.b - 7 - p, 5.6, 7.4, '#d8a84c'); s.eli(o + 9, s.b - 7 - p, 3.4, 5, '#a8743c', linha=0); s.eli(o + 9, s.b - 7 - p, 1.4, 1.6, '#fff0b0', linha=0)
@bicho
def pedra(s): c = '#8c8498'; o = s.x; p = s.q[2] * .4; s.pol([(o - 12, s.b - 6 - p), (o - 11, s.b - 15 - p), (o - 5, s.b - 21 - p), (o + 5, s.b - 22 - p), (o + 11, s.b - 16 - p), (o + 13, s.b - 6 - p), (o + 8, s.b), (o - 8, s.b)], c, luz=1.3); s.lin([(o - 7, s.b - 18), (o - 4, s.b - 12), (o - 8, s.b - 7)], 1, '#5c5470', linha=0); s.lin([(o + 9, s.b - 4), (o + 5, s.b - 7)], 1, '#5c5470', linha=0); s.mapa(o - 1, s.b - 15 - p, ['yyy.yyy', 'yky.yky'], dict(y='#ffe45c', k=K)); s.pol([(o - 8, s.b - 20 - p), (o - 3, s.b - 23 - p), (o + 3, s.b - 21 - p), (o - 2, s.b - 18 - p)], '#6cb84c'); s.lin([(o, s.b - 8 - p), (o + 6, s.b - 8 - p)], 1.2, K, linha=0)
@bicho
def mago(s): c = '#5c6cf0'; o = s.x; s.corpo(8, 11, c); olhos(s, o + 2, s.cy - 1); s.pol([(o - 11, s.top + 3), (o + 11, s.top + 3), (o + 5, s.top + .6), (o + 1, s.top - 11), (o - 4, s.top - 9), (o - 5, s.top + .6)], '#3c2c8c'); s.mapa(o - 1, s.top - 5, ['.y.', 'yyy', '.y.'], dict(y='#ffe45c')); s.brilho(o + 11, s.b - 7, 5, '#c88cff', .7); s.eli(o + 11, s.b - 7, 2, 2, '#f0c8ff')
@bicho
def inflado(s): c = '#b8d83c'; o = s.x; r = [10, 11, 10.4, 10.8][s.i]; b = s.b - 1 - s.q[2]; s.eli(o, b - r, r, r, c); s.eli(o - 4, b - r - 4, 2, 1.6, '#f4ffb0', linha=0); [s.pol([(o + math.cos(a) * r - math.sin(a) * 2, b - r + math.sin(a) * r + math.cos(a) * 2), (o + math.cos(a) * (r + 3.4), b - r + math.sin(a) * (r + 3.4)), (o + math.cos(a) * r + math.sin(a) * 2, b - r + math.sin(a) * r - math.cos(a) * 2)], '#6c8c1c') for a in (-2.6, -1.8, -1.0, 2.7, .5)]; olhos(s, o + 3, b - r - 2, 7); s.mapa(o, b - r + 3, ['kkkkk', '.WWW.'], dict(k=K, W=W))
@bicho
def morcego(s): c = '#7c3c8c'; o = s.x; y = s.b - 14 - [0, 2, 3, 1][s.i]; w = [-6, 2, 6, -1][s.i]; [s.pol([(o + q * 4, y), (o + q * 11, y - 5 - w), (o + q * 16, y + 1 - w * .4), (o + q * 12, y + 2), (o + q * 10, y + 5), (o + q * 6, y + 3)], '#a85cb8') for q in (-1, 1)]; s.eli(o, y, 6.4, 6, c); [s.pol([(o + q * 2, y - 5), (o + q * 5.6, y - 10), (o + q * 5.6, y - 3)], c) for q in (-1, 1)]; olhos(s, o + 2, y - 1); s.px(o, y + 4, W); s.px(o + 4, y + 4, W)
# ---- chefes (96x96, 4 quadros) ----
C = {}
def chefe(f): C[f.__name__] = f; return f
class Chefe(Des):
    def __init__(s, i): super().__init__(96, 96); s.i = i; s.t = [0, 1, 0, -1][i]; s.x = 48; s.b = 88
def olhao(s, x, y, r, iris, dx=1.5): s.eli(x, y, r, r * 1.1, '#fffaf0', luz=.4); s.eli(x + dx, y + .5, r * .55, r * .66, iris, linha=0, luz=.3); s.eli(x + dx, y + .5, r * .28, r * .36, K, linha=0, chapado=1); s.px(x + dx - r * .3, y - r * .35, W); s.px(x + dx - r * .3 + 1, y - r * .35, W)
@chefe
def rei(s):
    o, b, t = s.x, s.b, s.t; w = 34 + t * 1.6; h = 46 - t * 2; s.pol([(o - w, b - 9), (o - w * .95, b - h * .55), (o - w * .55, b - h * .93), (o, b - h), (o + w * .58, b - h * .92), (o + w * .95, b - h * .5), (o + w, b - 8), (o + w * .72, b), (o - w * .72, b)], '#38b86c', 1); s.eli(o - 18, b - h + 12, 5, 3.4, '#d8ffe0', linha=0); s.eli(o - 10, b - h + 8, 2, 1.6, '#d8ffe0', linha=0)
    [s.eli(x, y - t, r, r, '#6ce0a0', linha=0, luz=.6) for x, y, r in ((o - 20, b - 12, 4), (o - 8, b - 7, 2.6), (o + 22, b - 26, 3))]; olhao(s, o - 6, b - h * .58, 7, '#e8a01c'); olhao(s, o + 14, b - h * .58, 7, '#e8a01c'); s.lin([(o - 12, b - h * .8), (o - 2, b - h * .74)], 3, '#1c6c44'); s.lin([(o + 20, b - h * .8), (o + 10, b - h * .74)], 3, '#1c6c44')
    s.pol([(o - 8, b - 17), (o + 18, b - 17), (o + 14, b - 8), (o - 3, b - 8)], '#6c1c3c', 1); [s.pol([(o - 5 + q * 6, b - 17), (o - 1 + q * 6, b - 17), (o - 3 + q * 6, b - 13)], '#fff') for q in range(4)]; Y = b - h + 3; s.pol([(o - 17, Y), (o - 20, Y - 16), (o - 10, Y - 8), (o - 1, Y - 20), (o + 8, Y - 8), (o + 18, Y - 16), (o + 16, Y)], '#ffc83c'); s.ret(o - 17, Y - 3, 33, 4, '#e8942c'); [s.eli(o - 10 + q * 9.6, Y - 1, 2, 2, z) for q, z in enumerate(('#ff4c6c', '#4cc8ff', '#ff4c6c'))]
@chefe
def siri(s):
    o, b, t = s.x, s.b, s.t; [s.lin([(o + q * 20, b - 18), (o + q * (32 + k * 2), b - 20 + k * 6 + t * (1 if k % 2 else -1)), (o + q * (36 + k), b - 4 + k * 2)], [5, 2.6], '#d8542c') for q in (-1, 1) for k in range(3)]; s.pol([(o - 28, b - 20), (o - 22, b - 38), (o, b - 44), (o + 22, b - 38), (o + 28, b - 20), (o + 16, b - 8), (o - 16, b - 8)], '#ff7038', 1); [s.eli(x, b - y, 3, 2.4, '#ffb06c', linha=0) for x, y in ((o - 16, 32), (o - 9, 37), (o + 15, 33))]
    for q in (-1, 1): X = o + q * 33; Y = b - 46 - t * q * 3; s.lin([(o + q * 24, b - 26), (X, b - 34)], 7, '#d8542c'); s.pol([(X - 11, Y + 10), (X - 13, Y - 4), (X - 6, Y - 15), (X - 1, Y - 3), (X + 4, Y - 15), (X + 12, Y - 5), (X + 11, Y + 8), (X, Y + 14)], '#ff7038', 1)
    [s.lin([(o + q * 7, b - 40), (o + q * 8, b - 53 + t)], 3.4, '#d8542c') for q in (-1, 1)]; [olhao(s, o + q * 8, b - 56 + t, 6.4, '#28a0d8') for q in (-1, 1)]; s.pol([(o - 9, b - 22), (o + 11, b - 22), (o + 7, b - 14), (o - 5, b - 14)], '#5c1c2c', 1); s.mapa(o - 6, b - 21, ['WW.WW.WW.WW.WW'], dict(W=W)); s.pol([(o - 14, b - 43), (o - 10, b - 52), (o - 4, b - 44)], '#fff0d8') if 0 else None; s.pol([(o + 12, b - 42), (o + 24, b - 46), (o + 20, b - 36)], '#ff5c9c'); s.pol([(o + 24, b - 34), (o + 33, b - 30), (o + 20, b - 32)], '#ff5c9c') if 0 else None
@chefe
def tanque(s):
    o, b, t = s.x, s.b, s.t; [s.pol([(o - 38, b - 8), (o - 32, b - 18), (o + 32, b - 18), (o + 38, b - 8), (o + 32, b), (o - 32, b)], '#3c3454')]; [s.eli(o - 28 + k * 14, b - 8, 5, 5, '#7c74a0') for k in range(5)]; [s.px(o - 28 + k * 14 + t * 2, b - 8 + (k + s.i) % 2, K) for k in range(5)]
    s.pol([(o - 30, b - 18), (o - 26, b - 42), (o + 22, b - 42), (o + 32, b - 18)], '#5c4ca8'); s.pol([(o - 22, b - 42), (o - 16, b - 64 + t), (o + 14, b - 64 + t), (o + 20, b - 42)], '#7c6cd0'); s.ret(o - 14, b - 59 + t, 30, 14, '#180c30'); f = s.i % 2; s.mapa(o - 9, b - 56 + t, ['cc....cc....', 'cc....cc....', '............', '............'] if f else ['............', 'cc....cc....', 'cc....cc....', '............'], dict(c='#ff4cc8')); s.mapa(o - 9 + 14, b - 57 + t, ['.cc', 'cc.', 'cc.', '.cc'], dict(c='#ff4cc8')); [s.ret(o - 22 + k * 11, b - 36, 7, 3, z, linha=0) for k, z in enumerate(('#4cf0ff', '#ff4cc8', '#4cf0ff', '#ff4cc8'))]
    s.lin([(o + 24, b - 30), (o + 42 - (s.i == 1) * 3, b - 33)], 9, '#9c94c0'); s.eli(o + 43 - (s.i == 1) * 3, b - 33, 4, 6, '#3c3454'); s.brilho(o + 45, b - 33, 9, '#ff6cd8', .5); [s.lin([(o + q * 9 - 1, b - 63 + t), (o + q * 14 - 1, b - 76 + t)], 1.6, '#9c94c0') for q in (-1, 1)]; [s.eli(o + q * 14 - 1, b - 77 + t, 2.6, 2.6, '#4cf0ff') for q in (-1, 1)]; [s.eli(o - 26 + k * 3, b - 46 - k * 6 - s.i, 3 - k * .6, 3 - k * .6, '#b8b0d0', a=200) for k in range(2)]
@chefe
def ieti(s):
    o, b, t = s.x, s.b, s.t; c = '#e8f4ff'; [s.pol([(o + q * 5, b - 14), (o + q * 20, b - 14), (o + q * 22, b), (o + q * 4, b)], c) for q in (-1, 1)]; s.lin([(o - 24, b - 48), (o - 36, b - 30 + t * 2), (o - 32, b - 12 + t * 2)], [13, 11], c); s.pol([(o - 28, b - 14), (o - 31, b - 42), (o - 22, b - 60), (o, b - 68), (o + 22, b - 60), (o + 31, b - 42), (o + 28, b - 14), (o + 14, b - 7), (o - 14, b - 7)], c, 1); s.lin([(o + 24, b - 48), (o + 37, b - 32 - t * 3), (o + 34, b - 14 - t * 3)], [13, 11], c); [s.eli(X, Y, 6, 5, '#7cb0e8') for X, Y in ((o - 32, b - 9 + t * 2), (o + 34, b - 11 - t * 3))]
    s.eli(o, b - 22, 16, 12, '#c0dcf8', linha=0, luz=.4); s.pol([(o - 16, b - 60), (o + 18, b - 60), (o + 20, b - 44), (o + 12, b - 35), (o - 9, b - 35), (o - 17, b - 44)], '#7cb0e8', 1); olhao(s, o - 6, b - 50, 5.4, '#e84c6c'); olhao(s, o + 10, b - 50, 5.4, '#e84c6c'); s.lin([(o - 13, b - 59), (o - 2, b - 55)], 3.6, c); s.lin([(o + 17, b - 59), (o + 6, b - 55)], 3.6, c); s.pol([(o - 7, b - 43), (o + 12, b - 43), (o + 8, b - 37), (o - 3, b - 37)], '#2c2454'); s.mapa(o - 5, b - 43, ['WW.......WW', 'WW.......WW', '.W.......W.'], dict(W=W)); [s.pol([(o + q * 14, b - 62), (o + q * 20, b - 80), (o + q * 24, b - 58)], '#5c84c0') for q in (-1, 1)]; [s.pol([(o + x, b - 10), (o + x + 2, b - 3), (o + x + 4, b - 10)], '#a8e4ff') for x in (-14, -4, 8)]
@chefe
def lava(s):
    o, b, t = s.x, s.b, s.t; [s.pol([(o + x, b - 14), (o + x + 13, b - 14), (o + x + 14 + t * q, b), (o + x - 1 + t * q, b)], '#4c2c3c') for x, q in ((-30, 1), (-10, -1), (14, 1))]; s.lin([(o + 26, b - 22), (o + 37, b - 28 + t), (o + 39, b - 36 + t)], [13, 11], '#6c3c44'); s.pol([(o + 28, b - 36 + t), (o + 34, b - 47 + t), (o + 46, b - 44 + t), (o + 48, b - 33 + t), (o + 38, b - 27 + t), (o + 30, b - 29 + t)], '#6c3c44', 1); s.mapa(o + 37, b - 42 + t, ['yyy', 'yky', 'yy.'], dict(y='#ffe45c', k=K)); s.lin([(o + 36, b - 31 + t), (o + 46, b - 33 + t)], 1.4, '#ffb03c', linha=0)
    s.pol([(o - 38, b - 14), (o - 34, b - 36), (o - 20, b - 54), (o, b - 60), (o + 18, b - 52), (o + 30, b - 32), (o + 32, b - 14)], '#5c3040', 1, luz=1.2); z = '#ff8c2c' if s.i % 2 else '#ffb03c'; [s.lin(P, 2.2, z, linha=0, luz=0) for P in ([(o - 34, b - 28), (o - 18, b - 32), (o - 12, b - 18)], [(o - 18, b - 32), (o - 10, b - 52)], [(o - 18, b - 32), (o + 4, b - 34), (o + 12, b - 18)], [(o + 4, b - 34), (o + 10, b - 54)], [(o + 4, b - 34), (o + 28, b - 30)])]; s.pol([(o - 14, b - 55), (o - 8, b - 68), (o + 6, b - 68), (o + 12, b - 55)], '#4c2434'); s.eli(o - 1, b - 67, 7, 2.6, z); s.brilho(o - 1, b - 72, 13, '#ff9c3c', .5); [s.eli(o - 4 + k * 5, b - 74 - ((s.i + k * 2) % 4) * 3, 2, 2, z) for k in range(3)]
@chefe
def nada(s):
    o, b, t = s.x, s.b - 6, s.t; [s.lin([(o + math.cos(a) * 20, b - 36 + math.sin(a) * 20), (o + math.cos(a + .2) * 34, b - 36 + math.sin(a + .2) * 32 + t * 2), (o + math.cos(a + .5 + t * .06) * 43, b - 36 + math.sin(a + .5 + t * .06) * 38)], [8, 2], '#2c1448') for a in np.arange(0, 6.2, .7)]; s.eli(o, b - 36, 29 + t, 29 - t, '#1c0c38'); [s.eli(o + math.cos(a + s.i * .3) * r, b - 36 + math.sin(a + s.i * .3) * r, 1, 1, z, linha=0, chapado=1) for a, r, z in ((.3, 24, '#fff'), (1.4, 22, '#c87cff'), (2.4, 25, '#7cc8ff'), (3.6, 23, '#fff'), (4.6, 25, '#ff7cc8'), (5.5, 21, '#fff'))]
    s.pol([(o - 20, b - 36), (o - 8, b - 50), (o + 8, b - 50), (o + 21, b - 36), (o + 8, b - 23), (o - 8, b - 23)], '#f4ecff', 1, luz=.5); s.eli(o + 2 + t, b - 36.5, 10, 11.4, '#a83cf0', linha=0); s.eli(o + 2 + t, b - 36.5, 5, 8, '#0c0418', linha=0, chapado=1); s.eli(o - 2 + t, b - 42, 2.4, 2.4, W, linha=0, chapado=1); s.brilho(o, b - 36, 46, '#8c3cff', .25); [s.pol([(o + q * 14, b - 60), (o + q * 26, b - 78 + t), (o + q * 24, b - 54)], '#3c1c64') for q in (-1, 1)]
# ---- ícones 16x16 ----
I = {}
def ic(n):
    def d(f): I[n] = f; return f
    return d
@ic('gema')
def _(s): s.pol([(3, 5), (6, 2), (11, 2), (14, 5), (8.5, 14)], '#5cc8ff'); s.pol([(6, 5), (8.5, 2.4), (11, 5), (8.5, 12)], '#b8f0ff', linha=0)
@ic('ouro')
def _(s): s.eli(8, 8, 6.4, 6.4, '#ffc83c'); s.eli(8, 8, 4, 4, '#ffe07c'); s.lin([(8, 5.4), (8, 10)], 1.6, '#c8841c', linha=0)
@ic('nucleo')
def _(s): s.pol([(8, 1), (11, 6), (15, 8), (11, 10), (8, 15), (5, 10), (1, 8), (5, 6)], '#c86cff'); s.eli(8, 8, 2.4, 2.4, '#ffe8ff', linha=0)
@ic('dado')
def _(s): s.pol([(3, 4), (12, 3), (13.4, 12), (4, 13.4)], '#ffffff'); [s.px(x, y, '#e83c5c') for x, y in ((5, 5), (10, 5), (8, 8), (5, 11), (11, 10))]
@ic('vida')
def _(s): s.pol([(8, 14), (2, 8), (2, 4.4), (5, 2.4), (8, 5), (11, 2.4), (14, 4.4), (14, 8)], '#ff4c6c'); s.px(4, 5, W); s.px(5, 4, W)
@ic('grana')
def _(s): s.ret(1.6, 4, 13, 9, '#5cc06c'); s.eli(8, 8.4, 2.6, 2.6, '#d8ffd0', linha=0); s.px(3, 6, '#d8ffd0'); s.px(12, 11, '#d8ffd0')
@ic('estrela')
def _(s): s.pol([(8 + math.cos(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2), 8.4 + math.sin(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2)) for i in range(10)], '#ffd83c')
@ic('estrela0')
def _(s): s.pol([(8 + math.cos(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2), 8.4 + math.sin(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2)) for i in range(10)], '#5c5478')
@ic('cadeado')
def _(s): s.lin([(5, 8), (5, 4.6), (8, 2.6), (11, 4.6), (11, 8)], 1.8, '#b8b8d0'); s.ret(3, 7, 10, 7.4, '#e8b03c'); s.px(8, 10, K); s.px(8, 11, K); s.px(7, 10, K)
@ic('engrenagem')
def _(s): [s.lin([(8, 8), (8 + math.cos(a) * 6.4, 8 + math.sin(a) * 6.4)], 2.8, '#b8b8d0', linha=0) for a in np.arange(0, 6.2, math.pi / 4)]; s.eli(8, 8, 4.6, 4.6, '#b8b8d0', linha=0); s.eli(8, 8, 2, 2, '#3c3454', linha=0)
@ic('espada')
def _(s): s.lin([(5, 11), (13, 3)], [3, 2], '#d8e4f8'); s.lin([(3.4, 8.4), (7.6, 12.6)], 2, '#ffc83c'); s.lin([(5, 11), (2.6, 13.4)], 2.4, '#a85c34')
@ic('portal')
def _(s): s.eli(8, 8, 5.6, 7, '#8c4cf0'); s.eli(8, 8, 3.4, 5, '#4cd8ff', linha=0); s.eli(8, 8, 1.4, 2.6, W, linha=0)
@ic('livro')
def _(s): s.pol([(2, 3.4), (8, 4.6), (14, 3.4), (14, 12), (8, 13.6), (2, 12)], '#fff4dc'); s.lin([(8, 5), (8, 13)], 1, '#a87c5c', linha=0); [s.lin([(a, y), (a + 3, y + .4)], 1, '#b89c8c', linha=0) for a in (3.6, 9.6) for y in (6.4, 8.8)]
@ic('presente')
def _(s): s.ret(2.4, 6, 11.4, 8, '#ff5c8c'); s.ret(1.6, 4.4, 13, 3, '#ff8cb0'); s.ret(7, 4.4, 2.2, 9.6, '#ffe45c', linha=0); [s.eli(8 + q * 2.6, 3, 2, 1.5, '#ffe45c') for q in (-1, 1)]
@ic('raio')
def _(s): s.pol([(9, 1), (3, 9), (7, 9), (5, 15), (13, 6), (9, 6), (12, 1)], '#ffe45c')
@ic('olho')
def _(s): s.pol([(1, 8), (5, 4), (11, 4), (15, 8), (11, 12), (5, 12)], W); s.eli(8, 8, 2.8, 2.8, '#3c8cf0', linha=0); s.px(8, 8, K)
@ic('escudo')
def _(s): s.pol([(8, 1.4), (14, 3.6), (13, 10), (8, 14.6), (3, 10), (2, 3.6)], '#6c9cf0'); s.pol([(8, 4), (11, 5), (10.4, 9), (8, 11.6)], '#c8e0ff', linha=0)
@ic('seta')
def _(s): s.pol([(8, 2), (14, 8), (10.4, 8), (10.4, 14), (5.6, 14), (5.6, 8), (2, 8)], '#7ce05c')
if __name__ == '__main__':
    D = '/tmp/claude-0/s/517855248896/scratchpad/t9/'; L = []
    for f in B.values():
        for i in range(4): s = Bicho(i); f(s); L.append(s.fim())
    F1 = folha(L, 16, D + 'b.png', 36, 36); L = []
    for f in C.values():
        for i in range(4): s = Chefe(i); f(s); L.append(s.fim())
    F2 = folha(L, 8, D + 'c.png', 96, 96); L = []
    for f in I.values(): s = Des(16, 16); s.lim = 100; f(s); L.append(s.fim())
    F3 = folha(L, 20, D + 'i.png', 16, 16); z = 2; im = Image.new('RGBA', (800, F1.shape[0] + F2.shape[0] + F3.shape[0] + 20), '#6cae5c'); y = 0
    for F in (F1, F2, F3): im.alpha_composite(Image.fromarray(F), (0, y)); y += F.shape[0] + 8
    im.resize((im.width * z, im.height * z), 0).save(D + 'bz.png')
