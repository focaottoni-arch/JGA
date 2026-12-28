"""Terraço da muralha, palco da luta do EP 03. Usa os pincéis, a sujeira e a luz do prédio. Rode: python3 atelie/terraco16.py
A área de luta vai de y 121 a 310. Tudo que tem volume fica fora dela; dentro só há coisas rentes ao chão."""
import math
from random import Random
import numpy as np
from PIL import Image
import predio16 as P
from pincel16 import *
from objetos16 import O

def gera():
    W, H = 860, 416; P.W, P.H = W, H; P.rng = rng = Random(1610); t = P.t = Tela(W, H, '#131a2c'); P.luz = np.zeros((H, W, 3), np.float32) + np.array([.5, .55, .68], np.float32)
    # mar e horizonte
    for y in range(0, 62):
        for _ in range(4 + y // 6): x = rng.randrange(W); t.r(x, y, rng.randint(3, 10 + y // 4), 1, rng.choice(['#1f2c48', '#283a5c', '#1a243c']))
    for x in range(520, 600): k = abs(x - 560); [(rng.random() < .5 - k / 90) and t.r(x, y, rng.randint(1, 4), 1, '#7f9cc0') for y in range(0, 60, 3)]
    # piso
    b = (13, 121, 847, 312); P.piso_ladrilho(b, 44, 30, ['#6b6f78', '#747880', '#62666f', '#7b7e84'], '#474a55', ['#8a8d92']); P.suja_chao(b, 1.6)
    for x0 in range(30, 830, 200):   # junta de dilatação com piche
        t.r(x0, 121, 3, 190, '#33343c'); [t.r(x0 + rng.randint(-1, 2), y, 2, 2, '#2a2b33') for y in range(121, 310, 5)]
    P.linha_chao(13, 296, 834, 4, AMA); [t.pol([(x, 296), (x + 7, 296), (x + 3, 300), (x - 4, 300)], FES[1]) for x in range(18, 840, 16)]
    for x, y, a, c in ((250, 270, 34, 9), (610, 150, 42, 10), (468, 216, 20, 5), (90, 200, 26, 7)): t.el(x - a, y - c, a * 2, c * 2, '#2e3a50'); t.el(x - a + 4, y - c + 1, a * 2 - 14, c * 2 - 5, '#3c4c68'); t.l([(x - a // 2, y - 2), (x + a // 4, y - 3)], '#8fa8c0')
    for x, y in ((113, 243), (691, 233), (757, 177)): P.ralo(x, y)
    t.r(398, 238, 62, 40, FES[1]); t.r(400, 240, 58, 36, FER[1]); t.r(400, 240, 58, 1, FER[3]); [t.l([(404 + i * 7, 274), (412 + i * 7, 242)], FER[2]) for i in range(7)]; t.r(424, 254, 12, 4, FES[0]); t.r(425, 254, 10, 1, FER[4]); [t.r(a, c, 3, 5, FES[3]) for a in (402, 453) for c in (244, 266)]
    pts = [(x, int(134 + math.sin(x / 40) * 3)) for x in range(20, 842, 6)]; t.l(pts, '#1d1c26', 2); t.l([(x, y - 1) for x, y in pts], '#44434e')
    # muro do fundo: face com ameias, arame em cima
    for j in range(8):
        for x in range(-(j % 2) * 13, W, 26): t.r(x, 66 + j * 7, 25, 6, PED[2 if (x * 3 + j) % 5 else 1]); t.r(x, 66 + j * 7, 25, 1, PED[3]); t.r(x, 72 + j * 7, 26, 1, PED[0])
    t.r(0, 58, W, 9, PED[3]); t.r(0, 58, W, 1, PED[4]); t.r(0, 66, W, 1, PED[0]); [t.r(x, 58, 1, 8, PED[2]) for x in range(0, W, 38)]
    P.suja_parede(0, 64, W, 121, rng); t.r(0, 116, W, 5, PED[1]); t.r(0, 116, W, 1, PED[3])
    for x in range(8, W, 48): t.r(x, 34, 3, 26, FER[2]); t.r(x, 34, 1, 26, FER[4]); t.l([(x + 1, 36), (x + 7, 28)], FER[3])
    [t.r(0, y, W, 1, FER[2]) for y in (38, 46, 54)]; P.concertina(0, W, 34)
    [P.pilar(x, 121, PED, 58) for x in (200, 420, 640)]
    [P.arandela(x, 84, '#fff', 118, 1.15) for x in (150, 432, 708)]
    t.placa(560, 80, 'ALA B', AMA) if 0 else None; t.texto(300, 86, 'ALA NORTE', PED[4]); t.r(296, 82, largura('ALA NORTE') + 8, 1, PED[4]); t.r(296, 94, largura('ALA NORTE') + 8, 1, PED[4])
    # mureta da frente
    t.r(0, 312, W, 104, PED[2]); t.r(0, 312, W, 2, PED[4]); t.r(0, 326, W, 1, PED[0]); [t.r(x, 314, 1, 12, PED[1]) for x in range(0, W, 38)]
    for j in range(12):
        for x in range(-(j % 2) * 13, W, 26): t.r(x, 328 + j * 7, 25, 6, PED[1 if (x + j) % 3 else 2]); t.r(x, 328 + j * 7, 25, 1, PED[2])
    for a, c in ((0, 13), (847, 860)): t.r(a, 66, c - a, 260, PED[1]); t.r(a if a else a, 66, 2 if a else 0, 260, PED[3]); (not a) and t.r(11, 66, 2, 260, PED[3])
    # volumes encostados no muro do fundo e na mureta
    L = [('caixote', 60, 120, 0), ('tambor', 92, 120, 0), ('refletor', 246, 118, 0), ('refletor', 600, 118, 2), ('caixote2', 484, 120, 0), ('tambor', 520, 120, 0), ('balde', 380, 120, 0), ('banco', 780, 120, 0), ('corda', 334, 119, 0), ('camera', 664, 90, 2)]
    for n, x, y, k in L:
        if n not in ('camera',): w, d = O[n]['base']; P.luz[y - 4:y + 4, x - w // 2:x + w // 2 + 4] *= .6
    [P.lampada(x, 150, 120, '#fff1d0', .55, .5) for x in (246, 600)]; P.lampada(560, 60, 200, '#9cc4ff', .25, .7)
    [P.escurece(0, 121 + i, W, 122 + i, .62 + i * .06) for i in range(6)]; P.escurece(0, 312, W, H, .72)
    base = Image.fromarray(P.ilumina(np.asarray(t.im.convert('RGB')), P.luz)).convert('RGBA')
    for n, x, y, k in L:
        o = O[n]; q = np.asarray(o['q'][k % len(o['q'])]).copy(); l = P.luz[y - 6:y + 6, max(0, x - 10):x + 10].mean(axis=(0, 1)) * .9 + .12; q[..., :3] = P.ilumina(q[..., :3], np.ones(q.shape[:2] + (3,), np.float32) * l); base.alpha_composite(Image.fromarray(q), (x - o['pe'][0], y - o['pe'][1]))
    base.convert('RGB').save(P.EP / 'img/terraco16.png', optimize=True)

def muralha():
    """Parede da escalada, 640 x 240. Emenda em cima e embaixo; a faixa de subida fica no centro."""
    W, H = 640, 240; P.W, P.H = W, H; r = P.rng = Random(1611); t = P.t = Tela(W, H, PED[0]); P.luz = np.zeros((H, W, 3), np.float32) + np.array([.72, .78, .9], np.float32)
    for j in range(20):
        x = -(j % 2) * 17 - j % 3 * 4
        while x < W:
            w = r.choice([28, 34, 40]); c = r.choice([PED[1], PED[2], PED[2], '#686a80', '#565a72']); y = j * 12; t.r(x, y, w - 1, 11, c); t.r(x, y, w - 1, 1, PED[3] if c != PED[1] else PED[2]); t.r(x, y, 1, 11, '#7a7d8e' if c != PED[1] else PED[2]); t.r(x, y + 10, w - 1, 1, '#33344c')
            [t.r(x + r.randrange(2, w - 5), y + r.randrange(3, 9), r.randint(1, 4), 1, r.choice([PED[1], PED[3], '#33344c'])) for _ in range(3)]
            if r.random() < .08: t.pol([(x + 4, y + 11), (x + 10, y + 5), (x + 18, y + 11)], '#33344c')
            x += w
    for x, w in ((90, 65), (482, 64), (-10, 34), (612, 40)):   # contrafortes
        t.r(x, 0, w, H, PED[2]); t.r(x, 0, 5, H, PED[3]); t.r(x + w - 7, 0, 7, H, PED[0]); t.r(x + w, 0, 5, H, '#1e1d30')
        for y in range(0, H, 24): t.r(x, y, w - 7, 1, PED[1]); t.r(x, y + 1, w - 7, 1, PED[3]); [t.r(x + 6 + r.randrange(max(1, w - 18)), y + r.randrange(3, 22), r.randint(2, 5), 1, PED[1]) for _ in range(5)]
    t.r(289, 0, 62, H, '#4d4f66'); t.r(289, 0, 2, H, PED[3]); t.r(349, 0, 2, H, PED[0])   # faixa de subida
    for y in range(0, H, 12): t.r(291, y + 11, 58, 1, '#33344c'); [t.r(292 + r.randrange(50), y + r.randrange(2, 10), r.randint(2, 6), 1, r.choice(['#5d6078', '#3f4158'])) for _ in range(4)]
    for y in range(12, 240, 24): x = 324 + int(math.sin(y / 19) * 12); t.r(x - 9, y - 1, 22, 6, '#1e1d30'); t.r(x - 9, y - 2, 22, 3, PED[3]); t.r(x - 9, y - 2, 22, 1, PED[4]); t.r(x - 6, y + 5, 16, 1, '#2c2d44')
    for _ in range(34):   # infiltração e limo, dando a volta na emenda
        x, y, h, w = r.randrange(W), r.randrange(H), r.randint(20, 90), r.randint(2, 6)
        for k in range(h): P.luz[(y + k) % H, x:x + max(1, w - w * k // h)] *= .8
    for _ in range(26):
        x, y = r.randrange(W), r.randrange(H); [t.p(x + r.randint(-9, 9), (y + r.randint(0, 7)) % H, r.choice(['#3d5a4c', '#2f473f', '#547056'])) for _ in range(46)]
    Image.fromarray(P.ilumina(np.asarray(t.im.convert('RGB')), P.luz)).save(P.EP / 'img/muralha16.png', optimize=True)
    # cais: laje com limo na linha d'água
    t = Tela(W, 38); t.r(0, 0, W, 17, PED[2]); t.r(0, 0, W, 1, PED[0]); t.r(0, 16, W, 2, PED[4])
    for x in range(-10, W, 46): t.l([(x + 6, 0), (x, 16)], PED[1]); t.r(x + 1, 18, 1, 14, PED[0]); [t.r(x + r.randrange(6, 40), r.randrange(2, 15), r.randint(2, 7), 1, r.choice([PED[1], PED[3]])) for _ in range(7)]
    t.r(0, 18, W, 15, PED[1]); [t.r(x, 18, 1, 15, PED[0]) for x in range(-9, W, 46)]; [t.r(r.randrange(W), 24 + r.randrange(9), r.randint(3, 12), 1, r.choice(['#2f473f', '#3d5a4c', '#26352f'])) for _ in range(260)]; t.r(0, 33, W, 5, '#1b2436'); [t.r(r.randrange(W), 33 + r.randrange(4), r.randint(4, 14), 1, '#6f8ea6') for _ in range(40)]
    for x in (60, 236, 420, 580): t.r(x, 4, 12, 9, FES[2]); t.r(x, 4, 12, 2, FES[4]); t.r(x + 2, 13, 8, 2, FES[0])
    a = np.asarray(t.im); Image.fromarray(P.ilumina(a[..., :3], np.zeros((38, W, 3), np.float32) + np.array([.6, .66, .82], np.float32))).save(P.EP / 'img/cais16.png', optimize=True)
    # janela de cela vista de fora
    t = Tela(50, 40); t.r(1, 1, 48, 36, PED[0]); t.r(3, 3, 44, 31, FES[0]); t.r(3, 25, 44, 9, '#2b2620'); t.r(8, 22, 14, 12, '#3a3128'); [(t.r(x, 3, 3, 31, FER[1]), t.r(x, 3, 1, 31, FER[3]), t.r(x, 30, 3, 4, '#78432f')) for x in range(6, 46, 7)]; t.r(3, 17, 44, 2, FER[1]); t.r(3, 17, 44, 1, FER[2]); t.r(0, 34, 50, 5, PED[3]); t.r(0, 34, 50, 1, PED[4]); t.r(0, 38, 50, 1, PED[0]); t.contorna().im.save(P.EP / 'img/janela-da-muralha16.png', optimize=True)
if __name__ == '__main__': gera(); muralha()
