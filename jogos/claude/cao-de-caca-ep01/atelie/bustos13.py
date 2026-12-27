# EP 13 — rostos grandes: o 17 abalado (l13s), o 17 com raiva (l13r), ele criança (cri13) e a mãe (mae13). As lágrimas são desenhadas no jogo (js/ep13.js).
from bustos7 import *
import bustos6
_cab, _tra, _olh, _sob, _boc = bustos6.cabeca6, bustos6.tras6, bustos6.olhos6, bustos6.sobr6, bustos6.boca6
L8 = BU7['l8']
BU13 = {'l13': {**L8}, 'l13s': {**L8, 'mol': 1}, 'l13r': {**L8, 'raiva': 1, 'pele': '#eac4b0', 'olho': '#7c9cbc'},
  'cri13': dict(pele='#f0d6c4', D=1, w=17.6, qx=10.6, b='camiseta', c='#c2a878', olho='#6c88a8', sob='#33303a', gsob=1.6, cab='menino', h='#25242e', forte=.74, frio=1, cri=1),
  'mae13': dict(pele='#f0d4c0', D=-1, w=17.4, qx=8.8, b='camiseta', c='#a4604a', olho='#6c88a8', sob='#2c2a34', gsob=1.6, cab='longo', h='#282530', fem=1, forte=.86)}
def cabeca13(sp, v):
    c = sp.get('cab')
    if c == 'menino':  # a mesma franja escura, mais cheia e bagunçada
        s = _cab({**sp, 'cab': 'franja'}, v); D = sp['D']; x, y = CX, CY; f = D * v * 5.6; e = x + f * .4; h = sp['h']
        for a, b, p, q in ((-9, -34, -13, -42), (-2, -37, 1, -45), (6, -36, 12, -41), (12, -32, 20, -34)): s.pol([(e + a - 3, y + b + 3), (e + p, y + q), (e + a + 4, y + b + 3)], h, linha=0)
        [s.eli(x + f + d * 10.4, y + 9, 3.8, 2, '#e8a898', linha=0, chapado=1) for d in (-1, 1)]; return s
    if c == 'longo':  # risca ao meio, fios soltos e uma presilha
        s = _cab({**sp, 'cab': None, 'h': None}, v); D = sp['D']; w = sp['w']; h = sp['h']; hc = cla(h, .24); x, y = CX, CY; dx = D * v; f = dx * 5.6; e = x + f * .4
        s.pol([(e, y - 26), (e - 8, y - 22), (e - 14.6, y - 11), (x - w + 1.4, y + 4), (x - w - .6, y + 20), (x - w - 5, y + 24), (x - w - 6.4, y + 2), (x - w - 4.4, y - 17), (x - 14, y - 34), (x, y - 39), (x + 14, y - 34), (x + w + 4.4, y - 17), (x + w + 6.4, y + 2), (x + w + 5, y + 24), (x + w + .6, y + 20), (x + w - 1.4, y + 4), (e + 14.6, y - 11), (e + 8, y - 22)], h, suave=0)
        [s.lin(P, 1.2, hc, linha=0) for P in ([(e - 1, y - 36), (e - 10, y - 28), (x - w - 1, y - 12), (x - w - 3, y + 10)], [(e + 2, y - 36), (e + 11, y - 28), (x + w + 1, y - 12), (x + w + 3, y + 10)], [(e - 3, y - 31), (e - 11, y - 21), (x - w + .6, y - 6)], [(e + 4, y - 31), (e + 12, y - 21), (x + w - .6, y - 6)])]
        s.lin([(x - D * (w + 1), y - 18), (x - D * (w - 6), y - 24)], 3, '#d8a050'); return s
    s = _cab(sp, v)
    if sp.get('raiva'):  # testa franzida, sulcos do nariz e do maxilar, uma mecha fora do lugar
        D = sp['D']; x, y = CX, CY; dx = D * v; f = dx * 5.6; pl = sp['pele']; w = sp['w']; q = esc(pl, .34); X = x + f
        [s.lin([(X + d * 1.6, y - 11.5), (X + d * 2.4, y - 7)], 1.3, q, linha=0) for d in (-1, 1)]; s.lin([(X - 7, y - 14.6), (X, y - 13.2), (X + 7, y - 14.6)], 1, esc(pl, .22), linha=0)
        [s.lin([(X + d * 5, y + 7.6), (X + d * 8.6, y + 12), (X + d * 9, y + 16)], 1.3, q, linha=0) for d in (-1, 1)]; [s.lin([(x + d * (w - 4) + f * .7, y + 9), (x + d * (w - 7) + f * .8, y + 15), (x + d * (w - 9) + f * .8, y + 17)], 1.6, esc(pl, .24), linha=0) for d in (-1, 1)]
        [s.eli(X + d * 9.6, y + 6.4, 5, 2.6, '#d89484', linha=0, chapado=1) for d in (-1, 1)]; [s.lin([(X + d * 9 - 4.6, y + 5), (X + d * 9, y + 6.4), (X + d * 9 + 4.6, y + 5)], 1.4, '#a85c58', linha=0) for d in (-1, 1)]
        e = x + f * .4; s.pol([(e + D * 3, y - 22), (e + D * 8, y - 8), (e + D * 9.6, y - 20)], sp['h'], linha=0)
        s.lin([(x - D * (w - 6), y - 21), (x - D * (w - 4), y - 17), (x - D * (w - 7), y - 13)], 1.1, esc(pl, .2), linha=0)
    return s
