# Mapas e móveis vistos de cima (3/4). Também grava paredes e móveis sólidos em motor/dados/dados.js
from cenas import luz, cidade, fogo
from bonecos import PO, E_, W as BW, H as BH
from pixel import *
import random, json, sys
O = '/tmp/claude-0/s/517855248896/scratchpad/'; SOL = {}
m_ = lambda c, k: tuple(mist(hexc(c), (255, 240, 220) if k > 0 else (12, 8, 24), abs(k)))
def novo(w, h, c): im = Image.new('RGB', (w, h), hexc(c)); return im, ImageDraw.Draw(im)
def xadrez(g, x0, y0, x1, y1, a, b, n=22, j=None):
    for i, y in enumerate(range(y0, y1, n)):
        for k, x in enumerate(range(x0, x1, n)): c = a if (i + k) % 2 else b; g.rectangle([x, y, min(x + n, x1) - 1, min(y + n, y1) - 1], fill=hexc(c)); g.line([(x, y), (min(x + n, x1) - 2, y)], fill=m_(c, .16)); g.line([(x, min(y + n, y1) - 1), (min(x + n, x1) - 1, min(y + n, y1) - 1)], fill=m_(c, -.16))
def porta2(g, x, y, c='#8c8c98', olho=1):  # porta dupla na parede de cima; y = pé da parede
    g.rectangle([x - 24, y - 52, x + 24, y], fill=hexc('#2c1a1c')); g.rectangle([x - 21, y - 49, x + 21, y], fill=hexc(c)); g.line([(x, y - 49), (x, y)], fill=m_(c, -.5), width=2); g.line([(x - 21, y - 49), (x + 21, y - 49)], fill=m_(c, .4)); g.rectangle([x - 21, y - 10, x + 21, y - 1], fill=m_(c, -.25))
    if olho: [(g.ellipse([X - 6, y - 42, X + 6, y - 30], fill=m_(c, -.6)), g.ellipse([X - 4, y - 40, X + 4, y - 32], fill=hexc('#ffe8b0'))) for X in (x - 11, x + 11)]
def borda(g, w, h, c, porta=None, l=12, b=14):  # paredes laterais e de baixo vistas por cima
    for q in ([0, 0, l, h], [w - l - 1, 0, w, h]): g.rectangle(q, fill=hexc(c))
    g.line([(l, 0), (l, h)], fill=m_(c, -.5)); g.line([(w - l - 1, 0), (w - l - 1, h)], fill=m_(c, .3))
    for a, z in ([(0, w)] if not porta else [(0, porta[0]), (porta[1], w)]): g.rectangle([a, h - b, z, h], fill=hexc(c)); g.line([(a, h - b), (z, h - b)], fill=m_(c, .35)); g.line([(a, h - b + 1), (z, h - b + 1)], fill=m_(c, .15))
