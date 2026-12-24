# Seis mapas 800x360. O mesmo caminho vira desenho (png) e dado do jogo (js/mapas.js).
from pixel import *; import json, sys
W, H = 800, 360; Yg, Xg = np.mgrid[0:H, 0:W].astype(np.float32)
def ruido(r, esc, oit=3):
    o = np.zeros((H, W), np.float32); a = 1.; t = 0
    for k in range(oit):
        e = max(2, esc / 2 ** k); g = r.random((int(H / e) + 3, int(W / e) + 3)).astype(np.float32); y = Yg / e; x = Xg / e; i = y.astype(int); j = x.astype(int); u = y - i; v = x - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v)
        o += a * ((g[i, j] * (1 - v) + g[i, j + 1] * v) * (1 - u) + (g[i + 1, j] * (1 - v) + g[i + 1, j + 1] * v) * u); t += a; a *= .5
    return o / t
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.; DIT = np.tile(BAY, (H // 4 + 1, W // 4 + 1))[:H, :W]
def pinta(img, M, cores, v, d=.10):  # v 0..1 escolhe a cor, com pontilhado nas trocas
    n = len(cores); i = np.clip(np.floor((v + (DIT - .5) * d) * n), 0, n - 1).astype(int); C = np.array([hexc(c) for c in cores], np.uint8); img[M] = C[i[M]]
def suave(P):  # catmull-rom reamostrado a cada 4 px
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for t in np.arange(0, 1, .02): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    o.append(P[-1]); o = np.array(o); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; n = int(s[-1] // 4); u = np.linspace(0, s[-1], n + 1); return np.stack([np.interp(u, s, o[:, 0]), np.interp(u, s, o[:, 1])], 1)
def rola(M, dy, dx):  # desloca sem dar a volta na borda
    q = np.pad(M, 6); return np.roll(np.roll(q, dy, 0), dx, 1)[6:-6, 6:-6]
def dist(P):
    D = np.full((H, W), 1e9, np.float32)
    for x, y in P[::2]: D = np.minimum(D, (Xg - x) ** 2 + (Yg - y) ** 2)
    return np.sqrt(D)
def poly(P, s=1): im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon([tuple(q) for q in (curva(P) if s else P)], fill=255); return np.asarray(im) > 0
# ---- enfeites: função(s) desenha com a base no meio embaixo ----
def arvore(c='#4cb050', t='#8c5a38'):
    def f(s): x = s.w / 2; b = s.h - 4; s.lin([(x, b), (x, b - 14)], [7, 5], t); s.eli(x - 8, b - 19, 9, 8, c); s.eli(x + 8, b - 19, 9, 8, c); s.eli(x, b - 28, 12, 11, c); s.eli(x + 1, b - 18, 9, 7, c, linha=0); [s.px(x + a, b - q, '#ff6c5c') for a, q in ((-9, 20), (5, 29), (9, 18), (-2, 24))] if c == '#58b84c' else 0
    return f, 44, 48, 9
def cerej(): return arvore('#ff9cc4', '#7c4c44')
def pinho(neve=1):
    def f(s):
        x = s.w / 2; b = s.h - 3; s.lin([(x, b), (x, b - 8)], 5, '#6c4a3c')
        for k in range(3): w = 14 - k * 3.4; y = b - 6 - k * 10; s.pol([(x - w, y), (x + w, y), (x, y - 17)], '#2c7c74'); s.pol([(x - w * .62, y - 7), (x + w * .5, y - 6), (x, y - 17)], '#f0faff', sobre=1, linha=0) if neve else 0
    return f, 36, 50, 8
def palmeira():
    def f(s):
        x = s.w / 2; b = s.h - 3; s.lin([(x - 3, b), (x, b - 15), (x + 5, b - 30)], [5, 3.6], '#b8845c'); [s.lin([(x + 5, b - 30), (x + 5 + math.cos(a) * 12, b - 33 + math.sin(a) * 7), (x + 5 + math.cos(a) * 20, b - 29 + math.sin(a) * 13)], [5, 2], '#3cb868') for a in (3.6, 5.8, 2.7, .3, 4.7)]; [s.eli(x + 5 + q, b - 28, 2.4, 2.4, '#8c5434') for q in (-3, 2)]
    return f, 52, 50, 7
def rocha(c='#9c94a8', w=11, h=10):
    def f(s): x = s.w / 2; b = s.h - 3; s.pol([(x - w, b), (x - w * .9, b - h * .6), (x - w * .3, b - h * 1.1), (x + w * .5, b - h), (x + w, b - h * .4), (x + w * .9, b)], c, luz=1.3)
    return f, w * 2 + 8, h + 9, w * .8
def moita(c='#58bc58', flor=None):
    def f(s): x = s.w / 2; b = s.h - 3; [s.eli(x + a, b - 5 - q, 6, 5.4, c, linha=0) for a, q in ((-6, 0), (6, 0), (0, 3))]; [s.px(x + a, b - q, flor) or s.px(x + a + 1, b - q, flor) for a, q in ((-6, 6), (1, 10), (6, 5), (-1, 4))] if flor else 0
    return f, 30, 20, 8
def predio(c, h, luz):
    def f(s):
        x = s.w / 2; b = s.h - 3; s.pol([(x - 15, b), (x - 15, b - h), (x + 15, b - h), (x + 15, b)], c); s.ret(x - 15, b - h, 30, 4, luz, linha=0)
        for j in range(int((h - 14) // 8)):
            for i in range(4):
                if (i * 7 + j * 5 + h) % 3: s.ret(x - 11 + i * 6, b - h + 9 + j * 8, 3.4, 4, luz if (i + j * 3) % 4 else '#fff4b0', linha=0, chapado=1)
        s.lin([(x + 7, b - h), (x + 7, b - h - 9)], 1.4, '#b8b0d8'); s.eli(x + 7, b - h - 10, 1.8, 1.8, '#ff4c7c')
    return f, 40, h + 20, 14
def placa(c1, c2):
    def f(s): x = s.w / 2; b = s.h - 3; s.lin([(x, b), (x, b - 18)], 2.4, '#6c6490'); s.ret(x - 9, b - 34, 18, 17, c1); s.ret(x - 6, b - 31, 12, 11, '#1c1038', linha=0); s.mapa(x - 4, b - 30, ['..cc..', '.cccc.', 'cccccc', '..cc..', '..cc..', '..cc..'], dict(c=c2)); s.brilho(x, b - 26, 16, c1, .35)
    return f, 36, 44, 5
def cristal(c='#7ce0ff', k=1.):
    def f(s): x = s.w / 2; b = s.h - 3; [s.pol([(x + a - w, b - 2), (x + a - w + d, b - h * .75), (x + a + d * 1.6, b - h), (x + a + w + d, b - h * .7), (x + a + w, b - 1)], c, luz=1.4) for a, w, h, d in ((-6 * k, 3.4, 14 * k, -3), (6 * k, 3.6, 17 * k, 3), (0, 4.6, 25 * k, 0))]; s.brilho(x, b - 12 * k, 18 * k, c, .3)
    return f, int(44 * k), int(36 * k), 8
def coluna(c='#8c7cb0', q=0):
    def f(s): x = s.w / 2; b = s.h - 3; h = 40 if not q else 22; s.ret(x - 8, b - 5, 16, 5, c); s.pol([(x - 5, b - 5), (x - 5, b - h), (x + 5, b - h - (q and 5)), (x + 5, b - 5)], c); [s.lin([(x + a, b - 7), (x + a, b - h + 2)], 1, '#5c4c84', linha=0) for a in (-1.6, 2)]; None if q else s.ret(x - 8, b - h - 4, 16, 5, c)
    return f, 24, 52, 7
def tocha(c='#c85cff'):
    def f(s): x = s.w / 2; b = s.h - 3; s.lin([(x, b), (x, b - 16)], 3, '#4c3c5c'); s.pol([(x - 5, b - 20), (x + 5, b - 20), (x + 3, b - 14), (x - 3, b - 14)], '#6c5c84'); s.pol([(x - 4, b - 20), (x - 2, b - 27), (x, b - 24), (x + 2, b - 30), (x + 4, b - 20)], c); s.brilho(x, b - 23, 14, c, .4)
    return f, 32, 38, 4
def barraca(c='#ff5c6c'):
    def f(s): x = s.w / 2; b = s.h - 3; s.lin([(x, b), (x, b - 26)], 2, '#f0e0c0'); [s.pol([(x + a, b - 22 + abs(i - 1.5)), (x + a + 9, b - 22 + abs(i - 1.5)), (x, b - 36)], c if i % 2 else '#fff8f0', linha=0) for i, a in enumerate((-18, -9, 0, 9))]; s.eli(x + 13, b - 1, 5, 2.4, '#5cc8ff')
    return f, 46, 44, 7
def casinha():
    def f(s): x = s.w / 2; b = s.h - 3; s.ret(x - 17, b - 20, 34, 20, '#f8e4c0'); s.pol([(x - 22, b - 18), (x - 13, b - 36), (x + 13, b - 36), (x + 22, b - 18)], '#e8604c'); s.ret(x - 4, b - 12, 9, 12, '#8c5434'); s.ret(x - 13, b - 14, 6, 6, '#6cc8f0'); s.ret(x + 8, b - 14, 6, 6, '#6cc8f0'); s.ret(x + 8, b - 42, 5, 9, '#a85c4c')
    return f, 54, 52, 20
def cone():
    def f(s): x = s.w / 2; b = s.h - 3; s.pol([(x - 52, b), (x - 32, b - 26), (x - 15, b - 52), (x + 13, b - 52), (x + 34, b - 24), (x + 54, b)], '#6c3c48', luz=1.2); s.pol([(x - 15, b - 52), (x + 13, b - 52), (x + 15, b - 42), (x + 7, b - 32), (x + 4, b - 43), (x - 4, b - 24), (x - 7, b - 43), (x - 14, b - 40)], '#ff8c2c', linha=0); s.eli(x - 1, b - 52, 14, 3.4, '#ffd84c'); s.brilho(x, b - 56, 26, '#ff9c3c', .4)
    return f, 116, 78, 40
def portal(c='#8c4cf0'):
    def f(s): x = s.w / 2; b = s.h - 4; s.eli(x, b - 20, 14, 20, '#d8b45c'); s.eli(x, b - 20, 10.6, 16.6, c, linha=0); s.eli(x, b - 20, 6, 11, '#5ce0ff', linha=0); s.eli(x, b - 20, 2.4, 6, '#ffffff', linha=0); s.brilho(x, b - 20, 28, c, .35)
    return f, 60, 56, 13
def cola(img, d, x, y):
    f, w, h, _ = d; s = Des(int(w), int(h)); f(s); o = s.fim().astype(np.float32); x = int(x - w / 2); y = int(y - h + 3); a0, b0 = max(0, y), max(0, x); a1, b1 = min(H, y + o.shape[0]), min(W, x + o.shape[1])
    if a1 <= a0 or b1 <= b0: return
    c = o[a0 - y:a1 - y, b0 - x:b1 - x]; a = c[..., 3:] / 255; img[a0:a1, b0:b1] = (img[a0:a1, b0:b1] * (1 - a) + c[..., :3] * a).astype(np.uint8)
VER = ['#8cd45c', '#7cc850', '#6cbc48', '#5cae44']; ARE = ['#ffeab0', '#fce09c', '#f4d488', '#eac878']; NEV = ['#ffffff', '#f0f8ff', '#e0eefc', '#cce0f4']; NEO = ['#443470', '#3c2c64', '#342658', '#2c204c']; LAV = ['#6c4450', '#5e3a48', '#523040', '#462838']; VAZ = ['#4c3c74', '#423466', '#382a58', '#2e224a']
MAPAS = [
 dict(id='campo', n=1, chao=VER, cam=['#f0d898', '#e4c884', '#d4b46c'], bor='#a87c4c', P=[[(-24, 84), (110, 84), (215, 96), (250, 165), (180, 220), (170, 280), (270, 292), (350, 235), (345, 130), (400, 68), (490, 80), (505, 165), (470, 235), (540, 285), (640, 262), (660, 170), (600, 110), (660, 60), (824, 66)]], agua=[([(560, 150), (585, 142), (605, 165), (612, 200), (585, 218), (556, 205), (548, 175)], 'a')], tuf='#4c9c3c', flor=['#ffffff', '#ffe45c', '#ff8cb8'], deco=[(casinha(), 300, 70), (arvore(), 60, 170), (arvore('#58b84c'), 96, 205), (arvore(), 55, 262), (cerej(), 305, 185), (cerej(), 700, 320), (arvore('#58b84c'), 740, 150), (arvore(), 715, 205), (arvore(), 765, 245), (rocha(), 430, 150), (moita(flor='#ff6c8c'), 120, 140), (moita(flor='#fff'), 420, 300), (moita(), 560, 60), (arvore('#58b84c'), 25, 50), (cerej(), 25, 330), (rocha(w=8, h=7), 105, 300), (moita(flor='#ffe45c'), 740, 290), (arvore(), 790, 335)]),
 dict(id='praia', n=2, chao=ARE, cam=['#d8a468', '#cc9458', '#bc8448'], bor='#8c5c38', P=[[(-24, 240), (90, 236), (150, 180), (130, 100), (190, 60), (300, 66), (330, 130), (290, 200), (330, 262), (430, 268), (480, 200), (440, 130), (480, 66), (590, 62), (630, 130), (590, 200), (640, 256), (824, 250)]], agua=[([(-60, 300), (100, 312), (240, 304), (400, 316), (560, 304), (700, 312), (860, 302), (900, 420), (-60, 420)], 'a')], tuf='#e0b868', flor=['#ffb8a0', '#ffffff', '#ff8c8c'], deco=[(palmeira(), 60, 180), (palmeira(), 85, 110), (palmeira(), 230, 150), (palmeira(), 390, 90), (barraca(), 215, 245), (barraca('#5c8cff'), 540, 250), (palmeira(), 545, 140), (palmeira(), 710, 90), (palmeira(), 735, 190), (rocha('#b8a890'), 385, 215), (rocha('#b8a890', 9, 8), 690, 150), (palmeira(), 30, 60), (palmeira(), 780, 150), (barraca('#ffb83c'), 700, 210), (rocha('#a89c94', 14, 12), 120, 338), (rocha('#a89c94', 10, 9), 660, 344)]),
 dict(id='neon', n=3, chao=NEO, cam=['#5c5484', '#544c7a', '#4c4470'], bor='#ff4cc8', P=[[(-24, 170), (120, 170), (122, 76), (300, 74), (302, 258), (178, 260), (176, 300), (440, 298), (442, 74), (570, 74), (572, 190), (660, 192), (662, 288), (824, 288)]], reto=1, agua=[], tuf='#5c4c90', flor=['#4cf0ff', '#ff4cc8'], deco=[(predio('#5c4ca8', 58, '#4cf0ff'), 60, 122), (predio('#7c4c9c', 74, '#ff6cd0'), 215, 230), (predio('#4c5cb0', 52, '#ffe45c'), 375, 128), (predio('#8c4c8c', 66, '#4cf0ff'), 375, 258), (predio('#5c4ca8', 48, '#ff6cd0'), 510, 268), (predio('#4c5cb0', 72, '#5cffb0'), 640, 132), (predio('#7c4c9c', 60, '#ffe45c'), 735, 236), (predio('#5c4ca8', 80, '#ff6cd0'), 740, 130), (placa('#ff4cc8', '#4cf0ff'), 160, 140), (placa('#4cf0ff', '#ffe45c'), 490, 130), (predio('#4c5cb0', 44, '#ff6cd0'), 70, 268), (predio('#8c4c8c', 56, '#5cffb0'), 110, 345), (placa('#5cffb0', '#ff4cc8'), 590, 262), (predio('#5c4ca8', 60, '#4cf0ff'), 20, 90), (predio('#7c4c9c', 50, '#4cf0ff'), 785, 345)]),
 dict(id='gelo', n=4, chao=NEV, cam=['#a8c4e4', '#9cb8dc', '#90acd4'], bor='#6488bc', P=[[(824, 80), (690, 78), (600, 110), (610, 190), (690, 230), (660, 288), (540, 292), (480, 230), (500, 130), (430, 70), (330, 84), (310, 160), (380, 220), (340, 290), (220, 292), (170, 220), (210, 140), (150, 74), (-24, 80)]], agua=[([(395, 130), (430, 122), (450, 150), (440, 186), (412, 192), (390, 165)], 'g'), ([(80, 150), (120, 140), (140, 175), (125, 215), (85, 210), (66, 180)], 'g')], tuf='#b8d0ec', flor=['#ffffff', '#a8d8ff'], deco=[(pinho(), 55, 130), (pinho(), 40, 250), (pinho(), 100, 282), (pinho(), 260, 80), (pinho(), 270, 215), (cristal(), 250, 180), (cristal('#a89cff'), 560, 180), (pinho(), 560, 60), (pinho(), 430, 300), (cristal('#7ce0ff', .7), 420, 240), (pinho(), 745, 160), (pinho(), 770, 220), (cristal(), 735, 300), (rocha('#a8bcd8', 13, 12), 545, 245), (pinho(), 20, 350), (pinho(), 790, 330), (pinho(), 30, 55)]),
 dict(id='vulcao', n=5, chao=LAV, cam=['#b08c84', '#a47e78', '#94706c'], bor='#38202c', P=[[(-24, 90), (90, 88), (190, 70), (260, 120), (230, 190), (290, 236), (390, 200), (460, 150), (560, 160), (600, 230), (690, 250), (824, 210)], [(-24, 270), (90, 272), (190, 296), (290, 290), (390, 262), (420, 200), (460, 150), (560, 160), (600, 230), (690, 250), (824, 210)]], agua=[([(480, 230), (530, 222), (560, 255), (570, 300), (520, 330), (460, 320), (440, 285), (450, 250)], 'l'), ([(70, 150), (130, 140), (170, 165), (165, 215), (110, 228), (66, 200)], 'l')], tuf='#7c4c54', flor=['#ff9c4c', '#ffce5c'], deco=[(cone(), 380, 118), (rocha('#7c5460', 14, 13), 330, 170), (rocha('#7c5460', 10, 9), 620, 160), (cristal('#ff7c4c', .8), 660, 190), (rocha('#8c5c60', 12, 12), 60, 60), (cristal('#ff7c4c'), 560, 90), (rocha('#7c5460', 15, 14), 680, 110), (cristal('#ffb04c', .8), 270, 60), (rocha('#7c5460', 13, 11), 640, 310), (rocha('#7c5460', 15, 15), 745, 140), (cristal('#ff7c4c'), 750, 310), (rocha('#8c5c60', 10, 9), 40, 330), (rocha('#7c5460', 9, 8), 200, 245), (cristal('#ff7c4c', .7), 40, 190)]),
 dict(id='vazio', n=6, chao=VAZ, cam=['#a898d0', '#9c8cc6', '#8c7cb8'], bor='#241848', P=[[(-24, 180), (90, 180), (150, 110), (250, 70), (380, 62), (520, 74), (620, 130), (610, 230), (500, 288), (340, 296), (210, 270), (190, 200), (270, 150), (390, 130), (500, 160), (490, 220), (390, 232), (330, 200)]], agua=[([(700, 60), (760, 50), (800, 90), (790, 160), (730, 170), (690, 120)], 'v'), ([(40, 240), (90, 230), (130, 270), (110, 330), (50, 336), (10, 290)], 'v')], tuf='#5c4c8c', flor=['#c87cff', '#7cc8ff'], deco=[(coluna(), 60, 130), (coluna(q=1), 100, 90), (coluna(), 200, 60), (tocha(), 300, 116), (tocha(), 560, 200), (coluna(), 680, 240), (coluna(q=1), 720, 280), (cristal('#c87cff'), 440, 196), (cristal('#c87cff', .8), 140, 240), (tocha('#5cc8ff'), 270, 245), (tocha('#5cc8ff'), 450, 270), (coluna(), 740, 215), (cristal('#7cc8ff', .8), 660, 90), (coluna(), 25, 70), (coluna(q=1), 660, 330), (coluna(), 765, 330), (portal('#5c1c9c'), 336, 214)])]
AG = dict(a=['#8cf0ff', '#5cd0f4', '#44b8ec', '#349cdc'], g=['#d8f8ff', '#b8ecff', '#9cdcfc', '#88ccf4'], l=['#ffe86c', '#ffb83c', '#ff8c2c', '#f06420'], v=['#180c34', '#1c1040', '#20144c', '#281a5c'])
def faz(m):
    r = np.random.default_rng(m['n'] * 7); img = np.zeros((H, W, 3), np.uint8); n1 = ruido(r, 70); n2 = ruido(r, 18, 2); pinta(img, np.ones((H, W), bool), m['chao'], np.clip((n1 * .65 + n2 * .35 - .22) * 1.8, 0, .999), .5)
    if m['id'] == 'neon': g = (Xg % 32 < 1) | (Yg % 32 < 1); img[g] = hexc('#241a40'); g = ((Xg // 32 + Yg // 32) % 7 == 0) & (Xg % 32 > 3) & (Xg % 32 < 29) & (Yg % 32 > 3) & (Yg % 32 < 29); img[g] = (img[g] * .8 + np.array(hexc('#5c4ca8')) * .2).astype(np.uint8)
    if m['id'] == 'vazio': k = 40; o = ((Yg // 20) % 2) * 20; g = ((Xg + o) % k < 1) | (Yg % 20 < 1); img[g] = (img[g] * .72).astype(np.uint8)
    Ps = []
    for P in m['P']:
        if m.get('reto'):  # cantos arredondados curtos
            Q = []; 
            for i, p in enumerate(P):
                p = np.array(p, float)
                if 0 < i < len(P) - 1: a = np.array(P[i - 1]) - p; b = np.array(P[i + 1]) - p; Q += [p + a / np.hypot(*a) * 13, p + (a / np.hypot(*a) + b / np.hypot(*b)) * 3.6, p + b / np.hypot(*b) * 13]
                else: Q.append(p)
            o = np.array(Q); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; u = np.linspace(0, s[-1], int(s[-1] // 4) + 1); Ps.append(np.stack([np.interp(u, s, o[:, 0]), np.interp(u, s, o[:, 1])], 1))
        else: Ps.append(suave(P))
    D = dist(np.vstack(Ps)); blo = D < 15; tufo = np.zeros((H, W), bool)
    for _ in range(520):  # tufos e florzinhas
        x, y = int(r.integers(2, W - 4)), int(r.integers(2, H - 4))
        if D[y, x] < 19: continue
        if r.random() < .72: [img.__setitem__((y - (q == 1), x + q), hexc(m['tuf'])) for q in (0, 1, 2)]; img[y - 1, x] = hexc(m['chao'][0]) if m['id'] != 'gelo' else hexc(m['tuf'])
        else: c = hexc(m['flor'][int(r.integers(len(m['flor'])))]); img[y, x] = c; img[y, x + 1] = c; img[y - 1, x] = c; img[y + 1, x + 1] = hexc(m['tuf'])
    ani = []
    for P, t in m['agua']:
        M = poly(P); C = AG[t]; E = np.asarray(Image.fromarray(M).convert('L').resize((W, H))); q = M.copy()
        for k, c in ((4, None), (2, None)):
            z = np.zeros_like(M)
            for dx in range(-k, k + 1, 2):
                for dy in range(-k, k + 1, 2): z |= rola(M, dy, dx) if dx * dx + dy * dy <= k * k + 1 else z
            if k == 4: img[z & ~M] = hexc({'a': '#fff0c0' if m['id'] != 'praia' else '#fff8dc', 'g': '#ffffff', 'l': '#38202c', 'v': '#6c5ca0'}[t])
            else: img[z & ~M] = hexc({'a': '#c89c64', 'g': '#88a8d0', 'l': '#241420', 'v': '#241848'}[t]) if not (m['id'] == 'praia') else hexc('#ffffff')
        pinta(img, M, C, np.clip((ruido(r, 34) - .25) * 1.9, 0, .999), .3); up = M & ~np.roll(M, 4, 0); img[up] = (img[up] * (.62 if t != 'l' else .8)).astype(np.uint8); ys, xs = np.where(M & np.roll(M, 6, 0) & np.roll(M, -4, 0) & np.roll(M, 7, 1) & np.roll(M, -7, 1)); i = r.permutation(len(ys))[:max(6, len(ys) // 700)]; ani += [[int(xs[j]), int(ys[j]), t] for j in i]; blo |= M
    # caminho
    b = D < 15.5 + (n2 - .5) * (0 if m.get('reto') else 3); img[(D < 18.5) & ~b] = (img[(D < 18.5) & ~b] * .82).astype(np.uint8); img[b] = hexc(m['bor']); c = D < 13 + (n2 - .5) * (0 if m.get('reto') else 2); pinta(img, c, m['cam'], np.clip(n2 * .75 + D / 13 * .28 - .08, 0, .999), .35); top = c & ~np.roll(c, 2, 0); img[top] = (img[top] * .84).astype(np.uint8)
    for _ in range(420):
        x, y = int(r.integers(2, W - 4)), int(r.integers(2, H - 4))
        if D[y, x] < 10: q = .86 if r.random() < .6 else 1.09; img[y, x:x + 2] = np.clip(img[y, x:x + 2] * q, 0, 255).astype(np.uint8)
    if m['id'] == 'neon':
        for P in Ps:
            for i in range(0, len(P), 6): x, y = P[i].astype(int); img[max(0, y - 1):y + 1, max(0, x - 1):max(0, x + 2)] = hexc('#4cf0ff')
    for d, x, y in sorted(m['deco'], key=lambda q: q[2]):
        e = (((Xg - x - 3) / (d[3] * 1.45)) ** 2 + ((Yg - y) / (d[3] * .55 + 2)) ** 2) < 1; img[e] = (img[e] * .72).astype(np.uint8); cola(img, d, x, y); blo |= (((Xg - x) / (d[3] + 2)) ** 2 + ((Yg - y + 4) / (d[3] * .6 + 5)) ** 2) < 1
    # grade 5x5 de lugares proibidos
    G = blo[2::5, 2::5]; bits = ''.join('%x' % int(''.join('1' if v else '0' for v in np.pad(G.reshape(-1), (0, -G.size % 4))[i:i + 4]), 2) for i in range(0, G.size, 4)); return img, Ps, bits, ani
if __name__ == '__main__':
    out = []; R = []
    for m in MAPAS: img, Ps, bits, ani = faz(m); Image.fromarray(img).quantize(96, dither=0).save('../img/mapa%d.png' % m['n'], optimize=True); R.append(img); out.append(dict(id=m['id'], P=[[int(v) for v in np.round(P[::2]).reshape(-1)] for P in Ps], g=bits, ani=ani))
    open('../js/mapas.js', 'w').write('// Gerado por atelie/mapas.py: caminhos, lugares proibidos e pontos de brilho da água.\nconst MAPAS = ' + json.dumps(out, separators=(',', ':')) + ';\n')
    F = np.vstack([np.hstack(R[i:i + 2]) for i in (0, 2, 4)]); Image.fromarray(F).save('/tmp/claude-0/s/517855248896/scratchpad/t9/mapas.png')
