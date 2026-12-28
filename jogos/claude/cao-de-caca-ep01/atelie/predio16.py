"""O interior da prisão (EP 03, Parte 02) como um prédio só. Rode: python3 atelie/predio16.py

Todas as salas ficam na mesma imagem, ligadas por portas de verdade. Sai daqui:
  img/predio16.png     pisos, paredes e luz
  img/moveis16.png     móveis já iluminados, um recorte por móvel e por quadro
  mapas-interior.js    colisão, salas, portas e posição de cada móvel
Convenção: x, y é o pé. Parede do fundo de cada sala tem 64 de altura. Entre as salas há 14 de parede.
"""
import json, math
from pathlib import Path
from random import Random
import numpy as np
from PIL import Image, ImageDraw
from pincel16 import *
from objetos16 import O, vapor
import unidade7   # acrescenta os objetos da Unidade 7 à tabela O

EP = Path(__file__).resolve().parents[1] / 'temporada-2/ep-03-a-chegada-a-prisao'
T, FH, VAO, ESP = 14, 64, 40, 36
# Unidade 7: planta quadrada no meio do mar, norte em cima. Medidas em MAPA-UNIDADE-7.md.
MURO = (100, 216, 1508, 1602); W, H = 1608, 1740
TORRES = [(96, 262), (1512, 262), (96, 1640), (1512, 1640)]
SALAS = {
    'docas': ('Docas', (624, 92, 984, 192)), 'passarela': ('Passarela das docas', (768, 192, 840, 252)),
    'celas': ('Bloco de celas A', (150, 330, 570, 490)), 'controle': ('Controle e revista', (584, 330, 1024, 490)), 'celasb': ('Bloco de celas B', (1038, 330, 1458, 490)),
    'refeitorio': ('Refeitório', (150, 568, 470, 768)), 'cozinha': ('Cozinha', (150, 846, 470, 1006)), 'academia': ('Academia', (150, 1084, 470, 1288)),
    'galeria': ('Corredor central', (484, 568, 1124, 1288)), 'patio': ('Pátio de convivência', (572, 660, 1036, 1200)),
    'biblioteca': ('Biblioteca', (1138, 568, 1458, 730)), 'enfermaria': ('Enfermaria', (1138, 808, 1458, 916)), 'laboratorio': ('Laboratório', (1138, 994, 1458, 1102)), 'vigilancia': ('Sala de vigilância', (1138, 1180, 1458, 1288)),
    'celasc': ('Bloco de celas C', (150, 1366, 570, 1524)), 'isolamento': ('Isolamento', (584, 1366, 1024, 1524)), 'celasd': ('Bloco de celas D', (1038, 1366, 1458, 1524)),
    'esgoto': ('Acesso ao esgoto', (744, 1602, 864, 1652)),
}
BLOCOS = ['celas', 'celasb', 'celasc', 'celasd']
ABERTAS = ['docas', 'passarela', 'esgoto']   # a céu aberto, sem parede do fundo
QUADRA, ARO, ARCO = (650, 700, 958, 886), (804, 726), 128   # piso da quadra, ponto do chão embaixo do aro e raio da linha de dois pontos
# portas: sala de cima ou da esquerda, a outra, centro x ou começo do y, estilo da folha
PORTAS = [('passarela', 'controle', 804, 'estanque'), ('celas', 'galeria', 527, 'grade'), ('controle', 'galeria', 804, 'aco'), ('celasb', 'galeria', 1081, 'grade'), ('refeitorio', 'cozinha', 400, 'aco'),
          ('galeria', 'celasc', 527, 'grade'), ('galeria', 'isolamento', 804, 'isolada'), ('galeria', 'celasd', 1081, 'grade'), ('isolamento', 'esgoto', 804, 'isolada'),
          ('refeitorio', 'galeria', 650, 'vaivem'), ('cozinha', 'galeria', 910, 'vaivem'), ('academia', 'galeria', 1150, 'vaivem'), ('galeria', 'biblioteca', 640, 'vaivem2'), ('galeria', 'enfermaria', 850, 'vaivem2'), ('galeria', 'laboratorio', 1034, 'vaivem2'), ('galeria', 'vigilancia', 1222, 'vaivem2')]
PLACAS = {'celas': 'BLOCO A', 'celasb': 'BLOCO B', 'celasc': 'BLOCO C', 'celasd': 'BLOCO D', 'controle': 'CONTROLE', 'biblioteca': 'BIBLIOTECA', 'refeitorio': 'REFEITÓRIO', 'cozinha': 'COZINHA', 'academia': 'ACADEMIA', 'enfermaria': 'ENFERMARIA', 'laboratorio': 'LABORATÓRIO',
          'vigilancia': 'VIGILÂNCIA', 'isolamento': 'ISOLAMENTO', 'passarela': 'DOCAS', 'galeria': 'PÁTIO', 'esgoto': 'ESGOTO'}
COR_PORTA = {'grade': FER, 'madeira': VER, 'aco': AZU, 'verde': TEA, 'estanque': FES, 'isolada': VRM, 'vaivem': LAR, 'vaivem2': VER}
def poe_obj(nome, q, pe, base, fps): O[nome] = dict(q=[k.contorna().im for k in q], pe=pe, base=base, fps=fps, sombra=base)
rng = Random(1604)
t = Tela(W, H, '#1a2238')
luz = np.zeros((H, W, 3), np.float32) + np.array([.62, .7, .95], np.float32)
solidos, moveis = [], []


# ---------- luz ----------
def ambiente(x0, y0, x1, y1, c): luz[max(0, y0):y1, max(0, x0):x1] = c
def lampada(x, y, r, c, f, ey=.66, caixa=None):
    x0, x1, y0, y1 = max(0, x - r), min(W, x + r), max(0, int(y - r * ey)), min(H, int(y + r * ey))
    if caixa: x0, y0, x1, y1 = max(x0, caixa[0]), max(y0, caixa[1]), min(x1, caixa[2]), min(y1, caixa[3])
    if x1 <= x0 or y1 <= y0: return
    Y, X = np.mgrid[y0:y1, x0:x1]; k = np.clip(1 - np.hypot((X - x) / r, (Y - y) / (r * ey)), 0, 1) ** 1.35
    luz[y0:y1, x0:x1] += k[..., None] * np.array([v / 255 * f for v in hx(c)], np.float32)
def feixe(pts, c, f):   # luar que entra pela janela e cai no chão
    m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon(pts, fill=255); a = np.asarray(m, np.float32)[..., None] / 255
    luz[:] = luz + a * np.array([v / 255 * f for v in hx(c)], np.float32)
def escurece(x0, y0, x1, y1, k): luz[max(0, y0):y1, max(0, x0):x1] *= k


# ---------- pisos ----------
def piso_ladrilho(b, w, h, cores, junta, brilho, xadrez=False):
    x0, y0, x1, y1 = b
    for j, y in enumerate(range(y0, y1, h)):
        for i, x in enumerate(range(x0, x1, w)):
            c = cores[(i + j) % 2] if xadrez else cores[min(len(cores) - 1, int(rng.random() ** 2 * len(cores)))]; a, b2 = min(w, x1 - x), min(h, y1 - y)
            t.r(x, y, a, b2, c); t.r(x, y, a, 1, brilho[(i + j) % 2] if xadrez else brilho[0]); t.r(x + a - 1, y, 1, b2, junta); t.r(x, y + b2 - 1, a, 1, junta)
            if rng.random() < .16 and a > 7 and b2 > 5: t.r(x + rng.randrange(2, a - 4), y + rng.randrange(2, b2 - 2), rng.randint(2, 4), 1, junta)
            if rng.random() < .035 and a > 9: X = x + 3; Y = y + 2; t.l([(X, Y), (X + 3, Y + 3), (X + 3, Y + min(6, b2 - 3))], junta)
def piso_taco(b):
    x0, y0, x1, y1 = b
    for j, y in enumerate(range(y0, y1, 8)):
        x = x0 - (j * 37) % 48
        while x < x1:
            l = rng.choice([32, 40, 48]); R = MAD if rng.random() < .3 else MDE; c = R[2] if R is MAD else R[3]; a, z = max(x0, x), min(x1, x + l); t.r(a, y, z - a, min(8, y1 - y), c); t.r(a, y, z - a, 1, MAD[3] if rng.random() < .5 else MAD[2]); t.r(a, min(y1 - 1, y + 7), z - a, 1, MDE[1]); t.r(z - 1, y, 1, min(8, y1 - y), MDE[1])
            if z - a > 16: t.grao(a + 3, y + 2, z - a - 6, 4, MDE[2], 2, rng, (4, 11))
            x += l