def restaurante():
    w, h, P = 600, 470, 96; r = random.Random(4); im, g = novo(w, h, '#a87c58'); xadrez(g, 0, P, w, h, '#c4a486', '#a4846a')
    for q in ([268, 262, 332, h], [268, 240, 552, 290], [496, P, 552, 290]): g.rectangle(q, fill=hexc('#742434'))
    for q in ([271, 290, 329, h], [271, 243, 549, 287], [499, P, 549, 287]): g.rectangle(q, fill=hexc('#742434'), outline=hexc('#c49a58'))
    g.rectangle([273, 245, 327, h], fill=hexc('#742434')); g.rectangle([273, 245, 547, 285], fill=hexc('#742434')); g.rectangle([501, P, 547, 285], fill=hexc('#742434'))
    [g.polygon([(x, y), (x + 5, y - 4), (x + 10, y), (x + 5, y + 4)], outline=hexc('#983c50')) for x, y in [(295, y) for y in range(265, h, 24)] + [(x, 265) for x in range(319, 540, 24)] + [(519, y) for y in range(121, 262, 24)]]
    for y in range(0, P): g.line([(0, y), (w, y)], fill=mist(hexc('#4c2c2c'), hexc('#a87854'), min(1, y / 70)))
    g.rectangle([0, 0, w, 9], fill=hexc('#2c1a20')); g.line([(0, 10), (w, 10)], fill=hexc('#c49a58')); g.rectangle([0, 78, w, P - 1], fill=hexc('#5c382c')); g.line([(0, 78), (w, 78)], fill=hexc('#a8744c')); g.line([(0, P - 1), (w, P - 1)], fill=hexc('#24141a')); [g.rectangle([x + 3, 82, x + 25, 92], outline=hexc('#7c4c38')) for x in range(0, w, 30)]
    for x in (52, 162, 272, 382):  # janelas
        g.rectangle([x - 2, 20, x + 56, 74], fill=hexc('#3c2424')); g.rectangle([x, 22, x + 54, 72], fill=hexc('#16203e')); cidade(g, x, 26, x + 54, 72, r); g.line([(x + 27, 22), (x + 27, 72)], fill=hexc('#5c3c30'), width=2); g.line([(x, 42), (x + 54, 42)], fill=hexc('#5c3c30'))
        for s in (-1, 1): [g.rectangle([x + 27 + s * (33 - k * 3) - 1, 18, x + 27 + s * (33 - k * 3) + 2, 78 - k * 6], fill=hexc(('#7c2434', '#5c1828', '#94303c')[k % 3])) for k in range(5)]
        g.rectangle([x - 9, 15, x + 63, 19], fill=hexc('#c49a58')); g.line([(x - 9, 15), (x + 63, 15)], fill=hexc('#f0d090'))
    for x in (28, 140, 250, 360, 470, 578): g.rectangle([x - 7, 10, x + 7, P], fill=hexc('#b49878')); g.rectangle([x - 7, 10, x - 3, P], fill=hexc('#dcc4a0')); g.rectangle([x + 4, 10, x + 7, P], fill=hexc('#84684c')); g.rectangle([x - 9, P - 9, x + 9, P + 2], fill=hexc('#c4a884')); g.line([(x - 9, P - 9), (x + 9, P - 9)], fill=hexc('#f0dcb8')); g.rectangle([x - 9, 10, x + 9, 15], fill=hexc('#c49a58'))
    porta2(g, 524, P); borda(g, w, h, '#5c382c', (262, 338)); g.rectangle([262, h - 14, 338, h], fill=hexc('#8c3040')); [g.rectangle([x - 5, h - 26, x + 5, h], fill=hexc('#b49878')) for x in (262, 338)]
    for x, y in ((130, 210), (130, 340), (300, 180), (460, 370), (460, 200), (300, 380)): luz(im, x, y, 80, 60, '#ffd090', .26)
    luz(im, 524, 70, 40, 60, '#ffe8b8', .25); SOL['restaurante'] = dict(w=w, h=h, s=[[0, 0, 500, P], [548, 0, w, P], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 16, 262, h], [338, h - 16, w, h], [500, 0, 548, P - 8], [262, h - 4, 338, h]]); return im
