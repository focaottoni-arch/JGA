# Cenários (270 de altura; parede acaba em y=188, pés entre 198 e 246) e objetos soltos.
from pixel import *
import random, json
HH, CH = 270, 188
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.
c_ = lambda h: np.array(hexc(h), float)
def base(w, faixas):  # degradê com pontilhado
    A = np.zeros((HH, w, 3)); D = np.tile(BAY, (HH // 4 + 1, w // 4 + 1))[:HH, :w]
    for (y0, a), (y1, b) in zip(faixas, faixas[1:]):
        t = (np.arange(y0, y1) - y0) / max(1, y1 - y0); q = np.floor(t[:, None] * 6 + D[y0:y1]) / 6; A[y0:y1] = c_(a) + (c_(b) - c_(a)) * np.clip(q, 0, 1)[..., None]
    return Image.fromarray(A.clip(0, 255).astype(np.uint8))
def luz(im, x, y, rx, ry, c, f, passos=5):  # clarão em degraus pontilhados
    A = np.array(im, float); h, w = A.shape[:2]; Y, X = np.mgrid[0:h, 0:w]; d = np.sqrt(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2); t = np.clip(1 - d, 0, 1); D = np.tile(BAY, (h // 4 + 1, w // 4 + 1))[:h, :w]; q = np.floor(t * passos + D) / passos * f; A += (c_(c) - A * .35) * q[..., None]; im.paste(Image.fromarray(A.clip(0, 255).astype(np.uint8)))
def esc(im, x0, y0, x1, y1, f): P = im.crop((x0, y0, x1, y1)); im.paste(Image.fromarray((np.array(P, float) * f).astype(np.uint8)), (x0, y0))
def piso(g, w, y0, a, b, junta, n=9, k=1.):  # xadrez em perspectiva
    ys = [y0 + (HH - y0) * (i / n) ** 1.35 for i in range(n + 1)]
    for i in range(n):
        s0, s1 = 26 + i * 5.2, 26 + (i + 1) * 5.2; m = int(w / 26 / 2) + 3
        for j in range(-m, m): g.polygon([(w / 2 + j * s0, ys[i]), (w / 2 + (j + 1) * s0, ys[i]), (w / 2 + (j + 1) * s1, ys[i + 1]), (w / 2 + j * s1, ys[i + 1])], fill=hexc(a if (i + j) % 2 else b))
        g.line([(0, ys[i]), (w, ys[i])], fill=hexc(junta))
def cidade(g, x0, y0, x1, y1, r, cor=('#1c2440', '#2c3858'), jan='#e8b868', dens=.3):
    for k, c in enumerate(cor[::-1]):
        x = x0
        while x < x1:
            w = r.randrange(8, 20); h = r.randrange(int((y1 - y0) * (.35 - k * .12)), int((y1 - y0) * (.8 - k * .24))); X = min(x1, x + w); g.rectangle([x, y1 - h, X, y1], fill=hexc(c))
            for yy in range(y1 - h + 3, y1 - 1, 4):
                for xx in range(x + 2, X - 1, 3):
                    if r.random() < dens: g.point((xx, yy), fill=hexc(jan if r.random() < .8 else '#8cb8d8'))
            x += w
def restaurante():
    w = 900; r = random.Random(4); im = base(w, [(0, '#241820'), (60, '#4c3030'), (130, '#94694c'), (188, '#a87c58'), (270, '#a87c58')]); g = ImageDraw.Draw(im)
    for x in range(0, w, 100):  # painéis dourados
        g.rectangle([x + 14, 96, x + 86, 156], outline=hexc('#c49a64')); g.rectangle([x + 16, 98, x + 84, 154], outline=hexc('#7c5440'))
    for x in (110, 310, 510, 680):  # janelas com a cidade
        g.rectangle([x - 4, 34, x + 84, 150], fill=hexc('#3c2424')); g.rectangle([x, 38, x + 80, 146], fill=hexc('#141c38')); g.rectangle([x, 90, x + 80, 146], fill=hexc('#24305c')); cidade(g, x, 60, x + 80, 146, r); [g.line([(q, 38), (q, 146)], fill=hexc('#5c3c30'), width=2) for q in (x + 26, x + 54)]; g.line([(x, 78), (x + 80, 78)], fill=hexc('#5c3c30'), width=2)
        for s in (-1, 1):  # cortinas
            for k in range(7): X = x + 40 + s * (50 - k * 3); g.rectangle([X - 1, 26, X + 2, 158 - k * 5], fill=hexc(('#7c2434', '#5c1828', '#94303c')[k % 3]))
        g.rectangle([x - 16, 22, x + 96, 29], fill=hexc('#c49a58')); g.line([(x - 16, 23), (x + 96, 23)], fill=hexc('#f0d090'))
    for x in (56, 256, 456, 656, 852):  # colunas
        g.rectangle([x - 11, 0, x + 11, 188], fill=hexc('#b49878')); g.rectangle([x - 11, 0, x - 5, 188], fill=hexc('#dcc4a0')); g.rectangle([x + 5, 0, x + 11, 188], fill=hexc('#84684c')); [g.line([(x + q, 24), (x + q, 170)], fill=hexc('#94785c')) for q in (-3, 1)]; g.rectangle([x - 15, 172, x + 15, 188], fill=hexc('#c4a884')); g.line([(x - 15, 172), (x + 15, 172)], fill=hexc('#f0dcb8')); g.rectangle([x - 15, 14, x + 15, 24], fill=hexc('#c49a58')); g.line([(x - 15, 14), (x + 15, 14)], fill=hexc('#f0d090'))
    g.rectangle([0, 160, w, 187], fill=hexc('#5c382c')); g.line([(0, 160), (w, 160)], fill=hexc('#a8744c')); g.line([(0, 187), (w, 187)], fill=hexc('#2c1a18')); [g.rectangle([x + 4, 165, x + 44, 183], outline=hexc('#7c4c38')) for x in range(0, w, 50)]
    for x in (56, 256, 456, 656, 852): g.rectangle([x - 11, 160, x + 11, 171], fill=hexc('#b49878')); g.rectangle([x - 11, 160, x - 5, 171], fill=hexc('#dcc4a0')); g.rectangle([x - 15, 172, x + 15, 188], fill=hexc('#c4a884')); g.line([(x - 15, 172), (x + 15, 172)], fill=hexc('#f0dcb8'))
    # entrada à esquerda, porta da cozinha à direita
    g.rectangle([-2, 70, 34, 188], fill=hexc('#341c1c')); g.rectangle([2, 76, 28, 188], fill=hexc('#1c2844')); g.line([(28, 76), (28, 188)], fill=hexc('#c49a58')); g.rectangle([20, 130, 24, 142], fill=hexc('#f0d090'))
    g.rectangle([776, 78, 838, 188], fill=hexc('#3c2420')); g.rectangle([782, 84, 832, 188], fill=hexc('#8c8c98')); g.rectangle([806, 84, 808, 188], fill=hexc('#4c4c5c')); [(g.ellipse([X - 8, 102, X + 8, 118], fill=hexc('#4c5060')), g.ellipse([X - 6, 104, X + 6, 116], fill=hexc('#ffe8b0'))) for X in (794, 820)]; g.rectangle([782, 170, 832, 187], fill=hexc('#6c6c7c')); g.rectangle([784, 60, 830, 74], fill=hexc('#2c1a18')); [g.line([(X, 65), (X, 69)], fill=hexc('#e8a850')) for X in range(790, 826, 3)]
    # adega
    g.rectangle([586, 60, 640, 160], fill=hexc('#3c2420'))
    for yy in range(66, 156, 11):
        for xx in range(591, 637, 8): g.ellipse([xx, yy, xx + 6, yy + 6], fill=hexc(r.choice(['#5c1c2c', '#2c4c3c', '#4c2c44', '#1c1014']))); g.point((xx + 2, yy + 2), fill=hexc('#d8b880'))
    piso(g, w, 188, '#c4a888', '#94745c', '#7c5c48'); g.polygon([(0, 214), (w, 214), (w, 240), (0, 240)], fill=hexc('#6c2030')); [g.line([(0, y), (w, y)], fill=hexc('#c49a58')) for y in (216, 238)]; [g.polygon([(x, 227), (x + 7, 223), (x + 14, 227), (x + 7, 231)], outline=hexc('#94384c')) for x in range(0, w, 28)]
    for x in (160, 350, 556, 740):  # lustres
        g.line([(x, 0), (x, 26)], fill=hexc('#c49a58')); [g.line([(x - s, 34 + abs(s) // 9), (x + s, 34 + abs(s) // 9)], fill=hexc('#c49a58')) for s in (24, 14)]; g.polygon([(x - 26, 36), (x + 26, 36), (x + 14, 48), (x, 54), (x - 14, 48)], fill=hexc('#ecd4a0')); [g.line([(x + q, 37), (x + q, 50 - abs(q) // 2)], fill=hexc('#fff8dc' if q % 8 else '#c8a470')) for q in range(-24, 25, 4)]; [(g.rectangle([x + q, 27, x + q + 1, 33], fill=hexc('#fff4d0')), g.point((x + q, 25), fill=hexc('#ffc060'))) for q in range(-24, 25, 12)]
        luz(im, x, 46, 110, 100, '#ffc878', .42); luz(im, x, 222, 90, 26, '#ffd8a0', .22)
    luz(im, 808, 112, 50, 60, '#ffe8b8', .25); return im
def cozinha():
    w = 640; r = random.Random(7); im = base(w, [(0, '#1c2430'), (50, '#3c4c5c'), (120, '#7c94a0'), (188, '#94a8b0'), (270, '#94a8b0')]); g = ImageDraw.Draw(im); [g.line([(0, y), (w, y)], fill=tuple(int(v * .86) for v in im.getpixel((3, y)))) for y in range(64, 188, 8)]
    for y in range(64, 188, 8): [g.line([(x + (y // 8 % 2) * 6, y), (x + (y // 8 % 2) * 6, y + 7)], fill=tuple(int(v * .86) for v in im.getpixel((3, y + 2)))) for x in range(0, w, 12)]
    g.rectangle([0, 0, w, 10], fill=hexc('#28303c')); [(g.rectangle([x, 10, x + 70, 15], fill=hexc('#e8f0f0')), g.line([(x, 16), (x + 70, 16)], fill=hexc('#8c9ca4'))) for x in (60, 210, 360, 510)]
    g.polygon([(190, 40), (450, 40), (474, 74), (166, 74)], fill=hexc('#6c7884')); g.polygon([(190, 40), (450, 40), (453, 46), (187, 46)], fill=hexc('#b0bcc4')); g.rectangle([166, 74, 474, 80], fill=hexc('#c4d0d4')); g.line([(166, 81), (474, 81)], fill=hexc('#3c4450')); [g.line([(x, 48), (x - 6 if x < 320 else x + 6, 73)], fill=hexc('#5c6874')) for x in range(210, 450, 26)]
    g.line([(20, 66), (150, 66)], fill=hexc('#3c4450'), width=2); g.line([(490, 66), (620, 66)], fill=hexc('#3c4450'), width=2)
    for x in list(range(28, 150, 24)) + list(range(498, 620, 24)):  # panelas penduradas
        q = r.choice([7, 8, 10]); c = r.choice(['#a86444', '#4c5460', '#8c98a0']); g.line([(x, 67), (x, 82)], fill=hexc('#3c4450'), width=2); g.ellipse([x - q, 82, x + q, 82 + 2 * q], fill=hexc('#242a34')); g.ellipse([x - q + 1, 83, x + q - 1, 81 + 2 * q], fill=hexc(c)); g.ellipse([x - q + 3, 85, x + q - 4, 78 + 2 * q], fill=tuple(int(v * .7) for v in hexc(c)))
    def bancada(x0, x1, c='#a8b4bc'): g.rectangle([x0, 134, x1, 187], fill=hexc('#6c7884')); g.rectangle([x0 - 3, 130, x1 + 3, 136], fill=hexc(c)); g.line([(x0 - 3, 130), (x1 + 3, 130)], fill=hexc('#ecf4f4')); [(g.rectangle([x, 141, min(x1, x + 36) - 3, 184], outline=hexc('#4c5864')), g.line([(x + 8, 146), (min(x1, x + 36) - 12, 146)], fill=hexc('#c4d0d4'))) for x in range(x0 + 3, x1 - 12, 38)]
    bancada(16, 160); bancada(480, 624); bancada(180, 460, '#444c58')
    for x in range(186, 456, 54):  # fogões
        g.rectangle([x, 141, x + 48, 184], fill=hexc('#3c444c')); g.rectangle([x + 6, 154, x + 42, 178], fill=hexc('#1c1c24')); g.rectangle([x + 9, 157, x + 39, 175], fill=hexc('#7c3420')); g.rectangle([x + 9, 168, x + 39, 175], fill=hexc('#c86830')); [g.ellipse([q, 144, q + 5, 149], fill=hexc('#c4d0d4')) for q in (x + 8, x + 21, x + 34)]; g.rectangle([x + 10, 112, x + 38, 128], fill=hexc('#8c98a0')); g.rectangle([x + 10, 112, x + 16, 128], fill=hexc('#c4d0d4')); g.rectangle([x + 8, 110, x + 40, 113], fill=hexc('#5c6874')); [g.line([(q, 129), (q, 127 + q % 2)], fill=hexc('#58a8e8')) for q in range(x + 8, x + 41, 2)]
    for x, c in [(34, '#a83c34'), (46, '#d89038'), (58, '#5c8c4c'), (70, '#d89038'), (530, '#5c8c4c'), (542, '#a83c34'), (556, '#e8dcc0')]: g.ellipse([x, 121, x + 11, 131], fill=hexc(c)); g.point((x + 3, 124), fill=hexc('#fff0d8'))
    g.rectangle([96, 124, 140, 130], fill=hexc('#a87848')); g.rectangle([580, 108, 596, 130], fill=hexc('#e8e4dc')); g.rectangle([600, 116, 614, 130], fill=hexc('#a86444'))
    piso(g, w, 188, '#a4b0b4', '#78868e', '#5c6870'); [luz(im, x, 14, 110, 90, '#d8f0ff', .3) for x in (95, 245, 395, 545)]; [luz(im, x + 24, 180, 40, 26, '#ff9848', .3) for x in range(186, 456, 54)]; luz(im, 320, 226, 280, 34, '#e8f4f8', .14); return im
def servico():
    w = 480; im = base(w, [(0, '#14181c'), (70, '#2c3834'), (140, '#546860'), (188, '#5c7068'), (270, '#5c7068')]); g = ImageDraw.Draw(im); g.rectangle([0, 130, w, 187], fill=hexc('#3c4c48')); g.line([(0, 130), (w, 130)], fill=hexc('#8ca49c')); [g.line([(x, 131), (x, 187)], fill=hexc('#344440')) for x in range(0, w, 16)]
    for y, c in ((22, '#6c7c78'), (34, '#8c5c40')): g.rectangle([0, y, w, y + 6], fill=hexc(c)); g.line([(0, y + 1), (w, y + 1)], fill=hexc('#a8b8b0')); [g.rectangle([x, y - 1, x + 5, y + 7], fill=hexc('#4c5854')) for x in range(30, w, 90)]
    for x in (120, 330): g.rectangle([x - 26, 74, x + 26, 187], fill=hexc('#24302c')); g.rectangle([x - 22, 78, x + 22, 187], fill=hexc('#7c8c84' if x == 120 else '#8c8c98')); g.rectangle([x - 16, 86, x + 16, 122], outline=hexc('#5c6c64')); g.rectangle([x + 12, 134, x + 16, 142], fill=hexc('#d8c068'))
    g.rectangle([98, 62, 142, 72], fill=hexc('#d8dcd0')); [g.line([(x, 66), (x, 68)], fill=hexc('#344440')) for x in range(103, 138, 3)]; g.ellipse([322, 92, 338, 108], fill=hexc('#ffe8b0'))
    for x, c in ((200, '#486c8c'), (222, '#8c4c40')): g.polygon([(x, 172), (x + 18, 172), (x + 16, 190), (x + 2, 190)], fill=hexc(c)); g.arc([x, 164, x + 18, 180], 180, 360, fill=hexc('#a8b8b0'))
    [g.line([(210 + k * 7, 176), (236 + k * 5, 84)], fill=hexc('#b89460'), width=2) for k in range(2)]; [g.rectangle([402 + a, 150 - b, 432 + a, 186 - b], fill=hexc('#a87c50'), outline=hexc('#6c4830')) for a, b in ((0, 0), (32, 0), (14, 36))]; piso(g, w, 188, '#788880', '#64746c', '#4c5c54'); [(g.rectangle([x - 20, 12, x + 20, 15], fill=hexc('#e8fff0')), luz(im, x, 20, 90, 170, '#c8f0d8', .34), luz(im, x, 224, 90, 24, '#d8f8e8', .2)) for x in (120, 330)]; return im
def escola():  # instituição, de noite, por fora
    w = 480; r = random.Random(3); im = base(w, [(0, '#0c1020'), (110, '#24304c'), (188, '#44546c'), (270, '#1c2430')]); g = ImageDraw.Draw(im); [g.point((r.randrange(w), r.randrange(100)), fill=hexc('#8c9cc0')) for _ in range(70)]; luz(im, 392, 40, 70, 70, '#8ca4d0', .3); g.ellipse([376, 24, 408, 56], fill=hexc('#d8e0ec')); [g.ellipse([a, b, a + c, b + c], fill=hexc('#b4c0d4')) for a, b, c in ((384, 32, 7), (396, 40, 5), (390, 46, 4))]
    g.rectangle([90, 70, 350, 200], fill=hexc('#1c2434')); g.polygon([(80, 72), (360, 72), (330, 46), (110, 46)], fill=hexc('#141a28')); g.polygon([(190, 70), (250, 70), (220, 34)], fill=hexc('#202a3c')); g.rectangle([216, 20, 223, 40], fill=hexc('#202a3c'))
    for y in (84, 124, 162):
        for x in range(104, 340, 30):
            if not (190 < x < 240 and y > 150): g.rectangle([x, y, x + 16, y + 24], fill=hexc('#0c1018')); a = (x, y) in ((224, 84), (134, 124), (284, 124)); g.rectangle([x + 2, y + 2, x + 14, y + 22], fill=hexc('#d8b468' if a else '#28344c')); g.line([(x + 8, y), (x + 8, y + 24)], fill=hexc('#0c1018')); g.line([(x, y + 11), (x + 16, y + 11)], fill=hexc('#0c1018'))
    g.rectangle([204, 156, 236, 200], fill=hexc('#0c1018')); g.rectangle([0, 198, w, 270], fill=hexc('#141c24')); [g.line([(x, 206 + abs(x - 240) // 40), (x + 4, 205)], fill=hexc('#28343c')) for x in range(0, w, 7)]
    for x in range(0, w, 12):  # grade
        if not 196 < x < 246: g.line([(x, 168), (x, 226)], fill=hexc('#080a10'), width=2); g.polygon([(x - 2, 168), (x + 1, 161), (x + 4, 168)], fill=hexc('#080a10'))
    g.line([(0, 180), (194, 180)], fill=hexc('#080a10'), width=2); g.line([(248, 180), (w, 180)], fill=hexc('#080a10'), width=2); return im
def galpao():  # sala do programa
    w = 480; im = base(w, [(0, '#101216'), (80, '#282c34'), (188, '#50565f'), (270, '#50565f')]); g = ImageDraw.Draw(im)
    for x in range(0, w, 60): g.line([(x, 0), (x, 188)], fill=hexc('#1c2028')); g.line([(x + 1, 40), (x + 1, 188)], fill=hexc('#5c646c'))
    [g.line([(0, y), (w, y)], fill=hexc('#22262e')) for y in (62, 124)]; g.rectangle([0, 148, w, 158], fill=hexc('#742430')); g.rectangle([196, 74, 284, 124], fill=hexc('#14161c')); g.rectangle([199, 77, 281, 121], fill=hexc('#742430'))
    for k, ch in enumerate(('0110 1001 1000 1000 0110', '0110 1001 1000 1000 0110', '0110 1001 1111 1001 1001')):  # letras CCA
        for a, l in enumerate(ch.split()):
            for b, v in enumerate(l):
                if v == '1': g.rectangle([208 + k * 24 + b * 4, 87 + a * 5, 211 + k * 24 + b * 4, 91 + a * 5], fill=hexc('#e4dcd4'))
    piso(g, w, 188, '#6c727a', '#5c626a', '#444a52'); [(g.polygon([(x - 14, 24), (x + 14, 24), (x + 6, 14), (x - 6, 14)], fill=hexc('#0c0e12')), g.line([(x, 0), (x, 14)], fill=hexc('#0c0e12')), g.rectangle([x - 11, 24, x + 11, 25], fill=hexc('#fff4d8')), luz(im, x, 24, 70, 200, '#ffe8c0', .4), luz(im, x, 224, 74, 24, '#ffe8c0', .3)) for x in (90, 240, 390)]; return im
def ceu():
    w = 480; r = random.Random(9); im = base(w, [(0, '#0c1024'), (90, '#2c2c54'), (190, '#8c5c74'), (240, '#c88874'), (270, '#c88874')]); g = ImageDraw.Draw(im); [g.point((r.randrange(w), r.randrange(110)), fill=hexc('#a8b0d8')) for _ in range(90)]; luz(im, 330, 70, 90, 90, '#d8b8c8', .3); g.ellipse([304, 44, 356, 96], fill=hexc('#ecdcd4')); [g.ellipse([a, b, a + c, b + c], fill=hexc('#d0bcc0')) for a, b, c in ((314, 56, 11), (336, 68, 8), (324, 78, 6), (342, 54, 5))]; [g.line([(x, y), (x + n, y)], fill=hexc('#6c4c70')) for x, y, n in ((20, 120, 90), (50, 124, 120), (210, 138, 70), (380, 128, 80), (360, 132, 60))]; return im
def predios(k):
    w = 480; r = random.Random(20 + k); im = Image.new('RGBA', (w, HH), (0, 0, 0, 0)); g = ImageDraw.Draw(im); c = ('#4c3c5c', '#2c2844')[k]; x = 0
    while x < w:
        L = min(w - x, r.randrange(26, 52)); L = w - x if w - x - L < 14 else L; h = r.randrange(70, 150) - k * 14; g.rectangle([x, HH - h - 40, x + L - 1, HH], fill=hexc(c)); g.line([(x, HH - h - 40), (x + L - 1, HH - h - 40)], fill=tuple(int(v * 1.3) for v in hexc(c)))
        if r.random() < .5: X = x + L // 2; g.line([(X, HH - h - 58), (X, HH - h - 40)], fill=hexc(c)); g.point((X, HH - h - 59), fill=hexc('#ff5c4c'))
        elif L > 30: g.rectangle([x + 7, HH - h - 54, x + 21, HH - h - 40], fill=hexc(c)); g.polygon([(x + 5, HH - h - 54), (x + 23, HH - h - 54), (x + 14, HH - h - 61)], fill=hexc(c))
        for yy in range(HH - h - 34, HH, 8): [g.rectangle([xx, yy, xx + 2, yy + 3], fill=hexc(r.choice(['#e8b468', '#d89858']) if r.random() < .34 else ('#5c4c6c', '#38345c')[k])) for xx in range(x + 4, x + L - 5, 7)]
        x += L
    return im
def telha():  # telhado repetível de 64: beirada e fachada
    im = Image.new('RGBA', (64, 90), hexc('#3c3440') + (255,)); g = ImageDraw.Draw(im); g.rectangle([0, 0, 63, 13], fill=hexc('#7c7080')); [g.point((x * 7 % 64, 3 + x % 10), fill=hexc('#948898' if x % 3 else '#645868')) for x in range(40)]; g.line([(0, 0), (63, 0)], fill=hexc('#a498a4')); g.rectangle([0, 14, 63, 20], fill=hexc('#544858')); g.line([(0, 14), (63, 14)], fill=hexc('#b0a4ac')); g.line([(0, 21), (63, 21)], fill=hexc('#1c1824'))
    for y in range(24, 90, 6): g.line([(0, y), (63, y)], fill=hexc('#302a34')); [g.line([(x + (y // 6 % 2) * 6, y), (x + (y // 6 % 2) * 6, y + 5)], fill=hexc('#302a34')) for x in range(0, 64, 12)]
    [(g.rectangle([x, 34, x + 14, 56], fill=hexc('#1c1824')), g.rectangle([x + 2, 36, x + 12, 54], fill=hexc(c))) for x, c in ((10, '#d8a058'), (40, '#40385c'))]; return im
PW, PH = 120, 90
def objetos():
    L = {}
    def O(n, d): s = Des(PW, PH); s.lim = 200; d(s); L[n] = s.fim(cor='#14101c')
    def mesa(s, extra=0): s.lin([(60, 60), (60, 84)], 5, '#5c3c2c'); s.pol([(40, 86), (80, 86), (66, 80), (54, 80)], '#5c3c2c'); s.pol([(24, 46), (96, 46), (99, 70), (90, 66), (80, 72), (70, 67), (60, 73), (50, 67), (40, 72), (30, 66), (21, 70)], '#e4dcd8'); s.eli(60, 46, 37, 7, '#f8f4f0'); s.eli(42, 46, 8, 2.4, '#d0d8e0'); s.eli(78, 46, 8, 2.4, '#d0d8e0'); s.lin([(60, 45), (60, 34)], 2.4, '#e8e0c8'); s.lin([(60, 33), (60, 29)], 1.8, '#ffb040', linha=0); s.brilho(60, 30, 16, '#ffc060', .45); s.lin([(51, 45), (51, 38)], .8, '#c8d8e8', linha=0); s.eli(51, 36, 2.4, 3, '#a8283c' if not extra else '#c8dce8')
    O('mesa', mesa); O('mesa2', lambda s: mesa(s, 1))
    O('cadeira', lambda s: (s.lin([(48, 60), (45, 86)], 3, '#5c3828'), s.lin([(74, 62), (76, 86)], 3, '#5c3828'), s.pol([(44, 58), (78, 58), (78, 64), (44, 64)], '#8c2c3c'), s.pol([(42, 60), (48, 60), (46, 22), (39, 24)], '#6c4430')))
    O('balcao', lambda s: (s.pol([(34, 40), (86, 40), (82, 86), (38, 86)], '#6c4030'), s.pol([(30, 35), (90, 35), (90, 41), (30, 41)], '#a87448'), s.pol([(48, 26), (70, 26), (73, 35), (46, 35)], '#ece4d4'), s.eli(60, 62, 8, 8, '#c49a58')))
    O('prato', lambda s: (s.eli(60, 45, 8, 3.4, '#f4f4f8'), s.eli(60, 44.6, 4.6, 1.6, '#c8d0dc', linha=0))); O('faca', lambda s: (s.lin([(50, 45), (58, 45)], 3, '#5c3828'), s.pol([(58, 42.6), (72, 44), (70, 47), (58, 47)], '#d8e4ec')))
    O('taca', lambda s: (s.lin([(60, 50), (60, 57)], 1, '#d8e8f0', linha=0), s.lin([(57, 57.4), (63, 57.4)], 1, '#d8e8f0', linha=0), s.eli(60, 46, 3.6, 4.4, '#a8283c')))
    O('caixa', lambda s: (s.ret(44, 56, 32, 30, '#8c6444'), s.lin([(46, 58), (74, 84)], 2.6, '#a87c54'), s.ret(44, 56, 32, 4, '#a87c54', linha=0), s.ret(44, 82, 32, 4, '#a87c54', linha=0)))
    O('ar', lambda s: (s.ret(38, 58, 44, 28, '#9ca4a8'), s.eli(54, 72, 10, 10, '#3c4450'), s.lin([(46, 72), (62, 72)], 2, '#7c8890', linha=0), s.lin([(54, 64), (54, 80)], 2, '#7c8890', linha=0), [s.lin([(68, y), (78, y)], 1, '#5c6870', linha=0) for y in (64, 68, 72, 76)]))
    O('cano', lambda s: (s.ret(6, 22, 108, 9, '#a87048'), [s.ret(x, 20, 5, 13, '#6c4838') for x in (18, 58, 98)], s.lin([(12, 32), (12, 86)], 3, '#544858'), s.lin([(108, 32), (108, 86)], 3, '#544858'), [s.lin([(x, 32), (x - 1, 38)], 1.4, '#d8d0d8', linha=0) for x in range(30, 96, 11)]))
    O('porta', lambda s: (s.ret(30, 14, 54, 72, '#544858'), s.pol([(26, 14), (88, 14), (80, 6), (34, 6)], '#3c3440'), s.ret(42, 26, 26, 60, '#8c3440'), s.eli(63, 56, 1.8, 1.8, '#e8c878')))
    O('placa', lambda s: (s.lin([(40, 60), (40, 86)], 3, '#3c3440'), s.lin([(80, 60), (80, 86)], 3, '#3c3440'), s.ret(20, 26, 80, 36, '#241c30'), s.ret(23, 29, 74, 30, '#9c2c40')))
    O('fogo0', lambda s: fogo(s, 0)); O('fogo1', lambda s: fogo(s, 1)); O('fogo2', lambda s: fogo(s, 2)); folha(list(L.values()), 7, '../img/objetos.png', PW, PH); json.dump(dict(n=list(L), w=PW, h=PH, c=7), open('../img/objetos.json', 'w'))
def fogo(s, k):
    r = random.Random(k); j = lambda a: r.uniform(-a, a)
    for c, z in (('#c83820', 1), ('#f07c28', .72), ('#ffd868', .42)): s.pol([(60 - 15 * z, 86), (60 - 17 * z, 86 - 22 * z), (60 - 9 * z + j(3), 86 - 44 * z + j(6)), (60 - 5 * z, 86 - 30 * z), (60 + j(4), 86 - 66 * z + j(8)), (60 + 7 * z, 86 - 34 * z), (60 + 12 * z + j(3), 86 - 46 * z + j(6)), (60 + 16 * z, 86 - 18 * z), (60 + 14 * z, 86)], c, linha=0, chapado=1)
    s.brilho(60, 60, 30, '#ff8030', .3)
if __name__ == '__main__':
    for n, i in dict(escola=escola(), ceu=ceu()).items(): i.quantize(96, dither=0).save(f'../img/{n}.png', optimize=True)
    for k in (0, 1): predios(k).save(f'../img/predios{k}.png', optimize=True)