def piso_grama(b):   # terra batida com o mato que sobrou
    x0, y0, x1, y1 = b; t.r(x0, y0, x1 - x0, y1 - y0, '#6a5b50'); t.grao(x0, y0, x1 - x0, y1 - y0, '#7a6a5c', 900, rng, (2, 8)); t.grao(x0, y0, x1 - x0, y1 - y0, '#584a44', 700, rng, (2, 7))
    for _ in range(300): t.r(rng.randrange(x0, x1 - 2), rng.randrange(y0, y1 - 1), 2, 1, rng.choice(['#8f8272', '#453a38']))
    for _ in range(46):
        X, Y, a, c = rng.randrange(x0 + 8, x1 - 8), rng.randrange(y0 + 6, y1 - 4), rng.randint(10, 34), rng.randint(5, 13)
        for _ in range(a * c // 2): u, v = rng.gauss(0, .42), rng.gauss(0, .42); px, py = int(X + u * a), int(Y + v * c); (x0 < px < x1 - 1 and y0 + 3 < py < y1) and t.l([(px, py), (px + rng.choice([-1, 0, 1]), py - rng.randint(1, 3))], rng.choice(['#4c6a45', '#3c5a3f', '#5f7a48', '#7a7a4a']))
def tapete(x, y, w, h, R, B=AMA):
    t.r(x + 2, y + h, w - 2, 2, '#1f1626'); t.r(x, y, w, h, R[2]); t.r(x + 3, y + 3, w - 6, h - 6, B[2]); t.r(x + 4, y + 4, w - 8, h - 8, R[1]); t.r(x + 7, y + 7, w - 14, h - 14, R[2])
    for i in range(x + 14, x + w - 12, 14):
        for j in range(y + 13, y + h - 10, 12): t.pol([(i, j - 3), (i + 4, j), (i, j + 3), (i - 4, j)], R[3]); t.p(i, j, B[3])
    [t.r(i, y + (h if k else -2), 1, 2, B[3]) for i in range(x + 1, x + w, 3) for k in (0, 1)]
    t.r(x, y, w, 1, R[3])
def linha_chao(x, y, w, h, R): t.r(x, y, w, h, R[2]); t.r(x, y, w, 1, R[3]); [t.r(x + rng.randrange(max(1, w)), y + rng.randrange(max(1, h)), 2 if w > 3 else 1, 1, R[1]) for _ in range((w + h) // 9)]


# ---------- paredes ----------
def parede(sala, tipo, R, B, friso=AMA):
    _, (x0, y0, x1, y1) = SALAS[sala]; y = y0 - FH; w = x1 - x0; r = Random(sala)
    t.r(x0, y, w, FH, R[2]); t.r(x0, y, w, 3, R[1])
    if tipo == 'tijolo':
        for j in range(FH // 6 + 1):
            for x in range(x0 - (j % 2) * 8, x1, 16):
                a, z = max(x0, x), min(x1, x + 15); yy = y + 3 + j * 6
                if z > a and yy + 5 <= y0: c = R[3] if r.random() < .13 else R[1] if r.random() < .12 else R[2]; t.r(a, yy, z - a, 5, c); t.r(a, yy, z - a, 1, R[3]); t.r(a, yy + 5, z - a, 1, R[1]); t.r(z, yy, 1, 6, R[1])
    if tipo == 'azulejo':
        for yy in range(y + 3, y0 - 6, 7):
            for x in range(x0, x1, 9): t.r(x, yy, 8, 6, R[3]); t.r(x, yy, 8, 1, R[4]); t.r(x + 7, yy, 1, 6, R[2])
        t.r(x0, y + 24, w, 6, B[2]); t.r(x0, y + 24, w, 1, B[3]); [t.r(x + 2, y + 26, 4, 2, B[4]) for x in range(x0, x1, 9)]
    if tipo == 'listras': [(t.r(x, y + 3, 5, FH - 3, R[3]), t.p(x + 2, y + 12, friso[2]), t.p(x + 2, y + 24, friso[2])) for x in range(x0 + 4, x1 - 4, 12)]
    if tipo == 'reboco': t.grao(x0, y + 4, w, FH - 8, R[3], w // 5, r, (2, 8)); t.grao(x0, y + 4, w, FH - 8, R[1], w // 7, r, (2, 6))
    if tipo in ('listras', 'reboco'):   # barra de tinta velha, lascada na borda
        t.r(x0, y0 - 30, w, 30, B[2]); t.r(x0, y0 - 30, w, 1, B[3]); t.grao(x0, y0 - 28, w, 26, B[1], w // 5, r, (2, 9)); t.grao(x0, y0 - 28, w, 26, B[3], w // 12, r, (2, 6))
        for _ in range(w // 13): X = r.randrange(x0, x1 - 9); Y = y0 - 30 + int(r.random() ** 2 * 22); l = r.randint(3, 9); t.r(X, Y, l, r.randint(2, 4), R[2]); t.r(X + 1, Y - 1, max(1, l - 3), 1, R[2]); t.r(X, Y, l, 1, R[1])
    t.r(x0, y0 - 5, w, 5, B[1]); t.r(x0, y0 - 5, w, 1, B[3])
    suja_parede(x0, y, x1, y0, r)
def suja_parede(x0, y, x1, y0, r):
    w = x1 - x0
    for _ in range(w // 16):   # infiltração escorrendo do teto
        X = r.randrange(x0, x1 - 5); h = r.randint(10, 44); l = r.randint(2, 5)
        for j in range(h): luz[y + 3 + j, X + (j // 9) % 2:X + (j // 9) % 2 + max(1, l - j * l // h)] *= .72
    for _ in range(w // 60):   # rachadura
        X, Y = r.randrange(x0 + 6, x1 - 10), y + r.randint(6, 22); pts = [(X, Y)]
        for _ in range(r.randint(3, 6)): X += r.randint(-4, 5); Y += r.randint(3, 6); pts.append((min(x1 - 2, X), min(y0 - 8, Y)))
        t.l(pts, '#2b2a34')
    for _ in range(max(1, w // 130)):   # dias riscados na parede
        X, Y = r.randrange(x0 + 10, x1 - 26), y + r.randint(26, 40); [t.r(X + i * 3, Y, 1, 7, '#b9b8ae') for i in range(4)]; t.l([(X - 2, Y + 6), (X + 11, Y)], '#b9b8ae')
def suja_chao(b, n=1):
    x0, y0, x1, y1 = b; A = (x1 - x0) * (y1 - y0)
    for _ in range(int(A / 3000 * n)):   # mancha: escurece o próprio piso, com a borda quebrada
        X, Y, a, c = rng.randrange(x0, x1), rng.randrange(y0, y1), rng.randint(9, 26), rng.randint(5, 11); f = [rng.uniform(.7, 1.15) for _ in range(9)]; k = rng.choice([.86, .8, .9])
        for py in range(max(y0, Y - c), min(y1, Y + c)):
            for px in range(max(x0, X - a), min(x1, X + a)):
                an = (math.atan2((py - Y) / c, (px - X) / a) / math.tau % 1) * 8; i = int(an); lim = f[i] * (1 - an + i) + f[(i + 1) % 8] * (an - i); d = math.hypot((px - X) / a, (py - Y) / c) / lim
                if d < .62 or (d < .8 and (px + py) % 2 == 0): luz[py, px] *= k
    for _ in range(int(A / 9500 * n)):
        X, Y = rng.randrange(x0 + 12, x1 - 20), rng.randrange(y0 + 8, y1 - 14); pts = [(X, Y)]
        for _ in range(rng.randint(3, 6)): X += rng.randint(-3, 9); Y += rng.randint(-3, 5); pts.append((min(x1 - 2, max(x0 + 1, X)), min(y1 - 2, max(y0 + 1, Y))))
        t.l(pts, '#3a3942')
def ralo(x, y): t.r(x, y, 16, 10, FES[1]); t.r(x, y, 16, 1, FES[3]); [t.r(x + 2 + i * 3, y + 2, 1, 6, FES[0]) for i in range(5)]
def concertina(x0, x1, y):   # arame farpado enrolado em cima do muro
    for x in range(x0, x1 - 8, 7): t.d.arc((x, y - 8, x + 11, y + 4), 0, 360, FER[3] if x // 7 % 2 else FER[2]); t.p(x + 5, y - 9, PAP[3]); t.p(x + 11, y - 2, PAP[2]); t.p(x + 2, y + 3, PAP[2])
    t.r(x0, y - 2, x1 - x0, 1, FER[1])
def pilar(x, y0, R, h=FH): t.r(x, y0 - h, 14, h, R[2]); t.r(x, y0 - h, 3, h, R[3]); t.r(x + 11, y0 - h, 3, h, R[1]); t.r(x - 2, y0 - h, 18, 5, R[3]); t.r(x - 2, y0 - h, 18, 1, R[4]); t.r(x - 2, y0 - h + 5, 18, 1, R[0]); t.r(x - 2, y0 - 8, 18, 8, R[2]); t.r(x - 2, y0 - 8, 18, 1, R[4])
def janela(x, y, w=44, h=34, chao=None, grade=False, forca=.5):
    t.r(x - 2, y - 2, w + 4, h + 4, FES[0]); t.r(x - 2, y - 2, w + 4, 1, FES[3]); t.r(x, y, w, h, '#1d2c52'); t.r(x, y + h * 2 // 3, w, h // 3 + 1, '#17274a'); [t.p(x + rng.randrange(w), y + rng.randrange(h * 2 // 3), '#c9d8ea') for _ in range(w // 6)]
    [t.r(x + rng.randrange(w - 8), y + h * 2 // 3 + 2 + i * 3, rng.randint(4, 9), 1, '#3f6292') for i in range(max(1, h // 9))]; t.l([(x + 3, y + h - 12), (x + 12, y + 3)], '#3b578b'); t.l([(x + 5, y + h - 12), (x + 14, y + 3)], '#2c4272')
    for i in range(1, 3): t.r(x + i * w // 3 - 1, y, 2, h, FES[3])
    t.r(x, y + h // 2 - 1, w, 2, FES[3])
    [(t.r(a, y, 2, h, FER[1]), t.r(a, y, 1, h, FER[3])) for a in range(x + 3, x + w - 1, 6)]
    t.r(x - 4, y + h + 2, w + 8, 4, PED[2]); t.r(x - 4, y + h + 2, w + 8, 1, PED[3]); t.r(x - 4, y + h + 5, w + 8, 1, FES[0])
    if chao:
        for i in range(3): a = x + i * w // 3 + 2; b = a + w // 3 - 4; feixe([(a + 6, chao + 4), (b + 6, chao + 4), (b + 32, chao + 62), (a + 32, chao + 62)], '#7fb0f0', forca)
def arandela(x, y, c='#dce8ea', r=70, f=.85, caixa=None): c = '#dce8ea' if c != '#ffb95c' else '#e8d2a0'; t.r(x - 11, y - 2, 22, 7, FES[1]); t.r(x - 10, y - 1, 20, 4, '#f2f6f0'); t.r(x - 10, y + 2, 20, 1, '#b9c9cc'); [t.r(x - 8 + i * 5, y - 2, 1, 7, FES[2]) for i in range(4)]; lampada(x, y + 12, r, c, f, .8, caixa); lampada(x, y + 48, r + 26, c, f * .62, .55, caixa)
def cartaz(x, y, w, h, R, S=PAP, kind=0):
    t.r(x, y, w, h, CONTORNO); t.r(x + 1, y + 1, w - 2, h - 2, R[2]); t.r(x + 1, y + 1, w - 2, 1, R[4])
    if kind == 0: [t.r(x + 3, y + 4 + i * 3, w - 6 - (i * 5) % 7, 1, S[3]) for i in range((h - 6) // 3)]
    if kind == 1: t.pol([(x + 2, y + h - 3), (x + w // 3, y + 5), (x + w // 2, y + h // 2), (x + w * 2 // 3, y + 7), (x + w - 3, y + h - 3)], S[2]); t.el(x + w - 9, y + 3, 5, 5, AMA[4])
    if kind == 2: t.el(x + w // 2 - 4, y + 4, 8, 8, S[3]); t.r(x + w // 2 - 6, y + 12, 12, h - 15, S[2])
def quadro_avisos(x, y, w=54, h=28): t.r(x, y, w, h, MDE[1]); t.r(x + 2, y + 2, w - 4, h - 4, TRR[3]); t.r(x, y, w, 1, MDE[4]); [(t.r(x + a, y + b, c, d, R[3]), t.r(x + a + 1, y + b + 3, c - 3, 1, R[1]), t.r(x + a + 1, y + b + 5, c - 4, 1, R[1]), t.p(x + a + c // 2, y + b, VRM[3])) for a, b, c, d, R in ((5, 5, 11, 13, PAP), (19, 4, 13, 9, AMA), (19, 15, 12, 8, PAP), (35, 6, 12, 15, AZU)) if a + c < w - 2]


def monta():
    sala = lambda n: SALAS[n][1]; r = rng
    # mar em volta da prisão
    for y in range(0, H):
        if (y * 7) % 13 < 5: t.r(0, y, W, 1, '#1d2944')
    for _ in range(W * H // 420): x, y = r.randrange(W), r.randrange(H); t.r(x, y, r.randint(4, 18), 1, r.choice(['#27395c', '#22324f', '#31496e']))
    # espuma e pedras junto da muralha
    mx0, my0, mx1, my1 = MURO
    for _ in range(420):
        k = r.randrange(3); y = r.randrange(my0 - 4, my1 + 46); x = r.choice([mx0 - r.randint(3, 26), mx1 + r.randint(0, 22)]) if k else r.randrange(mx0, mx1); y = y if k else my1 + 40 + r.randrange(12)
        t.r(x, y, r.randint(3, 13), 1, r.choice(['#8fb4c9', '#5d7f98', '#46657f']))
    muro()
    # corpo do prédio (topo das paredes)
    dentro = [n for n in SALAS if n not in ABERTAS and n != 'patio']
    t.r(mx0 + ESP, my0 + ESP, mx1 - mx0 - 2 * ESP, my1 - my0 - 2 * ESP, '#2b2a40')
    for x in range(mx0 + ESP, mx1 - ESP, 22): t.r(x, my0 + ESP, 1, my1 - my0 - 2 * ESP, '#232135')
    for y in range(my0 + ESP, my1 - ESP, 14): t.r(mx0 + ESP, y, mx1 - mx0 - 2 * ESP, 1, '#37364f')
    # cor geral da luz de cada sala
    cores = dict(celas=(.46, .54, .7), controle=(.56, .62, .7), celasb=(.44, .52, .7), refeitorio=(.58, .62, .64), cozinha=(.56, .6, .62), academia=(.46, .56, .6), galeria=(.5, .56, .64), biblioteca=(.5, .48, .5),
                 enfermaria=(.56, .64, .7), laboratorio=(.46, .58, .62), vigilancia=(.34, .42, .54), celasc=(.42, .5, .68), isolamento=(.44, .3, .36), celasd=(.42, .5, .68), docas=(.4, .5, .74), passarela=(.42, .52, .74), esgoto=(.34, .42, .5))
    for n, c in cores.items(): x0, y0, x1, y1 = sala(n); ambiente(x0 - T, y0 - (0 if n in ABERTAS else FH + T), x1 + T, y1 + (0 if n in ABERTAS else T), c)

    # ===== PISOS =====
    for n in BLOCOS:
        b = sala(n); piso_ladrilho(b, 24, 16, ['#565b74', '#5e647c', '#4f546c', '#686e84'], '#3f4259', ['#747a90']); x0, y0, x1, y1 = b; linha_chao(x0, y0 + 74, x1 - x0, 3, AMA)
        for k in range(3): t.r(x0 + 2 + k * 124, y0, 118, 62, '#4a5068'); [t.r(x0 + 2 + k * 124, y0 + j, 118, 1, '#3b4058') for j in range(0, 62, 12)]; [t.r(x0 + 2 + k * 124 + (j % 2) * 10 + i * 20, y0 + j * 12, 1, 12, '#3b4058') for j in range(5) for i in range(6)]
    b = sala('controle'); piso_ladrilho(b, 30, 20, ['#7d858a', '#868e90', '#747c84'], '#5c646c', ['#989f9e']); x0, y0, x1, y1 = b; linha_chao(804 - 34, y0, 3, y1 - y0, AMA); linha_chao(804 + 31, y0, 3, y1 - y0, AMA); [t.pol([(804 - 7, y), (804 + 7, y), (804, y + 8)], AMA[2]) for y in range(y0 + 16, y1 - 12, 34)]
    piso_taco(sala('biblioteca')); x0, y0, x1, y1 = sala('biblioteca'); tapete(x0 + 194, y0 + 66, 116, 66, VRM)
    piso_ladrilho(sala('refeitorio'), 20, 14, ['#96604f', '#c2ab8c'], '#6d4642', ['#a97260', '#d8c4a4'], True)
    piso_ladrilho(sala('cozinha'), 14, 10, ['#8f9694', '#9ba19d', '#858c8b'], '#626a6b', ['#aeb3ac'])
    piso_ladrilho(sala('enfermaria'), 18, 12, ['#8ea09f', '#7b9091'], '#5e7274', ['#a3b3b0', '#8fa3a2'], True)
    piso_ladrilho(sala('laboratorio'), 26, 17, ['#5d7480', '#657d88', '#556b77'], '#425560', ['#78909a'])
    piso_ladrilho(sala('vigilancia'), 32, 22, ['#4a4f62', '#51566a', '#44495b'], '#34384a', ['#5e6378'])
    b = sala('academia'); piso_ladrilho(b, 28, 19, ['#35596a', '#3b6272', '#305262'], '#274455', ['#477386']); x0, y0, x1, y1 = b
    t.r(x0 + 96, y0 + 82, 130, 72, '#1f1626'); [(t.r(x0 + 97 + i * 32, y0 + 82 + j * 34, 31, 33, [AZU, VRM][(i + j) % 2][2]), t.r(x0 + 97 + i * 32, y0 + 82 + j * 34, 31, 1, [AZU, VRM][(i + j) % 2][3]), t.grao(x0 + 99 + i * 32, y0 + 86 + j * 34, 26, 26, [AZU, VRM][(i + j) % 2][1], 6, r, (2, 4))) for i in range(4) for j in range(2)]
    b = sala('isolamento'); piso_ladrilho(b, 28, 18, ['#55505e', '#5d5866', '#4c4755'], '#38343f', ['#6b6674']); x0, y0, x1, y1 = b; linha_chao(x0, y0 + 40, x1 - x0, 4, VRM); [t.pol([(x, y0 + 40), (x + 6, y0 + 40), (x + 2, y0 + 44), (x - 4, y0 + 44)], FES[1]) for x in range(x0 + 4, x1 - 6, 14)]
    # galeria: corredor em volta do pátio, com uma faixa de cor por ala
    b = sala('galeria'); piso_ladrilho(b, 30, 20, ['#7f877f', '#888f86', '#767e78', '#929a8e'], '#5f6765', ['#9da395']); x0, y0, x1, y1 = b
    for cx, R in ((527, LAR), (804, AZU), (1081, LAR)): linha_chao(cx - 2, y0, 4, 40, R)
    for cx, R in ((527, ROX), (804, VRM), (1081, ROX)): linha_chao(cx - 2, y1 - 40, 4, 40, R)
    linha_chao(x0 + 42, y0 + 40, x1 - x0 - 84, 3, AMA); linha_chao(x0 + 42, y1 - 43, x1 - x0 - 84, 3, AMA); linha_chao(x0 + 42, y0 + 40, 3, y1 - y0 - 80, AMA); linha_chao(x1 - 45, y0 + 40, 3, y1 - y0 - 80, AMA)
    for a, bb, c, est in PORTAS:
        if est.startswith('vaivem'): (linha_chao(x0, c + 21, 42, 3, TEA) if bb == 'galeria' else linha_chao(x1 - 42, c + 21, 42, 3, VER))
    patio()
    # docas e passarela: estrado de madeira sobre estacas
    for n in ('docas', 'passarela'):
        x0, y0, x1, y1 = sala(n); t.r(x0 - 4, y0 - 4, x1 - x0 + 8, y1 - y0 + (22 if n == 'docas' else 4), MDE[0])
        for j, y in enumerate(range(y0, y1, 7)):
            x = x0 - (j * 29) % 46
            while x < x1: l = r.choice([38, 46, 54]); a, z = max(x0, x), min(x1, x + l); c = r.choice([MDE[2], MDE[2], '#69473d', '#53342f']); (z > a) and (t.r(a, y, z - a, 6, c), t.r(a, y, z - a, 1, MDE[3]), t.p(a + 1, y + 3, FES[0]), t.grao(a + 2, y + 2, max(1, z - a - 4), 3, MDE[1], 2, r, (3, 10))); x += l
        if n == 'docas': [(t.r(x, y1 + 4, 8, 20, MDE[1]), t.r(x, y1 + 4, 2, 20, MDE[3]), t.r(x - 3, y1 + 23, 14, 1, '#8fb4c9')) for x in range(x0 + 6, x1, 48) if not 740 < x < 860]
        t.r(x0 - 4, y0 - 4, x1 - x0 + 8, 4, MDE[3]); t.r(x0 - 4, y0, 4, y1 - y0, MDE[2]); t.r(x1, y0, 4, y1 - y0, MDE[1])
    x0, y0, x1, y1 = sala('docas'); linha_chao(x0, y0 + 6, x1 - x0, 3, AMA)
    # acesso do esgoto, do lado de fora da muralha
    b = sala('esgoto'); x0, y0, x1, y1 = b; t.r(x0 - 12, y0 - 2, x1 - x0 + 24, y1 - y0 + 26, PED[1]); t.r(x0 - 12, y1 + 8, x1 - x0 + 24, 16, PED[0]); [t.r(x0 - 12 + r.randrange(150), y1 + 22 + r.randrange(6), r.randint(4, 14), 1, '#8fb4c9') for _ in range(20)]; piso_ladrilho(b, 20, 13, ['#4c5a5c', '#546365', '#445154'], '#303c3f', ['#637274']); t.el(x0 + 34, y0 + 12, 52, 28, FES[0]); t.el(x0 + 37, y0 + 13, 46, 24, FES[1]); [t.r(x0 + 40 + i * 7, y0 + 14, 2, 22, FER[2]) for i in range(6)]; t.r(x0 + 36, y0 + 24, 48, 2, FER[2])

    for n in SALAS:
        if n in ('patio', 'docas', 'passarela', 'esgoto'): continue
        suja_chao(sala(n), 1.6 if n in BLOCOS + ['isolamento', 'cozinha', 'galeria'] else 1.1)
    for x, y in ((sala('refeitorio')[0] + 182, sala('refeitorio')[1] + 176), (sala('cozinha')[0] + 190, sala('cozinha')[1] + 136), (500, 1262), (1090, 930), (400, 1270), (sala('celasd')[0] + 260, sala('celasd')[3] - 20)): ralo(x, y)

    # ===== PAREDES =====
    AZT = rampa('2b2c44 454a66 5d6681 7b87a0 a8b4bf'); ESC = rampa('25263c 3e435e 565d78 727b93 9ba5b0')
    for n in BLOCOS: parede(n, 'tijolo', AZT if n in ('celas', 'celasc') else ESC, FER)
    parede('controle', 'reboco', PED, AZU); parede('biblioteca', 'reboco', PED, VER); parede('refeitorio', 'azulejo', CRE, TEA); parede('cozinha', 'azulejo', rampa('3a3f4a 646c70 8d9692 aeb5aa d5d8c8'), AZU); parede('academia', 'tijolo', rampa('223244 38546a 4f7487 6d97a3 a2c3bf'), LAR)
    parede('galeria', 'reboco', PED, VER); parede('enfermaria', 'azulejo', rampa('3a4650 62757c 879c9f a9bcba d3e0da'), TEA); parede('laboratorio', 'reboco', rampa('23303a 3b505a 546d76 70898f a2b8b8'), FER); parede('vigilancia', 'reboco', rampa('1f2130 33374a 484e62 5f667a 8a90a0'), FES); parede('isolamento', 'tijolo', rampa('241c28 3f3242 594857 705d6a 98848c'), VRM)
    for n in BLOCOS:
        x0, y0, x1, y1 = sala(n); s = BLOCOS.index(n)
        for k in range(3): x = x0 + 2 + k * 124; janela(x + 84, y0 - 54, 26, 20, y0 + 6, True, .34); (s < 2 or k == 1) and cartaz(x + 34, y0 - 52, 16, 21, [ROX, TEA, LAR, AZU][(k + s) % 4], PAP, 1 + (k + s) % 2); cartaz(x + 54, y0 - 48, 12, 14, [AMA, VRM, AZU][(k + s) % 3], PAP, k); t.r(x + 8, y0 - 36, 18, 3, MAD[3]); livros_(x + 9, y0 - 46, 15, 10); lampada(x + 60, y0 + 14, 74, '#ffd08a', (.42, .3, .2, .36)[s] if (k + s) % 3 else .1, .7, (x, y0 - FH, x + 118, y0 + 62)); (k < 2) and pilar(x + 118, y0, FER)
        pilar(x0 + 372 - 7, y0, FER); t.texto(x0 + 385, y0 - 26, 'BLOCO', PAP[2]); t.texto(x0 + 396, y0 - 17, 'ABCD'[s], AMA[3])
    x0, y0, x1, y1 = sala('controle'); janela(x0 + 34, y0 - 58, 48, 34, y0, False, .4); janela(x1 - 84, y0 - 58, 48, 34, y0, False, .4); quadro_avisos(x0 + 112, y0 - 54, 48, 28); [arandela(x, y0 - 50, r=70, f=.7) for x in (766, 842)]
    t.r(x0 + 286, y0 - 58, 60, 34, MDE[1]); t.r(x0 + 288, y0 - 56, 56, 30, AZU[4]); t.d.rectangle((x0 + 298, y0 - 52, x0 + 334, y0 - 30), None, AZU[1]); t.d.rectangle((x0 + 308, y0 - 46, x0 + 324, y0 - 36), None, AZU[2]); [t.r(x0 + a, y0 - b, 4, 4, VRM[2]) for a, b in ((296, 54), (333, 54), (296, 31), (333, 31))]   # planta da unidade na parede
    x0, y0, x1, y1 = sala('biblioteca'); janela(x0 + 140, y0 - 58, 44, 36, y0, False, .42); [arandela(x0 + a, y0 - 48, '#ffb95c', 64, .7) for a in (126, 228)]
    x0, y0, x1, y1 = sala('refeitorio'); t.r(x0 + 150, y0 - 58, 60, 34, MAD[2]); t.r(x0 + 152, y0 - 56, 56, 30, '#28403c'); t.texto(x0 + 158, y0 - 51, 'CALDO', PAP[3]); t.texto(x0 + 158, y0 - 43, 'ARROZ', AMA[4]); t.texto(x0 + 158, y0 - 35, 'FRUTA', TEA[4]); janela(x0 + 230, y0 - 57, 44, 32, y0, False, .3)
    t.r(x0 + 26, y0 - 57, 104, 40, FES[1]); t.r(x0 + 28, y0 - 55, 100, 36, '#8a4a3a'); t.r(x0 + 28, y0 - 55, 100, 5, FES[2]); [t.r(x0 + 34 + i * 18, y0 - 50, 2, 9, FER[3]) for i in range(5)]; [(t.el(x0 + 30 + i * 18, y0 - 42, 10, 8, [FER, TRR, FER, AMA, FER][i][3]), t.r(x0 + 30 + i * 18, y0 - 41, 10, 2, [FER, TRR, FER, AMA, FER][i][4])) for i in range(5)]; t.r(x0 + 24, y0 - 18, 108, 4, FER[3]); t.r(x0 + 24, y0 - 18, 108, 1, FER[4]); lampada(x0 + 78, y0 - 30, 74, '#ffab58', .9)
    x0, y0, x1, y1 = sala('cozinha'); t.r(x0 + 120, y0 - 58, 96, 14, FER[2]); t.r(x0 + 120, y0 - 58, 96, 1, FER[4]); t.r(x0 + 128, y0 - 44, 80, 5, FER[1]); [t.r(x0 + 130 + i * 9, y0 - 43, 4, 3, FES[0]) for i in range(8)]; janela(x0 + 236, y0 - 57, 30, 24, y0, False, .3); [arandela(x0 + a, y0 - 50, r=66, f=.6) for a in (60, 292)]
    x0, y0, x1, y1 = sala('academia'); t.r(x0 + 20, y0 - 56, 96, 42, FER[2]); t.r(x0 + 22, y0 - 54, 92, 38, '#5f7f88'); [t.pol([(x0 + a, y0 - 16), (x0 + a + 10, y0 - 16), (x0 + a + 36, y0 - 54), (x0 + a + 26, y0 - 54)], '#7a9aa0') for a in (28, 44, 70)]; t.r(x0 + 67, y0 - 54, 2, 38, FER[2]); cartaz(x0 + 130, y0 - 54, 22, 30, VRM, PAP, 2); janela(x0 + 200, y0 - 60, 40, 22, y0, True, .3)
    x0, y0, x1, y1 = sala('enfermaria'); janela(x0 + 134, y0 - 57, 44, 30, y0, False, .4); t.r(x0 + 226, y0 - 52, 18, 18, PAP[3]); t.r(x0 + 232, y0 - 50, 6, 14, VRM[2]); t.r(x0 + 228, y0 - 46, 14, 6, VRM[2]); [arandela(x0 + a, y0 - 50, r=70, f=.7) for a in (74, 206)]
    x0, y0, x1, y1 = sala('laboratorio'); t.r(x0 + 150, y0 - 56, 60, 32, FER[1]); t.r(x0 + 152, y0 - 54, 56, 28, '#22343a'); [t.l([(x0 + 156, y0 - 32 - i * 7), (x0 + 170 + i * 6, y0 - 38 - i * 4), (x0 + 204, y0 - 34 - i * 6)], '#8fb9ae') for i in range(3)]; [arandela(x0 + a, y0 - 50, r=70, f=.62) for a in (70, 250)]
    x0, y0, x1, y1 = sala('vigilancia'); quadro_avisos(x0 + 214, y0 - 56, 54, 28); t.r(x0 + 282, y0 - 54, 26, 34, FES[2]); [t.r(x0 + 285 + (i % 3) * 7, y0 - 51 + i // 3 * 9, 5, 6, AMA[2 + i % 2]) for i in range(9)]
    x0, y0, x1, y1 = sala('galeria'); [pilar(x, y0, PED) for x in (x0 + 76, x0 + 176, x0 + 252, x0 + 374, x0 + 450, x0 + 550)]; [janela(x0 + a, y0 - 58, 62, 34, y0, False, .3) for a in (100, 192 + 12, 392, 478)]; [arandela(x0 + a, y0 - 48, '#ffcf86', 74, .62) for a in (84, 260, 382, 558)]
    x0, y0, x1, y1 = sala('isolamento'); t.texto(x0 + 26, y0 - 56, 'ALTA SEGURANÇA', VRM[3]); [t.r(x0 + a, y0 - 58, 3, 54, FES[2]) for a in (12, 424)]
    # ===== PORTAS: passagens e batentes =====
    saida = []
    for a, b, c, est in PORTAS:
        A, B = sala(a), sala(b); lado = est.startswith('vaivem')
        if not lado:
            y0 = B[1]; ya = A[3]; x = c - VAO // 2
            t.r(x, ya, VAO, y0 - ya, '#6a6f7e'); [t.r(x, y, VAO, 1, '#4c5064') for y in range(ya + 8, y0, 14)]; t.r(x, ya, 3, y0 - ya, '#2a2940'); t.r(x + VAO - 3, ya, 3, y0 - ya, '#2a2940'); escurece(x, ya, x + VAO, y0, .82)
            R = COR_PORTA[est]
            for X in (x - 5, x + VAO): t.r(X, y0 - 52, 5, 52, R[2]); t.r(X, y0 - 52, 1, 52, R[4]); t.r(X + 4, y0 - 52, 1, 52, R[0])
            t.r(x, ya - 2, VAO, 2, R[3]); t.r(x, y0, VAO, 3, R[1]); t.r(x, y0, VAO, 1, R[3])
            saida.append(dict(a=a, b=b, e=est, x=c, y=y0, lado=0, s=[x, y0 - 9, x + VAO, y0 - 1], z=[x, ya, x + VAO, y0]))
            if est == 'isolada' or b == 'esgoto': saida[-1]['trava'] = 1
        else:
            X = A[2]; y0, y1 = c, c + 46; t.r(X, y0, T, y1 - y0, '#8d8a78'); [t.r(X + i, y0, 1, y1 - y0, '#6a6860') for i in (0, 6, 13)]
            R = COR_PORTA[est]; t.r(X, y0 - 50, T, 50, R[2]); t.r(X, y0 - 50, 2, 50, R[3]); t.r(X, y0 - 50, T, 2, R[4]); t.r(X + T - 2, y0 - 50, 2, 50, R[1]); t.r(X, y0 - 3, T, 3, R[0]); t.r(X, y1, T, 3, R[3])
            saida.append(dict(a=a, b=b, e=est, x=X + T // 2, y=y0, lado=1, s=[X + 3, y0, X + 11, y1], z=[X - 4, y0, X + T + 4, y1]))
    # quina iluminada do topo das paredes
    for n in dentro: x0, y0, x1, y1 = sala(n); t.r(x0 - 2, y0 - FH - 2, x1 - x0 + 4, 2, '#8b8aa0'); t.r(x0 - 2, y0 - FH, 2, y1 - y0 + FH, '#6f6e88'); t.r(x1, y0 - FH, 2, y1 - y0 + FH, '#8b8aa0'); t.r(x0 - 2, y1, x1 - x0 + 4, 3, '#8b8aa0'); t.r(x0 - 2, y1 + 3, x1 - x0 + 4, 1, '#1b1a2c')
    for p in saida:   # reabre o vão na quina
        if not p['lado']: x = p['x'] - VAO // 2; ya = sala(p['a'])[3]; t.r(x, ya, VAO, 4, '#7a7e8c')
        else: X = p['x'] - T // 2; t.r(X - 1, p['y'], 3, 46, '#8d8a78'); t.r(X + T - 1, p['y'], 3, 46, '#8d8a78')
    for n in dentro: x0, y0, x1, y1 = sala(n); [escurece(x0, y0 + i, x1, y0 + i + 1, .66 + i * .055) for i in range(6)]; [escurece(x0 + i, y0, x0 + i + 1, y1, .74 + i * .06) for i in range(4)]
    return saida


def muro():
    """Muralha em quadrado, mais baixa que as torres, com passeio de ronda, ameias e a face de fora virada para o sul."""
    x0, y0, x1, y1 = MURO; r = Random(7)
    ambiente(x0 - 30, y0 - 90, x1 + 30, y1 + 60, (.42, .52, .76))
    for j in range(6):   # face sul, até a água
        for x in range(x0 - (j % 2) * 12, x1, 24): a, z = max(x0, x), min(x1, x + 23); (z > a) and (t.r(a, y1 + j * 7, z - a, 6, PED[2 if r.random() < .6 else 1]), t.r(a, y1 + j * 7, z - a, 1, PED[3]))
    t.r(x0, y1 + 41, x1 - x0, 3, PED[0]); [t.r(r.randrange(x0, x1 - 12), y1 + 34 + r.randrange(8), r.randint(4, 14), 1, r.choice(['#2f473f', '#3d5a4c'])) for _ in range(180)]
    for a, b, c, d in ((x0, y0, x1, y0 + ESP), (x0, y1 - ESP, x1, y1), (x0, y0, x0 + ESP, y1), (x1 - ESP, y0, x1, y1)):
        for y in range(b, d, 12):
            for x in range(a - (y // 12 % 2) * 9, c, 19): u, z = max(a, x), min(c, x + 18); (z > u) and (t.r(u, y, z - u, min(11, d - y), r.choice(['#5c6076', '#656a7e', '#545870'])), t.r(u, y, z - u, 1, '#7d8194'))
    for a, b, c, d, dx, dy in ((x0, y0, x1, y0 + 7, 1, 0), (x0, y1 - 7, x1, y1, 1, 0), (x0, y0, x0 + 7, y1, 0, 1), (x1 - 7, y0, x1, y1, 0, 1)):   # ameias
        t.r(a, b, c - a, d - b, PED[1])
        for i in range(0, (c - a) if dx else (d - b), 18): X, Y = a + i * dx, b + i * dy; w, h = (11, 7) if dx else (7, 11); t.r(X, Y, w, h, PED[3]); t.r(X, Y, w, 2, PED[4]); t.r(X, Y + h, w, 2, PED[0])
    concertina(x0 + 60, 740, y0 + ESP + 1); concertina(868, x1 - 60, y0 + ESP + 1); concertina(x0 + 60, x1 - 60, y1 - ESP - 1)
    for x in range(x0 + 180, x1 - 100, 210): arandela(x, y1 + 8, r=60, f=.8)


def torre_canto():
    """Torre alta com cabine de vigia no topo. Vai como objeto para poder cobrir quem passar atrás."""
    q = []
    for k in range(4):
        o = Tela(96, 214); r = Random(12); R = PED
        o.r(12, 82, 72, 128, R[2])
        for j in range(18):
            for x in range(12 - (j % 2) * 9, 84, 18): a, z = max(12, x), min(84, x + 17); (z > a) and (o.r(a, 82 + j * 7, z - a, 6, r.choice([R[2], R[2], '#6a6e84', '#575b72'])), o.r(a, 82 + j * 7, z - a, 1, R[3]))
        o.r(12, 82, 4, 128, R[3]); o.r(76, 82, 8, 128, R[1]); o.r(6, 196, 84, 14, R[1]); o.r(6, 196, 84, 2, R[3]); o.r(42, 118, 9, 20, FES[0]); o.r(42, 118, 9, 1, R[4]); o.r(42, 158, 9, 20, FES[0]); o.r(42, 158, 9, 1, R[4])
        o.r(4, 72, 88, 11, R[3]); o.r(4, 72, 88, 1, R[4]); o.r(4, 80, 88, 3, R[0]); [o.r(x, 60, 2, 13, FER[3]) for x in range(5, 92, 9)]; o.r(4, 59, 88, 2, FER[4])
        o.r(16, 28, 64, 46, R[1]); o.r(16, 28, 64, 1, R[3]); o.r(20, 34, 56, 24, FES[0]); o.r(21, 35, 54, 22, '#d9b878'); o.r(21, 35, 54, 5, '#f0dca4'); [o.r(x, 34, 2, 24, FES[1]) for x in (38, 56)]
        x = [26, 32, 38, 32][k]; o.r(x, 44, 8, 13, '#3a3340'); o.el(x + 1, 38, 6, 7, '#3a3340')   # vulto do vigia
        o.r(8, 14, 80, 15, FER[1]); o.r(8, 14, 80, 2, FER[3]); o.r(14, 8, 68, 7, FER[2]); o.r(14, 8, 68, 1, FER[4]); o.r(46, 0, 2, 9, FER[2]); o.r(45, 0, 4, 3, VRM[3] if k % 2 else VRM[1]); o.r(80, 62, 12, 8, FES[1]); o.r(82, 64, 9, 5, '#fff6da')
        q.append(o)
    poe_obj('torre', q, (48, 209), (72, 26), .7)


def patio():
    b = SALAS['patio'][1]; x0, y0, x1, y1 = b; ambiente(x0, y0, x1, y1, (.42, .52, .74)); r = rng
    piso_ladrilho(b, 34, 23, ['#5d646c', '#666d74', '#555c65'], '#434a54', ['#767d82'])
    for _ in range(9):   # placas de concreto que cederam, com terra e mato
        X, Y, a, c = r.randrange(x0 + 20, x1 - 70), r.randrange(y0 + 250, y1 - 40), r.randint(26, 60), r.randint(12, 22)
        for _ in range(a * c // 2): u, v = r.gauss(.5, .2), r.gauss(.5, .2); px, py = int(X + u * a), int(Y + v * c); t.r(px, py, r.randint(1, 4), 1, r.choice(['#5b5148', '#4c443f', '#6a5f52', '#4d6047']))
    # quadra: asfalto gasto, faixas falhadas
    qx0, qy0, qx1, qy1 = QUADRA; t.r(qx0 - 4, qy0 - 4, qx1 - qx0 + 8, qy1 - qy0 + 8, '#3c4348'); t.r(qx0, qy0, qx1 - qx0, qy1 - qy0, '#4b5c5a'); t.grao(qx0, qy0, qx1 - qx0, qy1 - qy0, '#566866', 520, r, (1, 5)); t.grao(qx0, qy0, qx1 - qx0, qy1 - qy0, '#414f4f', 420, r, (1, 6))
    g = Tela(W, H); L = '#c9c7ae'; ax, ay = ARO
    g.d.rectangle((qx0 + 4, qy0 + 4, qx1 - 5, qy1 - 5), None, L, 2); gx, gy = 34, 62
    g.r(ax - gx, qy0 + 4, gx * 2, gy, '#6d4a42'); g.grao(ax - gx, qy0 + 4, gx * 2, gy, '#7c574d', 70, r, (1, 4)); g.d.rectangle((ax - gx, qy0 + 4, ax + gx, qy0 + 4 + gy), None, L, 2); g.d.arc((ax - gx, qy0 + 4 + gy - 21, ax + gx, qy0 + 4 + gy + 21), 0, 180, L, 2)
    g.d.arc((ax - ARCO, ay - round(ARCO * .62), ax + ARCO, ay + round(ARCO * .62)), 0, 180, L, 2); [g.r(x, qy0 + 4, 2, ay - qy0 - 3, L) for x in (ax - ARCO, ax + ARCO - 1)]
    a = np.asarray(g.im).copy(); z = np.random.default_rng(4); falha = z.random((H // 3 + 1, W // 3 + 1)).repeat(3, 0).repeat(3, 1)[:H, :W]; a[..., 3] = np.where(falha < .16, 0, a[..., 3]); t.im.alpha_composite(Image.fromarray(a))
    suja_chao(b, 1.3)
    for _ in range(9):   # rachaduras fundas na quadra
        X, Y = r.randrange(qx0 + 10, qx1 - 40), r.randrange(qy0 + 20, qy1 - 20); pts = [(X, Y)]
        for _ in range(r.randint(4, 8)): X += r.randint(-2, 10); Y += r.randint(-5, 6); pts.append((min(qx1 - 3, X), max(qy0 + 3, min(qy1 - 3, Y))))
        t.l(pts, '#2c3338')
    for X, Y, a, c in ((qx0 + 46, qy0 + 142, 30, 8), (x0 + 330, y0 + 420, 44, 11), (x0 + 60, y0 + 300, 26, 7)): t.el(X, Y, a * 2, c * 2, '#33465c'); t.el(X + 3, Y + 2, a * 2 - 8, c * 2 - 5, '#3d5570'); t.r(X + a - 10, Y + c - 3, 15, 1, '#8fb0c8')   # poças
    t.d.rectangle((x0, y0, x1 - 1, y1 - 1), None, '#8c8d84', 3); t.d.rectangle((x0 + 3, y0 + 3, x1 - 4, y1 - 4), None, '#353b45', 1)


def livros_(x, y, w, h):
    X = x
    while X < x + w: R = rng.choice(LIVROS); L = rng.randint(2, 3); a = h - rng.randint(0, 3); t.r(X, y + h - a, L, a, R[2]); t.r(X, y + h - a, 1, a, R[3]); X += L


# ---------- móveis ----------
def mv(sala, nome, x, y, solido=True, prof=0, fase=0, chao=True):
    X, Y = SALAS[sala][1][0] + x, SALAS[sala][1][1] + y; o = O[nome]; moveis.append([nome, X, Y, prof, fase, chao])
    if solido and o['base']: w, d = o['base']; solidos.append([X - w // 2, Y - d, X + w // 2, Y])
def mobilia():
    torre_canto()
    for x, y in TORRES: moveis.append(['torre', x, y, 0, x % 4, True])
    for s in BLOCOS:
        n = BLOCOS.index(s); x0, y0 = SALAS[s][1][:2]
        for k in range(3): x = 2 + k * 124; mv(s, ['beliche', 'beliche2', 'beliche3'][(k + n) % 3], x + 42, 24); mv(s, 'vaso-san', x + 104, 18); mv(s, 'grade', x + 29, 66); mv(s, 'grade-c', x + 73, 66); mv(s, 'grade-c', x + 103, 66)
        solidos.extend([[x0 + a, y0, x0 + b, y0 + 68] for a, b in ((118, 128), (242, 252), (366, 378))]); mv(s, 'camera', 398, -42, False, fase=n)
    s = 'celas'; mv(s, 'mesa-xadrez', 86, 128); mv(s, 'banqueta', 58, 126); mv(s, 'banqueta', 114, 126); mv(s, 'carrinho', 200, 106); mv(s, 'banco-verde', 318, 146); mv(s, 'lixeira', 20, 104); mv(s, 'balde', 24, 148); mv(s, 'goteira', 160, 138, False)
    s = 'celasb'; mv(s, 'varal', 220, 118); mv(s, 'banco-verde', 330, 146); mv(s, 'tambor', 400, 104); mv(s, 'caixote', 140, 148); mv(s, 'goteira', 290, 100, False, fase=3); mv(s, 'mesa-xadrez', 316, 104) if 0 else None
    s = 'celasc'; mv(s, 'carrinho', 330, 112); mv(s, 'mesa-ref2', 190, 138); mv(s, 'banqueta', 128, 136); mv(s, 'banqueta', 252, 136); mv(s, 'balde', 22, 104); mv(s, 'goteira', 76, 122, False, fase=5); mv(s, 'lixeira2', 400, 142)
    s = 'celasd'; mv(s, 'banco', 130, 142); mv(s, 'banco', 210, 142); mv(s, 'carrinho', 330, 108); mv(s, 'ventilador', 398, 140); mv(s, 'lixeira', 20, 142); mv(s, 'goteira', 262, 116, False, fase=1); mv(s, 'caixote2', 30, 106) if 0 else None
    s = 'controle'; mv(s, 'detector', 220, 88, False); solidos.extend([[804 - 27, 413, 804 - 20, 419], [804 + 20, 413, 804 + 27, 419]]); mv(s, 'esteira', 134, 92); mv(s, 'posto', 354, 100); mv(s, 'mesa-adm', 58, 66); mv(s, 'cadeira-ad2', 58, 38); mv(s, 'arquivo', 20, 12); mv(s, 'fichario', 40, 136); mv(s, 'arquivo2', 96, 13); mv(s, 'armarios', 300, 14); mv(s, 'banco-verde', 300, 150); mv(s, 'cafe', 414, 12); mv(s, 'palmeira', 418, 150); mv(s, 'camera', 160, -44, False); mv(s, 'relogio', 284 - 14, -38, False)
    s = 'biblioteca'; mv(s, 'estante', 36, 14); mv(s, 'estante2', 96, 14); mv(s, 'estante', 270, 14); mv(s, 'estante-baixa', 176, 12); mv(s, 'arquivo', 218, 13)
    mv(s, 'balcao-livros', 96, 62) if 0 else None; mv(s, 'mesa-leitura', 118, 120); mv(s, 'cadeira-d', 68, 122, prof=-3); mv(s, 'cadeira-c', 124, 140); mv(s, 'devolucao', 146, 56); mv(s, 'carro-livros', 40, 148); mv(s, 'caixote', 304, 40) if 0 else None
    mv(s, 'mesa-edgar', 226, 118); mv(s, 'cadeira-e', 275, 120, prof=-3); mv(s, 'cadeira-f', 212, 92); mv(s, 'costela', 304, 152); mv(s, 'camera', 128, -46, False)
    s = 'refeitorio'; mv(s, 'balcao', 78, 36); mv(s, 'bandejas', 154, 34); mv(s, 'bebedouro', 212, 12); mv(s, 'lixeira2', 292, 14); [mv(s, 'vapor', x, 12, False, 30, i * 3) for i, x in enumerate((44, 96))]
    for x, y, m in ((70, 108, 'mesa-ref'), (212, 90, 'mesa-ref2'), (90, 172, 'mesa-ref2'), (212, 166, 'mesa-ref')): mv(s, 'banco-ref', x, y - 26); mv(s, m, x, y); mv(s, 'banco-ref', x, y + 18)
    mv(s, 'goteira', 146, 128, False); mv(s, 'relogio', 296, -38, False); mv(s, 'balde', 300, 184); mv(s, 'ventilador', 16, 66)
    s = 'cozinha'; mv(s, 'pia', 58, 16); mv(s, 'fogao', 146, 16); mv(s, 'fogao', 206, 16, fase=1); mv(s, 'vapor', 146, -14, False, 40); mv(s, 'geladeira', 296, 14); mv(s, 'mesa-coz', 112, 90); mv(s, 'panelas', 248, 134) if 0 else mv(s, 'panelas', 44, 148); mv(s, 'sacos', 250, 146); mv(s, 'caixote2', 196, 148); mv(s, 'lixeira', 296, 144)
    s = 'academia'; mv(s, 'bicicleta', 32, 42); mv(s, 'bicicleta', 84, 42, fase=3); mv(s, 'halteres', 160, 18); mv(s, 'armarios', 246, 14); mv(s, 'saco', 270, 80); mv(s, 'supino', 46, 122); mv(s, 'ventilador', 300, 156); mv(s, 'barra-flexao', 50, 184); mv(s, 'bola', 238, 178, False); mv(s, 'banco-verde', 180, 190); mv(s, 'goteira', 262, 142, False, fase=4)
    s = 'enfermaria'; mv(s, 'armario-med', 40, 14); mv(s, 'maca', 116, 62); mv(s, 'soro', 162, 56, fase=1); mv(s, 'maca2', 220, 62); mv(s, 'soro', 266, 56); mv(s, 'biombo', 288, 26); mv(s, 'mesa-adm', 250, 98) if 0 else None; mv(s, 'carrinho', 296, 98); mv(s, 'lixeira', 180, 14); mv(s, 'pia', 78 + 210, 14) if 0 else None
    s = 'laboratorio'; mv(s, 'bancada-lab', 66, 22); mv(s, 'centrifuga', 140, 18); mv(s, 'armario-med', 292, 14); mv(s, 'bancada-lab', 196, 84, fase=2); mv(s, 'banqueta', 170, 100); mv(s, 'arquivo2', 236, 13); mv(s, 'goteira', 100, 92, False, fase=6)
    s = 'vigilancia'; mv(s, 'monitores', 92, 26); mv(s, 'cadeira-ad2', 70, 44); mv(s, 'cadeira-ad2', 120, 44); mv(s, 'radio', 188, 15); mv(s, 'mesa-adm', 236, 92); mv(s, 'arquivo', 296, 13); mv(s, 'cafe', 134, 100) if 0 else None; mv(s, 'sofa', 60, 102)
    s = 'isolamento'; [mv(s, f'porta-iso{i}', x, 4) for i, x in enumerate((58, 134, 306, 382))]; [mv(s, 'sirene', x, -40, False, fase=i * 3) for i, x in enumerate((96, 344))]; mv(s, 'tambor', 24, 140); mv(s, 'banco', 320, 126); mv(s, 'goteira', 150, 100, False); mv(s, 'camera', 220, -40, False)
    s = 'docas'; mv(s, 'barco-docas', 118, -10, False); mv(s, 'guindaste', 296, 40); mv(s, 'cabeco', 34, 14); mv(s, 'cabeco', 206, 14); mv(s, 'caixote', 24, 62); mv(s, 'caixote2', 64, 60); mv(s, 'tambor', 104, 58); mv(s, 'corda', 60, 88); mv(s, 'caixote2', 330, 78); mv(s, 'tambor', 290, 84); mv(s, 'refletor', 14, 92); mv(s, 'refletor', 348, 98, fase=2); mv(s, 'boia', 250, 22, False)
    s = 'esgoto'; mv(s, 'tambor', 14, 20)
    # corredor em volta do pátio
    s = 'galeria'; mv(s, 'telefones', 128, 12); mv(s, 'arquivo2', 224, 13); mv(s, 'lixeira', 288, 13); mv(s, 'banco', 430, 14); mv(s, 'armarios', 510, 14); mv(s, 'lixeira2', 362, 13); mv(s, 'balde', 548, 20) if 0 else None
    [mv(s, 'camera', x, -44, False, fase=i) for i, x in enumerate((100, 270, 392, 566))]; mv(s, 'carrinho', 30, 160); mv(s, 'banco-verde', 34, 258); mv(s, 'balde', 18, 420); mv(s, 'tambor', 18, 664); mv(s, 'banco-verde', 34, 484); mv(s, 'lixeira', 614, 64); mv(s, 'banco-verde', 606, 196); mv(s, 'bebedouro', 620, 380); mv(s, 'caixote', 616, 580); mv(s, 'banco', 170, 712); mv(s, 'banco', 452, 712); mv(s, 'lixeira2', 250, 710); mv(s, 'goteira', 60, 330, False, fase=2); mv(s, 'goteira', 590, 470, False, fase=5); mv(s, 'mato', 8, 700, False); mv(s, 'mato', 630, 700, False)
    # pátio: cercado, quadra ao norte, convivência ao sul
    s = 'patio'; L = SALAS[s][1]
    for x, w in ((8 + 66, 132), (232, 176), (392, 132)): mv(s, f'alambrado{w}', x, 4)
    for x, w in ((66, 132), (156, 44)): pass
    [mv(s, 'alambrado176', x, 534) for x in (90, 374)]
    for x in (2, 461):
        mv(s, 'alambrado-l200', x, 206, False); mv(s, 'alambrado-l200', x, 532, False); solidos.extend([[L[0] + x - 3, L[1], L[0] + x + 3, L[1] + 208], [L[0] + x - 3, L[1] + 330, L[0] + x + 3, L[3]]])
    mv(s, 'tabela', ARO[0] - L[0], ARO[1] - 12 - L[1]); [mv(s, 'poste-quadra', x, y, fase=i) for i, (x, y) in enumerate(((56, 40), (410, 40)))]; mv(s, 'poste', 36, 330 + 40); mv(s, 'poste', 428, 330 + 40, fase=1)
    mv(s, 'banco-verde', 36, 130); mv(s, 'banco-verde', 428, 130)
    mv(s, 'arvore', 370, 372 + 26); mv(s, 'mesa-xadrez', 118, 400); mv(s, 'banqueta', 90, 398); mv(s, 'banqueta', 146, 398); mv(s, 'horta', 232, 342); mv(s, 'banco', 232, 366); mv(s, 'varal', 100, 482); mv(s, 'barra-flexao', 388, 492); mv(s, 'canteiro2', 232, 450) if 0 else mv(s, 'horta', 232, 446, fase=1); mv(s, 'lixeira2', 300, 338); mv(s, 'banco-verde', 330, 470) if 0 else None; mv(s, 'mesa-xadrez', 306, 470); mv(s, 'banqueta', 278, 468); mv(s, 'banqueta', 334, 468); mv(s, 'tambor', 24, 500); mv(s, 'supino', 186, 420 + 86); mv(s, 'halteres', 300, 412); mv(s, 'caixote2', 430, 300); mv(s, 'banco-verde', 40, 300)
    [mv(s, 'mato', x, y, False) for x, y in ((24, 262), (440, 268), (180, 300), (300, 520), (150, 512), (404, 300), (20, 420), (446, 440), (210, 500), (70, 28), (398, 224))]; mv(s, 'arbusto', 24, 300) if 0 else None


def luzes():
    sala = lambda n: SALAS[n][1]; cx = lambda n: (sala(n)[0] - 14, sala(n)[1] - FH, sala(n)[2] + 14, sala(n)[3]); F = '#dfeaee'
    def l(n, x, y, r, c, f, ey=.6): b = sala(n); lampada(b[0] + x, b[1] + y, r, c, f, ey, cx(n))
    for n, f in zip(BLOCOS, (.8, .7, .5, .62)): [l(n, x, 112, 92, F, f * (.6 if n == 'celasc' and x > 200 else 1), .5) for x in (92, 300)]; l(n, 390, 110, 50, '#ff8a70', .3, .8)
    [l('controle', x, 70, 110, F, .72) for x in (76, 220, 364)]; l('controle', 220, 90, 50, '#a8ffd0', .3)
    l('biblioteca', 118, 98, 80, '#ffd694', .7, .62); l('biblioteca', 226, 94, 104, '#ffc874', 1.35, .62)
    [l('refeitorio', x, y, 104, F, .7, .55) for x, y in ((80, 116), (214, 130))]; l('refeitorio', 78, 24, 70, '#ffc890', .5)
    l('cozinha', 112, 70, 110, F, .74); l('cozinha', 250, 90, 90, F, .5); l('cozinha', 176, 10, 60, '#ff9c58', .5)
    [l('academia', x, 90, 100, F, .8, .55) for x in (84, 250)]
    [l('enfermaria', x, 50, 96, '#e2f2f0', .72) for x in (110, 226)]; l('laboratorio', 80, 40, 90, '#cfeee4', .62); l('laboratorio', 200, 76, 100, '#cfeee4', .7); l('vigilancia', 92, 44, 110, '#9fd6e0', .62); l('vigilancia', 236, 78, 70, '#ffd694', .5)
    [l('isolamento', x, 6, 120, '#ff4a40', .72, .8) for x in (96, 344)]; l('isolamento', 220, 90, 110, '#ff8070', .3)
    b = sala('galeria')   # calhas do corredor
    for x, y, r, f in ((527, 616, 96, .66), (690, 612, 80, .4), (804, 616, 90, .6), (930, 612, 80, .4), (1081, 616, 96, .66), (527, 760, 80, .5), (527, 900, 86, .6), (527, 1040, 74, .3), (527, 1180, 90, .62), (1081, 740, 80, .5), (1081, 900, 86, .62), (1081, 1050, 74, .4), (1081, 1200, 90, .6), (690, 1246, 86, .5), (804, 1246, 80, .45), (930, 1246, 86, .5)): lampada(x, y, r, F, f, .6, (b[0], b[1] - FH, b[2], b[3]))
    p = sala('patio'); lampada(804, 790, 210, '#f3f0dc', .62, .6, p); lampada(p[0] + 56, p[1] + 50, 130, '#f3f0dc', .95, .66, p); lampada(p[0] + 410, p[1] + 50, 130, '#f3f0dc', .95, .66, p); [lampada(p[0] + x, p[1] + 372, 150, '#f0e2b8', 1.15, .62, p) for x in (36, 428)]; lampada(p[0] + 232, p[1] + 430, 150, F, .42, .6, p)
    b = sala('docas'); lampada(b[0] + 14, b[1] + 78, 120, '#fff1d0', 1., .6); lampada(b[0] + 348, b[1] + 84, 120, '#fff1d0', 1., .6); lampada(804, 226, 60, F, .5, .8); b = sala('esgoto'); lampada(b[0] + 60, b[1] + 20, 70, '#9fd0a0', .4)
    for q in PORTAS:
        if not q[3].startswith('vaivem'): lampada(q[2], SALAS[q[1]][1][1] + 6, 46, '#ff7060' if q[3] == 'isolada' else '#ffe0a0', .3, .5)


BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) + .5) / 16 - .5
def ilumina(rgb, L, x0=0, y0=0):
    """Multiplica pela luz em degraus, com pontilhado nas bordas: luz de pixel art, sem degradê liso."""
    g = rgb.astype(np.float32); m0 = g @ np.array([.3, .59, .11], np.float32); rgb = m0[..., None] * np.array([.97, 1., 1.05], np.float32) * .52 + g * .48
    h, w = rgb.shape[:2]; bx = np.tile(BAYER, (h // 4 + 2, w // 4 + 2)); bx = bx[y0 % 4:y0 % 4 + h, x0 % 4:x0 % 4 + w]
    v = L.max(axis=2); q = np.floor(v * 9 + bx * .8 + .5) / 9; k = np.where(v > 0, q / np.maximum(v, 1e-3), 0)[..., None]; r = rgb.astype(np.float32) * L * k
    m = r.max(axis=2, keepdims=True); r = np.where(m > 255, r * 255 / np.maximum(m, 1) + (m - 255) * .25, r); return np.clip(r, 0, 255).astype(np.uint8)


# ---------- folhas das portas: 7 desenhos, da fechada à aberta ----------
def textura(est):
    if est == 'grade': f = Tela(40, 50); [(f.r(x, 0, 3, 50, FER[2]), f.r(x, 0, 1, 50, FER[4]), f.r(x + 2, 0, 1, 50, FER[0])) for x in range(1, 40, 6)]; [(f.r(0, y, 40, 4, FER[2]), f.r(0, y, 40, 1, FER[4]), f.r(0, y + 3, 40, 1, FER[0])) for y in (0, 23, 46)]; f.r(30, 19, 8, 11, FES[2]); f.r(30, 19, 8, 1, FES[4]); f.r(33, 23, 2, 4, AMA[3]); return f
    w = 20 if est in ('madeira', 'verde') else 40 if est in ('aco', 'estanque', 'isolada') else 45; R = FER if est.startswith('vaivem') else FES if est == 'isolada' else COR_PORTA[est]; f = Tela(w, 50); f.r(0, 0, w, 50, R[2]); f.r(0, 0, w, 1, R[4]); f.r(0, 0, 1, 50, R[3]); f.r(w - 1, 0, 1, 50, R[0]); f.r(0, 45, w, 5, FER[2]); f.r(0, 45, w, 1, FER[4])
    if est == 'estanque': [f.r(2, y, 36, 1, R[3]) for y in (6, 40)]; f.d.ellipse((11, 15, 28, 32), None, AMA[3], 2); f.l([(12, 23), (27, 23)], AMA[3], 2); f.l([(19, 16), (19, 31)], AMA[3], 2); [f.p(x, y, R[4]) for x in (3, 36) for y in (4, 14, 24, 34, 42)]
    elif est == 'isolada': f.r(12, 9, 16, 6, FES[0]); [f.r(x, 9, 1, 6, FER[3]) for x in (15, 19, 23)]; [f.r(0, y, 40, 5, VRM[1]) or f.r(0, y, 40, 1, VRM[3]) for y in (22, 38)]; [f.pol([(x, 27), (x + 4, 27), (x + 1, 31), (x - 3, 31)], AMA[2]) for x in range(3, 40, 9)]; f.r(31, 29, 6, 8, FER[3]); f.r(33, 31, 2, 3, FES[0])
    elif est == 'aco': f.r(10, 7, 20, 14, FES[1]); f.r(11, 8, 18, 12, AZU[4]); f.l([(14, 18), (21, 9)], PAP[4]); f.r(3, 26, 34, 1, R[1]); f.r(31, 27, 5, 2, AMA[3]); f.r(31, 30, 2, 3, AMA[2])
    elif est == 'madeira': f.r(3, 6, 14, 14, FES[0]); f.r(4, 7, 12, 12, '#c9b684'); [f.r(x, 7, 1, 12, FES[2]) for x in (6, 9, 12)]; f.r(2, 27, 16, 1, R[1]); f.r(15, 24, 3, 6, FER[4])
    elif est == 'verde': f.r(4, 7, w - 8, 14, FES[1]); f.r(5, 8, w - 10, 12, AZU[4]); f.l([(7, 18), (12, 9)], PAP[4]); f.r(2, 25, w - 4, 6, FER[3]); f.r(2, 25, w - 4, 1, FER[4])
    else: f.r(8, 6, w - 16, 15, FES[1]); f.r(9, 7, w - 18, 13, AZU[4]); f.r(w // 2, 7, 1, 13, FES[2]); f.l([(12, 18), (18, 8)], PAP[4]); f.r(4, 26, w - 8, 5, FER[3]); f.r(4, 26, w - 8, 1, FER[4]); f.r(4, 30, w - 8, 1, FER[1]); f.r(1, 34, w - 2, 1, R[1])
    if est not in ('estanque', 'isolada'): [f.r(x, 8, 1, 12, FES[2]) for x in range(8, w - 5, 4)] if est not in ('madeira', 'aco') else [f.r(x, 8, 1, 12, FES[2]) for x in range(14, 28, 4)] if est == 'aco' else None
    r = Random(est)
    for _ in range(26): x, y = r.randrange(1, w - 3), r.randrange(24, 44); f.r(x, y, r.randint(1, 3), 1, r.choice([R[1], R[0], '#78432f', '#a5653c']))
    [f.r(x, y, 1, 1, R[4]) for x in (2, w - 3) for y in (3, 22, 41)]
    return f
def folha(tela, tex, x, y, ang, sentido, lado, R):
    """Projeta a folha girando na dobradiça: cada coluna da porta vai para o seu ponto do chão."""
    w = tex.w; cols = []
    for i in range(w):
        s = i * sentido; u = (i / max(1, w - 1)); c, z = math.cos(ang), math.sin(ang)
        px, py = (x + s * c, y + i * z * .62) if not lado else (x + i * z, y + s * c)
        cols.append((py, px, i))
    for esp in range(3):   # espessura da folha
        for py, px, i in sorted(cols): X, Y = round(px) + (esp if lado else 0), round(py) - (0 if lado else 2 - esp); col = tex.im.crop((i, 0, i + 1, tex.h)); (esp < 2) and tela.r(X, Y - tex.h, 1, tex.h, R[1]) if tex.im.getpixel((i, 8))[3] or esp == 2 else None; (esp == 2 or lado and ang > .5) and tela.im.alpha_composite(col, (max(0, X), max(0, Y - tex.h)))
def porta(est):
    q = []; R = COR_PORTA[est]; tex = textura(est)
    for k in range(7):
        a = (k / 6) ** .85 * math.pi / 2 * .96
        if est == 'grade': f = Tela(52, 86); d = round(k / 6 * 33); g = tex.im.crop((d, 0, 40, 50)); f.im.alpha_composite(g, (6, 8)); q.append((f, 26, 58)); continue
        f = Tela(76, 112); esp = f.im.copy()
        if est in ('madeira', 'verde'): m = Tela(tex.w, 50); m.im.paste(tex.im.transpose(0), (0, 0)); folha(f, tex, 18, 60, a, 1, False, R); folha(f, m, 57, 60, a, -1, False, R)
        elif est in ('aco', 'estanque', 'isolada'): folha(f, tex, 18, 60, a, 1, False, R)
        else: folha(f, tex, 24, 60, a, 1, True, R)
        q.append((f, 38 if est not in ('vaivem', 'vaivem2') else 26, 60))
    return [(f.contorna().im, ax, ay) for f, ax, ay in q]


def gera():
    portas = monta(); mobilia(); luzes()
    # sombra dos móveis: elipse ou faixa logo abaixo e à direita do apoio
    som = Image.new('L', (W, H)); ds = ImageDraw.Draw(som)
    for nome, x, y, prof, fase, ch in moveis:
        s = O[nome]['sombra']
        if s and s[0]: w, d = s; ds.rounded_rectangle((x - w // 2 - 1, y - d + 2, x + w // 2 + 4, y + 3), 4, fill=255) if d < 24 else ds.ellipse((x - w // 2 - 3, y - d - 1, x + w // 2 + 7, y + 5), fill=255)
    base = ilumina(np.asarray(t.im.convert('RGB')), luz * (1 - np.asarray(som, np.float32)[..., None] / 255 * .42)); fundo = Image.fromarray(base)
    # recortes dos móveis
    pecas, lista = [], []
    def recorta(im, x, y, ax, ay, ilum=True):
        bb = im.getbbox(); a = np.asarray(im.crop(bb)).copy()
        if ilum: X, Y = int(min(W - 1, max(0, x))), int(min(H - 1, max(0, y - 4))); L = luz[max(0, Y - 6):Y + 6, max(0, X - 10):X + 10].mean(axis=(0, 1)); L = L * .86 + .14; g = np.ones((a.shape[0], a.shape[1], 3), np.float32) * L * np.linspace(1.06, .93, a.shape[0])[:, None, None]; a[..., :3] = ilumina(a[..., :3], g)
        return Image.fromarray(a), bb[0] - ax, bb[1] - ay
    def acende(im, p):   # o que é lâmpada na torre não escurece com a noite
        o = np.asarray(im.crop(im.getbbox())); a = np.asarray(p[0]).copy(); m = (o[..., 0] > 205) & (o[..., 0] > o[..., 2] + 30); a[m] = o[m]; return Image.fromarray(a), p[1], p[2]
    chaves = {}
    for nome, x, y, prof, fase, ch in moveis:
        o = O[nome]; L = tuple(np.round(luz[int(min(H - 1, max(0, y - 4))), int(min(W - 1, max(0, x)))] * 5).astype(int)); k = (nome, L)
        if k not in chaves: chaves[k] = len(pecas); pecas.append([recorta(q, x, y, *o['pe'], nome not in ('vapor',)) for q in o['q']]); nome == 'torre' and pecas.append([acende(q, p) for q, p in zip(o['q'], pecas.pop())])
        lista.append([chaves[k], x, y, prof, o['fps'], fase, nome])
    for p in portas:
        L = porta(p['e']); p['q'] = len(pecas); pecas.append([recorta(im, p['x'], p['y'] + 10, ax, ay) for im, ax, ay in L])
        if not p['lado']:   # verga com a placa do setor, vista da sala de baixo
            nome = PLACAS[p['a']]; w = max(52, largura(nome) + 14); v = Tela(w + 2, 18); R = {'grade': LAR, 'aco': AZU, 'estanque': ROX, 'isolada': VRM}[p['e']]; v.placa(w // 2 + 1, 2, nome, R, w); im = v.contorna().im; p['v'] = len(pecas); pecas.append([recorta(im, p['x'], p['y'] + 10, w // 2 + 1, 66)])
            if p['b'] != 'esgoto':   # do lado de cima, a placa fica presa na parede baixa
                nome = PLACAS[p['b']]; ya = SALAS[p['a']][1][3]; w = largura(nome) + 14; v = Tela(w + 2, 18); v.placa(w // 2 + 1, 2, nome, R); im = v.contorna().im; i = len(pecas); pecas.append([recorta(im, p['x'], ya - 10, w // 2 + 1, 16)]); lista.append([i, p['x'] + 26 + w // 2, ya + 15, 0, 0, 0, 'placa'])
        else:   # placa pendurada em cima do vão, virada para a galeria e para a outra sala
            for nome, R, dx in ((PLACAS[p['a'] if p['a'] != 'galeria' else p['b']], LAR if p['e'] == 'vaivem' else VER, 1 if p['e'] == 'vaivem' else -1), (PLACAS['galeria'], TEA, -1 if p['e'] == 'vaivem' else 1)):
                w = largura(nome) + 12; v = Tela(w + 10, 22); v.r(0 if dx > 0 else 4, 3, w + 6, 2, FER[3]); [v.r(x, 5, 1, 4, FER[4]) for x in (10, w)]; v.placa(w // 2 + 5, 7, nome, R); im = v.contorna().im; i = len(pecas); pecas.append([recorta(im, p['x'] + dx * 20, p['y'], (w + 10) // 2, 70)]); lista.append([i, p['x'] + dx * (8 + w // 2), p['y'] - 1, 0, 0, 0, 'placa'])
    # ondas do mar, 6 quadros
    mar = []
    for k in range(6):
        m = Tela(96, 48); r = Random(8)
        for i in range(26): x, y, l = r.randrange(96), r.randrange(48), r.randint(5, 16); f = math.sin(k * math.pi / 3 + i); (f > -.4) and m.r(int(x + f * 3), y, int(l * (.6 + f * .4)), 1, ['#4f7298', '#38557f', '#7fa6bd'][i % 3])
        mar.append((m.im, 0, 0))
    imar = len(pecas); pecas.append(mar)
    # monta o atlas em prateleiras
    todos = sorted(((im.height, im.width, i, k) for i, q in enumerate(pecas) for k, (im, _, _) in enumerate(q)), reverse=True); LARG = 1024; x = y = alto = 0; lugar = {}
    for h, w, i, k in todos:
        if x + w > LARG: x, y, alto = 0, y + alto + 1, 0
        lugar[i, k] = (x, y); x += w + 1; alto = max(alto, h)
    atlas = Image.new('RGBA', (LARG, y + alto + 1)); saida = []
    for i, q in enumerate(pecas): saida.append([[*lugar[i, k], im.width, im.height, dx, dy] for k, (im, dx, dy) in enumerate(q)]); [atlas.paste(im, lugar[i, k]) for k, (im, _, _) in enumerate(q)]
    # colisão: tudo que não é piso
    s = list(solidos); X = [0] + sorted({v for _, (a, _, c, _) in SALAS.values() for v in (a, c)}) + [W]
    livre = [r for _, r in SALAS.values()] + [tuple(p['z']) for p in portas]
    ys = sorted({0, H} | {v for r in livre for v in (r[1], r[3])}); 
    for y0, y1 in zip(ys, ys[1:]):
        xs = sorted((r[0], r[2]) for r in livre if r[1] <= y0 and r[3] >= y1); a = 0
        for c, d in xs:
            if c > a: s.append([a, y0, c, y1])
            a = max(a, d)
        if a < W: s.append([a, y0, W, y1])
    return fundo, atlas, dict(w=W, h=H, s=s, salas={n: dict(nome=v[0], r=list(v[1]), **({'ceu': 1} if n in ABERTAS else {})) for n, v in SALAS.items()}, portas=portas, moveis=lista, pecas=saida, mar=imar)


if __name__ == '__main__':
    fundo, atlas, d = gera(); fundo = fundo.quantize(255, dither=Image.Dither.NONE) if 0 else fundo
    fundo.save(EP / 'img/predio16.png', optimize=True); atlas.save(EP / 'img/moveis16.png', optimize=True)
    j = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    linhas = ['// Gerado por atelie/predio16.py. Não edite à mão.', 'const PREDIO16 = {', f"  w: {W}, h: {H}, mar: {d['mar']},", '  salas: ' + j(d['salas']) + ',', '  // a, b: salas ligadas. s: colisão com a porta fechada. z: vão. q: desenhos da folha. v: verga com placa', '  portas: [' + ',\n    '.join(j(p) for p in d['portas']) + '],', '  // [peça, x, y, profundidade, quadros por segundo, fase, nome]', '  moveis: [' + ',\n    '.join(j(m) for m in d['moveis']) + '],', '  // cada peça: um [x, y, w, h, dx, dy] por quadro', '  pecas: [' + ',\n    '.join(j(p) for p in d['pecas']) + '],', '  s: ' + j(d['s']) + ',', f'  quadra: {list(QUADRA)}, aro: {list(ARO)}, arco: {ARCO}, muro: {list(MURO)}, torres: {j([list(p) for p in TORRES])},', '};', 'MP.predio16 = PREDIO16;', '']
    (EP / 'mapas-interior.js').write_text('\n'.join(linhas), encoding='utf-8'); print('prédio', fundo.size, 'móveis', atlas.size, len(d['moveis']), 'colisões', len(d['s']))