def cozinha():
    w, h, P = 520, 390, 104; r = random.Random(7); im, g = novo(w, h, '#94a8b0'); xadrez(g, 0, P, w, h, '#a4b2b8', '#84939c', 24)
    for y in range(0, P): g.line([(0, y), (w, y)], fill=mist(hexc('#2c3844'), hexc('#94a8b0'), min(1, y / 60)))
    for y in range(12, P, 6): [g.line([(x + (y // 6 % 2) * 5, y), (x + (y // 6 % 2) * 5, y + 5)], fill=tuple(int(v * .88) for v in im.getpixel((x + 3, y)))) for x in range(0, w, 10)]; g.line([(0, y), (w, y)], fill=tuple(int(v * .88) for v in im.getpixel((3, y))))
    g.rectangle([0, 0, w, 9], fill=hexc('#28303c')); g.polygon([(150, 14), (370, 14), (384, 36), (136, 36)], fill=hexc('#6c7884')); g.rectangle([136, 36, 384, 41], fill=hexc('#c4d0d4')); g.line([(150, 14), (370, 14)], fill=hexc('#b0bcc4')); g.line([(136, 42), (384, 42)], fill=hexc('#3c4450'))
    for a, b in ((22, 122), (398, 498)):
        g.line([(a, 24), (b, 24)], fill=hexc('#3c4450'), width=2)
        for x in range(a + 6, b, 18): q = r.choice([5, 6, 7]); c = r.choice(['#a86444', '#4c5460', '#8c98a0']); g.line([(x, 25), (x, 34)], fill=hexc('#3c4450')); g.ellipse([x - q, 34, x + q, 34 + 2 * q], fill=hexc('#242a34')); g.ellipse([x - q + 1, 35, x + q - 1, 33 + 2 * q], fill=hexc(c)); g.ellipse([x - q + 3, 37, x + q - 3, 31 + 2 * q], fill=m_(c, -.3))
    def bal(x0, y0, x1, y1, c='#b4c0c8', f='#6c7884', alt=24): g.rectangle([x0, y0, x1, y1], fill=hexc(c)); g.rectangle([x0, y0, x1, y0 + 1], fill=m_(c, .5)); g.rectangle([x0, y1, x1, y1 + alt], fill=hexc(f)); g.line([(x0, y1), (x1, y1)], fill=hexc('#3c4450')); [(g.rectangle([x, y1 + 3, min(x1, x + 26) - 3, y1 + alt - 3], outline=m_(f, -.35)), g.line([(x + 6, y1 + 7), (min(x1, x + 26) - 9, y1 + 7)], fill=hexc('#d0dce0'))) for x in range(x0 + 3, x1 - 10, 27)]
    bal(14, 74, 128, 98); bal(392, 74, 506, 98); g.rectangle([132, 70, 388, 98], fill=hexc('#3c444c')); g.line([(132, 70), (388, 70)], fill=hexc('#8c98a0'))
    for x in range(134, 386, 51):  # fogões vistos de cima e o forno na frente
        [(g.ellipse([X - 8, 75, X + 8, 87], fill=hexc('#1c1c24')), g.ellipse([X - 6, 77, X + 6, 85], outline=hexc('#58a8e8'))) for X in (x + 13, x + 36)]; g.ellipse([x + 4, 66, x + 22, 80], fill=hexc('#5c6874')); g.ellipse([x + 5, 66, x + 21, 77], fill=hexc('#c4d0d4')); g.ellipse([x + 7, 68, x + 19, 75], fill=hexc(r.choice(['#a84830', '#c89040', '#5c7c44']))); g.rectangle([x, 98, x + 48, 122], fill=hexc('#4c545c')); g.rectangle([x + 6, 104, x + 42, 119], fill=hexc('#1c1c24')); g.rectangle([x + 8, 106, x + 40, 117], fill=hexc('#8c3c20')); g.rectangle([x + 8, 112, x + 40, 117], fill=hexc('#d87834')); [g.rectangle([q, 100, q + 3, 102], fill=hexc('#d0dce0')) for q in (x + 8, x + 22, x + 36)]
    for x, c in ((24, '#a83c34'), (34, '#d89038'), (44, '#5c8c4c'), (410, '#5c8c4c'), (420, '#a83c34'), (431, '#e8dcc0')): g.ellipse([x, 80, x + 9, 89], fill=m_(c, -.4)); g.ellipse([x, 79, x + 8, 87], fill=hexc(c)); g.point((x + 2, 81), fill=hexc('#fff0d8'))
    g.rectangle([66, 78, 104, 92], fill=hexc('#a87848')); g.line([(66, 78), (104, 78)], fill=hexc('#d0a470')); g.line([(78, 85), (94, 85)], fill=hexc('#d8e4ec'), width=2); g.rectangle([452, 76, 490, 92], fill=hexc('#7c8c98')); g.rectangle([455, 79, 487, 90], fill=hexc('#4c6878'))
    borda(g, w, h, '#4c5864', (226, 294)); g.rectangle([226, h - 14, 294, h], fill=hexc('#788890')); [luz(im, x, 150, 100, 90, '#e8f8ff', .2) for x in (110, 260, 410)]; [luz(im, x + 24, 128, 34, 26, '#ff9848', .34) for x in range(134, 386, 51)]; luz(im, 260, 250, 230, 130, '#e8f4f8', .1)
    SOL['cozinha'] = dict(w=w, h=h, s=[[0, 0, w, 124], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 16, 226, h], [294, h - 16, w, h], [226, h - 4, 294, h]]); return im
def servico():
    w, h, P = 440, 240, 92; im, g = novo(w, h, '#5c7068'); xadrez(g, 0, P, w, h, '#74867e', '#64766e', 24)
    for y in range(0, P): g.line([(0, y), (w, y)], fill=mist(hexc('#1c2422'), hexc('#5c7468'), min(1, y / 70)))
    g.rectangle([0, 62, w, P - 1], fill=hexc('#3c4c48')); g.line([(0, 62), (w, 62)], fill=hexc('#8ca49c')); [g.line([(x, 63), (x, P)], fill=hexc('#344440')) for x in range(0, w, 14)]
    for y, c in ((10, '#6c7c78'), (18, '#8c5c40')): g.rectangle([0, y, w, y + 4], fill=hexc(c)); g.line([(0, y), (w, y)], fill=hexc('#a8b8b0')); [g.rectangle([x, y - 1, x + 3, y + 5], fill=hexc('#4c5854')) for x in range(24, w, 70)]
    g.rectangle([92, 38, 128, P], fill=hexc('#24302c')); g.rectangle([95, 41, 125, P], fill=hexc('#7c8c84')); g.rectangle([100, 46, 120, 66], outline=hexc('#5c6c64')); g.rectangle([118, 70, 121, 75], fill=hexc('#d8c068')); g.rectangle([94, 28, 126, 35], fill=hexc('#d8dcd0')); [g.line([(x, 31), (x, 32)], fill=hexc('#344440')) for x in range(98, 124, 3)]; porta2(g, 350, P)
    borda(g, w, h, '#2c3834'); [(luz(im, x, 40, 80, 60, '#d8f8e4', .3), luz(im, x, 160, 90, 70, '#d8f8e4', .24)) for x in (110, 330)]; SOL['servico'] = dict(w=w, h=h, s=[]); return im
def galpao():
    w, h, P = 440, 320, 92; im, g = novo(w, h, '#585e68'); xadrez(g, 0, P, w, h, '#646a74', '#5a606a', 32)
    for y in range(0, P): g.line([(0, y), (w, y)], fill=mist(hexc('#14161c'), hexc('#484e58'), min(1, y / 80)))
    [g.line([(x, 0), (x, P)], fill=hexc('#24282e')) for x in range(0, w, 44)]; g.rectangle([0, 66, w, 72], fill=hexc('#742430')); g.rectangle([176, 18, 264, 58], fill=hexc('#14161c')); g.rectangle([179, 21, 261, 55], fill=hexc('#742430'))
    for k, ch in enumerate(('0110 1001 1000 1000 0110', '0110 1001 1000 1000 0110', '0110 1001 1111 1001 1001')):
        for a, l in enumerate(ch.split()): [g.rectangle([188 + k * 24 + b * 4, 26 + a * 5, 191 + k * 24 + b * 4, 30 + a * 5], fill=hexc('#e4dcd4')) for b, v in enumerate(l) if v == '1']
    g.rectangle([40, 116, w - 40, h - 30], outline=hexc('#8c3440'), width=2); borda(g, w, h, '#24282e'); [luz(im, x, y, 70, 60, '#ffe8c0', .3) for x in (90, 220, 350) for y in (150, 240)]; SOL['galpao'] = dict(w=w, h=h, s=[]); return im
def rua():  # quarteirões à noite: 3 avenidas em pé e 3 deitadas
    w, h = 1400, 1200; r = random.Random(11); im, g = novo(w, h, '#3c4054'); VS, HS = (240, 640, 1040), (200, 560, 920); L = 120; S = []
    for _ in range(9000): g.point((r.randrange(w), r.randrange(h)), fill=hexc(r.choice(['#444860', '#34384a'])))
    for v in VS: [g.rectangle([v + 58, y, v + 61, y + 12], fill=hexc('#b09c6c')) for y in range(4, h, 28)]
    for q in HS: [g.rectangle([x, q + 58, x + 12, q + 61], fill=hexc('#b09c6c')) for x in range(4, w, 28)]
    for v in VS:
        for q in HS:
            g.rectangle([v + 20, q + 18, v + 100, q + 102], fill=hexc('#3c4054'))
            for k in range(5): [g.rectangle([v + 22 + k * 16, a, v + 30 + k * 16, a + 11], fill=hexc('#a8a8b4')) for a in (q + 3, q + 106)]; [g.rectangle([a, q + 22 + k * 16, a + 11, q + 29 + k * 16], fill=hexc('#a8a8b4')) for a in (v + 3, v + 106)]
    XS = [(0, 240), (360, 640), (760, 1040), (1160, 1400)]; YS = [(0, 200), (320, 560), (680, 920), (1040, 1200)]; TC = ['#544c60', '#4c5464', '#5c4c50', '#4a5058']; FC = ['#7c5448', '#5c6478', '#84705c', '#6c4c58']; k = 0
    for y0, y1 in YS:
        for x0, x1 in XS:
            g.rectangle([x0, y0, x1, y1], fill=hexc('#6c6c7c')); [g.line([(x, y0), (x, y1)], fill=hexc('#5c5c6c')) for x in range(x0, x1, 16)]; [g.line([(x0, y), (x1, y)], fill=hexc('#5c5c6c')) for y in range(y0, y1, 16)]; g.rectangle([x0, y0, x1, y1], outline=hexc('#9494a4'))
            a, b, c, d = x0 + (18 if x0 else 0), y0 + (14 if y0 else 0), x1 - (18 if x1 < w else 0), y1 - (20 if y1 < h else 0); f = d - 58 if y1 < h else d; tc, fc = TC[k % 4], FC[(k * 3 + 1) % 4]; k += 1
            g.rectangle([a, b, c, f], fill=hexc(tc)); g.rectangle([a, b, c, f], outline=m_(tc, .3), width=3); g.rectangle([a + 4, b + 4, c - 4, f - 4], outline=m_(tc, -.3), width=2)
            for _ in range(3):  # caixas de ar e claraboias no telhado
                X, Y = r.randrange(a + 14, c - 50), r.randrange(b + 14, max(b + 15, f - 44)); t = r.random()
                if t < .5: g.rectangle([X, Y, X + 30, Y + 18], fill=m_('#8c94a0', -.1)); g.rectangle([X, Y + 18, X + 30, Y + 27], fill=m_('#8c94a0', -.4)); g.ellipse([X + 5, Y + 2, X + 19, Y + 15], fill=hexc('#3c4450')); g.line([(X + 6, Y + 8), (X + 18, Y + 8)], fill=hexc('#a0a8b4'))
                else: g.rectangle([X, Y, X + 34, Y + 22], fill=m_(tc, -.45)); g.rectangle([X + 2, Y + 2, X + 32, Y + 20], fill=hexc('#c89c54' if t < .8 else '#38445c')); g.line([(X + 17, Y + 2), (X + 17, Y + 20)], fill=m_(tc, -.45))
            if y1 < h:  # fachada
                g.rectangle([a, f, c, d], fill=hexc(fc)); g.line([(a, f), (c, f)], fill=m_(fc, .4)); [g.line([(a, y), (c, y)], fill=m_(fc, -.14)) for y in range(f + 5, d, 5)]; rest = x0 == 0 and y0 == 680
                for X in range(a + 10, c - 20, 26): lit = r.random() < .45; g.rectangle([X, f + 8, X + 14, f + 24], fill=m_(fc, -.6)); g.rectangle([X + 1, f + 9, X + 13, f + 23], fill=hexc('#e8b860' if lit else '#2c344c')); g.line([(X + 7, f + 9), (X + 7, f + 23)], fill=m_(fc, -.6))
                px = 120 if rest else (a + c) // 2 + r.randrange(-50, 50); g.rectangle([px - 12, d - 30, px + 12, d], fill=hexc('#241820')); g.rectangle([px - 10, d - 28, px + 10, d], fill=hexc('#8c2c3c' if rest else r.choice(['#3c5c5c', '#5c3c34', '#44486c']))); g.point((px + 6, d - 14), fill=hexc('#f0d090'))
                if rest: [g.polygon([(px - 34 + q * 14, d - 38), (px - 20 + q * 14, d - 38), (px - 22 + q * 14, d - 26), (px - 36 + q * 14, d - 26)], fill=hexc('#a83444' if q % 2 else '#ece4d8')) for q in range(5)]
                elif r.random() < .7: X = px + 22; g.rectangle([X, d - 26, min(c - 4, X + 44), d - 4], fill=hexc('#241820')); g.rectangle([X + 2, d - 24, min(c - 6, X + 42), d - 6], fill=hexc(r.choice(['#e8c070', '#70b8b8', '#c87888']))); g.rectangle([X - 2, d - 32, min(c - 2, X + 46), d - 26], fill=hexc(r.choice(['#a83444', '#345c6c', '#6c4c84'])))
            S.append([a, b, c, d])
    A = np.array(im, float); A = A * .74 + np.array([8, 6, 26]); im = Image.fromarray(A.clip(0, 255).astype(np.uint8)); PT = []
    for v in VS:
        for q in HS:
            for x, y in ((v - 8, q - 8), (v + 128, q + 128)): PT.append([x, y])
    for v in (500, 900): [PT.append([v, q - 8]) for q in HS]
    for x, y in PT: luz(im, x, y + 8, 92, 74, '#ffc878', .4)
    for x, y in ((120, 930), (500, 552), (900, 912), (1200, 552)): luz(im, x, y, 70, 44, '#ffd090', .26)
    luz(im, 700, 20, 90, 90, '#000010', .0); SOL['rua'] = dict(w=w, h=h, s=S, postes=PT); return im
OW, OH = 128, 104
def objetos():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#14101c'), s)
    def mesa(s, ag=0): s.eli(ax, ay - 1, 17, 6, '#4c3428'); s.pol([(ax - 27, ay - 22), (ax + 27, ay - 22), (ax + 28, ay - 9), (ax + 20, ay - 4), (ax + 10, ay - 7), (ax, ay - 2), (ax - 10, ay - 7), (ax - 20, ay - 4), (ax - 28, ay - 9)], '#d8d0d0'); s.eli(ax, ay - 22, 28, 14, '#f8f4f0'); [(s.eli(ax + q, ay - 22, 7, 4, '#ccd4dc'), s.eli(ax + q, ay - 22, 4, 2.2, '#f4f8fa', linha=0)) for q in (-16, 16)]; s.lin([(ax, ay - 24), (ax, ay - 33)], 2.2, '#e8e0c8'); s.lin([(ax, ay - 34), (ax, ay - 37)], 1.6, '#ffb040', linha=0); s.brilho(ax, ay - 36, 13, '#ffc060', .4); s.lin([(ax - 6, ay - 28), (ax - 6, ay - 24)], .8, '#c8d8e8', linha=0); s.eli(ax - 6, ay - 30, 2.2, 2.8, '#b8d4e4' if ag else '#a8283c')
    Q('mesa', mesa, [-26, -20, 26, -2]); Q('mesa2', lambda s: mesa(s, 1), [-26, -20, 26, -2])
    Q('cadeira', lambda s: (s.lin([(ax - 7, ay - 10), (ax - 7, ay)], 2.4, '#5c3828'), s.lin([(ax + 7, ay - 10), (ax + 7, ay)], 2.4, '#5c3828'), s.pol([(ax - 9, ay - 16), (ax + 9, ay - 16), (ax + 9, ay - 8), (ax - 9, ay - 8)], '#8c2c3c'), s.pol([(ax - 11, ay - 9), (ax - 7, ay - 9), (ax - 7, ay - 31), (ax - 11, ay - 32)], '#6c4430')), [-9, -10, 9, 0])
    Q('balcao', lambda s: (s.pol([(ax - 22, ay - 24), (ax + 22, ay - 24), (ax + 20, ay), (ax - 20, ay)], '#6c4030'), s.pol([(ax - 24, ay - 36), (ax + 24, ay - 36), (ax + 24, ay - 24), (ax - 24, ay - 24)], '#a87448'), s.pol([(ax - 9, ay - 34), (ax + 9, ay - 34), (ax + 9, ay - 27), (ax - 9, ay - 27)], '#ece4d4'), s.eli(ax, ay - 11, 6, 6, '#c49a58')), [-22, -20, 22, 0])
    Q('vaso', lambda s: (s.pol([(ax - 9, ay - 14), (ax + 9, ay - 14), (ax + 7, ay), (ax - 7, ay)], '#a86848'), [s.eli(ax + a, ay - b, 7, 6, c) for a, b, c in ((-7, 21, '#2c5444'), (7, 21, '#2c5444'), (0, 29, '#3c6c50'), (0, 19, '#3c6c50'))]), [-8, -10, 8, 0])
    Q('adega', lambda s: (s.pol([(ax - 22, ay - 56), (ax + 22, ay - 56), (ax + 22, ay), (ax - 22, ay)], '#4c2c24'), [s.eli(ax - 16 + i * 8, ay - 48 + j * 10, 3, 3, ['#7c2438', '#345c48', '#5c3454', '#241418'][(i * 3 + j) % 4], linha=0) for i in range(5) for j in range(5)]), [-22, -16, 22, 0])
    Q('ilha', lambda s: (s.pol([(ax - 46, ay - 18), (ax + 46, ay - 18), (ax + 46, ay), (ax - 46, ay)], '#6c7884'), s.pol([(ax - 48, ay - 42), (ax + 48, ay - 42), (ax + 48, ay - 18), (ax - 48, ay - 18)], '#c0ccd4'), [s.eli(ax + q, ay - 31, 8, 5.4, '#f0f4f8') for q in (-34, -14)], s.pol([(ax + 6, ay - 37), (ax + 36, ay - 37), (ax + 36, ay - 24), (ax + 6, ay - 24)], '#a87848'), s.eli(ax + 14, ay - 31, 4, 4, '#b83c34'), s.eli(ax + 23, ay - 32, 4, 4, '#5c8c4c'), s.lin([(ax + 29, ay - 34), (ax + 33, ay - 27)], 1.8, '#dce8ec')), [-46, -30, 46, 0])
    Q('caixa', lambda s: (s.ret(ax - 13, ay - 16, 26, 16, '#84603c'), s.ret(ax - 13, ay - 30, 26, 14, '#ac8050'), s.lin([(ax - 12, ay - 23), (ax + 12, ay - 23)], 1.4, '#6c4c30', linha=0)), [-13, -18, 13, 0])
    Q('lixeira', lambda s: (s.ret(ax - 21, ay - 18, 42, 17, '#345848'), s.ret(ax - 23, ay - 34, 46, 16, '#487860'), s.lin([(ax, ay - 34), (ax, ay - 19)], 1.2, '#28483c', linha=0), [s.eli(ax + q, ay, 2.4, 2.4, '#1c1c24') for q in (-16, 16)]), [-22, -20, 22, 0])
    Q('poste', lambda s: (s.eli(ax, ay - 1, 5, 2.6, '#3c4050'), s.lin([(ax, ay - 2), (ax, ay - 70)], 2.6, '#4c5264'), s.pol([(ax - 6, ay - 80), (ax + 6, ay - 80), (ax + 4, ay - 70), (ax - 4, ay - 70)], '#ffe09c'), s.pol([(ax - 7, ay - 80), (ax + 7, ay - 80), (ax, ay - 86)], '#3c4050'), s.brilho(ax, ay - 75, 17, '#ffd080', .45)), [-4, -5, 4, 0])
    Q('cavalete', lambda s: ([s.lin([(ax + q, ay - 16), (ax + q + d, ay)], 2.4, '#c8c4c0') for q in (-22, 22) for d in (-4, 4)], [s.ret(ax - 30, ay - y, 60, 7, '#ece4dc') for y in (26, 15)], [s.pol([(ax - 28 + k * 16, ay - y), (ax - 20 + k * 16, ay - y), (ax - 24 + k * 16, ay - y + 7), (ax - 32 + k * 16, ay - y + 7)], '#c03440', linha=0) for k in range(4) for y in (26, 15)]), [-31, -14, 31, 0])
    def carro(s, c): s.pol([(ax - 38, ay - 20), (ax + 38, ay - 20), (ax + 39, ay - 5), (ax - 39, ay - 5)], esc(c, .25)); s.pol([(ax - 38, ay - 32), (ax + 38, ay - 32), (ax + 39, ay - 18), (ax - 39, ay - 18)], c, .4); s.pol([(ax - 24, ay - 46), (ax + 14, ay - 46), (ax + 22, ay - 22), (ax - 30, ay - 22)], '#28344c'); s.pol([(ax - 20, ay - 46), (ax + 11, ay - 46), (ax + 12, ay - 32), (ax - 22, ay - 32)], c); [s.eli(ax + q, ay - 3, 6.4, 5, '#18181f') for q in (-24, 24)]; [s.eli(ax + q, ay - 3, 2.6, 2, '#8c94a0', linha=0) for q in (-24, 24)]; s.ret(ax + 35, ay - 17, 4, 5, '#ffe8a0', linha=0); s.ret(ax - 39, ay - 17, 3, 5, '#e03840', linha=0)
    def carroV(s, c, f): s.pol([(ax - 19, ay - 78), (ax + 19, ay - 78), (ax + 20, ay - 12), (ax - 20, ay - 12)], c); s.pol([(ax - 20, ay - 14), (ax + 20, ay - 14), (ax + 19, ay - 2), (ax - 19, ay - 2)], esc(c, .3)); s.pol([(ax - 15, ay - 60), (ax + 15, ay - 60), (ax + 16, ay - 24), (ax - 16, ay - 24)], '#28344c'); s.pol([(ax - 14, ay - 60), (ax + 14, ay - 60), (ax + 14, ay - 36), (ax - 14, ay - 36)], esc(c, -.1) if 0 else c); [s.ret(ax + q, ay - 12, 6, 4, '#ffe8a0' if f else '#e03840', linha=0) for q in (-17, 11)]
    from bonecos import esc
    Q('carro', lambda s: carro(s, '#a03844')); Q('carro2', lambda s: carro(s, '#5c7898')); Q('carroD', lambda s: carroV(s, '#5c7898', 1)); Q('carroS', lambda s: carroV(s, '#a03844', 0))
    Q('prato', lambda s: (s.eli(ax, ay - 6, 7, 5, '#f4f4f8'), s.eli(ax, ay - 6, 4, 2.8, '#c8d0dc', linha=0))); Q('taca', lambda s: (s.lin([(ax, ay - 6), (ax, ay)], 1, '#d8e8f0', linha=0), s.eli(ax, ay - 9, 3, 3.6, '#a8283c')))
    def fg(s, k): r = random.Random(k); j = lambda a: r.uniform(-a, a); [s.pol([(ax - 11 * z, ay), (ax - 13 * z, ay - 14 * z), (ax - 7 * z + j(2), ay - 30 * z + j(4)), (ax - 3 * z, ay - 20 * z), (ax + j(3), ay - 46 * z + j(5)), (ax + 5 * z, ay - 23 * z), (ax + 9 * z + j(2), ay - 32 * z + j(4)), (ax + 12 * z, ay - 12 * z), (ax + 10 * z, ay)], c, linha=0, chapado=1) for c, z in (('#c83820', 1), ('#f07c28', .72), ('#ffd868', .42))]; s.brilho(ax, ay - 18, 24, '#ff8030', .3)
    [Q(f'fogo{k}', lambda s, k=k: fg(s, k)) for k in range(3)]; folha([v[0] for v in L.values()], 8, '../img/objetos.png', OW, OH); return {n: v[1] for n, v in L.items()}
if __name__ == '__main__':
    M = dict(restaurante=restaurante(), servico=servico(), cozinha=cozinha(), galpao=galpao(), rua=rua()); ob = objetos()
    for n, i in M.items(): i.quantize(128, dither=0).save(f'../img/{n}.png', optimize=True)
    A = json.load(open('../img/atores.json')) if 0 else None; vel = open('../motor/dados/dados.js').read(); at = json.dumps(json.JSONDecoder().raw_decode(vel.split('const AT = ')[1])[0])
    open('../motor/dados/dados.js', 'w').write('// Gerado pelo atelie: retratos (AT), objetos (OB), bonecos (BN) e mapas (MP).\nconst AT = ' + at + ',\n OB = ' + json.dumps(dict(n=list(ob), s=ob, w=OW, h=OH, c=8)) + ',\n BN = ' + json.dumps(dict(p=PO, e=list(E_), w=BW, h=BH)) + ',\n MP = ' + json.dumps(SOL) + ';\n')
    R = Image.new('RGB', (1680, 1560), (60, 60, 70)); R.paste(M['restaurante'], (0, 0)); R.paste(M['cozinha'], (610, 0)); R.paste(M['servico'], (1140, 0)); R.paste(M['galpao'], (1140, 250)); o = Image.open('../img/objetos.png').convert('RGBA'); R.paste(o, (0, 580), o); R.paste(M['rua'].crop((0, 560, 1040, 1200)), (0, 900)); B = Image.open('../img/bonecos.png').convert('RGBA'); D = o
    def bo(e, l, p, x, y): b = B.crop((PO.index(p) * BW, (list(E_).index(e) * 3 + l) * BH, PO.index(p) * BW + BW, (list(E_).index(e) * 3 + l) * BH + BH)); R.paste(b, (x - 42, y - 70), b)
    def oo(n, x, y): i = list(ob).index(n); b = o.crop((i % 8 * OW, i // 8 * OH, i % 8 * OW + OW, i // 8 * OH + OH)); R.paste(b, (x - 64, y - 92), b)
    bo('senhor', 2, 'si', 94, 208); oo('mesa', 130, 214); oo('mesa', 460, 206); bo('mulher', 0, 'id', 420, 240); bo('d17', 0, 'id', 300, 300); bo('garcom', 0, 'fa', 250, 380); oo('balcao', 215, 410); oo('ilha', 720, 300); bo('chefe', 0, 'id', 870, 240); bo('d17', 1, 'id', 870, 330); bo('d17', 0, 'w1', 300, 1340); oo('carro', 380, 1370); oo('poste', 232, 1256); R.save(O + 'm11.png')
