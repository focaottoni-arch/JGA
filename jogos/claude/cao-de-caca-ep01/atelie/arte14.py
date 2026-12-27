# Temporada 2 · EP 01 — cenários, parede, armas, xícara, carro por dentro, carros e fachadas da rua. Usado por ep14.py.
import random, math
from PIL import ImageFilter
from ep06 import *
from ep10 import horizonte
D = '../img/'
def nova(w, h, c=(0, 0, 0, 0)): im = Image.new('RGBA', (w, h), c); g = ImageDraw.Draw(im); return im, g, (lambda x, y, a, b, c: g.rectangle((x, y, x + a - 1, y + b - 1), fill=c) if a > 0 and b > 0 else None)
def tijolo(R, r, x0, y0, w, h, C, junta):
    R(x0, y0, w, h, junta)
    for j, y in enumerate(range(y0, y0 + h, 7)):
        x = x0 - (j % 2) * 9
        while x < x0 + w:
            a, b = max(x0, x), min(x0 + w, x + 17)
            if b > a: k = r.random(); c = C[0] if k < .62 else C[1] if k < .86 else C[2]; R(a, y, b - a, min(6, y0 + h - y), c); R(a, y, b - a, 1, C[3])
            x += 18
def janela(R, r, x, y, w, h, veneziana=0):
    R(x - 4, y - 4, w + 8, h + 8, '#15131c'); R(x - 2, y - 2, w + 4, h + 4, '#4c4856')
    for q in range(0, h, 3): R(x, y + q, w, min(3, h - q), '#%02x%02x%02x' % mist((14, 18, 44), (74, 54, 96), q / h))
    horizonte(R, r, x, y + h // 3, w, h - h // 3, .4, ('#14183a', '#1d2248', '#10142c'))
    for q in range(1, 3 if w > 60 else 2): R(x + w * q // (3 if w > 60 else 2) - 1, y, 3, h, '#2c2a36')
    R(x, y + h // 2, w, 2, '#2c2a36')
    if veneziana: [R(x, y + q, w, 2, '#6c6a78') for q in range(0, h * veneziana // 10, 5)]
    R(x - 7, y + h + 4, w + 14, 5, '#5c5866'); R(x - 7, y + h + 9, w + 14, 2, '#1a1822')
def sala14():
    w, h = 700, 420; im, g = tela(w, h, '#0e0d14'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(14)
    tijolo(R, r, 14, 0, w - 28, 126, ('#4a4152', '#544858', '#40384a', '#5c5062'), '#2c2734')
    for x, y, a, b in ((20, 62, 34, 40), (160, 4, 40, 30), (486, 84, 26, 36), (648, 8, 30, 44)):  # reboco velho por cima do tijolo
        g.polygon([(x + r.randrange(-3, 4) + a * math.cos(t) / 2 + a / 2, y + r.randrange(-3, 4) + b * math.sin(t) / 2 + b / 2) for t in [k * .7 for k in range(9)]], fill=hexc('#5a5362'))
    R(14, 0, w - 28, 5, '#1c1924'); R(14, 7, w - 28, 5, '#5c6070'); R(14, 7, w - 28, 1, '#8c90a0'); R(14, 11, w - 28, 1, '#343642'); [R(x, 5, 5, 9, '#3c3e4a') for x in range(40, w, 104)]; R(183, 12, 4, 108, '#50535f'); R(183, 12, 1, 108, '#80849a')
    R(14, 118, w - 28, 10, '#2c2430'); R(14, 118, w - 28, 1, '#54465a'); R(14, 127, w - 28, 3, '#121018')
    # assoalho
    R(14, 130, w - 28, h - 144, '#4a3634')
    for y in range(130, h - 14, 13):
        R(14, y, w - 28, 1, '#30232a'); o = r.randrange(0, 80)
        for x in range(14 + o - 80, w - 14, 80): x = max(14, x); c = r.choice(('#4a3634', '#503a36', '#453231', '#543e3a')); R(x, y + 1, min(80, w - 14 - x), 12, c); R(x, y + 1, 1, 12, '#30232a'); [R(min(w - 40, x + r.randrange(4, 60)), y + r.randrange(3, 12), r.randrange(6, 18), 1, '#3c2b2c') for _ in range(2)]
    # tapete
    R(200, 160, 294, 134, '#22141e'); R(203, 163, 288, 128, '#5a2434'); R(210, 170, 274, 114, '#7c5a48'); R(212, 172, 270, 110, '#4c1e2e'); R(222, 182, 250, 90, '#5a2434')
    for x in range(232, 466, 26): g.polygon([(x, 227), (x + 9, 216), (x + 18, 227), (x + 9, 238)], fill=hexc('#7c5a48')); g.polygon([(x + 4, 227), (x + 9, 221), (x + 14, 227), (x + 9, 233)], fill=hexc('#3c1826'))
    [R(q, y, 3, 1, '#7c5a48') for q in (197, 494) for y in range(162, 292, 4)]
    # guarda-roupa (as folhas são do jogo)
    R(56, 26, 100, 104, '#14101a'); R(58, 28, 96, 100, '#4c3436'); R(58, 28, 96, 5, '#74524a'); R(54, 24, 104, 5, '#5c4040'); R(54, 24, 104, 1, '#8c665a'); R(63, 38, 84, 90, '#15111b'); R(63, 42, 84, 2, '#8c8494'); [R(x, 44, 9, r.randrange(40, 60), c) for x, c in ((68, '#22222c'), (79, '#1c1c24'), (124, '#2c2430'), (135, '#1e2230'))]; R(66, 118, 24, 8, '#3c2c2c'); R(116, 119, 26, 7, '#24242e')
    # janela com a chuva e a cidade
    janela(R, r, 506, 20, 52, 66); R(494, 14, 10, 84, '#3c2432'); R(494, 14, 3, 84, '#5a3444'); R(562, 14, 8, 84, '#3c2432'); R(565, 14, 3, 84, '#5a3444'); R(490, 11, 84, 3, '#8c7058')
    # porta de aço
    R(570, 34, 66, 96, '#121018'); R(573, 37, 60, 93, '#3c3a48'); R(576, 45, 53, 85, '#0b0c14'); R(640, 66, 12, 18, '#5c6070'); R(642, 68, 8, 8, '#1c2430'); R(643, 70, 3, 3, '#d04050'); R(576, 130, 53, 4, '#2c2a34')
    # cama desarrumada
    R(33, 286, 142, 98, '#120f18'); R(35, 288, 138, 92, '#54383a'); R(35, 288, 10, 92, '#74504a'); R(45, 293, 126, 82, '#8c8898'); R(47, 295, 122, 78, '#a8a4b0'); R(51, 304, 26, 58, '#c4c0c8'); R(51, 304, 26, 3, '#dcd8dc'); R(74, 308, 3, 50, '#8c8898'); g.polygon([(88, 292), (172, 291), (172, 378), (96, 378), (82, 352), (92, 326)], fill=hexc('#34405c')); g.polygon([(88, 292), (104, 292), (106, 324), (96, 352), (108, 378), (96, 378), (82, 352), (92, 326)], fill=hexc('#4c5a7c'))
    [g.line([(a, 298), (b, 336), (c, 374)], fill=hexc('#283248')) for a, b, c in ((120, 114, 124), (140, 146, 138), (158, 152, 160))]; R(35, 380, 138, 5, '#2c1c22')
    # bancada
    R(459, 306, 124, 74, '#120f18'); R(462, 308, 118, 46, '#6c4a3e'); R(462, 308, 118, 2, '#94705a'); [R(462, y, 118, 1, '#5a3c34') for y in (320, 332, 344)]; R(462, 354, 118, 22, '#3c2a2a'); R(468, 358, 50, 14, '#4c3632'); R(524, 358, 50, 14, '#4c3632'); R(490, 364, 6, 2, '#c8a058'); R(546, 364, 6, 2, '#c8a058')
    g.polygon([(470, 314), (516, 311), (519, 341), (473, 344)], fill=hexc('#c8bc9c')); [g.line(p, fill=hexc('#8c8068')) for p in ([(476, 320), (512, 317)], [(480, 314), (484, 342)], [(498, 313), (501, 341)], [(475, 332), (517, 328)])]; g.line([(481, 336), (492, 325), (507, 321)], fill=hexc('#b03040'), width=2)
    R(526, 312, 34, 22, '#1c1c26'); R(528, 314, 30, 18, '#304868'); [R(531, 317 + q * 3, 22 - q * 4 % 9, 1, '#90b8e0') for q in range(5)]; R(524, 334, 38, 8, '#3c3e4c'); R(566, 314, 9, 9, '#c8c0bc'); R(568, 316, 5, 5, '#2c1a1a')
    # caixas, mochila e fios
    for x, y, a in ((636, 300, 38), (642, 268, 30)): R(x, y, a, 34, '#120f18'); R(x + 1, y + 1, a - 2, 10, '#9c7a54'); R(x + 1, y + 11, a - 2, 21, '#7c5c40'); R(x + a // 2 - 3, y + 1, 6, 31, '#b4946c')
    g.ellipse((196, 340, 248, 374), fill=hexc('#14121a')); g.ellipse((198, 341, 246, 370), fill=hexc('#2e3440')); R(206, 346, 32, 2, '#50586c'); g.arc((210, 330, 234, 352), 180, 360, fill=hexc('#50586c'), width=2)
    im = luzq(im, [[345, 96, 190, (255, 196, 128), 1.05, .8], [345, 220, 170, (255, 176, 120), .4, .6], [535, 150, 150, (104, 136, 230), .8, 1.1], [540, 325, 70, (130, 176, 240), .4], [105, 110, 110, (255, 190, 140), .32], [100, 330, 120, (150, 140, 200), .3]], (.50, .49, .66))
    return im
def painel14():  # 538x192: à esquerda a madeira com os ganchos, à direita a cortiça com a investigação
    im = Image.new('RGB', (538, 192), '#17121a'); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(5)
    R(3, 3, 532, 186, '#6c4c40'); R(3, 3, 532, 2, '#9c7460'); R(3, 187, 532, 2, '#3c2828'); R(9, 9, 520, 174, '#1c151c')
    for j, y in enumerate(range(11, 182, 22)):
        c = ('#3c2c30', '#423034', '#38292d')[j % 3]; R(11, y, 236, min(21, 182 - y), c); R(11, y, 236, 1, '#544044'); [R(r.randrange(14, 210), y + r.randrange(4, 18), r.randrange(10, 34), 1, '#2e2226') for _ in range(7)]; [R(x, y + 9, 2, 2, '#8c7c70') for x in (15, 240)]
    R(248, 9, 5, 174, '#6c4c40'); R(248, 9, 1, 174, '#9c7460'); R(254, 11, 274, 171, '#8c6a4a')
    for _ in range(1100): R(254 + r.randrange(272), 11 + r.randrange(169), r.randrange(1, 4), 1, r.choice(('#7a5a3e', '#9c7a58', '#84623f')))
    P = lambda x, y, a, b, c='#d8d0bc': (R(x + 3, y + 3, a, b, '#4c3626'), R(x, y, a, b, c), R(x, y + b - 1, a, 1, '#a89c88'), R(x + a - 1, y, 1, b, '#b8ac98'))
    def linhas(x, y, a, n, p=6, c='#7c7470'): [R(x, y + q * p, a - (q * 13) % max(8, a // 3), 2, c) for q in range(n)]
    def retrato(x, y, a, b, k):  # vulto sem rosto: ninguém é identificado
        P(x, y, a, b, '#e4dfd2'); R(x + 4, y + 4, a - 8, b - 15, '#3c4254'); m = x + a // 2; R(x + 4, y + 4, a - 8, 8, '#4c5268'); g.ellipse((m - 8, y + 11, m + 7, y + 28), fill=hexc('#171824')); g.pieslice((m - 16, y + 27, m + 15, y + 62 + k), 180, 360, fill=hexc('#171824')); R(x, y + b - 11, a, 10, '#e4dfd2'); R(x + 7, y + b - 7, a - 16, 2, '#8c847c')
    # mapa da cidade
    P(262, 20, 92, 74, '#b8b498'); [R(262, y, 91, 2, '#e4e0cc') for y in (32, 50, 71)]; [R(x, 20, 2, 73, '#e4e0cc') for x in (280, 303, 331)]; g.line([(262, 88), (292, 62), (353, 40)], fill=hexc('#e4e0cc'), width=3); g.line([(262, 58), (290, 42), (318, 28), (353, 22)], fill=hexc('#7894a8'), width=4); [R(x, y, 9, 7, '#9c987c') for x, y in ((267, 36), (288, 36), (310, 55), (338, 56), (286, 76), (312, 78))]
    # jornal rasgado
    P(262, 108, 70, 62, '#ccc6b4'); R(267, 113, 58, 6, '#3c3840'); linhas(267, 123, 26, 7); linhas(298, 146, 28, 3); R(298, 123, 27, 19, '#6c6c74')
    retrato(368, 18, 48, 62, 0); retrato(430, 24, 44, 58, 2); P(484, 20, 38, 50, '#e8d890'); linhas(488, 28, 30, 6, 6, '#8c7840')
    P(350, 104, 54, 66); linhas(355, 112, 44, 9); retrato(416, 98, 50, 66, 1); P(476, 86, 46, 40, '#c4ccd4'); linhas(481, 93, 36, 5, 6, '#5c6878'); P(480, 138, 40, 32, '#e4dfd2'); linhas(484, 144, 32, 4)
    F = [(308, 24), (392, 22), (452, 28), (441, 102), (377, 108), (297, 112), (499, 90), (500, 142)]
    for a, b in ((0, 1), (1, 3), (2, 3), (3, 4), (4, 5), (3, 6), (0, 5)): (x, y), (u, v) = F[a], F[b]; g.line([(x, y + 2), ((x + u) // 2, (y + v) // 2 + 5), (u, v + 2)], fill=hexc('#5c2028')); g.line([(x, y), ((x + u) // 2, (y + v) // 2 + 3), (u, v)], fill=hexc('#d03c4c'), width=1)
    for x, y in F: R(x - 2, y - 2, 5, 5, '#8c1c2c'); R(x - 2, y - 2, 3, 3, '#ec5464'); R(x - 1, y - 2, 1, 1, '#ffc4c4')
    for x, y, s in ((392, 48, 17), (452, 53, 16), (308, 58, 12)):  # os X, em pincel atômico
        for q in (-1, 1): g.line([(x - s, y - s * q), (x - 2, y - q), (x + s + 1, y + s * q + 1)], fill=hexc('#7c1424'), width=6); g.line([(x - s, y - s * q - 1), (x - 2, y - q - 1), (x + s, y + s * q)], fill=hexc('#d82c40'), width=4)
    return luzq(im, [[130, 70, 210, (255, 214, 160), .85, .8], [395, 80, 200, (255, 214, 160), .8, .8]], (.62, .58, .70))
def armas14():  # pistola dourada (0,0,56,38) e katana (0,40,200,26)
    im, g, R = nova(200, 68)
    K = '#17131c'; g.polygon([(2, 5), (6, 2), (50, 2), (53, 5), (53, 16), (50, 18), (30, 18), (28, 23), (22, 24), (18, 36), (4, 36), (3, 33), (8, 19), (2, 16)], fill=K)
    R(5, 4, 46, 9, '#c89438'); R(5, 4, 46, 2, '#ffe9a4'); R(5, 6, 46, 2, '#ecc05c'); R(5, 11, 46, 2, '#8c5c24'); [R(8 + q * 3, 5, 1, 7, '#8c5c24') for q in range(4)]; R(27, 6, 9, 4, '#4c3420'); R(9, 13, 40, 4, '#9c6c2c'); R(47, 7, 4, 3, K); R(49, 2, 2, 2, '#ecc05c')
    g.polygon([(10, 17), (20, 17), (16, 34), (6, 34)], fill=hexc('#4a2c2c') + (255,)); [g.line([(9 - q // 2 + 1, 20 + q * 3), (17 - q // 2, 20 + q * 3)], fill=hexc('#74483c') + (255,)) for q in range(5)]; g.arc((18, 13, 29, 23), 0, 120, fill=hexc('#9c6c2c') + (255,), width=2)
    # katana: lâmina curva, guarda dourada, cabo trançado
    c = lambda x: 58 - 9 * (x / 196) ** 1.9; top = [(x, c(x) - 3) for x in range(52, 190, 3)] + [(197, c(197) - 2)]; bot = [(x, c(x) + 3) for x in range(190, 51, -3)]
    g.polygon([(x, y - 1) for x, y in top] + [(x, y + 1) for x, y in bot], fill=K)
    for x in range(53, 194): y = round(c(x)); a = 2 if x < 186 else 1; R(x, y - a, 1, 1, '#8c98ac'); R(x, y - a + 1, 1, a, '#b8c4d4'); R(x, y, 1, a, '#f0f6fc'); (R(x, y + 1, 1, 1, '#d0dcec') if (x // 4) % 2 and x < 186 else None)
    y = round(c(26)); g.polygon([(4, 55), (50, 53), (50, 61), (4, 63)], fill=K); 
    for x in range(6, 49): q = round(59 - x * .04) - 3; R(x, q, 1, 6, '#2c2834'); (R(x, q + (x % 8 if x % 8 < 4 else 7 - x % 8), 1, 2, '#8c3444'))
    R(3, 55, 4, 8, '#c89c40'); R(48, 49, 6, 17, K); R(49, 50, 4, 15, '#c89c40'); R(49, 50, 2, 15, '#f4d484'); R(54, 54, 5, 7, '#9c7430'); return im
def escrit14():  # a sala do detetive, de madrugada
    w, h = 560, 330; im, g = tela(w, h, '#0c0e16'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(23)
    R(12, 0, w - 24, 122, '#4c5264'); [R(x, 0, 1, 82, '#444a5c') for x in range(20, w - 12, 16)]; R(12, 82, w - 24, 34, '#5c4238'); [R(x, 86, 40, 26, '#52392f') for x in range(20, w - 40, 48)]; R(12, 80, w - 24, 3, '#8c6a54'); R(12, 116, w - 24, 6, '#1a161c')
    janela(R, r, 196, 10, 150, 62, 4)
    R(40, 14, 118, 60, '#5c4030'); R(43, 17, 112, 54, '#94704c')
    for k, (x, y, a, b) in enumerate(((48, 22, 26, 20), (80, 21, 20, 26), (106, 24, 26, 18), (134, 21, 17, 24), (50, 48, 22, 18), (82, 51, 28, 16), (118, 47, 28, 20))): R(x + 1, y + 1, a, b, '#5c4030'); R(x, y, a, b, ('#dcd6c6', '#c4ccd4', '#e4dcb4')[k % 3]); [R(x + 3, y + 4 + q * 4, a - 6 - q % 2 * 4, 1, '#746c70') for q in range((b - 5) // 4)]; R(x + a // 2, y, 2, 2, '#d04050')
    [g.line(p, fill=hexc('#c03c4c')) for p in ([(61, 23), (90, 22), (119, 25), (142, 22)], [(90, 22), (96, 52), (132, 48)], [(61, 23), (61, 49)])]
    R(382, 12, 60, 106, '#241a1c'); [R(385, 15 + k * 25, 54, 22, '#3a2a28') or [R(387 + q * 5, 18 + k * 25 + (q * k) % 4, 4, 19 - (q * k) % 4, r.choice(('#5c3c44', '#40506c', '#7c6c54', '#3c4c40', '#6c6474', '#8c4c3c'))) for q in range(10) if (q + k * 3) % 8] for k in range(4)]
    R(462, 26, 54, 94, '#16131c'); R(465, 29, 48, 91, '#54404a'); R(471, 35, 36, 34, '#7c92b0'); [R(471, y, 36, 1, '#5c7090') for y in range(38, 69, 4)]; R(503, 76, 4, 7, '#d0aa58')
    R(12, 122, w - 24, h - 134, '#3c3c46'); [R(12 + ((x + y) % 2) * 0 + x * 28, 122 + y * 20, 27, 19, ('#40404c', '#3a3a45')[(x + y) % 2]) for x in range(19) for y in range(10) if 12 + x * 28 + 27 < w - 12 and 122 + y * 20 + 19 < h - 12]
    R(186, 150, 190, 118, '#1c2230'); R(190, 154, 182, 110, '#30405a'); R(198, 162, 166, 94, '#28364e')
    return luzq(im, [[271, 90, 190, (110, 142, 235), .95, .8], [280, 210, 130, (255, 196, 124), .95, .7], [100, 60, 90, (255, 206, 150), .3], [485, 60, 80, (150, 180, 230), .35]], (.46, .48, .68))
def mesa14():  # a mesa dele: pastas, abajur aceso e telefone (sprite, a base é o chão)
    im, g, R = nova(132, 66); K = '#14111a'; R(2, 20, 128, 44, K); R(4, 22, 124, 18, '#74503e'); R(4, 22, 124, 2, '#a47a5c'); R(4, 40, 124, 22, '#4c342e'); R(10, 44, 34, 14, '#5c4036'); R(88, 44, 34, 14, '#5c4036'); R(24, 50, 6, 2, '#d0aa58'); R(102, 50, 6, 2, '#d0aa58')
    g.polygon([(40, 26), (66, 25), (68, 36), (42, 37)], fill='#d8ccac'); [R(45, 28 + q * 3, 17 - q % 2 * 4, 1, '#8c8070') for q in range(3)]; R(74, 24, 26, 5, K); R(75, 25, 24, 3, '#c89c5c'); R(76, 28, 26, 5, K); R(77, 29, 24, 3, '#b88a4c'); R(78, 32, 22, 4, '#dcd4c0')
    R(12, 30, 16, 5, K); R(13, 31, 14, 3, '#5c5864'); R(18, 14, 3, 17, '#8c8494'); g.polygon([(10, 14), (15, 3), (25, 3), (30, 14)], fill=K); g.polygon([(12, 13), (16, 4), (24, 4), (28, 13)], fill='#3c7c5c'); R(16, 5, 7, 1, '#74b48c'); R(12, 13, 17, 2, '#fff0c0'); R(108, 26, 16, 9, K); R(109, 27, 14, 7, '#8c2c38'); R(107, 24, 18, 4, '#b43c48'); return im
def xicara14():  # mão e xícara no tamanho do retrato (64x64). A alça fica do lado da mão
    im, g, R = nova(64, 64); K = '#1a1420'
    g.polygon([(33, 63), (37, 40), (48, 34), (61, 42), (63, 63)], fill=K); g.polygon([(35, 63), (39, 43), (48, 37), (59, 44), (61, 63)], fill='#8c6a48'); g.polygon([(35, 63), (39, 43), (43, 41), (41, 63)], fill='#b08c60'); g.polygon([(36, 44), (47, 35), (54, 40), (42, 49)], fill='#e4e0e0'); g.polygon([(36, 44), (47, 35), (49, 37), (38, 46)], fill='#ffffff')
    g.rounded_rectangle((6, 13, 33, 43), 4, fill=K); g.rounded_rectangle((8, 15, 31, 41), 3, fill='#c8c4cc'); R(9, 17, 5, 22, '#f0eef0'); R(25, 17, 6, 22, '#948ea0'); R(12, 37, 16, 4, '#948ea0'); g.ellipse((7, 11, 32, 20), fill=K); g.ellipse((9, 12, 30, 18), fill='#e8e4e8'); g.ellipse((11, 13, 28, 18), fill='#3c2420'); R(14, 14, 8, 1, '#7c5040')
    g.polygon([(28, 23), (36, 19), (45, 22), (50, 32), (47, 40), (38, 44), (29, 40)], fill=K)
    for q in range(4): y = 21 + q * 5; g.rounded_rectangle((25 + q % 2, y, 42, y + 5), 2, fill=K); g.rounded_rectangle((26 + q % 2, y + 1, 41, y + 4), 1, fill='#d8a684'); R(27 + q % 2, y + 1, 12, 1, '#f4ccac')
    g.polygon([(38, 22), (45, 24), (48, 32), (45, 38), (38, 41)], fill='#d8a684'); g.line([(43, 25), (46, 32), (44, 37)], fill='#b07c64'); return im
def cabine14():  # moldura do carro visto pelo para-brisa (480x228): vidro transparente, painel e volante
    im, g, R = nova(480, 228); K = '#0b0a12'
    g.rectangle((0, 0, 480, 228), fill=K); g.polygon([(54, 24), (426, 24), (462, 164), (18, 164)], fill=(0, 0, 0, 0)); g.line([(54, 24), (18, 164)], fill='#2c2a3a', width=3); g.line([(426, 24), (462, 164)], fill='#2c2a3a', width=3); g.line([(54, 23), (426, 23)], fill='#34324a', width=2)
    R(0, 0, 480, 16, '#14121e'); g.rounded_rectangle((204, 14, 276, 38), 5, fill='#07060c'); g.rounded_rectangle((207, 17, 273, 35), 3, fill='#2c3450'); g.polygon([(214, 35), (232, 17), (240, 17), (222, 35)], fill='#4c5880')
    g.polygon([(0, 170), (90, 154), (390, 154), (480, 170), (480, 228), (0, 228)], fill='#1c1a28'); g.line([(0, 170), (90, 154), (390, 154), (480, 170)], fill='#4c4864', width=2); g.polygon([(0, 190), (120, 176), (360, 176), (480, 190), (480, 228), (0, 228)], fill='#12101a')
    [R(x, 160, 34, 3, '#0a0912') for x in (110, 300, 340)]
    return im
def volante14():
    im, g, R = nova(150, 92); g.ellipse((6, 6, 143, 140), outline='#0a0810', width=15); g.ellipse((9, 9, 140, 137), outline='#2c2a38', width=9); g.arc((10, 10, 139, 136), 195, 345, fill='#5c586c', width=2); g.polygon([(18, 72), (56, 62), (94, 62), (132, 72), (130, 84), (98, 80), (92, 92), (58, 92), (52, 80), (20, 84)], fill='#191722'); g.ellipse((58, 58, 92, 90), fill='#2c2a38'); R(70, 70, 10, 6, '#8c2c3c')
    for x, m in ((24, 1), (126, -1)):  # as luvas pretas
        q = lambda *l: [(x + m * a, b) for a, b in l]; g.polygon(q((-16, 34), (-4, 22), (12, 26), (17, 40), (10, 54), (-8, 58), (-18, 50)), fill='#07060b'); g.polygon(q((-13, 36), (-3, 25), (10, 28), (14, 40), (8, 51), (-7, 55), (-15, 48)), fill='#23222e')
        for k in range(4): g.line(q((-8 + k * 5, 27 + k), (-4 + k * 5, 38 + k)), fill='#3e3c4e', width=2)
    return im
CORES = [('#15151d', '#2a2a38', '#5c5c74'), ('#5c5a70', '#8a88a0', '#c8c8dc'), ('#7a2432', '#b03a48', '#ec7c80'), ('#22405c', '#38648c', '#80b4dc'), ('#7c5a2c', '#b48840', '#f0cc80'), ('#d0ccc8', '#ece8e4', '#ffffff')]
def carros14():  # traseira de 6 carros, 96x80 cada. O primeiro é o dele
    im, g, R = nova(576, 80)
    for i, (e, m, c) in enumerate(CORES):
        X = i * 96; q = lambda *l: [(X + a, b) for a, b in l] + [(X + 95 - a, b) for a, b in l[::-1]]; K = '#0a0910'; b = lambda x, y, a, h, cor: (R(X + x, y, a, h, cor), R(X + 96 - x - a, y, a, h, cor))
        b(9, 54, 17, 22, K); b(11, 56, 13, 19, '#1c1b24'); b(11, 60, 13, 1, '#34323e'); b(11, 66, 13, 1, '#34323e')
        g.polygon(q((5, 66), (4, 40), (10, 31), (22, 28), (29, 9), (36, 6)), fill=K); g.polygon(q((7, 64), (6, 41), (12, 33), (24, 30), (31, 11), (37, 8)), fill=m); g.polygon(q((31, 12), (37, 8), (47, 8)), fill=c)
        g.polygon(q((27, 29), (33, 13), (47, 13)), fill='#10131f'); g.polygon([(X + 35, 28), (X + 42, 14), (X + 50, 14), (X + 43, 28)], fill='#2c3654'); R(X + 12, 32, 72, 2, c); R(X + 7, 38, 82, 3, c if i else '#44445a'); R(X + 7, 52, 82, 12, e); R(X + 30, 43, 36, 11, e); R(X + 38, 45, 20, 8, '#d8d4c8'); [R(X + 40 + k * 3, 47, 2, 4, '#3c3844') for k in range(6)]
        b(8, 41, 19, 9, K); b(9, 42, 17, 7, '#8c1424'); b(9, 42, 17, 3, '#ff4c5c'); b(11, 43, 8, 1, '#ffd0c8'); R(X + 22, 62, 52, 5, '#15141c'); b(25, 64, 7, 4, '#5c5a68'); b(26, 65, 5, 2, '#0a0910')
        if i == 0: R(X + 10, 25, 76, 4, K); R(X + 11, 25, 74, 1, '#6c6c88'); b(20, 28, 4, 5, K); R(X + 9, 50, 78, 1, '#8c1c30')
    return im
def fachadas14():  # faixa de prédios de 1536x240 que se repete; o topo é transparente. A rua do jogo a coloca em perspectiva
    im, g, R = nova(1536, 240); r = random.Random(77); x = 0; k = 0
    PA = ('#2a2440', '#33284a', '#25283f', '#3c2a44', '#222840', '#2f2a4c'); NE = ('#ff4c78', '#48d8e8', '#ffb048', '#b070ff', '#58e8a0', '#ff6c50'); NO = ('BAR', 'HOTEL', '24H', 'CAFE', 'CINE', 'JOGOS', 'MOTEL', 'TAXI', 'LUZ', 'NOITE')
    while x < 1536:
        w = min(r.choice((96, 112, 128, 144)), 1536 - x); w = 1536 - x if 1536 - x - w < 90 else w; t = r.randrange(4, 92); c = PA[k % 6]; h = 240 - t; n = NE[k % 6]
        R(x, t, w, h, c); R(x, t, 3, h, cla(c, .16)); R(x + w - 4, t, 4, h, esc(c, .5)); R(x, t, w, 4, cla(c, .22)); R(x, t + 4, w, 2, esc(c, .45))
        if t > 14: R(x + w // 3, t - 12, 18, 12, esc(c, .3)); R(x + w // 3 + 26, t - 14, 1, 14, '#4c4868')
        for y in range(t + 14, 172, 18):
            for a in range(x + 10, x + w - 14, 16):
                on = r.random(); R(a - 1, y - 1, 10, 12, esc(c, .5)); R(a, y, 8, 10, r.choice(('#f4c878', '#ffdc98', '#d89c5c')) if on < .27 else '#6c88c0' if on < .33 else '#181a30'); (R(a, y + 5, 8, 1, '#a8784c') if on < .27 else None)
            if k % 3 == 1: R(x + 6, y + 13, w - 12, 1, esc(c, .4))
        R(x, 178, w, 62, esc(c, .42)); R(x + 6, 192, w - 12, 44, '#120f1c'); q = r.randrange(3)
        if q < 2:
            R(x + 9, 195, w - 18, 34, ('#e0a860', '#7cc4d0')[q]); R(x + 9, 195, w - 18, 7, ('#ffe4ac', '#d0f4f8')[q]); [R(a, 206, r.randrange(5, 12), 23, ('#8c5c3c', '#3c6c80')[q]) for a in range(x + 14, x + w - 24, 17)]; R(x + w // 2 - 1, 195, 3, 34, '#241c28'); [R(a, 186, 8, 8, n if (a - x) // 8 % 2 else '#e8dce0') for a in range(x + 5, x + w - 10, 8)]
        else: [R(x + 9, y, w - 18, 3, '#34324a') for y in range(196, 234, 5)]
        s = NO[k % 10]
        if k % 2 == 0: L = len(s) * 11 + 12; a = x + (w - L) // 2; R(a - 2, 162, L + 4, 22, n); R(a, 164, L, 18, '#150f20'); letras14(R, a + 7, 166, s, n)
        else:
            a = x + w - 22; H = len(s) * 16 + 8; R(a - 2, 84, 18, H + 4, n); R(a, 86, 14, H, '#150f20'); [letras14(R, a + 3, 90 + i * 16, u, n) for i, u in enumerate(s)]
        x += w; k += 1
    R(0, 236, 1536, 4, '#3c3850'); return im
GL = dict(P=('11110', '10001', '11110', '10000', '10000'), A=('01110', '10001', '11111', '10001', '10001'), B=('11110', '10001', '11110', '10001', '11110'), C=('01111', '10000', '10000', '10000', '01111'), E=('11111', '10000', '11110', '10000', '11111'), F=('11111', '10000', '11110', '10000', '10000'), G=('01111', '10000', '10011', '10001', '01111'), H=('10001', '10001', '11111', '10001', '10001'), I=('11111', '00100', '00100', '00100', '11111'), J=('00111', '00010', '00010', '10010', '01100'), L=('10000', '10000', '10000', '10000', '11111'), M=('10001', '11011', '10101', '10001', '10001'), N=('10001', '11001', '10101', '10011', '10001'), O=('01110', '10001', '10001', '10001', '01110'), R=('11110', '10001', '11110', '10010', '10001'), S=('01111', '10000', '01110', '00001', '11110'), T=('11111', '00100', '00100', '00100', '00100'), U=('10001', '10001', '10001', '10001', '01110'), X=('10001', '01010', '00100', '01010', '10001'), Z=('11111', '00010', '00100', '01000', '11111'))
GL.update({'2': ('11110', '00001', '01110', '10000', '11111'), '4': ('10010', '10010', '11111', '00010', '00010')})
def letras14(R, x, y, t, c):
    for i, u in enumerate(t):
        for j, l in enumerate(GL[u]): [R(x + i * 11 + k * 2 - (0 if len(t) > 1 else 1), y + j * 3 - (0 if len(t) > 1 else 0), 2, 3 if j < 4 else 2, '#fff0ee' if (k + j) % 5 else c) for k, b in enumerate(l) if b == '1']
def tudo14():
    A = dict(sala14=sala14(), painel14=painel14(), armas14=armas14(), escrit14=escrit14(), mesa14=mesa14(), xicara14=xicara14(), cabine14=cabine14(), volante14=volante14(), carros14=carros14(), fachadas14=fachadas14())
    fu = A['escrit14'].convert('RGB').crop((120, 0, 440, 160)).resize((160, 80), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.6)); A['fundoesc14'] = fu
    fu = A['sala14'].convert('RGB').crop((330, 0, 650, 160)).resize((160, 80), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.6)); A['fundosala14'] = fu
    for n, i in A.items(): i.save(D + n + '.png', optimize=True)
    return A
if __name__ == '__main__':
    import sys; A = tudo14(); Z = Image.new('RGB', (1560, 1500), '#556'); P = dict(sala14=(0, 0, 1), painel14=(710, 0, 1.5), armas14=(1100, 640, 2), escrit14=(0, 430, 1), mesa14=(570, 430, 2), xicara14=(860, 430, 4), cabine14=(0, 770, 1), volante14=(490, 770, 2), carros14=(0, 1010, 2), fachadas14=(0, 1180, 1), fundoesc14=(1130, 430, 1), fundosala14=(1300, 430, 1))
    for n, (x, y, k) in P.items(): i = A[n].convert('RGBA'); i = i.resize((int(i.width * k), int(i.height * k)), 0); Z.paste(i, (x, y), i)
    Z.save(sys.argv[1])