def tras13(sp, v):
    if sp.get('cab') != 'longo': return _tra(sp, v)
    s = novo(); x, y = CX, CY; dx = sp['D'] * v; h = esc(sp['h'], .12); s.pol([(x - 20, y - 16), (x - 26, y + 14), (x - 28, y + 44), (x - 23, y + 70), (x - 15, y + 60), (x - 9, y + 40), (x + 9, y + 40), (x + 15, y + 62), (x + 23, y + 68), (x + 28, y + 42), (x + 26, y + 14), (x + 20, y - 16)], h, suave=0); [s.lin([(x + d * 21, y + 4), (x + d * 23, y + 34), (x + d * 20, y + 58)], 1.3, cla(sp['h'], .2), linha=0) for d in (-1, 1)]; return s
def olhos13(sp, v, m):
    g = sp.get; D = g('D'); f = D * v * 5.6
    if g('cri'):  # olhos grandes de criança
        s = novo()
        for d in (-1, 1):
            X = round(CX + f + d * (8.6 - (.8 if d == D else 0) * v)); Y = CY + 2
            if m == 'fecha': [s.px(X + i, Y + 2 + (0 if abs(i) > 2 else 1), '#1c1218') for i in range(-5, 6)]; continue
            al = {'frente': 7, 'lado': 7, 'meio': 4, 'firme': 5}[m]; y0 = Y + 4 - al; q = D * 2 if m == 'lado' else 0
            for j in range(al): [s.px(X + i, y0 + j, '#f8f4f0' if j else '#dcd2d4') for i in range(-4, 5) if not (abs(i) == 4 and j in (0, al - 1))]
            for j in range(al): [s.px(X + q + i, y0 + j, g('olho') if j > 0 else '#3c4c60') for i in range(-2, 3) if not (abs(i) == 2 and j == al - 1)]
            for j in range(1, max(2, al - 2)): [s.px(X + q + i, y0 + j, '#181620') for i in (-1, 0, 1)]
            s.px(X + q - 1, y0 + 1, '#ffffff'); s.px(X + q, y0 + 1, '#ffffff'); s.px(X + q + 1, y0 + al - 2, '#b8d0e4'); [s.px(X + i, y0 - 1, '#1c1218') for i in range(-4, 5)]; s.px(X + d * 5, y0, '#1c1218')
        return s
    s = _olh({**sp, 'arr': 1} if g('raiva') else sp, v, 'lado' if g('raiva') and m == 'lado' else m)
    if g('raiva') or g('mol'):  # olhos molhados; com raiva, a borda vermelha
        for d in (-1, 1):
            X = round(CX + f + d * (8.4 - (.8 if d == D else 0) * v)); Y = round(CY)
            if m == 'fecha': s.lin([(X - 4, Y + 3), (X, Y + 4), (X + 4, Y + 3)], 1, '#c87c74' if g('raiva') else '#c8e4f4', linha=0); continue
            c = '#c05c54' if g('raiva') else '#d89c94'; [s.px(X + i, Y + 4, c) for i in range(-3, 4)]; s.px(X - D * 4, Y + 2, c)
            [s.px(X + i, Y + 3, '#d4ecfa') for i in (-3, -2, 2, 3)]; s.px(X + 1, Y, '#ffffff')
    return s
def sobr13(sp, v, m):
    g = sp.get; D = g('D'); f = D * v * 5.6
    if not (g('raiva') or g('mol')): return _sob(sp, v, m)
    s = novo()
    for d in (-1, 1):
        a = CX + f + d * 3.2; b = CX + f + d * (14 - (1.4 if d == D else 0) * v); y = CY - 7.6
        if g('raiva'): i, j, e = {'calma': (2.4, -3), 'ergue': (.6, -4.6), 'franze': (4, -3.6)}[m] + (3.1,)
        else: i, j, e = {'calma': (-2, .4), 'ergue': (-4.6, .8), 'franze': (-1.4 if d == D else 1, 1)}[m] + (2.2,)
        s.lin([(a, y + i), ((a + b) / 2, y + (i + j) / 2 - (1.2 if g('raiva') else .5)), (b, y + j + .8)], [e, e * .55], g('sob'), linha=0)
    return s
