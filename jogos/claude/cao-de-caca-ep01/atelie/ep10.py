# EP 10 — apartamento do detetive, estacionamento debaixo do viaduto, as duas fotos do depósito, objetos e o arquivo temporada-1/ep-10-o-cao-de-caca/dados.js.
import json, sys, random
from multiprocessing import Pool
from ep06 import *
import lutadores10 as L10
IMGS = '../img/'; D_ = '/tmp/claude-0/s/517855248896/scratchpad/t14/'
def horizonte(R, r, x0, y0, w, h, dens=.34, c=('#141a34', '#1c2342', '#10152a')):
    x = x0
    while x < x0 + w:
        n = min(r.randrange(12, 30), x0 + w - x); v = r.randrange(int(h * .25), int(h * .86)); R(x, y0 + h - v, n, v, r.choice(c)); [R(a, b, 2, 2, r.choice(['#e8b868', '#c89050', '#7c94c8'])) for a in range(x + 3, x + n - 3, 5) for b in range(y0 + h - v + 4, y0 + h - 2, 6) if r.random() < dens]; x += n
def ap10():
    w, h = 640, 370; im, g = tela(w, h, '#0e1018'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(10)
    R(12, 0, w - 24, 120, '#3f4654'); [R(x, 0, 1, 120, '#39404d') for x in range(24, w - 12, 18)]; R(12, 92, w - 24, 28, '#2f3440'); R(12, 90, w - 24, 3, '#5c6474'); R(12, 116, w - 24, 4, '#1b1e27')
    R(38, 26, 52, 92, '#191a22'); R(42, 30, 44, 88, '#5a4034'); R(47, 36, 34, 30, '#4a342a'); R(47, 72, 34, 40, '#4a342a'); R(78, 70, 4, 6, '#d0aa58'); R(62, 44, 4, 4, '#191a22')  # porta com olho mágico
    R(104, 30, 26, 3, '#7c5c44'); [R(q, 33, 2, 5, '#c8a868') for q in (108, 116, 124)]
    R(146, 8, 124, 84, '#1a1c25'); [R(150, y, 116, 4, '#%02x%02x%02x' % mist((12, 16, 38), (58, 48, 84), y / 90)) for y in range(12, 88, 4)]; horizonte(R, r, 150, 26, 116, 62); [R(q, 12, 3, 76, '#1a1c25') for q in (187, 226)]; R(140, 90, 136, 5, '#6c7484'); [R(150, 12 + q * 4, 116, 1, '#8c94a4') for q in range(3)]
    R(300, 8, 150, 82, '#5c4030'); R(304, 12, 142, 74, '#a07c54'); [R(304 + r.randrange(140), 12 + r.randrange(72), 2, 1, '#8c6a46') for _ in range(90)]  # quadro de cortiça
    CA = [(312, 18, 26, 20, '#d8d4c4'), (346, 16, 22, 26, '#e4e0d0'), (380, 20, 30, 20, '#c4ccd4'), (418, 16, 22, 28, '#e4e0d0'), (314, 52, 30, 24, '#c4ccd4'), (354, 54, 22, 26, '#e8d890'), (386, 52, 26, 26, '#e4e0d0'), (420, 56, 20, 20, '#d8d4c4')]
    for i, (x, y, a, b, c) in enumerate(CA): R(x + 1, y + 1, a, b, '#6c4c34'); R(x, y, a, b, c); (R(x + 3, y + 3, a - 6, b - 8, '#3c4454'), R(x + a // 2 - 3, y + 6, 6, b - 12, '#1c2030')) if i % 2 == 0 else [R(x + 3, y + 4 + q * 4, a - 6 - (q % 2) * 5, 1, '#6c6870') for q in range((b - 6) // 4)]
    for a, b in ((0, 2), (0, 4), (2, 6), (4, 6), (6, 3)): p, q = CA[a], CA[b]; g.line([(p[0] + p[2] // 2, p[1] + 2), (q[0] + q[2] // 2, q[1] + 2)], fill=hexc('#c03040'))
    [R(x + a // 2 - 1, y + 1, 3, 3, '#e04858') for x, y, a, b, c in CA]
    R(474, 6, 84, 112, '#241c1c')  # estante
    for k in range(5): R(478, 10 + k * 21, 76, 18, '#3a2a26'); [R(480 + q * 6, 13 + k * 21 + (q * k) % 3, 5, 15 - (q * k) % 3, r.choice(['#5c3c44', '#40506c', '#7c6c54', '#3c4c40', '#6c6474', '#8c4c3c'])) for q in range(12) if (q + k * 5) % 11]
    R(580, 14, 40, 104, '#8c94a0'); R(582, 16, 36, 34, '#b0b8c4'); R(582, 53, 36, 63, '#a4acb8'); R(586, 30, 3, 14, '#5c6474'); R(586, 60, 3, 22, '#5c6474'); R(600, 20, 12, 9, '#e8d890'); R(604, 34, 8, 8, '#d06050')  # geladeira
    R(12, 120, w - 24, h - 132, '#4c3a34')
    for y in range(120, h - 12, 12): R(12, y, w - 24, 1, '#3e2e2a'); [R(12 + (y // 12 % 3) * 26 + k * 78, y, 1, 12, '#3e2e2a') for k in range(9)]
    R(60, 196, 210, 116, '#242a3a'); R(64, 200, 202, 108, '#34405a'); R(72, 208, 186, 92, '#2c364e'); R(78, 214, 174, 80, '#34405a')
    R(12, 120, w - 24, 5, '#241c1c')
    im = luzq(im, [[375, 150, 230, (255, 206, 140), .95, .8], [208, 90, 170, (96, 130, 230), .7], [130, 230, 150, (255, 190, 120), .55], [600, 90, 80, (190, 210, 255), .3]], (.56, .57, .74))
    return im, dict(w=w, h=h, s=[[0, 0, w, 124], [0, 0, 12, h], [w - 12, 0, w, h], [0, h - 12, w, h]])
def via10():
    w, h = 980, 440; im, g = tela(w, h, '#0c1020'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(17)
    [R(0, y, w, 4, '#%02x%02x%02x' % mist((14, 16, 38), (70, 52, 84), y / 130)) for y in range(0, 130, 4)]; horizonte(R, r, 0, 30, w, 92, .3); R(0, 118, w, 34, '#2a2c3a'); [R(x, 98, 2, 52, '#4c5060') for x in range(0, w, 44)]; R(0, 98, w, 2, '#5c6070')
    for x in range(0, w, 7): g.line([(x, 100), (x + 24, 124)], fill=hexc('#383c4c')); g.line([(x + 24, 100), (x, 124)], fill=hexc('#383c4c'))
    R(0, 0, w, 34, '#3c3e4a'); R(0, 30, w, 6, '#22242e'); R(0, 6, w, 2, '#50525e'); [R(x, 8, 1, 22, '#30323e') for x in range(40, w, 110)]; [R(x + 8, 12, 3, 12, '#343642') for x in range(0, w, 55)]
    for x in (110, 420, 730):  # pilares do viaduto, com pichação
        R(x - 34, 26, 116, 14, '#4a4c58'); R(x - 4, 36, 56, 122, '#565864'); R(x - 4, 36, 10, 122, '#6a6c78'); R(x + 42, 36, 10, 122, '#40424e'); R(x - 8, 152, 64, 10, '#33353f'); [R(x + 8, y, 30, 1, '#4a4c58') for y in (66, 96, 126)]
    for x, c in ((120, '#a03848'), (432, '#3c7c84'), (742, '#a87c3c')): g.line([(x, 96), (x + 10, 84), (x + 18, 98), (x + 30, 84)], fill=hexc(c), width=3); g.ellipse([x + 4, 104, x + 28, 122], outline=hexc(c), width=3)
    R(0, 150, w, 290, '#3e404c'); [R(0, y, w, 1, '#383a46') for y in (206, 262, 330)]; R(0, 150, w, 8, '#24262f')
    for x in range(70, w, 92): g.line([(x, 160), (x - 16, 214)], fill=hexc('#8c8c80'), width=2); g.line([(x, 376), (x - 14, 430)], fill=hexc('#7c7c74'), width=2)
    for _ in range(80): x, y = r.randrange(w), r.randrange(166, 430); a = r.randrange(6, 40); g.ellipse([x, y, x + a, y + a // 4], fill=hexc(r.choice(['#383a46', '#444652', '#3a3c48'])))
    for _ in range(18): x, y = r.randrange(w), r.randrange(190, 410); a = r.randrange(24, 70); g.ellipse([x, y, x + a, y + a // 6], fill=hexc('#2e3654')); g.line([(x + 8, y + 3), (x + a - 12, y + 3)], fill=hexc('#6474a4'))
    im = luzq(im, [[500, 250, 330, (255, 176, 96), .9, .62], [135, 180, 170, (170, 190, 255), .5], [860, 190, 200, (255, 206, 140), .5]], (.52, .55, .8)); return im, dict(w=w, h=h, s=[[0, 0, w, 164], [0, 424, w, h]])
def foto10(v):  # v = 0 antes, 1 depois. As cinco diferenças: relógio, cadeira, lâmpada, caixas e o símbolo na parede
    w, h = 232, 168; im, g = tela(w, h, '#4c5450'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(4); R(0, 0, w, 104, '#5c665e'); [R(0, y, w, 1, '#545e56') for y in range(8, 104, 13)]; [R(x + (y // 13 % 2) * 12, y, 1, 13, '#545e56') for y in range(-5, 104, 13) for x in range(0, w, 24)]; R(0, 100, w, 5, '#343a36'); R(0, 105, w, 63, '#6c6458'); [R(0, y, w, 1, '#5e574c') for y in (118, 136, 158)]
    R(16, 14, 44, 40, '#2c302c'); R(19, 17, 38, 34, '#8cacb8'); R(37, 17, 2, 34, '#2c302c'); g.polygon([(22, 51), (32, 17), (38, 17), (28, 51)], fill=hexc('#a8c4cc'))
    g.ellipse([82, 12, 106, 36], fill=hexc('#262a26')); g.ellipse([85, 15, 103, 33], fill=hexc('#e8e4d4')); g.line([(94, 24), (94, 17)] if not v else [(94, 24), (100, 28)], fill=hexc('#262a26'), width=2); g.line([(94, 24), (99, 24)] if not v else [(94, 24), (88, 27)], fill=hexc('#a03040'), width=1)
    R(174, 0, 2, 20, '#262a26'); g.polygon([(163, 28), (187, 28), (180, 18), (170, 18)], fill=hexc('#3a4440')); g.ellipse([170, 26, 180, 35], fill=hexc('#fff0b8' if not v else '#4c4c48'))
    R(196, 44, 32, 60, '#3a3a34'); [(R(198, 48 + k * 18, 28, 14, '#2a2a26'), [R(200 + q * 6, 51 + k * 18, 5, 11, r.choice(['#d8d4c4', '#8c9c94', '#b0a484'])) for q in range(4)]) for k in range(3)]
    R(66, 74, 58, 7, '#7c5c40'); R(66, 81, 58, 4, '#5c4430'); R(70, 85, 4, 30, '#5c4430'); R(116, 85, 4, 30, '#5c4430'); R(76, 66, 12, 8, '#e4e0d0'); R(96, 64, 8, 10, '#a85048'); R(108, 68, 10, 6, '#3c4454')
    for a, b, q in ((0, 0, 1), (17, 0, 1), (8, -15, not v)):
        if q: R(150 + a, 112 + b, 16, 15, '#3a2c1e'); R(151 + a, 113 + b, 14, 13, '#a87c50'); R(156 + a, 113 + b, 4, 5, '#d8c090')
    if v: R(186, 138, 16, 15, '#3a2c1e'); R(187, 139, 14, 13, '#a87c50'); R(192, 139, 4, 5, '#d8c090')
    if not v: R(84, 98, 20, 4, '#4c3a30'); R(84, 102, 3, 22, '#4c3a30'); R(101, 102, 3, 22, '#4c3a30'); R(84, 78, 3, 24, '#5c463a'); R(101, 78, 3, 24, '#5c463a'); R(84, 82, 20, 5, '#5c463a')
    else: R(80, 128, 30, 4, '#4c3a30'); R(80, 118, 4, 12, '#5c463a'); R(80, 118, 22, 3, '#5c463a'); R(106, 116, 3, 14, '#4c3a30'); R(94, 122, 3, 8, '#4c3a30')
    R(30, 116, 14, 18, '#5c7484'); R(28, 114, 18, 4, '#7c94a4'); R(130, 40, 20, 26, '#e0d8c0'); R(132, 42, 16, 6, '#a03c3c'); [R(133 + (k % 4) * 4, 51 + k // 4 * 5, 2, 2, '#6c6860') for k in range(11)]
    im = luzq(im, [[174, 40, 150, (255, 236, 190), .8 if not v else .12], [38, 40, 120, (170, 200, 230), .5]], (.62, .64, .66) if not v else (.74, .76, .84)); return im
def objetos10():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    def mesa(s): s.pol([(ax - 54, ay - 30), (ax + 54, ay - 30), (ax + 58, ay - 14), (ax - 58, ay - 14)], '#7c5840'); s.ret(ax - 57, ay - 14, 24, 13, '#5c402e'); s.ret(ax + 33, ay - 14, 24, 13, '#5c402e'); [s.ret(ax + q, ay - 10, 8, 2.4, '#c8a868', linha=0) for q in (-49, 41)]; s.ret(ax - 33, ay - 14, 66, 3, '#4c3426', linha=0); s.ret(ax - 24, ay - 60, 44, 30, '#8c8c84'); s.ret(ax - 20, ay - 56, 36, 22, '#16262c', linha=0); s.ret(ax - 8, ay - 31, 14, 4, '#6c6c66'); s.pol([(ax - 22, ay - 26), (ax + 16, ay - 26), (ax + 18, ay - 20), (ax - 24, ay - 20)], '#a8a89c'); [s.lin([(ax - 20, ay - 24 + q * 2), (ax + 14, ay - 24 + q * 2)], .8, '#6c6c66', linha=0) for q in (0, 1)]; s.ret(ax + 27, ay - 27, 14, 9, '#e8e4d4', linha=0); s.lin([(ax + 29, ay - 24), (ax + 38, ay - 24)], .8, '#8c8880', linha=0); s.eli(ax - 38, ay - 24, 4, 4, '#a04840'); s.eli(ax - 38, ay - 26, 2.6, 1.6, '#3c2418', linha=0); s.lin([(ax + 46, ay - 28), (ax + 49, ay - 46), (ax + 38, ay - 54)], 2, '#3c3e48'); s.pol([(ax + 30, ay - 50), (ax + 36, ay - 58), (ax + 44, ay - 54), (ax + 40, ay - 46)], '#4c7464')
    Q('mesa10', mesa, [-58, -26, 58, 0]); Q('cad10', lambda s: (s.lin([(ax, ay - 12), (ax, ay - 2)], 3, '#2c2e38'), s.lin([(ax - 9, ay), (ax + 9, ay)], 2.6, '#2c2e38'), s.pol([(ax - 12, ay - 30), (ax + 12, ay - 30), (ax + 13, ay - 10), (ax - 13, ay - 10)], '#5c4034'), s.lin([(ax - 9, ay - 20), (ax + 9, ay - 20)], 1, '#4c3428', linha=0)))
    Q('sofa10', lambda s: (s.pol([(ax - 46, ay - 36), (ax + 46, ay - 36), (ax + 46, ay - 12), (ax - 46, ay - 12)], '#4c5644'), s.pol([(ax - 40, ay - 20), (ax + 40, ay - 20), (ax + 40, ay - 5), (ax - 40, ay - 5)], '#5e6a54'), s.lin([(ax, ay - 20), (ax, ay - 6)], 1, '#46503e', linha=0), [s.pol([(ax + d * 46 - 6, ay - 28), (ax + d * 46 + 6, ay - 28), (ax + d * 46 + 6, ay), (ax + d * 46 - 6, ay)], '#4c5644') for d in (-1, 1)], s.pol([(ax + 8, ay - 34), (ax + 38, ay - 32), (ax + 34, ay - 8), (ax + 12, ay - 10)], '#8c5c50'), s.lin([(ax + 12, ay - 26), (ax + 36, ay - 24)], 1.4, '#a87868', linha=0)), [-52, -16, 52, 0])
    Q('caixa10', lambda s: (s.pol([(ax - 16, ay - 20), (ax + 16, ay - 20), (ax + 14, ay), (ax - 14, ay)], '#a08050'), s.pol([(ax - 17, ay - 26), (ax + 17, ay - 26), (ax + 17, ay - 19), (ax - 17, ay - 19)], '#b8945c'), s.ret(ax - 8, ay - 14, 16, 7, '#e8e0cc', linha=0), s.lin([(ax - 6, ay - 11), (ax + 5, ay - 11)], 1, '#a03040', linha=0)), [-16, -10, 16, 0])
    Q('mesinha10', lambda s: (s.pol([(ax - 24, ay - 18), (ax + 24, ay - 18), (ax + 26, ay - 9), (ax - 26, ay - 9)], '#6c4c38'), s.lin([(ax - 22, ay - 8), (ax - 22, ay)], 3, '#4c3426'), s.lin([(ax + 22, ay - 8), (ax + 22, ay)], 3, '#4c3426'), s.ret(ax - 15, ay - 19, 15, 8, '#e8e4d4', linha=0), s.eli(ax + 10, ay - 16, 5, 2.6, '#c8c4bc')), [-26, -12, 26, 0])
    Q('casaco10', lambda s: (s.pol([(ax - 9, ay - 60), (ax + 9, ay - 60), (ax + 13, ay - 16), (ax - 12, ay - 14)], '#7a6448'), s.lin([(ax, ay - 58), (ax + 1, ay - 16)], 1.2, '#54442e', linha=0), s.pol([(ax - 6, ay - 62), (ax + 6, ay - 62), (ax, ay - 48)], '#64523a')))
    Q('barril10', lambda s: (s.ret(ax - 13, ay - 32, 26, 32, '#5c4038'), s.eli(ax, ay - 32, 13, 5, '#2c1c18'), [s.lin([(ax - 13, ay - q), (ax + 13, ay - q)], 1.6, '#443028', linha=0) for q in (10, 22)], [s.eli(ax + q, ay - 16, 2, 2.6, '#ff9040', linha=0) for q in (-6, 1, 8)]), [-13, -9, 13, 0])
    Q('carro10', lambda s: (s.pol([(ax - 48, ay - 22), (ax - 42, ay - 27), (ax + 34, ay - 27), (ax + 47, ay - 21), (ax + 49, ay - 8), (ax - 49, ay - 8)], '#2f4a48'), s.pol([(ax - 32, ay - 27), (ax - 24, ay - 41), (ax + 10, ay - 41), (ax + 24, ay - 27)], '#2f4a48'), s.pol([(ax - 27, ay - 27), (ax - 21, ay - 38), (ax - 6, ay - 38), (ax - 6, ay - 27)], '#6c8ca0'), s.pol([(ax - 3, ay - 27), (ax - 3, ay - 38), (ax + 9, ay - 38), (ax + 19, ay - 27)], '#6c8ca0'), s.lin([(ax - 46, ay - 17), (ax + 46, ay - 17)], 1.4, '#c8c4b8', linha=0), s.ret(ax + 43, ay - 21, 4, 5, '#fff0b8', linha=0), s.ret(ax - 48, ay - 21, 3, 6, '#d83840', linha=0), [(s.eli(ax + d, ay - 7, 9, 8, '#16161c'), s.eli(ax + d, ay - 7, 4.6, 4.2, '#a8a8a0', linha=0)) for d in (-29, 29)]), [-50, -16, 50, 0])
    folha([v[0] for v in L.values()], 8, IMGS + 'objetos10.png', OW, OH); return {n: v[1] for n, v in L.items()}
if __name__ == '__main__':
    q = lambda im, n, c=220: im.quantize(c, dither=0).save(f'{IMGS}{n}.png', optimize=True); M = {}
    for n, f in (('ap10', ap10), ('via10', via10)): im, m = f(); q(im, n); M[n] = m
    [q(foto10(v), 'foto10' + 'ab'[v]) for v in (0, 1)]; ob = objetos10()
    for n, m, c in (('ap10', 'fundoap10', (120, 0, 620, 250)), ('via10', 'fundovia10', (220, 20, 860, 340))): Image.open(f'{IMGS}{n}.png').convert('RGB').crop(c).filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(f'{IMGS}{m}.png', optimize=True)
    F = L10.monta('mapas' not in sys.argv)
    open('../temporada-1/ep-10-o-cao-de-caca/dados.js', 'w').write('// Gerado por atelie/ep10.py: folhas, rostos, mapas e objetos do EP 10.\nconst F10 = ' + json.dumps(F) + ', BU10 = ' + json.dumps([e for e in L10.SP10]) + ', OB10 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + '; Object.assign(OB.s, OB10.s); Object.assign(MP, ' + json.dumps(M) + ');\n')
    Z = Image.new('RGB', (1640, 880), (110, 100, 108)); [Z.paste(Image.open(f'{IMGS}{n}.png').convert('RGB'), p) for n, p in (('ap10', (0, 0)), ('via10', (650, 0)), ('foto10a', (0, 400)), ('foto10b', (240, 400)))]; a = Image.open(IMGS + 'objetos10.png'); Z.paste(a, (500, 460), a); Z.save(D_ + 'm10.png')
