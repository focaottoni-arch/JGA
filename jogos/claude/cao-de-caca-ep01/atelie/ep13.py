# EP 13 — a casa de antes da CCA, a delegacia (corredor e salas), a sala de interrogatório, o saguão da luta e os objetos. Grava temporada-1/ep-13-o-terceiro-cao/dados.js
import json, sys, random
from ep06 import *
from ep12 import ab, chao, janelao, divisa, placa, cl12, portaA
import lutadores13 as L13
IMGS = '../img/'; AZ, AZ2 = '#3c5478', '#26344c'
def borda(R, w, h, p, c='#1c1e24'): R(0, 0, 12, h, c); R(w - 12, 0, 12, h, c); R(0, h - 12, w, 12, c); R(0, h - 12, w, 2, '#4c5058'); return [[0, 0, w, p], [0, 0, 12, h], [w - 12, 0, w, h], [0, h - 12, w, h]]
def casa13():  # quarto do menino · sala e cozinha · varanda e quintal, tudo no fim da tarde
    w, h, p = 1240, 440, 118; im, g = tela(w, h, '#2c1e1c'); R = ab(im)[1]; r = random.Random(7)
    def tab(x0, x1, a, b, c):  # assoalho
        R(x0, p, x1 - x0, h - p, a)
        for y in range(p, h, 16):
            R(x0, y, x1 - x0, 1, b); o = r.randrange(0, 70); [R(x, y, 1, 16, b) for x in range(x0 + o, x1, 74)]; [R(r.randrange(x0, x1 - 30), y + r.randrange(4, 13), r.randrange(8, 26), 1, c) for _ in range((x1 - x0) // 60)]
    tab(12, 380, '#a87048', '#8c5a3a', '#b88058'); tab(380, 820, '#a06a44', '#865536', '#b07a54')
    R(12, 0, 368, p, '#c8a878'); [R(x, 0, 1, p, '#bc9a6a') for x in range(12, 380, 14)]; R(380, 0, 440, p, '#d0a884'); [R(x, 0, 2, 84, '#c69c78') for x in range(380, 820, 22)]; R(380, 84, 440, 30, '#b8845c')
    for x0, x1 in ((12, 380), (380, 820)): R(x0, 0, x1 - x0, 7, '#6c4834'); R(x0, p - 8, x1 - x0, 8, '#6c4834'); R(x0, p - 8, x1 - x0, 1, '#8c644a')
    def jan(x, q=70, a=58):  # janela com o pôr do sol e cortina
        R(x - 4, 20, q + 8, a + 8, '#6c4834'); [R(x, 24 + k * 6, q, 6, '#%02x%02x%02x' % mist((250, 190, 110), (232, 120, 84), k / 9)) for k in range(a // 6 + 1)]; g.ellipse([x + q * .56, 44, x + q * .56 + 20, 64], fill=hexc('#fff0b8')); R(x, 70, q, 12, '#8c6048'); [g.ellipse([x + k * 15 - 4, 62, x + k * 15 + 18, 84], fill=hexc('#74583c')) for k in range(q // 15)]; R(x - 6, 82, q + 12, 5, '#8c5f44'); R(x + q // 2 - 1, 24, 2, a, '#6c4834')
        for d in (0, 1): X = x - 8 if not d else x + q - 8; g.polygon([(X, 18), (X + 16, 18), (X + (12 if not d else 18), 56), (X + (8 if not d else 16), 90), (X + (-2 if not d else 6), 90)], fill=hexc('#d88c64')); [R(X + 3 + k * 5, 20, 1, 66, '#bc7450') for k in range(3)]
    jan(150); jan(452, 90); jan(664, 80)
    # quarto: desenhos na parede, prateleira, altura marcada no batente
    for i, (x, y, c) in enumerate(((36, 30, '#f4ead4'), (70, 38, '#f0e4cc'), (104, 28, '#f4ead4'), (262, 34, '#f0e4cc'), (296, 28, '#f4ead4'))): R(x, y, 26, 32, c); R(x + 11, y - 2, 4, 4, '#c85c4c'); (g.ellipse([x + 5, y + 6, x + 13, y + 14], outline=hexc('#d87848')), R(x + 4, y + 22, 18, 2, '#5c8c5c'), g.line([(x + 16, y + 21), (x + 16, y + 12)], fill=hexc('#4c5c8c')), g.line([(x + 20, y + 21), (x + 20, y + 15)], fill=hexc('#a04c4c')))
    [R(344, y, 14 - k % 2 * 5, 1, '#7c5038') for k, y in enumerate(range(50, 100, 8))]
    # sala: fotografias, relógio, armário da cozinha
    for x, y, a, b in ((406, 30, 26, 32), (566, 26, 34, 26), (612, 36, 24, 30)): R(x - 2, y - 2, a + 4, b + 4, '#5c3c2c'); R(x, y, a, b, '#e8cca4'); g.ellipse([x + a * .24, y + b * .25, x + a * .5, y + b * .5], fill=hexc('#5c4438')); g.ellipse([x + a * .52, y + b * .42, x + a * .72, y + b * .62], fill=hexc('#4c3830')); R(x + a // 5, y + b // 2, a // 3, b // 2, '#a4604a'); R(x + a // 2, y + b * 5 // 8, a // 3, b * 3 // 8, '#c2a878')
    R(756, 40, 58, 78, '#7c5040'); R(760, 44, 24, 70, '#946450'); R(787, 44, 24, 70, '#946450'); R(780, 74, 2, 8, '#e8c070'); R(789, 74, 2, 8, '#e8c070')
    g.rounded_rectangle([452, 236, 700, 356], 16, fill=hexc('#8c4838')); g.rounded_rectangle([460, 243, 692, 349], 12, outline=hexc('#d8a878'), width=2); [g.polygon([(x, 296), (x + 14, 280), (x + 28, 296), (x + 14, 312)], outline=hexc('#d8a878')) for x in range(480, 660, 34)]
    g.rounded_rectangle([130, 250, 300, 350], 14, fill=hexc('#5c7084')); g.rounded_rectangle([137, 256, 293, 344], 10, outline=hexc('#a8bccc'), width=2)
    # paredes internas com vão
    S = borda(R, w, h, p, '#4c3428'); S[2] = [w - 8, 0, w, h]
    for x in (380,): R(x - 6, p - 4, 12, 90, '#7c5440'); R(x - 6, p - 4, 3, 90, '#a07458'); R(x - 6, 300, 12, h - 312, '#7c5440'); R(x - 6, 300, 3, h - 312, '#a07458'); S += [[x - 6, 0, x + 6, 206], [x - 6, 300, x + 6, h]]
    # varanda e quintal
    R(820, 0, w - 820, h, '#8c9a58'); [R(0 + 820, y, w - 820, 6, '#%02x%02x%02x' % mist((250, 186, 112), (238, 140, 96), y / 100)) for y in range(0, 100, 6)]; g.ellipse([1040, 24, 1100, 84], fill=hexc('#fff2c0')); P = [(820, 106)] + [(x, int(78 - 12 * math.sin(x * .013) - 6 * math.sin(x * .04))) for x in range(820, w + 20, 20)] + [(w, 106)]; g.polygon(P, fill=hexc('#a87050'))
    [g.ellipse([x, 72 + x % 3 * 4, x + 44, 124], fill=hexc(('#7c7040', '#8c7c48')[x // 30 % 2])) for x in range(816, w, 30)]; R(820, 104, w - 820, 26, '#a47c58'); [R(x, 98, 9, 34, '#b88c66') for x in range(824, w, 15)]; [R(x, 98, 9, 2, '#d8b088') for x in range(824, w, 15)]; R(820, 130, w - 820, h - 130, '#8c9a58')
    for _ in range(1100): x, y = r.randrange(910, w - 8), r.randrange(134, h - 14); R(x, y, 1, r.randrange(2, 5), r.choice(['#7c8c4c', '#a0ac64', '#a8a45c', '#74844a']))
    for _ in range(46): x, y = r.randrange(930, w - 12), r.randrange(150, h - 20); R(x, y, 2, 2, r.choice(['#f4e8c0', '#f0b070', '#e88870']))
    R(826, 104, 78, h - 116, '#b08460'); [R(826, y, 78, 1, '#946a4a') for y in range(104, h - 12, 12)]; R(820, 0, 8, 214, '#7c5440'); R(820, 304, 8, h - 304, '#7c5440'); R(900, 110, 5, 108, '#e0c8a4'); R(900, 300, 5, h - 312, '#e0c8a4'); [R(894, y, 14, 3, '#e8d4b4') for y in (110, 214, 300)]; S += [[818, 0, 830, 206], [818, 304, 830, h], [896, 0, 906, 212], [896, 302, 906, h]]; S.append([820, 0, w, 128])
    [g.ellipse([x, 246 + k % 2 * 14, x + 30, 264 + k % 2 * 14], fill=hexc('#c8a880')) for k, x in enumerate(range(916, 1060, 38))]; R(0, h - 12, w, 12, '#3c2a22')
    # o sol entra pelas janelas e desenha retângulos no chão
    A = np.asarray(im).astype(float)
    for x, q in ((150, 70), (452, 90), (664, 80)):
        for y in range(p + 10, p + 150): o = int((y - p) * .42); A[y, x + o:x + q + o] = A[y, x + o:x + q + o] * (1.14, 1.08, .94) + (30, 18, 4)
    im = Image.fromarray(np.clip(A, 0, 255).astype('uint8'))
    return luzq(im, [[230, 210, 260, (255, 200, 130), .34], [540, 230, 320, (255, 200, 130), .36], [1060, 200, 420, (255, 206, 140), .42]], (.92, .8, .74)), dict(w=w, h=h, s=S)
def balcaoP(R, x0, x1, p): R(x0, p - 26, x1 - x0, 18, '#3c4654')
def deleg13():  # celas · sala dos investigadores · corredor das salas
    w, h, p = 1660, 460, 122; im, g = tela(w, h, '#14161c'); R = ab(im)[1]; r = random.Random(3)
    def sala(x0, x1, pa, fx, a, b, q): R(x0, 0, x1 - x0, p, pa); R(x0, 0, x1 - x0, 6, '#2c323c'); R(x0, 78, x1 - x0, 36, fx); R(x0, 77, x1 - x0, 2, '#a8b0b8'); R(x0, 114, x1 - x0, 8, '#23272f'); xadrez(g, x0, p, x1, h - 12, a, b, q); R(x0, p, x1 - x0, 4, '#23252a')
    sala(12, 520, '#7c868e', AZ2, '#747a7c', '#6c7274', 30); sala(520, 1140, '#a8aca4', AZ, '#8c8878', '#847f70', 36); sala(1140, w - 12, '#8c959c', AZ2, '#787e80', '#707678', 30); S = borda(R, w, h, p)
    # interrogatório e observação à esquerda
    for x, t, k in ((96, 'SALA 1', 0), (270, 'SALA 2', 0), (440, 'ARQUIVO', 0)): portaA(R, x, k, '#6c7886'); R(x - 9, 56, 18, 14, '#26303c'); placa(R, g, x, 20, t, AZ2, 74, 13)
    R(326, 36, 74, 44, '#22262e'); R(329, 39, 68, 38, '#3c4c5c'); [R(333 + k * 12, 41, 5, 34, '#4c6070') for k in range(5)]
    # investigadores: mural, janelas com chuva
    for x in (560, 1050): janelao(R, x, 22, 74, 48, '#24344c'); [R(x + r.randrange(70), 24 + r.randrange(40), 1, 5, '#5c7894') for _ in range(24)]
    R(690, 12, 190, 62, '#5c4434'); R(694, 16, 182, 54, '#b89468'); [(R(x, y, 20, 16, r.choice(['#ece4d0', '#dcd8cc', '#e8e0b8'])), R(x + 9, y - 1, 3, 3, '#c8483c')) for x, y in ((702, 20), (730, 40), (756, 20), (788, 42), (814, 22), (844, 44), (848, 20), (704, 48))]; [g.line([a, b], fill=hexc('#b83c34')) for a, b in (((712, 24), (740, 44)), ((740, 44), (766, 24)), ((766, 24), (798, 46)), ((798, 46), (824, 26)), ((824, 26), (854, 48)))]
    placa(R, g, 960, 18, 'HOMICÍDIOS', AZ, 104, 14); R(912, 44, 96, 26, '#22262e'); [R(916 + k * 23, 47, 19, 20, '#c8ccc8') for k in range(4)]
    # corredor das celas à direita
    for x in (1180, 1300, 1420): R(x, 30, 100, 92, '#14171c'); R(x + 3, 33, 94, 86, '#22272e'); R(x + 8, 92, 60, 10, '#4c545c'); R(x + 8, 102, 4, 14, '#3c444c'); [R(x + 4 + k * 10, 30, 3, 92, '#8c969e') for k in range(10)]; R(x, 64, 100, 4, '#747e86'); R(x + 42, 60, 14, 14, '#5c666e'); placa(R, g, x + 50, 8, f'CELA {(x - 1180) // 120 + 1}', AZ2, 66, 13)
    portaA(R, 1590, 1); placa(R, g, 1590, 18, 'SAGUÃO', '#8c3c38', 74, 13)
    for x in (520, 1140): divisa(R, x, h, p, '#59626c'); S += [[x - 8, 0, x + 8, 214], [x - 8, 296, x + 8, h]]
    R(180, 250, 200, 3, '#c8a03c') if 0 else None; [R(x, 254, 24, 3, '#a8b0b4') for x in range(30, 510, 60)]; [R(x, 254, 24, 3, '#a8b0b4') for x in range(1160, 1640, 60)]
    return luzq(im, [[x, y, q, (220, 232, 255), .5] for x, y, q in ((130, 230, 200), (390, 260, 190), (660, 220, 210), (960, 300, 220), (1260, 220, 200), (1540, 260, 200))], (.62, .66, .78)), dict(w=w, h=h, s=S)
def interr13():
    w, h, p = 460, 320, 126; im, g = tela(w, h, '#101218'); R = ab(im)[1]; R(12, 0, w - 24, p, '#59636c'); [R(x, 0, 2, p, '#525b64') for x in range(12, w - 12, 46)]; R(12, 0, w - 24, 6, '#23272f'); R(12, p - 9, w - 24, 9, '#23272f'); R(12, 88, w - 24, 2, '#6c7680')
    R(112, 24, 236, 58, '#1a1d23'); R(116, 28, 228, 50, '#1c2630'); g.polygon([(150, 28), (190, 28), (160, 78), (120, 78)], fill=hexc('#2a3844')); g.polygon([(214, 28), (226, 28), (196, 78), (184, 78)], fill=hexc('#26323e')); R(388, 40, 40, 86, '#1c1f24'); R(391, 43, 34, 83, '#6c7886'); R(416, 86, 5, 5, '#d8c070'); R(40, 30, 40, 40, '#2c323a'); g.ellipse([46, 36, 74, 64], fill=hexc('#dcdcd4')); g.line([(60, 50), (60, 40)], fill=0); g.line([(60, 50), (68, 53)], fill=0)
    xadrez(g, 12, p, w - 12, h - 12, '#5c6468', '#565e62', 32); R(12, p, w - 24, 5, '#22252a'); S = borda(R, w, h, p)
    return luzq(im, [[230, 196, 150, (255, 240, 206), 1.05], [230, 100, 160, (200, 220, 255), .2]], (.34, .37, .47)), dict(w=w, h=h, s=S)
def saguao13():  # o saguão: colunas, balcão, portas de vidro para a rua molhada
    w, h, p = 1120, 700, 150; im, g = tela(w, h, '#101218'); R = ab(im)[1]; r = random.Random(17); R(12, 0, w - 24, p, '#7c848a'); R(12, 0, w - 24, 9, '#262a32'); R(12, 94, w - 24, 44, AZ2); R(12, 93, w - 24, 2, '#a8b0b8'); R(12, 138, w - 24, 12, '#1f2229')
    # portas de vidro no centro: chuva, viatura ao longe, faixa azul e vermelha
    R(440, 8, 240, 142, '#1b1e25'); R(446, 14, 228, 136, '#141c2a'); [R(446, y, 228, 2, '#1a2434') for y in range(14, 150, 7)]; R(446, 118, 228, 32, '#1f2a38'); [R(446 + r.randrange(226), 14 + r.randrange(120), 1, 7, '#4c6480') for _ in range(110)]; g.ellipse([478, 92, 540, 128], fill=hexc('#2c3c5c')); g.ellipse([590, 92, 652, 128], fill=hexc('#4c2430')); [R(x, 8, 5, 142, '#22262e') for x in (498, 557, 617)]; R(552, 74, 4, 24, '#a8b0b8'); R(563, 74, 4, 24, '#a8b0b8'); placa(R, g, 560, 0, 'SAÍDA', '#8c3c38', 84, 14)
    for x in (70, 860): R(x, 26, 180, 54, '#22262e'); R(x + 4, 30, 172, 46, '#30445c'); [R(x + 4 + k * 43, 30, 3, 46, '#22262e') for k in range(1, 4)]; [R(x + 6 + r.randrange(166), 32 + r.randrange(36), 1, 6, '#5c7894') for _ in range(40)]
    R(270, 22, 150, 66, '#22262e'); R(274, 26, 142, 58, '#c8c4b4'); [R(280 + k * 34, 32, 28, 36, '#8c8c84') for k in range(4)]; [g.ellipse([286 + k * 34, 36, 302 + k * 34, 54], fill=hexc('#4c4c4c')) for k in range(4)]; [R(282 + k * 34, 72, 24, 3, '#4c4c4c') for k in range(4)]; placa(R, g, 345, 4, 'PROCURADOS', '#8c3c38', 104, 13)
    g.ellipse([736, 22, 800, 86], fill=hexc('#26344c')); g.ellipse([741, 27, 795, 81], fill=hexc('#c8a850')); g.ellipse([748, 34, 788, 74], fill=hexc('#26344c')); g.polygon([(768, 38), (773, 50), (785, 50), (775, 57), (779, 69), (768, 61), (757, 69), (761, 57), (751, 50), (763, 50)], fill=hexc('#e8d080'))
    xadrez(g, 12, p, w - 12, h - 12, '#868a8a', '#7a7e80', 44); R(12, p, w - 24, 5, '#23262c'); g.ellipse([430, 330, 690, 520], outline=hexc('#4c5c74'), width=5); g.ellipse([446, 342, 674, 508], outline=hexc('#c8a850'), width=2); g.polygon([(560, 362), (578, 408), (640, 408), (590, 436), (608, 484), (560, 456), (512, 484), (530, 436), (480, 408), (542, 408)], fill=hexc('#64748c'))
    for _ in range(300): R(r.randrange(14, w - 20), r.randrange(p + 6, h - 16), 2, 1, '#6c7072')
    S = borda(R, w, h, p)
    return luzq(im, [[200, 280, 250, (220, 232, 255), .45], [560, 400, 330, (220, 232, 255), .5], [930, 300, 250, (220, 232, 255), .45], [560, 170, 190, (150, 176, 230), .4]], (.56, .6, .74)), dict(w=w, h=h, s=S)
def objetos13():
    L = {}; OW, OH = 128, 104; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    MA, MB = '#8c5c3c', '#a87650'; CI = '#6c7680'
    # casa
    Q('cama13', lambda s: (s.ret(ax - 24, ay - 66, 48, 14, MA), s.ret(ax - 22, ay - 54, 44, 52, '#e8dcc8'), s.ret(ax - 16, ay - 52, 32, 13, '#fbf4e4'), s.ret(ax - 22, ay - 36, 44, 34, '#5c7898'), [s.ret(ax - 22, ay - 30 + k * 11, 44, 4, '#7c98b4', linha=0) for k in range(3)], s.ret(ax - 24, ay - 5, 48, 6, MA)), [-25, -58, 25, 0])
    Q('mesinha13', lambda s: (s.ret(ax - 26, ay - 24, 52, 11, MB), s.ret(ax - 22, ay - 13, 4, 12, MA), s.ret(ax + 18, ay - 13, 4, 12, MA), s.ret(ax - 16, ay - 23, 15, 8, '#f8f0dc', linha=0), s.lin([(ax - 13, ay - 20), (ax - 5, ay - 18)], 1, '#d87848', linha=0), [s.lin([(ax + 4 + k * 5, ay - 22), (ax + 7 + k * 5, ay - 16)], 1.8, c, linha=0) for k, c in enumerate(('#c85c4c', '#5c8c5c', '#4c6c9c'))]), [-28, -16, 28, 0])
    Q('sofa13', lambda s: (s.ret(ax - 46, ay - 40, 92, 22, '#a85c44'), s.ret(ax - 44, ay - 22, 88, 20, '#c07454'), s.ret(ax - 1, ay - 22, 2, 15, '#94503c', linha=0), [s.ret(ax + k, ay - 32, 11, 31, '#94503c') for k in (-52, 41)], s.ret(ax - 28, ay - 34, 17, 15, '#e8c890')), [-52, -22, 52, 0])
    Q('mesaj13', lambda s: (s.eli(ax, ay - 24, 46, 15, MA), s.eli(ax, ay - 27, 44, 12, MB, linha=0), s.ret(ax - 6, ay - 14, 12, 13, MA), s.eli(ax - 18, ay - 28, 8, 4, '#f4ece0'), s.eli(ax + 18, ay - 25, 8, 4, '#f4ece0'), s.pol([(ax - 4, ay - 30), (ax - 5, ay - 40), (ax + 5, ay - 40), (ax + 4, ay - 30)], '#6c94a8'), [s.eli(ax + a, ay + b, 3.6, 3.6, c) for a, b, c in ((-5, -47, '#f0c060'), (4, -49, '#e88c5c'), (0, -53, '#f4e0a0'))]), [-44, -26, 44, 0])
    Q('fogao13', lambda s: (s.ret(ax - 24, ay - 44, 48, 43, '#e4dccc'), s.ret(ax - 24, ay - 46, 48, 6, '#50484c'), s.ret(ax - 18, ay - 30, 36, 22, '#3c3438'), s.eli(ax - 9, ay - 50, 11, 8, '#a85c44'), s.ret(ax - 21, ay - 57, 24, 3, '#c87c5c')), [-25, -20, 25, 0])
    Q('arv13', lambda s: (s.pol([(ax - 9, ay), (ax - 6, ay - 34), (ax - 9, ay - 52), (ax + 9, ay - 52), (ax + 6, ay - 34), (ax + 10, ay)], '#7c5840'), s.lin([(ax - 3, ay - 6), (ax - 1, ay - 40)], 1.6, '#5c4030', linha=0), [s.eli(ax + a, ay + b, c, c * .8, k) for a, b, c, k in ((-26, -58, 22, '#a87c3c'), (26, -60, 23, '#a07438'), (0, -70, 26, '#c08c44'), (-14, -76, 16, '#d8a454'), (16, -78, 15, '#d89c50'))], [s.px(ax - 34 + (k * 23) % 70, ay - 84 + (k * 17) % 34, '#f0c878') for k in range(16)]), [-10, -10, 10, 0])
    Q('bala13', lambda s: (s.lin([(ax - 34, ay), (ax - 28, ay - 78)], 4, MA), s.lin([(ax + 34, ay), (ax + 28, ay - 78)], 4, MA), s.lin([(ax - 32, ay - 78), (ax + 32, ay - 78)], 5, MB)), [-36, -5, -28, 0])
    Q('pipa13', lambda s: (s.pol([(ax, ay - 34), (ax + 13, ay - 20), (ax, ay - 3), (ax - 13, ay - 20)], '#d8604c'), s.lin([(ax, ay - 34), (ax, ay - 3)], 1.2, '#f4e4c4', linha=0), s.lin([(ax - 13, ay - 20), (ax + 13, ay - 20)], 1.2, '#f4e4c4', linha=0)))
    # delegacia
    Q('mesad13', lambda s: (s.ret(ax - 36, ay - 28, 72, 10, '#8c6c50'), s.ret(ax - 34, ay - 18, 68, 17, '#6c523c'), s.ret(ax - 4, ay - 50, 28, 21, '#2c3038'), s.ret(ax - 1, ay - 47, 22, 14, '#50708c', linha=0), s.ret(ax + 6, ay - 30, 8, 3, '#2c3038'), s.ret(ax - 28, ay - 27, 18, 7, '#e8e4d4', linha=0), s.ret(ax - 24, ay - 34, 7, 7, '#a84c40')), [-37, -22, 37, 0])
    Q('mesaq13', lambda s: (s.pol([(ax - 38, ay - 8), (ax + 30, ay - 26), (ax + 36, ay - 14), (ax - 32, ay + 2)], '#8c6c50'), s.ret(ax - 6, ay - 16, 26, 14, '#2c3038'), [s.ret(ax - 30 + k * 17, ay - 5 + k % 2 * 3, 12, 5, '#e8e4d4') for k in range(4)]), [-36, -14, 36, 0])
    Q('mesai13', lambda s: (s.ret(ax - 48, ay - 30, 96, 13, '#7c868e'), s.ret(ax - 48, ay - 30, 96, 3, '#a8b0b8', linha=0), s.ret(ax - 44, ay - 17, 5, 16, '#4c545c'), s.ret(ax + 39, ay - 17, 5, 16, '#4c545c'), s.ret(ax - 36, ay - 28, 20, 8, '#c8a868', linha=0), s.ret(ax - 33, ay - 27, 14, 6, '#e8e4d4', linha=0), s.ret(ax + 4, ay - 31, 13, 7, '#2c3038'), s.px(ax + 14, ay - 29, '#f05048')), [-48, -18, 48, 0])
    Q('cadd13', lambda s: (s.ret(ax - 10, ay - 32, 20, 16, '#4c5662'), s.ret(ax - 11, ay - 16, 22, 7, '#5c6874'), s.ret(ax - 9, ay - 9, 3, 8, '#2c3038'), s.ret(ax + 6, ay - 9, 3, 8, '#2c3038')))
    Q('arqd13', lambda s: (s.ret(ax - 16, ay - 62, 32, 61, CI), [s.ret(ax - 13, ay - 58 + k * 14, 26, 11, '#7c8790') for k in range(4)], [s.ret(ax - 4, ay - 54 + k * 14, 8, 2, '#2c3038', linha=0) for k in range(4)]), [-17, -14, 17, 0])
    Q('banco13', lambda s: (s.ret(ax - 44, ay - 30, 88, 13, '#5c4838'), s.ret(ax - 44, ay - 16, 88, 9, '#74604c'), [s.ret(ax + k, ay - 8, 4, 8, '#2c3038') for k in (-38, 34)]), [-45, -14, 45, 0])
    Q('balcao13', lambda s: (s.ret(ax - 60, ay - 44, 120, 11, '#a8895c'), s.ret(ax - 58, ay - 33, 116, 32, AZ), s.ret(ax - 58, ay - 22, 116, 3, '#c8a850', linha=0), s.ret(ax - 40, ay - 58, 24, 16, '#2c3038'), s.ret(ax + 18, ay - 47, 20, 5, '#e8e4d4', linha=0)), [-60, -22, 60, 0])
    Q('coluna13', lambda s: (s.ret(ax - 13, ay - 90, 26, 88, '#8c949a'), s.ret(ax - 13, ay - 90, 6, 88, '#a8b0b6', linha=0), s.ret(ax + 7, ay - 90, 6, 88, '#6c747c', linha=0), s.ret(ax - 16, ay - 8, 32, 8, '#59616a')), [-15, -11, 15, 0])
    Q('colq13', lambda s: (s.pol([(ax - 13, ay - 2), (ax - 13, ay - 30), (ax + 13, ay - 46), (ax + 13, ay - 2)], '#8c949a'), s.lin([(ax - 13, ay - 30), (ax + 13, ay - 46)], 3, '#dce4ec', linha=0), s.ret(ax - 16, ay - 8, 32, 8, '#59616a'), s.pol([(ax + 18, ay), (ax + 22, ay - 12), (ax + 50, ay - 14), (ax + 52, ay)], '#8c949a')), [-15, -11, 15, 0])
    Q('planta13', lambda s: (s.ret(ax - 9, ay - 14, 18, 13, '#74503c'), [s.lin([(ax, ay - 12), (ax + a, ay - 36 - b)], 4, c) for a, b, c in ((-15, 0, '#4c6c50'), (14, 2, '#44644a'), (-6, 10, '#5c7c5c'), (6, 12, '#4c6c50'))]), [-9, -9, 9, 0])
    Q('porta13', lambda s: (s.ret(ax - 21, ay - 72, 42, 71, '#6c7886'), s.ret(ax - 9, ay - 62, 18, 14, '#26303c'), s.ret(ax + 11, ay - 36, 5, 5, '#d8c070')))
    Q('portaq13', lambda s: (s.pol([(ax - 30, ay - 3), (ax + 8, ay - 21), (ax + 14, ay - 12), (ax - 24, ay + 4)], '#6c7886'), s.pol([(ax + 6, ay - 7), (ax + 40, ay - 13), (ax + 42, ay - 3), (ax + 8, ay + 2)], '#7c8896')))
    Q('maca13', lambda s: (s.ret(ax - 40, ay - 20, 80, 5, '#a8b0b8'), [s.lin([(ax + a, ay - 15), (ax + a + b, ay - 2)], 2, '#747c84') for a, b in ((-30, 8), (-14, -8), (14, 8), (30, -8))], s.pol([(ax - 38, ay - 20), (ax - 36, ay - 29), (ax - 26, ay - 33), (ax - 14, ay - 28), (ax + 16, ay - 29), (ax + 34, ay - 32), (ax + 40, ay - 20)], '#c8ccd4', suave=1), s.lin([(ax - 20, ay - 27), (ax - 14, ay - 21)], 1.2, '#a4a8b4', linha=0), s.lin([(ax + 6, ay - 27), (ax + 10, ay - 21)], 1.2, '#a4a8b4', linha=0)))
    Q('caixae13', lambda s: (s.ret(ax - 17, ay - 20, 34, 19, '#b08c5c'), s.ret(ax - 19, ay - 24, 38, 6, '#c8a470'), s.ret(ax - 9, ay - 14, 18, 8, '#e8e4d4', linha=0), s.ret(ax - 7, ay - 11, 13, 2, '#a83c34', linha=0)))
    Q('vidro13', lambda s: [s.pol([(ax + a, ay - b), (ax + a + 6, ay - b - 4), (ax + a + 9, ay - b + 1)], '#b8ccdc') for a, b in ((-34, 2), (-20, 9), (-8, 3), (4, 10), (16, 4), (26, 9), (-28, 14))])
    Q('pasta13', lambda s: (s.pol([(ax - 13, ay - 4), (ax - 9, ay - 13), (ax + 13, ay - 11), (ax + 10, ay - 1)], '#c8a868'), s.pol([(ax - 6, ay - 6), (ax - 3, ay - 12), (ax + 9, ay - 10), (ax + 6, ay - 4)], '#ece6d4', linha=0)))
    folha([v[0] for v in L.values()], 8, IMGS + 'objetos13.png', OW, OH); return {n: v[1] for n, v in L.items()}
def palma13():  # a mão aberta, vista de cima, com a manga do terno
    s = Des(300, 200); s.lim = 140; P, E = '#f2d8cc', '#d4b0a4'
    s.pol([(96, 200), (104, 150), (196, 150), (206, 200)], '#22242e'); s.pol([(106, 152), (110, 138), (190, 138), (194, 152)], '#15161d'); s.pol([(112, 140), (104, 104), (112, 74), (188, 72), (198, 102), (188, 140)], P, suave=1)
    for a, b, w, l in ((118, 78, 13, 58), (142, 72, 14, 68), (166, 72, 14, 62), (187, 80, 12, 46)): x = a + (a - 152) * .22; s.lin([(a, b + 6), ((a + x) / 2 + (a - 152) * .04, b - l * .45), (x, b - l)], [w, w * .8], P); s.lin([(x - 4 + (a - 152) * .02, b - l + 6), (x + 3, b - l + 6)], 1.2, E, linha=0); [s.lin([(a + (x - a) * k - 5, b + (0 - l) * k), (a + (x - a) * k + 5, b - l * k)], 1.1, E, linha=0) for k in (.34, .66)]
    s.lin([(112, 124), (88, 108), (74, 84)], [17, 12], P); s.lin([(84, 102), (90, 96)], 1.1, E, linha=0)
    [s.lin(q, 1.5, E, linha=0) for q in ([(114, 96), (134, 104), (158, 98), (184, 90)], [(116, 108), (136, 116), (150, 134)], [(122, 90), (150, 88), (186, 80)])]; return Image.fromarray(s.fim(cor='#120c12'))
def punhos13():  # as duas mãos fechadas; as marcas da algema ficam nos pulsos
    s = Des(380, 170); s.lim = 140; P, E = '#eccabc', '#c89888'
    for m in (0, 1):
        X = lambda x: 380 - x if m else x; q = lambda l: [(X(a), b) for a, b in l]
        s.pol(q([(20, 170), (52, 116), (112, 128), (98, 170)]), '#22242e'); s.pol(q([(54, 120), (62, 104), (116, 114), (112, 130)]), '#15161d'); s.pol(q([(60, 108), (66, 90), (116, 98), (114, 116)]), P); s.lin(q([(64, 98), (115, 106)]), 3, '#a85c54', linha=0)
        s.pol(q([(62, 92), (66, 56), (96, 36), (136, 44), (148, 74), (138, 100), (110, 106)]), P, suave=1); [s.lin(q([(84 + k * 15, 40 + k * 2), (88 + k * 14, 66 + k), (84 + k * 13, 84)]), 1.8, E, linha=0) for k in range(4)]; s.lin(q([(74, 82), (104, 92), (134, 84)]), [14, 10], P); s.lin(q([(80, 89), (106, 98), (130, 92)]), 1.3, E, linha=0); [s.eli(X(80 + k * 16), 45 + k * 2, 5, 4, '#f8e0d4', linha=0) for k in range(4)]; s.lin(q([(70, 74), (80, 62), (92, 60)]), 1.3, '#a8a4bc', linha=0)
    return Image.fromarray(s.fim(cor='#120c12'))
if __name__ == '__main__':
    q = lambda im, n, c=200: im.convert('RGB').quantize(c, dither=0).save(f'{IMGS}{n}.png', optimize=True); M = {}; D = '/tmp/claude-0/s/517855248896/scratchpad/e13/'
    for n, f in (('casa13', casa13), ('deleg13', deleg13), ('interr13', interr13), ('saguao13', saguao13)): im, m = f(); q(im, n); M[n] = m
    ob = objetos13()
    for n, m, c in (('casa13', 'fundocasa13', (400, 0, 840, 230)), ('casa13', 'fundoquin13', (900, 0, 1240, 230)), ('interr13', 'fundoint13', (60, 0, 400, 180)), ('saguao13', 'fundosag13', (300, 0, 820, 270)), ('deleg13', 'fundodel13', (560, 0, 1040, 240))): Image.open(f'{IMGS}{n}.png').convert('RGB').crop(c).filter(ImageFilter.GaussianBlur(6)).resize((160, 80)).save(f'{IMGS}{m}.png', optimize=True)
    palma13().save(IMGS + 'palma13.png', optimize=True); punhos13().save(IMGS + 'punhos13.png', optimize=True)
    F = L13.monta13('mapas' not in sys.argv)
    open('../temporada-1/ep-13-o-terceiro-cao/dados.js', 'w').write('// Gerado por atelie/ep13.py: folhas, mapas e objetos do EP 13.\nconst BU13 = ["l13", "l13s", "l13r", "cri13", "mae13"], F13 = ' + json.dumps(F) + ', OB13 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + '; Object.assign(OB.s, OB13.s); Object.assign(MP, ' + json.dumps(M) + ');\n')
    Z = Image.new('RGB', (1670, 1930), (110, 100, 108)); y = 0
    for n in ('casa13', 'deleg13', 'saguao13'): a = Image.open(f'{IMGS}{n}.png').convert('RGB'); Z.paste(a, (0, y)); y += a.height + 6
    Z.paste(Image.open(IMGS + 'interr13.png').convert('RGB'), (1130, 920)); Z.save(D + 'm.png'); a = Image.open(IMGS + 'objetos13.png').convert('RGBA'); Z = Image.new('RGBA', a.size, (128, 120, 124, 255)); Z.alpha_composite(a); Z.convert('RGB').save(D + 'o.png'); print('EP 13: arte pronta', len(ob), a.size)