def boca13(sp, v, m):
    g = sp.get; D = g('D'); x = CX + D * v * 6.2; y = CY + 15.4
    if g('raiva'):  # dentes cerrados; ao gritar, a boca abre de verdade
        s = novo(); l2 = '#a8504c'; B = {'fecha': (6.6, 1.9), 'pouco': (6.8, 2.6), 'abre': (6.6, 5.4), 'larga': (8.4, 4.4), 'redonda': (5.4, 5)}[m]; w, a = B
        s.eli(x, y + a * .5, w + .9, a + 1, l2, linha=0, chapado=1); s.eli(x, y + a * .5, w, a, '#3c1018', linha=0, chapado=1)
        if m in ('fecha', 'pouco'): s.eli(x, y + a * .5, w - .4, a - .3, '#f2ece6', linha=0, chapado=1); s.lin([(x - w + 1, y + a * .5), (x + w - 1, y + a * .5)], .9, '#7c5c5c', linha=0); [s.lin([(x + q, y - a * .3), (x + q, y + a * 1.2)], .7, '#b09c98', linha=0) for q in (-4, -2, 0, 2, 4)]
        else: s.lin([(x - w * .7, y - a * .28), (x + w * .7, y - a * .28)], 2.2, '#f6f0ea', linha=0); s.lin([(x - w * .5, y + a * 1.24), (x + w * .5, y + a * 1.24)], 1.5, '#e4d8d0', linha=0); s.eli(x, y + a * .9, w * .5, a * .3, '#a04848', linha=0, chapado=1)
        return s
    if g('mol') and m == 'fecha': s = novo(); r = esc(g('pele'), .4); s.lin([(x - 5.4, y + 1.8), (x - 2, y + .4), (x + 2, y + .3), (x + 5.4, y + 1.6)], 1.4, r, linha=0); s.lin([(x - 2.8, y + 3.4), (x + 2.8, y + 3.4)], 1.4, '#c8948c', linha=0); return s
    if g('cri'):
        s = novo()
        if m == 'fecha': s.lin([(x - 4.4, y - 1.6), (x - 2, y), (x + 2, y), (x + 4.4, y - 1.6)], 1.3, '#a85c54', linha=0); return s
        w, a = {'pouco': (3.4, 1.4), 'abre': (4.2, 3), 'larga': (5.4, 2.6), 'redonda': (2.8, 2.6)}[m]; s.eli(x, y, w, a, '#6c2830', linha=0, chapado=1); s.lin([(x - w * .5, y - a * .5), (x + w * .5, y - a * .5)], 1.2, '#f6f0ea', linha=0); return s
    if g('fem') and m == 'fecha' and g('cab') == 'longo': s = novo(); s.lin([(x - 5.4, y - 1), (x - 2.4, y + .8), (x + 2.4, y + .8), (x + 5.4, y - 1)], 1.6, '#b0504c', linha=0); s.lin([(x - 2.4, y + 2.8), (x + 2.4, y + 2.8)], 1.3, '#c87c70', linha=0); return s
    return _boc(sp, v, m)
bustos6.cabeca6, bustos6.tras6, bustos6.olhos6, bustos6.sobr6, bustos6.boca6 = cabeca13, tras13, olhos13, sobr13, boca13
if __name__ == '__main__':
    import sys; G_, F = bustos6.grava(BU13, 'bustos13'); Z = Image.new('RGBA', (190 * 5, 170 * 3), (110, 100, 108, 255))
    for i, e in enumerate(BU13):
        b = i * 8; fb = i * 39
        for r, (v, ol, so, bo) in enumerate(((2, 1, 2, 0), (0, 4, 0, 2), (2, 2, 1, 1))):
            X, Y = i * 190, r * 170; [Z.alpha_composite(Image.fromarray(q), (X, Y)) for q in (G_[b + 5 + v], G_[b], G_[b + 1 + v])]; [Z.alpha_composite(Image.fromarray(F[k]), (X + FX, Y + FY)) for k in (fb + v * 5 + ol, fb + 15 + v * 3 + so, fb + 24 + v * 5 + bo)]
    Z.resize((Z.width * 2, Z.height * 2), 0).convert('RGB').save(sys.argv[1] if len(sys.argv) > 1 else 'bu13.png')
