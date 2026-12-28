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

EP = Path(__file__).resolve().parents[1] / 'temporada-2/ep-03-a-chegada-a-prisao'
W, H, T, FH, VAO = 1236, 860, 14, 64, 40
SALAS = {
    'celas': ('Bloco de celas', (14, 92, 434, 262)), 'administracao': ('Administração', (448, 92, 748, 262)), 'biblioteca': ('Biblioteca', (762, 92, 1082, 262)),
    'refeitorio': ('Refeitório', (14, 340, 354, 530)), 'galeria': ('Galeria central', (368, 340, 848, 530)), 'terraco': ('Terraço leste', (862, 340, 1222, 640)),
    'patio': ('Pátio central', (472, 361, 740, 522)),
    'academia': ('Academia', (110, 608, 470, 758)), 'entrada': ('Passarela do mar', (484, 608, 848, 738)),
}
# portas: sala de cima ou da esquerda, a outra, centro x ou começo do y, estilo da folha
PORTAS = [('celas', 'galeria', 402, 'grade'), ('administracao', 'galeria', 608, 'aco'), ('biblioteca', 'galeria', 816, 'madeira'), ('galeria', 'academia', 430, 'verde'), ('galeria', 'entrada', 690, 'estanque'),
          ('refeitorio', 'galeria', 432, 'vaivem'), ('galeria', 'terraco', 432, 'vaivem2')]
