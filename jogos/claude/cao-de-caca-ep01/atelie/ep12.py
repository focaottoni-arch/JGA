# EP 12 — a sede: pátio, galpão industrial, depósito, administração, o grande armazém, a estrada e a maleta. Grava temporada-1/ep-12-lealdade-e-traicao/dados.js
import json, sys, random
from ep06 import *
import lutadores12 as L12
IMGS = '../img/'; VERDE, VE2 = '#3f7a5c', '#2c5642'
def ab(im): g = ImageDraw.Draw(im); return g, (lambda x, y, a, b, c: R_(g, x, y, a, b, c))
def chao(R, g, r, x0, y0, x1, y1, c, c2, c3, q=40, man=26):
    R(x0, y0, x1 - x0, y1 - y0, c); [R(x0, y, x1 - x0, 1, c2) for y in range(y0, y1, q)]; [R(x, y0, 1, y1 - y0, c2) for x in range(x0, x1, q)]
    for _ in range(man * (x1 - x0) // 500): x, y = r.randrange(x0 + 8, x1 - 60), r.randrange(y0 + 10, y1 - 16); a = r.randrange(14, 54); g.ellipse([x, y, x + a, y + a // 3], fill=hexc(c3))
    for _ in range((x1 - x0) // 5): R(r.randrange(x0, x1 - 3), r.randrange(y0, y1 - 2), 2, 1, c2)
def janelao(R, x, y, w, h, c='#3c5470'): R(x - 3, y - 3, w + 6, h + 6, '#22252b'); R(x, y, w, h, c); [R(x + q, y, 2, h, '#22252b') for q in range(w // 4, w, w // 4)]; R(x, y + h // 2, w, 2, '#22252b'); R(x + 4, y + 3, w // 6, 2, '#90acc8')
def divisa(R, x, h, y0, c='#4c5058', a=214, b=300):  # parede com vão para o portão
    for p, q in ((36, a), (b, h)): R(x - 8, p, 16, q - p, '#24272d'); R(x - 6, p, 12, q - p, c); R(x - 6, p, 3, q - p, '#6c717a')
    R(x - 8, a - 30, 16, 30, '#383c44'); [R(x + s, y, 3, 8, '#d0a040') for s in (-14, 11) for y in range(a, b, 14)]
def placa(R, g, x, y, t, c=VE2, w=None, s=15): w = w or len(t) * 8 + 16; R(x - w // 2 - 1, y - 1, w + 2, 20, '#1c1f24'); R(x - w // 2, y, w, 18, c); R(x - w // 2, y, w, 2, VERDE); letras(g, x, y + 2, t, s, '#e8efe8', 'c')
def nave(w, h, divs, seed, pa='#5a5f66', ch=('#62645f', '#585a56', '#5c5e59'), nomes=()):  # galpão comprido em partes
    im, g = tela(w, h, '#14161b'); R = ab(im)[1]; g = ImageDraw.Draw(im); r = random.Random(seed)
    R(14, 0, w - 28, 116, pa); [R(x, 0, 2, 116, '#4e5259') for x in range(14, w - 14, 20)]; R(14, 0, w - 28, 10, '#33363c'); R(14, 12, w - 28, 4, '#7a7f86'); R(14, 74, w - 28, 12, VE2); R(14, 74, w - 28, 2, VERDE); R(14, 108, w - 28, 8, '#2c2f35'); chao(R, g, r, 14, 116, w - 14, h - 14, *ch); R(14, 116, w - 28, 5, '#2c2d2c')
    S = [[0, 0, w, 116], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 14, w, h]]
    for x in divs: divisa(R, x, h, 116); S += [[x - 8, 0, x + 8, 214], [x - 8, 296, x + 8, h]]
    for x, t in nomes: placa(R, g, x, 44, t)
    R(0, h - 14, w, 14, '#1c1e23'); R(0, h - 14, w, 2, '#4c5058'); return im, g, R, r, S
def tubos(R, x0, x1, y=22): R(x0, y, x1 - x0, 5, '#7c5c48'); R(x0, y, x1 - x0, 1, '#a07c60'); R(x0, y + 9, x1 - x0, 3, '#6c747c'); [R(x, y - 2, 4, 16, '#3c4048') for x in range(x0 + 30, x1, 90)]
def portaA(R, x, ab=0, c='#6c747c'): R(x - 24, 44, 48, 72, '#1c1f24'); R(x - 21, 47, 42, 69, '#0c0e12' if ab else c); (None if ab else [R(x - 21, y, 42, 2, '#565c64') for y in range(54, 114, 8)])
def fosco(R, x, y, n): [R(x + q * 26, y + 0, 14, 5, '#c89c3c') for q in range(n)]
def patio12():
    w, h = 1560, 480; im, g = tela(w, h, '#0c0f16'); R = ab(im)[1]; r = random.Random(12)
    [R(0, y, w, 4, '#%02x%02x%02x' % mist((14, 20, 34), (52, 60, 78), y / 110)) for y in range(0, 112, 4)]; P = [(0, 112)] + [(x, int(74 - 16 * math.sin(x * .011) - 9 * math.sin(x * .031 + 1))) for x in range(0, w + 20, 20)] + [(w, 112)]; g.polygon(P, fill=hexc('#1a222c'))
    for x in range(-10, 660, 26): y = r.randrange(52, 72); g.polygon([(x, 112), (x + 13, y), (x + 26, 112)], fill=hexc('#141b22'))
    R(0, 100, 640, 52, '#50555c'); R(0, 100, 640, 4, '#747a82'); [R(x, 104, 2, 48, '#43474d') for x in range(20, 640, 80)]; [R(x, 86, 2, 16, '#6c727a') for x in range(6, 640, 40)]; [R(0, y, 640, 1, '#8c929a') for y in (88, 93)]
    R(640, 6, w - 640, 146, '#565c64'); [R(x, 6, 2, 146, '#4a4f56') for x in range(640, w, 16)]; R(640, 0, w - 640, 10, '#2c3036'); R(640, 62, w - 640, 10, VE2); R(640, 62, w - 640, 2, VERDE); R(636, 0, 6, 152, '#33373d'); [janelao(R, x, 22, 70, 26, '#a88850' if q % 2 else '#33404e') for q, x in enumerate((668, 900, 1130, 1360))]
    for x, t in ((800, '1'), (1040, '2'), (1290, '3')): R(x - 56, 80, 112, 72, '#22252a'); [R(x - 52, y, 104, 5, '#7c8288' if y % 14 else '#686e74') for y in range(84, 152, 7)]; R(x - 9, 100, 18, 22, '#22252a'); letras(g, x, 102, t, 20, '#e0e4e0', 'c')
    R(1470, 78, 56, 74, '#1c1f24'); R(1474, 82, 48, 70, '#8c5c34'); R(1478, 88, 40, 60, '#a06c3c'); placa(R, g, 1498, 40, 'ENTRADA', '#8c2c38')
    chao(R, g, r, 0, 152, w, h, '#565a5e', '#4d5155', '#4a5058', 60, 30); R(0, 152, w, 5, '#22252a'); [R(x, 300, 40, 4, '#b8b4a4') for x in range(30, w, 90)]; [R(x, 158, 3, 60, '#c89c3c') for x in (740, 860, 980, 1100, 1230, 1350)]
    for _ in range(40): x, y = r.randrange(w - 90), r.randrange(180, h - 24); a = r.randrange(26, 90); g.ellipse([x, y, x + a, y + a // 5], fill=hexc('#3c4a5c')); g.line([(x + 10, y + 4), (x + a * .7, y + 4)], fill=hexc('#7c94ac'))
    return luzq(im, [[800, 190, 190, (255, 214, 150), .75], [1040, 190, 190, (255, 214, 150), .7], [1290, 190, 190, (255, 214, 150), .7], [1498, 170, 150, (255, 120, 100), .8], [330, 260, 220, (170, 200, 255), .5], [80, 330, 200, (255, 226, 170), .5]], (.62, .67, .86)), dict(w=w, h=h, s=[[0, 0, w, 156], [0, 0, 8, h], [w - 8, 0, w, h], [0, h - 8, w, h]])
def carga12():
    w, h = 1700, 470; im, g, R, r, S = nave(w, h, (560, 1130), 21, nomes=((280, 'SETOR A'), (845, 'SETOR B'), (1410, 'SETOR C'))); tubos(R, 14, w - 14, 28)
    for x in (110, 420, 700, 990, 1260, 1560): janelao(R, x - 34, 46, 68, 22)
    for x in (190, 740, 1320): portaA(R, x)
    portaA(R, 1610, 1); placa(R, g, 1610, 22, 'DEPÓSITO')
    [R(x, 330, 70, 4, '#c89c3c') for x in range(40, 520, 110)]; [R(x, 190, 70, 4, '#c89c3c') for x in range(600, 1090, 110)]
    for x in range(620, 1080, 60): R(x, 360, 46, 34, '#474a4a'); [R(x + 3, y, 40, 2, '#30332f') for y in range(364, 392, 5)]
    g.ellipse([1240, 190, 1560, 400], outline=hexc('#c89c3c'), width=3); g.ellipse([1330, 246, 1470, 344], outline=hexc('#c89c3c'), width=2)
    return luzq(im, [[x, y, q, (255, 226, 176), .62] for x, y, q in ((130, 240, 190), (420, 280, 190), (720, 220, 180), (980, 330, 190), (1270, 260, 190), (1580, 220, 190))], (.68, .7, .82)), dict(w=w, h=h, s=S)
def dep12():
    w, h = 1420, 470; im, g, R, r, S = nave(w, h, (700,), 31, '#57534f', ('#645e56', '#59544d', '#5d5850')); placa(R, g, 366, 22, 'DEPÓSITO 1'); placa(R, g, 1066, 22, 'DEPÓSITO 2')
    for x in list(range(40, 300, 88)) + list(range(410, 660, 88)) + list(range(740, 1000, 88)) + list(range(1120, 1380, 88)):  # prateleiras na parede
        R(x, 44, 82, 70, '#2c2f35'); [(R(x + 2, 48 + k * 22, 78, 18, '#3c4048'), R(x, 64 + k * 22, 82, 4, '#8c5c3c')) for k in range(3)]
        for k in range(3):
            for q in range(4): b = r.choice(['#8c6c48', '#a08058', '#5c6c64', '#74563c', '#6c747c']); a = r.randrange(9, 16); R(x + 5 + q * 19, 64 + k * 22 - a, 16, a, b); R(x + 11 + q * 19, 64 + k * 22 - a, 3, a, '#d0b888')
    portaA(R, 366); portaA(R, 1066); portaA(R, 720 + 330, 0) if 0 else None
    for y in (212, 300): R(14, y, 670, 3, '#a88840'); R(716, y, w - 730, 3, '#a88840')
    R(w - 14, 214, 14, 84, '#0c0e12'); S = [q for q in S if q[0] != w - 14] + [[w - 14, 0, w, 214], [w - 14, 298, w, h]]
    return luzq(im, [[x, y, q, (255, 214, 160), .6] for x, y, q in ((120, 230, 180), (366, 180, 170), (560, 330, 190), (830, 240, 190), (1066, 180, 170), (1300, 300, 190))], (.62, .62, .76)), dict(w=w, h=h, s=S)
def adm12():
    w, h = 1640, 470; im, g = tela(w, h, '#14161b'); R = ab(im)[1]; r = random.Random(41); S = [[0, 0, w, 124], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 14, w, h]]
    def sala(x0, x1, pa, p2, a, b, q): R(x0, 0, x1 - x0, 124, pa); R(x0, 0, x1 - x0, 6, p2); R(x0, 92, x1 - x0, 24, p2); R(x0, 90, x1 - x0, 2, '#9ca4a0'); R(x0, 116, x1 - x0, 8, '#2c2f35'); xadrez(g, x0, 124, x1, h - 14, a, b, q); R(x0, 124, x1 - x0, 4, '#24262a')
    sala(14, 560, '#7c8480', '#4c5854', '#74746c', '#6a6a63', 28); sala(560, 1130, '#6c747c', '#434b54', '#68625c', '#605b55', 36); sala(1130, w - 14, '#5c4a40', '#3c302a', '#5c4038', '#553a33', 40)
    for x in (560, 1130): divisa(R, x, h, 124, '#5c625f'); S += [[x - 8, 0, x + 8, 214], [x - 8, 296, x + 8, h]]
    for x in (90, 250, 410): portaA(R, x, 0, '#8c7058'); R(x + 11, 80, 4, 5, '#d8b860'); placa(R, g, x, 22, ('CONTAS', 'ROTAS', 'PESSOAL')[(x - 90) // 160], '#33433c', 66, 13)
    R(490, 30, 44, 56, '#d8d4c4'); [R(494, 36 + q * 7, 30 - q % 3 * 6, 2, '#6c6c64') for q in range(6)]
    janelao(R, 600, 24, 92, 48, '#33485c'); portaA(R, 1060, 0, '#8c7058'); placa(R, g, 1060, 22, 'ESCALA', '#33433c', 66, 13); portaA(R, 1600, 0, '#7c5c48')
    R(730, 18, 230, 64, '#1c1f24'); R(734, 22, 222, 56, '#26403a'); [g.line([(740 + q * 30, 66 - (q * 37 % 30)), (770 + q * 30, 66 - ((q + 1) * 37 % 30))], fill=hexc('#7cc8a0')) for q in range(7)]; [R(746 + (q * 53) % 196, 30 + (q * 29) % 40, 4, 4, '#d85848' if q % 3 == 0 else '#d8b050') for q in range(9)]; placa(R, g, 845, 2, 'OPERAÇÕES', w=90, s=13)
    [R(x, 14, 62, 76, '#33261f') for x in (1160, 1236, 1496)]; [[R(x + 4 + k * 8, 18 + q * 24, 6, 18 - (k * q) % 4, r.choice(['#74342c', '#3c5c4c', '#8c7c5c', '#4c5468'])) for k in range(7)] for x in (1160, 1236, 1496) for q in range(3)]
    R(1330, 12, 150, 76, '#33261f'); R(1336, 18, 138, 64, '#242a30'); g.polygon([(1405, 26), (1432, 50), (1405, 74), (1378, 50)], outline=hexc(VERDE)); g.polygon([(1405, 36), (1420, 50), (1405, 64), (1390, 50)], fill=hexc(VERDE))
    R(1230, 210, 300, 130, '#33433c'); R(1236, 216, 288, 118, '#3f5449'); R(1246, 226, 268, 98, '#384c42')
    R(w - 14, 214, 14, 84, '#0c0e12'); S = [q for q in S if q[0] != w - 14] + [[w - 14, 0, w, 214], [w - 14, 298, w, h]]
    return luzq(im, [[x, y, q, c, .55] for x, y, q, c in ((90, 200, 170, (255, 240, 210)), (330, 260, 200, (255, 240, 210)), (650, 230, 190, (200, 224, 255)), (845, 150, 170, (150, 240, 200)), (1010, 320, 180, (200, 224, 255)), (1390, 230, 240, (255, 200, 140)))], (.66, .67, .78)), dict(w=w, h=h, s=S)
def armaz12():
    w, h = 1160, 720; im, g = tela(w, h, '#101218'); R = ab(im)[1]; r = random.Random(51)
    R(14, 0, w - 28, 170, '#4c5058'); [R(x, 0, 2, 170, '#43474e') for x in range(14, w - 14, 22)]; R(14, 0, w - 28, 16, '#282b31'); [R(x, 0, 8, 170, '#33373d') for x in range(120, w, 230)]
    for x in list(range(26, 420, 98)) + list(range(740, 1120, 98)):  # estantes altíssimas do fundo
        R(x, 14, 92, 154, '#24272d'); [R(x + q, 14, 4, 154, '#a0643c') for q in (0, 88)]
        for k in range(5):
            R(x, 42 + k * 30, 92, 4, '#a0643c'); q = 6
            while q < 78: a, b = r.randrange(12, 26), r.randrange(12, 24); (R(x + q, 42 + k * 30 - b, min(a, 86 - q), b, r.choice(['#8c6c48', '#a08058', '#5c6c64', '#74563c', '#50606c'])), R(x + q, 42 + k * 30 - b, min(a, 86 - q), 1, '#c8b088')) if r.random() < .85 else 0; q += a + 2
    R(438, 96, 284, 8, '#7c848c'); R(438, 104, 284, 66, '#33373d'); [R(x, 60, 2, 38, '#9ca4ac') for x in range(440, 722, 20)]; R(438, 58, 284, 3, '#b8c0c8'); R(438, 78, 284, 2, '#8c949c')  # passarela do Líder
    R(552, 18, 56, 80, '#1c1f24'); R(556, 22, 48, 76, '#0a0c10'); placa(R, g, 580, 2, 'DIREÇÃO', w=76, s=13); [R(x, 112, 6, 58, '#50565e') for x in (470, 575, 684)]
    chao(R, g, r, 14, 170, w - 14, h - 14, '#5c605f', '#535756', '#565a5c', 48, 30); R(14, 170, w - 28, 6, '#202226')
    [R(x, y, 60, 4, '#c89c3c') for y in (250, 600) for x in range(60, w - 90, 104)]; [R(x, y, 4, 40, '#c89c3c') for x in (200, 956) for y in range(262, 600, 66)]
    g.polygon([(580, 372), (636, 424), (580, 476), (524, 424)], outline=hexc(VERDE), width=3); g.polygon([(580, 396), (610, 424), (580, 452), (550, 424)], fill=hexc('#3c5c4c')); [R(x, h - 14, 120, 14, '#1c1e23') for x in range(0, w, 120)]
    for x in (300, 860): [R(x + q, 690, 8, 5, '#c89c3c') for q in range(-50, 50, 16)]
    return luzq(im, [[580, 424, 330, (255, 232, 190), .75], [200, 300, 220, (190, 214, 255), .5], [960, 300, 220, (190, 214, 255), .5], [580, 80, 150, (170, 240, 200), .5], [240, 600, 200, (255, 214, 160), .45], [930, 600, 200, (255, 214, 160), .45]], (.6, .62, .78)), dict(w=w, h=h, s=[[0, 0, w, 174], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 14, w, h]])
def estrada12():  # cidade ficando para trás e o complexo escondido depois da serra
    w, h = 1500, 360; im, g = tela(w, h, '#0c1018'); R = ab(im)[1]; r = random.Random(7)
    [R(0, y, w, 3, '#%02x%02x%02x' % mist((10, 14, 30), (66, 62, 84), (y / 220) ** 1.3)) for y in range(0, 222, 3)]; [R(r.randrange(w), r.randrange(110), 1, 1, r.choice(['#8c98b8', '#c8d0e0'])) for _ in range(150)]
    for k in range(14): g.ellipse([-160 + k * 12, 96 + k * 8, 470 - k * 12, 300 - k * 4], fill='#%02x%02x%02x' % mist((58, 54, 76), (150, 108, 84), k / 14))
    x = -10
    while x < 380: n = r.randrange(12, 26); v = int(r.randrange(20, 92) * math.sin(max(.15, min(1, (400 - x) / 330)) * 1.5)); R(x, 226 - v, n, v, r.choice(['#1c2034', '#242840', '#181c2c'])); [R(a, b, 2, 2, r.choice(['#e8b868', '#c89050', '#8ca0c8'])) for a in range(x + 3, x + n - 3, 5) for b in range(229 - v, 222, 6) if r.random() < .5]; x += n
    P = [(200, 232)] + [(q, int(232 - (36 + 70 * math.sin((q - 300) * .0052) + 12 * math.sin(q * .03)) * max(0, min(1, (q - 200) / 260)) ** 1.2)) for q in range(200, w + 20, 14)] + [(w, 232)]; g.polygon(P, fill=hexc('#151b26'))
    P = [(0, 300)] + [(q, int(236 - 16 * math.sin(q * .008 + 2) - 5 * math.sin(q * .04))) for q in range(0, w + 20, 14)] + [(w, 300)]; g.polygon(P, fill=hexc('#10161e'))
    for q in range(420, 1010, 13): y = 238 - r.randrange(18, 44); g.polygon([(q - 8, 252), (q, y), (q + 8, 252)], fill=hexc('#0e141a'))
    R(1040, 158, 390, 84, '#343a42'); [R(q, 158, 2, 84, '#2c3138') for q in range(1040, 1430, 12)]; R(1040, 188, 390, 6, VE2); [g.polygon([(1040 + k * 98, 158), (1089 + k * 98, 138), (1138 + k * 98, 158)], fill=hexc('#282d34')) for k in range(4)]; [R(1056 + k * 48, 168, 26, 10, '#d8a858' if k % 3 else '#3c4854') for k in range(8)]
    for q in (1000, 1240, 1462): R(q, 112, 4, 132, '#3c424a'); R(q - 12, 108, 28, 6, '#e8d8a0'); g.polygon([(q - 8, 114), (q + 12, 114), (q + 44, 244), (q - 40, 244)], fill=hexc('#2c3034')) if 0 else None
    R(1170, 60, 10, 98, '#30353c'); R(1168, 56, 14, 6, '#d85848'); R(1210, 84, 9, 74, '#30353c'); R(980, 226, 500, 18, '#4c525a'); [R(q, 214, 2, 14, '#5c626a') for q in range(980, 1480, 16)]
    R(0, 250, w, 110, '#141a1e'); g.polygon([(0, 278), (w, 262), (w, 298), (0, 322)], fill=hexc('#2c2f36')); [g.line([(q, 299 - q * .0125), (q + 34, 298.6 - q * .0125)], fill=hexc('#a89858'), width=2) for q in range(0, w, 74)]; g.line([(0, 279), (w, 263)], fill=hexc('#50545c')); g.line([(0, 322), (w, 298)], fill=hexc('#50545c'))
    [R(q, 268 - r.randrange(4, 12), 2, 12, '#1c2628') for q in range(0, w, 7)]; [R(q, 352 - r.randrange(10, 30), 3, 34, '#0a0e12') for q in range(0, w, 5)]
    return luzq(im, [[1000, 190, 120, (255, 220, 160), .8], [1240, 190, 130, (255, 220, 160), .8], [1462, 190, 110, (255, 220, 160), .7]], (.92, .94, 1.04))
def mala12():  # maleta de equipamento, vista de cima
    w, h = 400, 220; im, g = tela(w, h, '#241c1c'); R = ab(im)[1]; r = random.Random(3); [R(0, y, w, 1, '#2c2322') for y in range(0, h, 9)]; [R(r.randrange(w), r.randrange(h), 14, 1, '#1e1717') for _ in range(120)]
    R(34, 22, 332, 176, '#0c0d11'); R(38, 26, 324, 168, '#3a3e47'); R(38, 26, 324, 3, '#6c727e'); R(46, 34, 308, 152, '#17181d'); [R(x, 34, 1, 152, '#1d1f25') for x in range(50, 354, 6)]; [R(46, y, 308, 1, '#1d1f25') for y in range(38, 186, 6)]
    for x in (62, 206): R(x, 48, 132, 78, '#0b0c0f'); R(x + 2, 124, 130, 2, '#2c2f37')
    for k in range(4): x = 66 + k * 34; R(x, 140, 26, 34, '#0b0c0f'); R(x + 3, 142, 20, 30, '#4c4230'); R(x + 3, 142, 20, 8, '#c89a3c'); [R(x + 5 + q * 6, 143, 4, 5, '#f0d080') for q in range(3)]
    R(214, 138, 60, 38, '#0b0c0f'); R(218, 146, 24, 14, '#24262e'); R(246, 146, 24, 14, '#24262e'); R(240, 149, 8, 2, '#3c404a'); R(221, 148, 8, 2, '#6c7488'); R(249, 148, 8, 2, '#6c7488')
    R(286, 138, 56, 38, '#0b0c0f'); R(292, 142, 18, 30, '#2a2c34'); R(316, 142, 18, 30, '#2a2c34'); [R(x + q * 5, 139, 3, 8, '#2a2c34') for x in (292, 316) for q in range(4)]
    [R(x, 14, 22, 12, '#8c919c') for x in (90, 288)]; return luzq(im, [[200, 90, 230, (255, 230, 190), .9]], (.55, .55, .68))
def objetos12():
    L = {}; OW, OH = 128, 104; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    MD, MC, FE = '#8c6844', '#a8845a', '#5c646c'
    def cx(s, x, y, a, b, c=MD): s.ret(x - a, y - b - 9, 2 * a, 9, cl12(c, .16)); s.ret(x - a, y - b, 2 * a, b, c); s.lin([(x - a + 2, y - b + 2), (x + a - 2, y - 2)], 2.4, cl12(c, -.2), linha=0); s.lin([(x - a, y - b + 1), (x + a, y - b + 1)], 2, cl12(c, .1), linha=0); s.lin([(x - a, y - 2), (x + a, y - 2)], 2, cl12(c, -.12), linha=0)
    Q('cx12', lambda s: cx(s, ax, ay, 19, 24), [-20, -18, 20, 0]); Q('cxg12', lambda s: (cx(s, ax, ay, 36, 34, '#74645a'), s.ret(ax - 13, ay - 24, 26, 12, VE2), s.ret(ax - 11, ay - 22, 22, 2, '#a8c8b4', linha=0)), [-37, -26, 37, 0]); Q('cxp12', lambda s: (cx(s, ax - 16, ay, 17, 20), cx(s, ax + 19, ay - 1, 16, 18, '#7c6c54'), cx(s, ax + 1, ay - 26, 17, 18, MC)), [-34, -16, 36, 0])
    Q('cxq12', lambda s: ([s.lin([(ax - 18 + q * 9, ay - 2 - (q * 5) % 7), (ax - 10 + q * 8, ay - 10 + (q * 7) % 9)], 3.4, (MD, MC)[q % 2]) for q in range(5)], s.pol([(ax - 8, ay - 7), (ax + 7, ay - 9), (ax + 9, ay - 2), (ax - 9, ay - 1)], MD)))
    def est(s):
        s.ret(ax - 46, ay - 84, 92, 82, '#23262c')
        for k in range(3): y = ay - 58 + k * 27; [s.ret(ax - 42 + q * 21, y - 6 - (q * 5 + k * 3) % 11, 19, 6 + (q * 5 + k * 3) % 11, ('#8c6c48', '#a08058', '#5c6c64', '#50606c')[(q + k * 2) % 4]) for q in range(4)]; s.ret(ax - 47, y, 94, 4, '#a0643c')
        [s.ret(ax + d * 45 - 2, ay - 86, 4, 86, '#b47448') for d in (-1, 1)]
    Q('est12', est, [-48, -14, 48, 0]); Q('estq12', lambda s: ([s.lin([(ax - 44, ay - 4 - q * 7), (ax + 44, ay - 9 - q * 6)], 3.4, '#a0643c') for q in range(3)], [s.ret(ax - 38 + q * 17, ay - 16 + (q * 5) % 9, 14, 10, (MD, MC, '#5c6c64')[q % 3]) for q in range(5)]), [-46, -18, 46, 0])
    def rolo(s): s.pol([(ax - 58, ay - 26), (ax + 58, ay - 26), (ax + 58, ay - 10), (ax - 58, ay - 10)], '#30343a'); [s.lin([(ax - 54 + q * 9, ay - 25), (ax - 54 + q * 9, ay - 11)], 2, '#50565e', linha=0) for q in range(13)]; s.ret(ax - 58, ay - 10, 116, 5, '#c89c3c'); [s.ret(ax + q, ay - 5, 5, 6, FE) for q in (-50, -4, 44)]
    Q('rol12', rolo, [-58, -20, 58, 0])
    def emp(s): s.ret(ax - 26, ay - 26, 40, 20, '#c8963c'); s.ret(ax - 26, ay - 44, 10, 20, '#b0822f'); [s.lin([(ax + q, ay - 26), (ax + q, ay - 58)], 3, '#33363d') for q in (-20, 10)]; s.ret(ax - 24, ay - 62, 38, 5, '#33363d'); s.lin([(ax + 20, ay - 2), (ax + 20, ay - 66)], 4, '#4c5058'); s.lin([(ax + 20, ay - 4), (ax + 48, ay - 4)], 3, '#8c949c'); s.ret(ax - 12, ay - 38, 14, 12, '#23262c'); [s.eli(ax + q, ay - 4, 7, 7, '#1c1d22') for q in (-17, 9)]
    Q('emp12', emp, [-28, -14, 22, 0]); Q('mesa12', lambda s: (s.ret(ax - 34, ay - 32, 68, 13, '#8c6c50'), s.ret(ax - 34, ay - 19, 68, 18, '#5c4636'), s.ret(ax - 14, ay - 48, 26, 18, '#23262c'), s.ret(ax - 12, ay - 46, 22, 13, '#4c7484', linha=0), s.ret(ax + 18, ay - 34, 12, 6, '#e0dccc')), [-35, -18, 35, 0]); Q('mesat12', lambda s: (s.pol([(ax - 34, ay - 30), (ax + 30, ay - 34), (ax + 34, ay - 6), (ax - 30, ay)], '#6c5240'), s.lin([(ax - 28, ay - 28), (ax - 26, ay - 4)], 3, '#4c382c', linha=0), s.ret(ax - 40, ay - 8, 16, 9, '#23262c')), [-35, -14, 35, 0])
    Q('rack12', lambda s: (s.ret(ax - 17, ay - 70, 34, 69, '#2a2e36'), [s.ret(ax - 13, ay - 66 + q * 11, 26, 8, '#3c424c') for q in range(6)], [s.px(ax - 9 + (q * 7) % 18, ay - 63 + (q * 11) % 60, ('#7ce0a0', '#e8c050')[q % 2]) for q in range(10)]), [-18, -14, 18, 0])
    Q('cam12', lambda s: (s.ret(ax - 58, ay - 60, 78, 50, '#50605a'), s.ret(ax - 58, ay - 60, 78, 5, '#74887e'), s.ret(ax - 40, ay - 42, 42, 12, VE2), s.pol([(ax + 21, ay - 46), (ax + 44, ay - 46), (ax + 56, ay - 26), (ax + 56, ay - 9), (ax + 21, ay - 9)], '#6c747a'), s.pol([(ax + 28, ay - 42), (ax + 42, ay - 42), (ax + 50, ay - 27), (ax + 28, ay - 27)], '#24303c'), s.ret(ax + 52, ay - 20, 5, 5, '#f0dca0'), [s.eli(ax + q, ay - 6, 8, 8, '#1a1b20') for q in (-42, -20, 40)]), [-60, -18, 58, 0])
    Q('guar12', lambda s: (s.ret(ax - 26, ay - 62, 52, 61, '#686e74'), s.ret(ax - 30, ay - 68, 60, 9, VE2), s.ret(ax - 20, ay - 54, 40, 22, '#c8a860'), s.ret(ax - 1, ay - 54, 2, 22, '#3c4046')), [-28, -20, 28, 0])
    Q('carga12o', lambda s: (cx(s, ax, ay - 2, 27, 30, '#7c6c54'), [s.lin([(ax + q, ay - 41), (ax + q, ay - 3)], 2.2, '#2c3038', linha=0) for q in (-13, 13)], s.lin([(ax - 26, ay - 40), (ax, ay - 70), (ax + 26, ay - 40)], 1.6, '#8c949c'), s.eli(ax, ay - 71, 4, 4, '#c89c3c')))
    Q('sofa12', lambda s: (s.ret(ax - 40, ay - 36, 80, 18, '#33443c'), s.ret(ax - 40, ay - 20, 80, 18, '#40564b'), [s.ret(ax + q, ay - 28, 9, 27, '#2c3a34') for q in (-45, 36)]), [-45, -20, 45, 0]); Q('mesar12', lambda s: (s.eli(ax, ay - 20, 52, 14, '#5c4234'), s.eli(ax, ay - 22, 48, 11, '#7c5a44', linha=0), s.ret(ax - 8, ay - 10, 16, 10, '#3c2c24'), [s.ret(ax + q, ay - 26, 10, 5, '#e0dccc') for q in (-32, 0, 24)]), [-52, -26, 52, 0])
    folha([v[0] for v in L.values()], 8, IMGS + 'objetos12.png', OW, OH); return {n: v[1] for n, v in L.items()}
def cl12(c, k): return '#%02x%02x%02x' % tuple(mist(hexc(c), (255, 246, 220) if k > 0 else (20, 12, 26), abs(k)))
if __name__ == '__main__':
    q = lambda im, n, c=200: im.convert('RGB').quantize(c, dither=0).save(f'{IMGS}{n}.png', optimize=True); M = {}
    for n, f in (('patio12', patio12), ('carga12', carga12), ('dep12', dep12), ('adm12', adm12), ('armaz12', armaz12)): im, m = f(); q(im, n); M[n] = m
    q(estrada12(), 'estrada12'); q(mala12(), 'mala12', 90); ob = objetos12()
    for n, m, c in (('armaz12', 'fundoarm12', (260, 20, 900, 340)),): Image.open(f'{IMGS}{n}.png').convert('RGB').crop(c).filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(f'{IMGS}{m}.png', optimize=True)
    F = L12.monta('mapas' not in sys.argv)
    open('../temporada-1/ep-12-lealdade-e-traicao/dados.js', 'w').write('// Gerado por atelie/ep12.py: folhas, mapas e objetos do EP 12.\nconst F12 = ' + json.dumps(F) + ', OB12 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + '; Object.assign(OB.s, OB12.s); Object.assign(MP, ' + json.dumps(M) + ');\n')
    D = '/tmp/claude-0/s/517855248896/scratchpad/t16/'; Z = Image.new('RGB', (1710, 1960), (110, 100, 108)); y = 0
    for n in ('patio12', 'carga12', 'dep12', 'adm12'): a = Image.open(f'{IMGS}{n}.png').convert('RGB'); Z.paste(a, (0, y)); y += a.height + 6
    Z.crop((0, 0, 1710, y)).save(D + 'm12a.jpg'); Z = Image.new('RGB', (1580, 1560), (110, 100, 108)); Z.paste(Image.open(IMGS + 'armaz12.png').convert('RGB'), (0, 0)); Z.paste(Image.open(IMGS + 'mala12.png').convert('RGB'), (1170, 0)); Z.paste(Image.open(IMGS + 'estrada12.png').convert('RGB'), (0, 730)); a = Image.open(IMGS + 'objetos12.png'); Z.paste(a, (0, 1100), a.convert('RGBA')); Z.save(D + 'm12b.jpg'); print(list(ob), a.size)