PLACAS = {'celas': 'CELAS', 'biblioteca': 'BIBLIOTECA', 'administracao': 'ADMINISTRAÇÃO', 'refeitorio': 'REFEITÓRIO', 'terraco': 'TERRAÇO', 'patio': 'PÁTIO', 'academia': 'ACADEMIA', 'entrada': 'PASSARELA', 'galeria': 'GALERIA'}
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
    sala = lambda n: SALAS[n][1]
    # mar em volta do prédio
    for y in range(0, H):
        k = (y * 7) % 13
        if k < 5: t.r(0, y, W, 1, '#1d2944')
    for _ in range(W * H // 420): x, y = rng.randrange(W), rng.randrange(H); t.r(x, y, rng.randint(4, 18), 1, rng.choice(['#27395c', '#22324f', '#31496e']))
    # corpo do prédio (topo das paredes)
    env = {n: (x0 - T, y0 - FH - T, x1 + T, y1 + T) for n, (_, (x0, y0, x1, y1)) in SALAS.items() if n != 'patio'}
    for n, (a, b, c, d) in env.items():
        if n in ('entrada',): b2 = d - T
        else: b2 = d
        t.r(a, max(0, b), c - a, b2 - max(0, b), '#2b2a40')
    r2 = Random(5)
    for n, (a, b, c, d) in env.items():   # lajes do topo da parede
        for x in range(a, c, 22): t.r(x, max(0, b), 1, (d if n != 'entrada' else d - T) - max(0, b), '#232135')
        for y in range(max(0, b), d if n != 'entrada' else d - T, 14): t.r(a, y, c - a, 1, '#37364f')
    # face de fora das paredes que dão para o mar
    for a, c, y in ((0, 96, 544), (848, 1236, 654), (96, 484, 772)):
        for j in range(5):
            for x in range(a - (j % 2) * 12, c, 24): x0, x1 = max(a, x), min(c, x + 23); (x1 > x0) and (t.r(x0, y + j * 7, x1 - x0, 6, PED[2 if (x + j) % 3 else 1]), t.r(x0, y + j * 7, x1 - x0, 1, PED[3]))
        t.r(a, y + 35, c - a, 3, PED[0]); [t.r(rng.randrange(a, c - 10), y + 36 + rng.randrange(5), rng.randint(5, 16), 1, '#8fb4c9') for _ in range((c - a) // 9)]
    # ambientes: cor geral de cada sala
    for n, c in dict(celas=(.46, .54, .7), biblioteca=(.5, .48, .5), administracao=(.56, .62, .7), refeitorio=(.58, .62, .64), galeria=(.52, .58, .64), terraco=(.4, .5, .72), academia=(.46, .56, .6), entrada=(.38, .47, .72)).items():
        x0, y0, x1, y1 = sala(n); ambiente(x0 - T, y0 - FH - T, x1 + T, y1 + (T if n != 'entrada' else 0), c)

    # ===== PISOS =====
    b = sala('celas'); piso_ladrilho(b, 24, 16, ['#565b74', '#5e647c', '#4f546c', '#686e84'], '#3f4259', ['#747a90'])
    x0, y0, x1, y1 = b; linha_chao(x0, y0 + 74, x1 - x0, 3, AMA)
    for k in range(3): t.r(x0 + 2 + k * 124, y0, 118, 62, '#4a5068'); [t.r(x0 + 2 + k * 124, y0 + j, 118, 1, '#3b4058') for j in range(0, 62, 12)]; [t.r(x0 + 2 + k * 124 + (j % 2) * 10 + i * 20, y0 + j * 12, 1, 12, '#3b4058') for j in range(5) for i in range(6)]
    piso_taco(sala('biblioteca')); x0, y0, x1, y1 = sala('biblioteca'); tapete(x0 + 194, y0 + 66, 116, 66, VRM)
    b = sala('administracao'); piso_ladrilho(b, 16, 11, ['#6f7a7e', '#858c89'], '#4c5458', ['#828c8e', '#999e98'], True)
    b = sala('refeitorio'); piso_ladrilho(b, 20, 14, ['#96604f', '#c2ab8c'], '#6d4642', ['#a97260', '#d8c4a4'], True)
    b = sala('galeria'); piso_ladrilho(b, 30, 20, ['#8b9288', '#949b8f', '#828a82', '#9ea595'], '#6a726f', ['#aab09e']); x0, y0, x1, y1 = b
    t.r(x0, y0 + 84, x1 - x0, 36, '#a9a88f'); [t.r(x0, y, x1 - x0, 2, TEA[2]) for y in (y0 + 82, y0 + 120)]; [t.r(x, y0 + 84, 1, 36, '#8f8f7c') for x in range(x0, x1, 30)]
    # faixas coloridas pintadas no chão, uma cor por setor, como em prédio público
    for (cx, R, dy) in ((402, LAR, 82), (608, AZU, 20), (816, VER, 82)): linha_chao(cx - 2, y0, 4, dy, R)
    for (cx, R) in ((430, TEA), (690, ROX)): linha_chao(cx - 2, y0 + 122, 4, y1 - y0 - 122, R)
    # Pátio aberto no miolo da galeria, com passagem pelos quatro lados.
    b = sala('patio'); x0, y0, x1, y1 = b
    ambiente(x0, y0, x1, y1, (.48, .56, .71))
    piso_ladrilho(b, 22, 15, ['#657476', '#778786', '#627172'], '#505d64', ['#86948f'])
    t.d.rectangle((x0, y0, x1 - 1, y1 - 1), outline='#a4a588', width=2)
    qx, qy, qw, qh = x0 + 48, y0 + 27, 147, 86
    t.r(qx, qy, qw, qh, '#465f60')
    t.grao(qx, qy, qw, qh, '#546f6a', 140, rng, (1, 3))
    linhas = '#9caa8f'
    t.d.rectangle((qx + 5, qy + 5, qx + qw - 6, qy + qh - 6), outline=linhas)
    t.d.line((qx + qw // 2, qy + 5, qx + qw // 2, qy + qh - 6), fill=linhas)
    t.d.ellipse((qx + 58, qy + 32, qx + 88, qy + 54), outline=linhas)
    for x in (qx + 5, qx + qw - 21):
        t.d.rectangle((x, qy + 24, x + 15, qy + 61), outline=linhas)
    for x in (x0 + 8, x1 - 35):
        t.r(x, y0 + 8, 27, 26, '#3d4647')
        t.r(x, y0 + 8, 27, 3, '#879087')
        t.r(x + 3, y0 + 12, 21, 18, '#434e36')
        t.grao(x + 3, y0 + 12, 21, 18, '#647456', 38, rng)
    b = sala('terraco'); piso_grama(b); x0, y0, x1, y1 = b
    for x, y, w, h in ((x0, y0 + 80, 300, 44), (x0 + 130, y0, 48, 214), (x0 + 60, y0 + 176, 240, 40)):
        for j in range(y, y + h, 12):
            for i in range(x - (j // 12 % 2) * 9, x + w, 19):
                a, z = max(x, i + rng.randint(0, 1)), min(x + w, i + 18)
                if z - a > 3 and not (min(abs(a - x), abs(z - x - w), abs(j - y), abs(j + 12 - y - h)) < 3 and rng.random() < .22): c = rng.choice(['#77788a', '#83858f', '#6b6d82', '#8f9095']); t.r(a, j, z - a, 11, c); t.r(a, j, z - a, 1, '#a3a49f'); t.r(a, j + 10, z - a, 1, '#4c4d63'); t.p(a, j, '#584a44'); t.p(z - 1, j + 10, '#584a44')
    # Mirante do terraço leste: lajes com faixa de segurança junto à muralha.
    piso_ladrilho((x0 + 204, y0 + 222, x1, y1), 19, 13,
                   ['#596776', '#677787', '#5e6b7b'], '#4c5868', ['#758391'])
    linha_chao(x0 + 206, y1 - 14, 148, 3, AMA)
    b = sala('academia'); piso_ladrilho(b, 28, 19, ['#35596a', '#3b6272', '#305262'], '#274455', ['#477386']); x0, y0, x1, y1 = b
    t.r(x0 + 118, y0 + 56, 130, 72, '#1f1626'); t.r(x0 + 117, y0 + 54, 130, 72, AZU[1]); [(t.r(x0 + 119 + i * 32, y0 + 56 + j * 34, 31, 33, [AZU, VRM][(i + j) % 2][2]), t.r(x0 + 119 + i * 32, y0 + 56 + j * 34, 31, 1, [AZU, VRM][(i + j) % 2][3]), t.grao(x0 + 121 + i * 32, y0 + 60 + j * 34, 26, 26, [AZU, VRM][(i + j) % 2][1], 6, rng, (2, 4))) for i in range(4) for j in range(2)]
    b = sala('entrada'); piso_ladrilho(b, 34, 16, ['#6a6f86', '#737890', '#60657d'], '#474a62', ['#8a8fa2']); x0, y0, x1, y1 = b; linha_chao(x0, y1 - 14, x1 - x0, 4, AMA); [t.pol([(x, y1 - 14), (x + 6, y1 - 14), (x + 2, y1 - 10), (x - 4, y1 - 10)], FES[1]) for x in range(x0 + 4, x1 - 6, 14)]
    t.r(x0 - T, y1, x1 - x0 + T, 5, PED[3]); t.r(x0 - T, y1, x1 - x0 + T, 1, PED[4])
    for j in range(5): [(t.r(max(x0 - T, x), y1 + 5 + j * 7, min(23, x1 - x), 6, PED[1 + (x + j) % 2]), t.r(max(x0 - T, x), y1 + 5 + j * 7, min(23, x1 - x), 1, PED[2])) for x in range(x0 - T - (j % 2) * 12, x1, 24)]
    t.r(x0 - T, y1 + 40, x1 - x0 + T, 2, PED[0])

    for n in SALAS:
        if n == 'patio': continue
        suja_chao(sala(n), 1.5 if n in ('celas', 'galeria', 'academia', 'refeitorio') else 1)
    ralo(300, 222); ralo(196, 502); ralo(470, 506); ralo(330, 742); ralo(1060, 600)
    concertina(862, 1222, 340 - FH - 5); concertina(484, 660, 608 - FH - 5); concertina(730, 848, 608 - FH - 5)

    # ===== PAREDES =====
    parede('celas', 'tijolo', rampa('2b2c44 454a66 5d6681 7b87a0 a8b4bf'), FER); parede('biblioteca', 'reboco', PED, VER); parede('administracao', 'reboco', PED, AZU); parede('refeitorio', 'azulejo', CRE, TEA)
    parede('galeria', 'reboco', PED, VER); parede('terraco', 'tijolo', PED, FES); parede('academia', 'tijolo', rampa('223244 38546a 4f7487 6d97a3 a2c3bf'), LAR); parede('entrada', 'tijolo', rampa('25263c 3e435e 565d78 727b93 9ba5b0'), PED)
    x0, y0, x1, y1 = sala('celas')
    for k in range(3): x = x0 + 2 + k * 124; janela(x + 84, y0 - 54, 26, 20, y0 + 6, True, .34); cartaz(x + 34, y0 - 52, 16, 21, [ROX, TEA, LAR][k], PAP, 1 + k % 2); cartaz(x + 54, y0 - 48, 12, 14, [AMA, VRM, AZU][k], PAP, k); t.r(x + 8, y0 - 36, 18, 3, MAD[3]); livros_(x + 9, y0 - 46, 15, 10); lampada(x + 60, y0 + 14, 74, '#ffd08a', .42, .7, (x, y0 - FH, x + 118, y0 + 62)); (k < 2) and pilar(x + 118, y0, FER)
    pilar(x0 + 372 - 7, y0, FER); quadro_avisos(x0 + 382, y0 - 54, 34, 26)
    x0, y0, x1, y1 = sala('biblioteca'); janela(x0 + 140, y0 - 58, 44, 36, y0, False, .42); [arandela(x0 + a, y0 - 48, '#ffb95c', 64, .7) for a in (126, 228)]
    x0, y0, x1, y1 = sala('administracao'); janela(x0 + 50, y0 - 58, 48, 34, y0, False, .4); janela(x0 + 206, y0 - 58, 48, 34, y0, False, .4)
    t.r(x0 + 118, y0 - 60, 62, 36, MDE[1]); t.r(x0 + 120, y0 - 58, 58, 32, AZU[4]); [t.pol(p, FOL[3]) for p in ([(x0 + 128, y0 - 34), (x0 + 134, y0 - 52), (x0 + 150, y0 - 48), (x0 + 146, y0 - 32)], [(x0 + 156, y0 - 46), (x0 + 170, y0 - 50), (x0 + 168, y0 - 36)])]; [t.r(x0 + 120, y0 - 58 + i * 8, 58, 1, AZU[3]) for i in range(1, 4)]; t.r(x0 + 138, y0 - 42, 2, 2, VRM[3]); quadro_avisos(x0 + 6, y0 - 56, 38, 26)
    x0, y0, x1, y1 = sala('refeitorio'); t.r(x0 + 26, y0 - 57, 104, 40, FES[1]); t.r(x0 + 28, y0 - 55, 100, 36, '#8a4a3a'); t.r(x0 + 28, y0 - 55, 100, 5, FES[2]); [t.r(x0 + 34 + i * 18, y0 - 50, 2, 9, FER[3]) for i in range(5)]; [(t.el(x0 + 30 + i * 18, y0 - 42, 10, 8, [FER, TRR, FER, AMA, FER][i][3]), t.r(x0 + 30 + i * 18, y0 - 41, 10, 2, [FER, TRR, FER, AMA, FER][i][4])) for i in range(5)]; t.r(x0 + 24, y0 - 18, 108, 4, FER[3]); t.r(x0 + 24, y0 - 18, 108, 1, FER[4]); lampada(x0 + 78, y0 - 30, 74, '#ffab58', .9)
    t.r(x0 + 150, y0 - 58, 60, 34, MAD[2]); t.r(x0 + 152, y0 - 56, 56, 30, '#28403c'); t.texto(x0 + 158, y0 - 51, 'CALDO', PAP[3]); t.texto(x0 + 158, y0 - 43, 'ARROZ', AMA[4]); t.texto(x0 + 158, y0 - 35, 'MAÇA' if 0 else 'FRUTA', TEA[4]); janela(x0 + 236, y0 - 57, 44, 32, y0, False, .3)
    x0, y0, x1, y1 = sala('galeria'); [pilar(x, y0, PED) for x in (x0 + 68, x0 + 188, x0 + 278, x0 + 396)]; janela(x0 + 98, y0 - 58, 70, 34, y0, False, .3); janela(x0 + 308, y0 - 58, 70, 34, y0, False, .3); [arandela(x0 + a, y0 - 48, '#ffcf86', 74, .62) for a in (195, 285, 75, 403)]
    x0, y0, x1, y1 = sala('terraco'); [pilar(x, y0, PED) for x in (x0 + 60, x0 + 180, x0 + 300)]
    [arandela(x0 + a, y0 - 50, '#fff', 90, 1.) for a in (120, 240)]; t.texto(x0 + 196, y0 - 30, 'ALA B', PED[4]) if 0 else None
    x0, y0, x1, y1 = sala('academia'); t.r(x0 + 20, y0 - 56, 96, 42, FER[2]); t.r(x0 + 22, y0 - 54, 92, 38, '#5f7f88'); [t.pol([(x0 + a, y0 - 16), (x0 + a + 10, y0 - 16), (x0 + a + 36, y0 - 54), (x0 + a + 26, y0 - 54)], '#7a9aa0') for a in (28, 44, 70)]; t.r(x0 + 67, y0 - 54, 2, 38, FER[2]); cartaz(x0 + 130, y0 - 54, 22, 30, VRM, PAP, 2); t.r(x0 + 190, y0 - 34, 130, 4, LAR[3]); janela(x0 + 200, y0 - 60, 40, 22, y0, True, .3)
    x0, y0, x1, y1 = sala('entrada'); [pilar(x, y0, PED) for x in (x0 + 40, x0 + 150, x0 + 250, x0 + 330)]; [arandela(x0 + a, y0 - 50, '#ffcf86', 84, .95) for a in (172, 238)]; t.r(x0 + 62, y0 - 50, 76, 8, FER[2]); t.r(x0 + 62, y0 - 50, 76, 1, FER[4]); t.r(x0 + 276, y0 - 60, 6, 55, FER[2]); t.r(x0 + 276, y0 - 60, 1, 55, FER[4]); t.r(x0 + 292, y0 - 60, 6, 55, FER[2]); t.r(x0 + 292, y0 - 60, 1, 55, FER[4])

    # ===== PORTAS: passagens e batentes =====
    saida = []
    for a, b, c, est in PORTAS:
        A, B = sala(a), sala(b); lado = est.startswith('vaivem')
        if not lado:
            y0 = B[1]; ya = A[3]; x = c - VAO // 2; base = '#6a6f7e' 
            t.r(x, ya, VAO, y0 - ya, base); [t.r(x, y, VAO, 1, '#4c5064') for y in range(ya + 8, y0, 14)]; t.r(x, ya, 3, y0 - ya, '#2a2940'); t.r(x + VAO - 3, ya, 3, y0 - ya, '#2a2940'); escurece(x, ya, x + VAO, y0, .82)
            R = {'grade': FER, 'madeira': VER, 'aco': AZU, 'verde': TEA, 'estanque': FES}[est]
            for X in (x - 5, x + VAO): t.r(X, y0 - 52, 5, 52, R[2]); t.r(X, y0 - 52, 1, 52, R[4]); t.r(X + 4, y0 - 52, 1, 52, R[0])
            t.r(x, ya - 2, VAO, 2, R[3]); t.r(x, y0, VAO, 3, R[1]); t.r(x, y0, VAO, 1, R[3])
            saida.append(dict(a=a, b=b, e=est, x=c, y=y0, lado=0, s=[x, y0 - 9, x + VAO, y0 - 1], z=[x, ya, x + VAO, y0]))
        else:
            X = A[2]; y0, y1 = c, c + 46; t.r(X, y0, T, y1 - y0, '#8d8a78'); [t.r(X + i, y0, 1, y1 - y0, '#6a6860') for i in (0, 6, 13)]
            R = LAR if est == 'vaivem' else VER; t.r(X, y0 - 50, T, 50, R[2]); t.r(X, y0 - 50, 2, 50, R[3]); t.r(X, y0 - 50, T, 2, R[4]); t.r(X + T - 2, y0 - 50, 2, 50, R[1]); t.r(X, y0 - 3, T, 3, R[0]); t.r(X, y1, T, 3, R[3])
            saida.append(dict(a=a, b=b, e=est, x=X + T // 2, y=y0, lado=1, s=[X + 3, y0, X + 11, y1], z=[X - 4, y0, X + T + 4, y1]))
    # quina iluminada do topo das paredes
    for n, (_, (x0, y0, x1, y1)) in SALAS.items():
        if n == 'patio': continue
        if n == 'entrada': t.r(x0, y0 - FH - 2, x1 - x0, 2, '#8b8aa0'); t.r(x0 - 2, y0 - FH - 2, 2, y1 - y0 + FH + 2, '#8b8aa0'); t.r(x1, y0 - FH - 2, 2, y1 - y0 + FH + 2, '#5c5b75'); continue
        t.r(x0 - 2, y0 - FH - 2, x1 - x0 + 4, 2, '#8b8aa0'); t.r(x0 - 2, y0 - FH, 2, y1 - y0 + FH, '#6f6e88'); t.r(x1, y0 - FH, 2, y1 - y0 + FH, '#8b8aa0'); t.r(x0 - 2, y1, x1 - x0 + 4, 3, '#8b8aa0'); t.r(x0 - 2, y1 + 3, x1 - x0 + 4, 1, '#1b1a2c')
    for p in saida:   # reabre o vão na quina
        if not p['lado']: x = p['x'] - VAO // 2; ya = sala(p['a'])[3]; t.r(x, ya, VAO, 4, '#7a7e8c' )
        else: X = p['x'] - T // 2; t.r(X - 1, p['y'], 3, 46, '#8d8a78'); t.r(X + T - 1, p['y'], 3, 46, '#8d8a78')
    # sombra das paredes no chão
    for n, (_, (x0, y0, x1, y1)) in SALAS.items():
        if n == 'patio': continue
        [escurece(x0, y0 + i, x1, y0 + i + 1, .66 + i * .055) for i in range(6)]; [escurece(x0 + i, y0, x0 + i + 1, y1, .74 + i * .06) for i in range(4)]
    return saida


def livros_(x, y, w, h):
    X = x
    while X < x + w: R = rng.choice(LIVROS); L = rng.randint(2, 3); a = h - rng.randint(0, 3); t.r(X, y + h - a, L, a, R[2]); t.r(X, y + h - a, 1, a, R[3]); X += L


# ---------- móveis ----------
def mv(sala, nome, x, y, solido=True, prof=0, fase=0, chao=True):
    X, Y = SALAS[sala][1][0] + x, SALAS[sala][1][1] + y; o = O[nome]; moveis.append([nome, X, Y, prof, fase, chao])
    if solido and o['base']: w, d = o['base']; solidos.append([X - w // 2, Y - d, X + w // 2, Y])
def mobilia():
    s = 'celas'
    for k in range(3):
        x = 2 + k * 124; mv(s, ['beliche', 'beliche2', 'beliche3'][k], x + 42, 24); mv(s, 'vaso-san', x + 104, 18)
        mv(s, 'grade', x + 29, 66); mv(s, 'grade-c', x + 73, 66); mv(s, 'grade-c', x + 103, 66)
    solidos.extend([[14 + 118, 92, 14 + 128, 160], [14 + 242, 92, 14 + 252, 160], [14 + 366, 92, 14 + 378, 160]])
    mv(s, 'mesa-xadrez', 86, 128); mv(s, 'banqueta', 58, 126); mv(s, 'banqueta', 114, 126); mv(s, 'carrinho', 200, 106); mv(s, 'banco-verde', 318, 158); mv(s, 'lixeira', 20, 104); mv(s, 'balde', 24, 158); mv(s, 'goteira', 160, 144, False); mv(s, 'camera', 398, -46, False)
    s = 'biblioteca'; mv(s, 'estante', 36, 14); mv(s, 'estante2', 96, 14); mv(s, 'estante', 270, 14); mv(s, 'estante-baixa', 176, 12); mv(s, 'arquivo', 218, 13)
    mv(s, 'balcao-livros', 52, 62); mv(s, 'carro-livros', 126, 58); mv(s, 'mesa-leitura', 98, 126); mv(s, 'cadeira-d', 48, 128, prof=-3); mv(s, 'cadeira-c', 104, 146); mv(s, 'caixote', 20, 160)
    mv(s, 'mesa-edgar', 226, 118); mv(s, 'cadeira-e', 275, 120, prof=-3); mv(s, 'cadeira-f', 212, 92); mv(s, 'costela', 304, 160); mv(s, 'camera', 128, -46, False)
    s = 'administracao'; mv(s, 'arquivo', 22, 12); mv(s, 'arquivo2', 268, 12); mv(s, 'arquivo', 190, 12); mv(s, 'cafe', 150, 12); mv(s, 'mesa-adm', 82, 74); mv(s, 'cadeira-ad2', 82, 48); mv(s, 'mesa-adm', 214, 74, fase=2); mv(s, 'cadeira-ad2', 214, 48); mv(s, 'sofa', 236, 112); mv(s, 'palmeira', 284, 154); mv(s, 'lixeira', 146, 76); mv(s, 'estante-baixa', 124, 160); mv(s, 'camera', 284, -46, False)
    s = 'refeitorio'; mv(s, 'balcao', 78, 36); mv(s, 'bandejas', 154, 34); mv(s, 'geladeira', 224, 12); mv(s, 'bebedouro', 300, 12); mv(s, 'lixeira2', 328, 16); mv(s, 'lixeira', 318, 184); [mv(s, 'vapor', x, 12, False, 30, i * 3) for i, x in enumerate((44, 96))]
    for x, y, m in ((86, 104, 'mesa-ref'), (238, 82, 'mesa-ref2'), (238, 162, 'mesa-ref')): mv(s, 'banco-ref', x, y - 26); mv(s, m, x, y); mv(s, 'banco-ref', x, y + 18)
    mv(s, 'balde', 22, 180); mv(s, 'goteira', 146, 170, False); mv(s, 'relogio', 312, -38, False); mv(s, 'camera', 226 - 4, -46, False) if 0 else None; mv(s, 'ventilador', 20, 70)
    s = 'galeria'; mv(s, 'posto', 407, 148); mv(s, 'telefones', 134, 12); mv(s, 'banco', 118, 62); mv(s, 'banco-verde', 140, 182); mv(s, 'banco', 396, 178); mv(s, 'lixeira', 184, 13); mv(s, 'camera', 284, -44, False); mv(s, 'camera', 20 + 60, -44, False, fase=3); mv(s, 'arquivo2', 296, 13); mv(s, 'goteira', 372, 74, False, fase=2); mv(s, 'balde', 344, 20); mv(s, 'mato', 6, 186, False); mv(s, 'mato', 470, 188, False)
    mv(s, 'detector', 322, 184, False); solidos.extend([[690 - 27, 519, 690 - 20, 525], [690 + 20, 519, 690 + 27, 525]])
    s = 'terraco'; mv(s, 'arvore', 68, 62); mv(s, 'horta', 96, 164); mv(s, 'horta', 250, 66, fase=1); mv(s, 'banco-verde', 230, 136); mv(s, 'banco-verde', 34, 164); mv(s, 'poste', 122, 76); mv(s, 'poste', 190, 172); mv(s, 'poste', 344, 222); mv(s, 'varal', 92, 278); mv(s, 'banco-verde', 281, 264); mv(s, 'mesa-xadrez', 98, 206); mv(s, 'banqueta', 70, 204); mv(s, 'banqueta', 126, 204); [mv(s, 'mato', x, y, False) for x, y in ((24, 24), (338, 146), (22, 226), (190, 262), (10, 290), (330, 40), (204, 214), (300, 160), (150, 292))]; mv(s, 'arbusto', 334, 128); mv(s, 'camera', 240, -40, False); mv(s, 'refletor', 336, 22); mv(s, 'refletor', 20 + 4, 26, fase=2)
    s = 'patio'
    mv(s, 'arbusto', 17, 24, False)
    mv(s, 'arbusto', 246, 24, False)
    mv(s, 'poste', 32, 111)
    mv(s, 'poste', 250, 82)
    mv(s, 'mesa-xadrez', 92, 132)
    mv(s, 'banqueta', 64, 130)
    mv(s, 'banqueta', 120, 130)
    mv(s, 'bola', 174, 79, False)
    s = 'academia'; mv(s, 'bicicleta', 32, 40); mv(s, 'bicicleta', 84, 40, fase=3); mv(s, 'halteres', 230, 18); mv(s, 'saco', 286, 74); mv(s, 'supino', 48, 112); mv(s, 'armarios', 160, 14); mv(s, 'ventilador', 342, 74); mv(s, 'bola', 100, 138, False); mv(s, 'banco-verde', 312, 140); mv(s, 'lixeira2', 18, 72); mv(s, 'goteira', 260, 142, False, fase=4)
    s = 'entrada'; [mv(s, 'mureta', 52 + i * 104, 129, False, 6) for i in range(3)]; mv(s, 'mureta', 312, 129, False, 6); mv(s, 'caixote', 24, 30); mv(s, 'caixote2', 62, 28); mv(s, 'tambor', 98, 26); mv(s, 'corda', 126, 32); mv(s, 'refletor', 28, 106); mv(s, 'refletor', 338, 106, fase=2); mv(s, 'boia', 312, -14, False); mv(s, 'banco', 318, 34); mv(s, 'tambor', 276, 24); mv(s, 'camera', 160, -44, False)


def luzes():
    sala = lambda n: SALAS[n][1]; cx = lambda n: (sala(n)[0] - 14, sala(n)[1] - FH, sala(n)[2] + 14, sala(n)[3])
    F = '#dfeaee'
    b = sala('celas'); [lampada(b[0] + x, b[1] + 112, 92, F, .8, .5, cx('celas')) for x in (92, 300)]; lampada(402, 200, 50, '#ff8a70', .3, .8, cx('celas'))
    b = sala('biblioteca'); lampada(b[0] + 98, b[1] + 104, 80, '#ffd694', .7, .62, cx('biblioteca')); lampada(b[0] + 226, b[1] + 94, 104, '#ffc874', 1.35, .62, cx('biblioteca'))
    b = sala('administracao'); [lampada(b[0] + x, b[1] + 60, 100, F, .7, .6, cx('administracao')) for x in (82, 214)]
    b = sala('refeitorio'); [lampada(b[0] + x, b[1] + y, 104, F, .72, .55, cx('refeitorio')) for x, y in ((86, 100), (238, 116))]; lampada(b[0] + 78, b[1] + 24, 70, '#ffc890', .5, .6, cx('refeitorio'))
    b = sala('galeria'); lampada(608, 462, 130, F, .75, .55, cx('galeria')); [lampada(x, 440, 96, F, .55, .55, cx('galeria')) for x in (430, 790)]; lampada(690, 520, 50, '#a8ffd0', .3, .6, cx('galeria'))
    b = sala('terraco'); [lampada(b[0] + x, b[1] + y, 112, F, 1.25, .6, cx('terraco')) for x, y in ((122, 74), (190, 170), (344, 220))]
    b = sala('academia'); [lampada(b[0] + x, b[1] + 84, 100, F, .8, .55, cx('academia')) for x in (84, 270)]
    b = sala('entrada'); lampada(b[0] + 28, b[1] + 92, 104, '#fff1d0', 1.1, .6, cx('entrada')); lampada(b[0] + 338, b[1] + 92, 104, '#fff1d0', 1.1, .6, cx('entrada'))
    b = sala('patio')
    for x, y in ((32, 108), (250, 82)):
        lampada(b[0] + x, b[1] + y, 72, '#f5e4ad', .94, .6, (b[0], b[1], b[2], b[3]))
    for p in PORTAS:
        if not p[3].startswith('vaivem'): lampada(p[2], SALAS[p[1]][1][1] + 6, 46, '#ffe0a0', .3, .5)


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
    w = 20 if est in ('madeira', 'verde') else 40 if est in ('aco', 'estanque') else 45; R = {'madeira': VER, 'verde': TEA, 'aco': AZU, 'estanque': FES, 'vaivem': FER, 'vaivem2': FER}[est]; f = Tela(w, 50); f.r(0, 0, w, 50, R[2]); f.r(0, 0, w, 1, R[4]); f.r(0, 0, 1, 50, R[3]); f.r(w - 1, 0, 1, 50, R[0]); f.r(0, 45, w, 5, FER[2]); f.r(0, 45, w, 1, FER[4])
    if est == 'estanque': [f.r(2, y, 36, 1, R[3]) for y in (6, 40)]; f.d.ellipse((11, 15, 28, 32), None, AMA[3], 2); f.l([(12, 23), (27, 23)], AMA[3], 2); f.l([(19, 16), (19, 31)], AMA[3], 2); [f.p(x, y, R[4]) for x in (3, 36) for y in (4, 14, 24, 34, 42)]
    elif est == 'aco': f.r(10, 7, 20, 14, FES[1]); f.r(11, 8, 18, 12, AZU[4]); f.l([(14, 18), (21, 9)], PAP[4]); f.r(3, 26, 34, 1, R[1]); f.r(31, 27, 5, 2, AMA[3]); f.r(31, 30, 2, 3, AMA[2])
    elif est == 'madeira': f.r(3, 6, 14, 14, FES[0]); f.r(4, 7, 12, 12, '#c9b684'); [f.r(x, 7, 1, 12, FES[2]) for x in (6, 9, 12)]; f.r(2, 27, 16, 1, R[1]); f.r(15, 24, 3, 6, FER[4])
    elif est == 'verde': f.r(4, 7, w - 8, 14, FES[1]); f.r(5, 8, w - 10, 12, AZU[4]); f.l([(7, 18), (12, 9)], PAP[4]); f.r(2, 25, w - 4, 6, FER[3]); f.r(2, 25, w - 4, 1, FER[4])
    else: f.r(8, 6, w - 16, 15, FES[1]); f.r(9, 7, w - 18, 13, AZU[4]); f.r(w // 2, 7, 1, 13, FES[2]); f.l([(12, 18), (18, 8)], PAP[4]); f.r(4, 26, w - 8, 5, FER[3]); f.r(4, 26, w - 8, 1, FER[4]); f.r(4, 30, w - 8, 1, FER[1]); f.r(1, 34, w - 2, 1, R[1])
    if est != 'estanque': [f.r(x, 8, 1, 12, FES[2]) for x in range(8, w - 5, 4)] if est not in ('madeira', 'aco') else [f.r(x, 8, 1, 12, FES[2]) for x in range(14, 28, 4)] if est == 'aco' else None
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
    q = []; R = {'grade': FER, 'madeira': VER, 'aco': AZU, 'verde': TEA, 'estanque': FES, 'vaivem': LAR, 'vaivem2': VER}[est]; tex = textura(est)
    for k in range(7):
        a = (k / 6) ** .85 * math.pi / 2 * .96
        if est == 'grade': f = Tela(52, 86); d = round(k / 6 * 33); g = tex.im.crop((d, 0, 40, 50)); f.im.alpha_composite(g, (6, 8)); q.append((f, 26, 58)); continue
        f = Tela(76, 112); esp = f.im.copy()
        if est in ('madeira', 'verde'): m = Tela(tex.w, 50); m.im.paste(tex.im.transpose(0), (0, 0)); folha(f, tex, 18, 60, a, 1, False, R); folha(f, m, 57, 60, a, -1, False, R)
        elif est in ('aco', 'estanque'): folha(f, tex, 18, 60, a, 1, False, R)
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
    chaves = {}
    for nome, x, y, prof, fase, ch in moveis:
        o = O[nome]; L = tuple(np.round(luz[int(min(H - 1, max(0, y - 4))), int(min(W - 1, max(0, x)))] * 5).astype(int)); k = (nome, L)
        if k not in chaves: chaves[k] = len(pecas); pecas.append([recorta(q, x, y, *o['pe'], nome not in ('vapor',)) for q in o['q']])
        lista.append([chaves[k], x, y, prof, o['fps'], fase, nome])
    for p in portas:
        L = porta(p['e']); p['q'] = len(pecas); pecas.append([recorta(im, p['x'], p['y'] + 10, ax, ay) for im, ax, ay in L])
        if not p['lado']:   # verga com a placa do setor, vista da sala de baixo
            nome = PLACAS[p['a']] if p['a'] != 'galeria' else PLACAS['galeria']; w = max(52, largura(nome) + 14); v = Tela(w + 2, 18); R = {'grade': LAR, 'madeira': VER, 'aco': AZU, 'verde': TEA, 'estanque': ROX}[p['e']]; v.placa(w // 2 + 1, 2, nome, R, w); im = v.contorna().im; p['v'] = len(pecas); pecas.append([recorta(im, p['x'], p['y'] + 10, w // 2 + 1, 66)])
            if p['a'] == 'galeria':   # quem está na galeria lê a placa presa na parede baixa
                nome = PLACAS[p['b']]; ya = SALAS['galeria'][1][3]; w = largura(nome) + 14; v = Tela(w + 2, 18); v.placa(w // 2 + 1, 2, nome, R); im = v.contorna().im; i = len(pecas); pecas.append([recorta(im, p['x'], ya - 10, w // 2 + 1, 16)]); lista.append([i, p['x'] + 26 + w // 2, ya + 15, 0, 0, 0, 'placa'])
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
    return fundo, atlas, dict(w=W, h=H, s=s, salas={n: dict(nome=v[0], r=list(v[1])) for n, v in SALAS.items()}, portas=portas, moveis=lista, pecas=saida, mar=imar)


if __name__ == '__main__':
    fundo, atlas, d = gera(); fundo = fundo.quantize(255, dither=Image.Dither.NONE) if 0 else fundo
    fundo.save(EP / 'img/predio16.png', optimize=True); atlas.save(EP / 'img/moveis16.png', optimize=True)
    j = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
    linhas = ['// Gerado por atelie/predio16.py. Não edite à mão.', 'const PREDIO16 = {', f"  w: {W}, h: {H}, mar: {d['mar']},", '  salas: ' + j(d['salas']) + ',', '  // a, b: salas ligadas. s: colisão com a porta fechada. z: vão. q: desenhos da folha. v: verga com placa', '  portas: [' + ',\n    '.join(j(p) for p in d['portas']) + '],', '  // [peça, x, y, profundidade, quadros por segundo, fase, nome]', '  moveis: [' + ',\n    '.join(j(m) for m in d['moveis']) + '],', '  // cada peça: um [x, y, w, h, dx, dy] por quadro', '  pecas: [' + ',\n    '.join(j(p) for p in d['pecas']) + '],', '  s: ' + j(d['s']) + ',', '};', 'MP.predio16 = PREDIO16;', '']
    (EP / 'mapas-interior.js').write_text('\n'.join(linhas), encoding='utf-8'); print('prédio', fundo.size, 'móveis', atlas.size, len(d['moveis']), 'colisões', len(d['s']))
