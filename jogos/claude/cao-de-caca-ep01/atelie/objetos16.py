"""Todos os objetos do interior da prisão, desenhados um a um. Os que se mexem têm um desenho para cada quadro."""
import math
from random import Random
from pincel16 import *

O = {}   # nome: dict(q=[quadros], pe=(x, y do apoio), base=(largura, fundo da colisão) ou None, fps, sombra)
def poe(nome, quadros, pe, base=None, fps=0, sombra=None, contorno=True):
    if not isinstance(quadros, list): quadros = [quadros]
    O[nome] = dict(q=[(t.contorna() if contorno else t).im for t in quadros], pe=pe, base=base, fps=fps, sombra=sombra or (base and (base[0], base[1])))
def rg(s): return Random(sum(map(ord, s)) * 7)

def livros(t, x, y, w, h, rng, vao=.08):
    X = x
    while X < x + w - 2:
        if rng.random() < vao: X += rng.randint(2, 5); continue
        R, L, a = rng.choice(LIVROS), rng.randint(2, 4), h - rng.randint(0, 4); L = min(L, x + w - X); t.r(X, y + h - a, L, a, R[2]); t.r(X, y + h - a, 1, a, R[3]); t.r(X + L - 1, y + h - a, 1, a, R[1])
        if a > 7 and L > 2: t.r(X, y + h - a + 2, L, 1, R[4])
        X += L

def estante(nome, w, h, prat, cheio=.06):
    rng = rg(nome); t = Tela(w + 2, h + 2); t.caixa(1, 1, w, 6, h - 6, MDE, rng); v = (h - 12) // prat
    for i in range(prat): y = 9 + i * v; t.r(4, y, w - 6, v - 3, MDE[0]); livros(t, 5, y + 1, w - 8, v - 4, rng, cheio); t.r(3, y + v - 3, w - 4, 2, MDE[3]); t.r(3, y + v - 1, w - 4, 1, MDE[1])
    poe(nome, t, (w // 2 + 1, h), (w, 13))
estante('estante', 66, 62, 4); estante('estante2', 50, 62, 4, .12); estante('estante-baixa', 58, 34, 2, .1)

def mesa(nome, w, t0, h, R, enfeita=None, base=None):
    rng = rg(nome); t = Tela(w + 2, t0 + h + 14); o = 12; y = o + t0
    for x in (4, w - 7): t.r(x, y, 4, h, R[1]); t.r(x, y, 1, h, R[2]); t.r(x, y + 3, 4, 2, R[0])
    t.r(8, y, w - 15, h - 5, R[0] + 'aa'); t.topo(1, o, w, t0, R, rng); t.r(1, y, w, 4, R[2]); t.r(1, y + 3, w, 1, R[1])
    if enfeita: enfeita(t, o, rng)
    poe(nome, t, (w // 2 + 1, o + t0 + h), base or (w - 2, t0 - 2))
def prato(t, x, y, k): t.r(x, y, 15, 8, FER[3]); t.r(x, y, 15, 1, FER[4]); t.r(x, y + 7, 15, 1, FER[1]); t.r(x + 1, y + 2, 6, 4, [AMA, TRR, CRE][k % 3][3]); t.r(x + 2, y + 3, 3, 1, [AMA, TRR, CRE][k % 3][4]); t.r(x + 8, y + 2, 5, 2, [FOL, LAR, FOL][k % 3][3]); t.r(x + 9, y + 5, 3, 2, VRM[3])
def copo(t, x, y, R=AZU): t.r(x, y, 4, 5, R[3]); t.r(x, y, 4, 1, R[4]); t.r(x + 3, y + 1, 1, 4, R[2])
mesa('mesa-ref', 92, 24, 16, MAD, lambda t, o, r: (prato(t, 9, o + 13, 0), prato(t, 37, o + 13, 1), prato(t, 66, o + 3, 2), copo(t, 28, o + 9), copo(t, 56, o + 12, VRM), t.r(44, o + 3, 6, 6, CRE[3]), t.r(45, o + 2, 4, 2, VRM[3])))
mesa('mesa-ref2', 92, 24, 16, MAD, lambda t, o, r: (prato(t, 14, o + 4, 1), prato(t, 60, o + 13, 0), copo(t, 34, o + 8, AMA), copo(t, 80, o + 9), t.r(42, o + 4, 6, 6, CRE[3]), t.r(43, o + 3, 4, 2, VRM[3])))
def abajur(t, x, y):
    t.r(x + 3, y + 4, 2, 9, AMA[2]); t.r(x, y + 12, 8, 2, AMA[1]); t.r(x - 2, y, 12, 5, VER[3]); t.r(x - 1, y - 1, 10, 1, VER[4]); t.r(x - 2, y + 4, 12, 1, AMA[4]); t.r(x + 6, y + 1, 4, 3, VER[2])
def aberto(t, x, y): t.r(x, y, 15, 8, PAP[3]); t.r(x + 7, y, 1, 8, PAP[1]); [t.r(x + a, y + b, 4, 1, PAP[1]) for a in (2, 9) for b in (2, 4, 6)]; t.r(x, y + 8, 15, 1, MDE[1])
def pilha(t, x, y, n, rng):
    for i in range(n): R = rng.choice(LIVROS); d = rng.randint(-1, 1); t.r(x + d, y - i * 3, 12, 3, R[2]); t.r(x + d, y - i * 3, 12, 1, R[3]); t.r(x + d + 9, y - i * 3 + 1, 3, 1, PAP[2])
mesa('mesa-leitura', 74, 24, 16, MDE, lambda t, o, r: (abajur(t, 33, o - 6), aberto(t, 8, o + 9), pilha(t, 55, o + 8, 3, r), t.r(50, o + 15, 9, 6, PAP[2]), t.r(61, o + 16, 7, 1, AMA[3])))
mesa('mesa-edgar', 70, 24, 16, MDE, lambda t, o, r: (abajur(t, 31, o - 6), pilha(t, 8, o + 9, 4, r), t.r(45, o + 11, 13, 9, FOL[2]), t.r(45, o + 11, 13, 1, FOL[3]), t.r(47, o + 13, 5, 1, PAP[3]), t.r(57, o + 11, 1, 9, FOL[1]), t.r(26, o + 15, 9, 6, PAP[2]), t.r(28, o + 17, 5, 1, PAP[0])))
def xadrez(t, o, r):
    t.r(9, o + 3, 16, 13, MDE[1])
    for i in range(8):
        for j in range(6): t.r(9 + i * 2, o + 3 + j * 2, 2, 2, CRE[3] if (i + j) % 2 else MDE[2])
    for x, y, R in ((11, 4, PAP), (15, 6, PAP), (19, 5, PAP), (13, 11, FES), (17, 9, FES), (21, 12, FES)): t.r(x, o + y - 2, 2, 4, R[3]); t.p(x, o + y - 2, R[4])
mesa('mesa-xadrez', 34, 20, 14, PED, xadrez, (30, 14))
def tela_pc(t, x, y, q):
    t.r(x, y, 24, 17, FES[1]); t.r(x + 1, y + 1, 22, 14, FES[2]); t.r(x + 2, y + 2, 20, 11, TEA[1]); t.r(x + 2, y + 2, 20, 1, TEA[2])
    for i in range(4): t.r(x + 4, y + 4 + i * 2, [13, 8, 15, 6][(i + q) % 4], 1, TEA[4] if i == q % 4 else TEA[3])
    t.r(x + 9, y + 17, 6, 3, FES[2]); t.r(x + 5, y + 19, 14, 2, FES[3]); t.r(x + 20, y + 14, 1, 1, VRM[3] if q % 2 else VER[4])
def mesa_adm(q):
    rng = rg('adm'); t = Tela(80, 60); t.caixa(1, 18, 76, 22, 17, MAD, rng); [(t.painel(5, 43 + i * 7, 20, 6, MAD), t.r(12, 45 + i * 7, 6, 1, AMA[3])) for i in range(2)]; t.painel(29, 43, 44, 13, MAD, 1); tela_pc(t, 9, 6, q); t.r(9, 30, 22, 5, FES[3]); [t.r(11 + i * 3, 31 + j * 2, 2, 1, FER[4]) for i in range(6) for j in range(2)]
    t.r(38, 22, 14, 9, PAP[3]); [t.r(40, 24 + i * 2, 9, 1, PAP[1]) for i in range(3)]; t.r(42, 28, 14, 9, PAP[2]); t.r(61, 20, 10, 7, FES[2]); t.r(60, 19, 12, 3, FES[3]); t.r(63, 23, 6, 3, FER[4]); copo(t, 62, 31, VRM); return t
poe('mesa-adm', [mesa_adm(q) for q in range(4)], (39, 57), (76, 20), 2.2)

def cadeira_lado(R, C):   # olhando para a direita
    t = Tela(24, 36); t.r(3, 2, 4, 20, R[2]); t.r(3, 2, 1, 20, R[3]); t.r(6, 4, 1, 14, R[1]); t.r(4, 18, 17, 5, C[3]); t.r(4, 18, 17, 1, C[4]); t.r(4, 22, 17, 2, C[1]); t.r(4, 24, 3, 10, R[1]); t.r(17, 24, 3, 10, R[1]); t.r(4, 24, 1, 10, R[2]); t.r(17, 24, 1, 10, R[2]); return t
def vira(t): o = Tela(t.w, t.h); o.im.paste(t.im.transpose(0), (0, 0)); return o
poe('cadeira-d', cadeira_lado(MDE, VRM), (12, 34), (16, 8)); poe('cadeira-e', vira(cadeira_lado(MDE, VRM)), (12, 34), (16, 8))
def cadeira_costas(R, C):
    t = Tela(24, 38); t.r(4, 24, 3, 12, R[1]); t.r(17, 24, 3, 12, R[1]); t.r(3, 14, 18, 10, C[2]); t.r(3, 14, 18, 1, C[3]); t.r(3, 3, 18, 17, R[2]); t.r(3, 3, 18, 2, R[4]); t.r(6, 7, 12, 9, C[2]); t.r(6, 7, 12, 1, C[3]); t.r(20, 3, 1, 17, R[1]); return t
def cadeira_frente(R, C):
    t = Tela(24, 38); t.r(3, 2, 18, 16, R[2]); t.r(3, 2, 18, 2, R[4]); t.r(6, 6, 12, 9, C[2]); t.r(6, 6, 12, 2, C[3]); t.r(3, 16, 18, 8, C[3]); t.r(3, 23, 18, 1, C[4]); t.r(3, 24, 18, 3, C[1]); t.r(4, 27, 3, 9, R[1]); t.r(17, 27, 3, 9, R[1]); return t
poe('cadeira-c', cadeira_costas(MDE, VRM), (12, 36), (16, 8)); poe('cadeira-f', cadeira_frente(MDE, VRM), (12, 36), (16, 8)); poe('cadeira-adm', cadeira_costas(FES, AZU), (12, 36), (16, 8)); poe('cadeira-ad2', cadeira_frente(FES, AZU), (12, 36), (16, 8))
def banqueta(): t = Tela(20, 24); t.el(1, 1, 18, 10, MAD[3]); t.d.arc((1, 1, 18, 10), 20, 160, MAD[4]); t.r(2, 7, 16, 3, MAD[2]); t.el(1, 0, 18, 9, MAD[3]); t.r(4, 10, 3, 12, FES[2]); t.r(13, 10, 3, 12, FES[2]); t.r(6, 16, 8, 1, FES[3]); return t
poe('banqueta', banqueta(), (10, 22), (14, 7))
def banco(w, R, enc=False):
    rng = rg('banco%d' % w); t = Tela(w + 2, 34 if enc else 22); y = 13 if enc else 1
    if enc: [t.r(x, 6, 3, 14, FES[2]) for x in (6, w - 8)]; [(t.r(1, a, w, 5, R[2]), t.r(1, a, w, 1, R[4]), t.r(1, a + 4, w, 1, R[1])) for a in (1, 7)]
    t.topo(1, y, w, 9, R, rng); t.r(1, y + 4, w, 1, R[1]); t.r(1, y + 9, w, 3, R[1]); [(t.r(x, y + 12, 4, 7, FES[2]), t.r(x, y + 12, 1, 7, FES[3])) for x in (5, w - 8)]; return t
poe('banco-ref', banco(84, MAD), (43, 20), (80, 8)); poe('banco', banco(58, MAD, 1), (30, 32), (54, 10)); poe('banco-verde', banco(58, TEA, 1), (30, 32), (54, 10))
def poltrona(): t = Tela(38, 40); t.r(5, 2, 28, 20, VRM[2]); t.r(5, 2, 28, 3, VRM[3]); t.r(5, 2, 28, 1, VRM[4]); [t.p(x, y, VRM[0]) for x in (12, 19, 26) for y in (9, 14)]; t.r(7, 18, 24, 11, VRM[3]); t.r(7, 28, 24, 1, VRM[4]); t.r(7, 29, 24, 7, VRM[1]); [(t.r(x, 13, 7, 23, VRM[2]), t.r(x, 13, 7, 2, VRM[4]), t.r(x + 6, 15, 1, 21, VRM[1])) for x in (1, 30)]; t.r(3, 36, 4, 2, MDE[1]); t.r(31, 36, 4, 2, MDE[1]); return t
poe('poltrona', poltrona(), (19, 38), (34, 14))
def sofa(): t = Tela(68, 38); t.r(4, 2, 60, 18, AZU[2]); t.r(4, 2, 60, 2, AZU[4]); t.r(33, 4, 1, 15, AZU[1]); [(t.r(x, 17, 26, 9, AZU[3]), t.r(x, 25, 26, 1, AZU[4])) for x in (7, 35)]; t.r(6, 26, 56, 8, AZU[1]); [(t.r(x, 11, 7, 23, AZU[2]), t.r(x, 11, 7, 2, AZU[4]), t.r(x + 6, 13, 1, 21, AZU[1])) for x in (1, 60)]; t.r(12, 14, 11, 9, AMA[3]); t.r(12, 14, 11, 1, AMA[4]); t.r(4, 34, 4, 2, MDE[1]); t.r(60, 34, 4, 2, MDE[1]); return t
poe('sofa', sofa(), (34, 36), (64, 14))

# plantas: três quadros de balanço, cada um com as folhas redesenhadas
def vaso(t, x, y, R=TRR, w=16): t.pol([(x - w // 2, y - 13), (x + w // 2, y - 13), (x + w // 2 - 3, y), (x - w // 2 + 3, y)], R[2]); t.pol([(x + 2, y - 13), (x + w // 2, y - 13), (x + w // 2 - 3, y), (x + 2, y)], R[1]); t.r(x - w // 2 - 1, y - 16, w + 3, 4, R[3]); t.r(x - w // 2 - 1, y - 16, w + 3, 1, R[4]); t.r(x - w // 2 + 1, y - 15, w - 1, 1, MDE[0])
def palma(q):
    t = Tela(52, 66); vaso(t, 26, 64); s = [0, 1, 2, 1][q]
    for a, c, R in ((-2.75, 21, FO2), (-.4, 21, FO2), (-2.2, 25, FOL), (-.95, 25, FOL), (-1.57, 29, FO2), (-3.1, 15, FOL), (-.05, 15, FOL)):
        X, Y = 26, 49; L = int(c * 1.45)
        for i in range(L):
            k = i / L; x = X + math.cos(a) * c * k + s * k * 1.4; y = Y + math.sin(a) * c * k * 1.25 + k * k * 15; l = int(6 * math.sin(math.pi * min(1, k * .85 + .1)))
            t.r(int(x), int(y), 1, 1, R[1]); [(t.p(int(x) + j, int(y) + j // 2 + 1, R[3] if j > 2 else R[2]), t.p(int(x) - j, int(y) + j // 2 + 1, R[4] if k > .5 and j < 3 else R[3])) for j in range(1, l) if (i + j) % 3]
    return t
poe('palmeira', [palma(q) for q in range(4)], (26, 64), (16, 8), 1.6)
def costela(q):
    t = Tela(44, 50); vaso(t, 22, 48, CRE, 18); s = [0, 1, 1, 0][q]
    for i, (dx, dy, r) in enumerate(((-13, -27, 7), (12, -26, 7), (-6, -36, 8), (7, -38, 7), (0, -27, 7), (-15, -19, 5), (15, -18, 5))):
        R = FO2 if i % 2 else FOL; X, Y = 22 + dx + (s if dy < -30 else 0), 48 + dy; t.l([(22, 33), (X, Y + 2)], R[1]); t.el(X - r, Y - r + 2, r * 2, r * 2 - 4, R[2]); t.el(X - r, Y - r + 2, r * 2 - 2, r * 2 - 6, R[3]); t.l([(X - r + 2, Y), (X + r - 3, Y - 1)], R[4]); [t.l([(X + e, Y + 1), (X + e + 1, Y + r - 3)], R[1]) for e in (-3, 1, 4)]
    return t
poe('costela', [costela(q) for q in range(4)], (22, 48), (16, 8), 1.3)
def samambaia(q): t = Tela(40, 34); vaso(t, 20, 32, AZU, 16); folhagem(t, 20, 13, 17, 11, FO2, Random(5), 150, [0, .8, 1.4, .8][q]); return t
poe('samambaia', [samambaia(q) for q in range(4)], (20, 32), (15, 7), 1.5)
def arvore(q):
    t = Tela(116, 122); r = Random(31); s = [0, 1, 2, 1][q]
    t.pol([(52, 118), (55, 70), (62, 70), (66, 118)], MDE[2]); t.pol([(60, 118), (60, 70), (62, 70), (66, 118)], MDE[1]); t.l([(56, 74), (40, 52)], MDE[2], 4); t.l([(60, 74), (78, 50)], MDE[1], 4); [t.l([(54 + i % 3 * 3, 80 + i * 6), (54 + i % 3 * 3, 85 + i * 6)], MDE[3 if i % 2 else 0]) for i in range(6)]; t.pol([(46, 118), (53, 108), (65, 108), (72, 118)], MDE[2])
    for x, y, a, b, R in ((30, 58, 24, 17, FO2), (86, 56, 25, 18, FO2), (58, 62, 30, 16, FO2), (40, 40, 27, 20, FOL), (76, 38, 27, 20, FOL), (58, 24, 28, 20, FOL)): folhagem(t, x, y, a, b, R, r, None, s * (1.2 if y < 45 else .7))
    return t
poe('arvore', [arvore(q) for q in range(4)], (59, 118), (22, 12), 1.4, (74, 26))
def canteiro(q, cores, seed):
    rng = Random(seed); t = Tela(80, 40); t.caixa(1, 14, 78, 13, 11, PED, rng); t.r(4, 16, 72, 9, MDE[0]); [t.r(14 * i + 6, 28, 1, 9, PED[1]) for i in range(1, 5)]
    for i in range(30): x, y = 5 + i * 2 + rng.randint(-1, 2) + i // 3, rng.randint(15, 23); R = FOL if i % 2 else FO2; t.l([(x, y), (x + rng.randint(-2, 2), y - rng.randint(4, 8))], R[2 + i % 2]); t.r(x - 1, y - 2, 4, 2, R[2])
    for i in range(12): x, y = 8 + i * 6 + rng.randint(-1, 1) + (q if i % 2 else 0) % 2, rng.randint(5, 16); C = cores[i % len(cores)]; t.l([(x + 1, y), (x + 1, y + 6)], FOL[2]); t.r(x, y, 4, 3, C[3]); t.r(x + 1, y - 1, 2, 5, C[3]); t.r(x + 1, y, 2, 2, AMA[4]); t.p(x + 3, y + 2, C[2])
    return t
poe('canteiro', [canteiro(q, [VRM, AMA, PAP], 3) for q in range(2)], (40, 38), (78, 20), 1.1); poe('canteiro2', [canteiro(q, [ROX, LAR, AZU], 9) for q in range(2)], (40, 38), (78, 20), .9)
def arbusto(q): t = Tela(42, 30); folhagem(t, 20, 16, 18, 12, FOL, Random(12), 170, [0, .7, 1.2, .7][q]); return t
poe('arbusto', [arbusto(q) for q in range(4)], (20, 28), (32, 12), 1.5)
def ilha(q):   # canteiro grande da galeria, com banco em volta
    rng = Random(77); t = Tela(150, 128); s = [0, 1, 2, 1][q]; y = 84
    t.el(3, y, 144, 42, MDE[1]); t.el(3, y - 6, 144, 42, MAD[2]); t.el(3, y - 9, 144, 42, MAD[3]); [t.l([(75 + math.cos(a) * 52, y + 12 + math.sin(a) * 14), (75 + math.cos(a) * 71, y + 12 + math.sin(a) * 20)], MAD[1]) for a in [i * math.pi / 11 for i in range(22)]]; t.d.arc((3, y - 9, 146, y + 32), 10, 170, MAD[4])
    t.el(20, y - 8, 110, 33, PED[1]); t.el(20, y - 17, 110, 33, PED[3]); t.el(23, y - 16, 104, 29, MDE[0])
    folhagem(t, 45, y - 6, 20, 11, FO2, rng); folhagem(t, 106, y - 6, 20, 11, FO2, rng); folhagem(t, 76, y + 2, 24, 9, FOL, rng)
    t.pol([(70, y), (72, 44), (79, 44), (83, y)], MDE[2]); t.r(79, 46, 2, 36, MDE[1]); t.l([(73, 56), (55, 38)], MDE[2], 3); t.l([(78, 54), (97, 36)], MDE[1], 3)
    for x, yy, a, b, R in ((46, 40, 25, 15, FO2), (105, 39, 25, 15, FO2), (76, 44, 27, 13, FO2), (59, 27, 25, 16, FOL), (93, 26, 25, 16, FOL), (76, 16, 24, 14, FOL)): folhagem(t, x, yy, a, b, R, rng, None, s * .9)
    for i in range(9): x, yy = 30 + i * 11, y - 2 + abs(i - 4) * -1 + rng.randint(0, 5); C = [VRM, AMA, PAP, ROX][i % 4]; t.r(x, yy, 4, 3, C[3]); t.r(x + 1, yy - 1, 2, 5, C[3]); t.p(x + 1, yy + 1, AMA[4])
    return t
poe('ilha', [ilha(q) for q in range(4)], (75, 125), (138, 32), 1.3, (140, 34))

# celas
def beliche(R):
    t = Tela(74, 62); rng = rg('bel'); [(t.r(x, 1, 4, 59, FER[2]), t.r(x, 1, 1, 59, FER[4]), t.r(x + 3, 1, 1, 59, FER[1])) for x in (1, 69)]
    for y, C in ((8, R), (37, AZU)): t.r(5, y, 64, 12, PAP[2]); t.r(5, y, 64, 1, PAP[4]); t.r(7, y + 1, 15, 8, PAP[3]); t.r(7, y + 8, 15, 1, PAP[1]); t.r(24, y - 1, 45, 11, C[2]); t.r(24, y - 1, 45, 2, C[3]); t.r(24, y - 1, 4, 11, C[4]); t.grao(30, y + 2, 38, 7, C[1], 6, rng); t.r(5, y + 11, 64, 4, FER[2]); t.r(5, y + 11, 64, 1, FER[4]); t.r(5, y + 15, 64, 6 if y < 20 else 4, FES[0] + 'b0')
    [t.r(60, y, 8, 1, FER[3]) for y in (25, 31)]; return t
poe('beliche', beliche(VRM), (37, 60), (72, 16)); poe('beliche2', beliche(VER), (37, 60), (72, 16)); poe('beliche3', beliche(LAR), (37, 60), (72, 16))
def vasosan(): t = Tela(22, 32); t.caixa(3, 1, 16, 4, 9, FER); t.el(2, 11, 18, 12, FER[3]); t.el(4, 13, 14, 8, FER[1]); t.el(5, 14, 12, 6, AZU[3]); t.r(4, 21, 14, 8, FER[2]); t.r(4, 28, 14, 2, FER[1]); return t
poe('vaso-san', vasosan(), (11, 30), (16, 10))
def grade_topo(w):
    t = Tela(w, 60); [(t.r(x, 5, 3, 53, FER[2]), t.r(x, 5, 1, 53, FER[4]), t.r(x + 2, 5, 1, 53, FER[0])) for x in range(2, w - 2, 7)]; [(t.r(0, y, w, 4, FER[2]), t.r(0, y, w, 1, FER[4]), t.r(0, y + 3, w, 1, FER[0])) for y in (2, 30, 55)]; return t
poe('grade', grade_topo(58), (29, 59), (58, 6), sombra=(58, 5)); poe('grade-c', grade_topo(30), (15, 59), (30, 6), sombra=(30, 5))
def carrinho(): t = Tela(46, 40); t.r(3, 10, 40, 22, FER[1]); t.r(4, 6, 38, 14, PAP[2]); [t.r(5 + i * 9, 3 + i % 2 * 2, 10, 10, [AZU, PAP, LAR, PAP][i][3]) for i in range(4)]; [t.r(5 + i * 9, 3 + i % 2 * 2, 10, 1, PAP[4]) for i in range(4)]; t.r(3, 14, 40, 17, CRE[2]); t.r(3, 14, 40, 2, CRE[4]); [t.r(3 + i * 8, 16, 1, 15, CRE[1]) for i in range(1, 5)]; t.r(3, 30, 40, 2, FER[3]); [(t.el(x, 32, 6, 6, FES[1]), t.p(x + 2, 34, FER[4])) for x in (5, 35)]; return t
poe('carrinho', carrinho(), (23, 38), (40, 12))

# refeitório
def balcao(w, seed):
    rng = Random(seed); t = Tela(w + 2, 52); t.caixa(1, 12, w, 17, 21, FER); [t.r(x, 31, 1, 18, FER[1]) for x in range(20, w, 26)]; t.r(1, 45, w, 1, FER[3])
    for i in range((w - 8) // 26): x = 7 + i * 26; R = [AMA, TRR, FOL, LAR, CRE][(i + seed) % 5]; t.r(x, 15, 20, 10, FES[1]); t.r(x + 1, 16, 18, 8, R[2]); [t.r(x + 2 + rng.randrange(14), 17 + rng.randrange(6), 3, 1, R[4]) for _ in range(9)]; t.l([(x + 14, 22), (x + 19, 11)], FER[4])
    [t.r(x, 2, 2, 12, FER[3]) for x in (3, w - 3)]; t.r(1, 1, w, 3, AZU[3]); t.r(1, 1, w, 1, AZU[4]); t.r(5, 4, w - 8, 8, AZU[3] + '46'); return t
poe('balcao', balcao(112, 1), (57, 50), (112, 18)); poe('balcao2', balcao(86, 3), (44, 50), (86, 18))
def vapor(q):
    t = Tela(26, 34)
    for k in range(4):
        v = ((q + k * 2) % 8) / 8; x, y = 12 + math.sin(v * 5 + k * 1.7) * 5, 30 - v * 28; a = int(120 * (1 - v) * min(1, v * 5)); s = 2 + int(v * 3); t.r(int(x), int(y), s, s, (235, 226, 205, a)); t.r(int(x) - 1, int(y) + 1, s + 2, max(1, s - 2), (235, 226, 205, a // 2))
    return t
poe('vapor', [vapor(q) for q in range(8)], (13, 33), None, 7, contorno=False)
def fogao(q):
    t = Tela(58, 56); t.caixa(1, 14, 56, 15, 25, FES); [(t.el(6 + i * 25, 16, 20, 10, FES[0]), t.el(9 + i * 25, 18, 14, 6, [LAR[3], LAR[2], AMA[3]][(q + i) % 3])) for i in range(2)]; t.r(8, 5, 17, 15, FER[3]); t.r(8, 5, 17, 2, FER[4]); t.r(8, 18, 17, 3, FER[1]); t.r(5, 9, 24, 2, FER[2]); t.r(35, 10, 15, 9, VRM[2]); t.r(35, 10, 15, 2, VRM[4]); t.r(8, 33, 41, 17, FES[1]); t.r(11, 36, 35, 9, [LAR[1], LAR[2], TRR[1]][q % 3]); t.r(9, 31, 39, 1, FER[4]); [t.r(10 + i * 9, 29, 3, 2, VRM[3]) for i in range(5)]; return t
poe('fogao', [fogao(q) for q in range(3)], (29, 54), (56, 16), 5)
def lixeira(R): t = Tela(20, 32); t.r(2, 6, 16, 23, R[2]); t.r(2, 6, 4, 23, R[3]); t.r(14, 6, 4, 23, R[1]); t.el(1, 1, 18, 9, R[3]); t.el(4, 3, 12, 5, FES[0]); t.r(2, 16, 16, 1, R[1]); t.r(3, 28, 14, 2, R[0]); return t
poe('lixeira', lixeira(VER), (10, 30), (15, 9)); poe('lixeira2', lixeira(LAR), (10, 30), (15, 9))
def bandejas(): t = Tela(34, 44); t.caixa(1, 12, 32, 12, 19, FER); [(t.r(4, 13 - i * 2, 25, 2, [TEA, LAR][i % 2][2]), t.r(4, 13 - i * 2, 25, 1, [TEA, LAR][i % 2][4])) for i in range(6)]; return t
poe('bandejas', bandejas(), (17, 42), (32, 13))
def geladeira(): t = Tela(38, 66); t.caixa(1, 1, 36, 7, 57, CRE); t.r(3, 29, 32, 2, CRE[1]); t.r(29, 14, 3, 11, FER[4]); t.r(29, 34, 3, 14, FER[4]); t.r(6, 13, 9, 7, PAP[4]); t.r(7, 15, 6, 1, AZU[3]); t.r(17, 17, 6, 6, AMA[3]); t.r(8, 23, 5, 4, VRM[3]); return t
poe('geladeira', geladeira(), (19, 64), (36, 13))

# biblioteca
def balcaolivro(): rng = rg('bl'); t = Tela(92, 48); t.caixa(1, 12, 90, 15, 19, MDE, rng); [t.painel(6 + i * 21, 30, 18, 13, MDE) for i in range(4)]; pilha(t, 9, 19, 4, rng); pilha(t, 24, 21, 2, rng); t.r(42, 16, 17, 8, PAP[3]); [t.r(44, 18 + i * 2, 11, 1, PAP[1]) for i in range(3)]; t.caixa(64, 9, 20, 5, 8, MAD); [t.r(67 + i * 4, 8, 3, 3, PAP[3]) for i in range(4)]; t.r(60, 21, 4, 3, AMA[3]); return t
poe('balcao-livros', balcaolivro(), (46, 46), (90, 16))
def carrolivro(): rng = rg('cl'); t = Tela(48, 46); [(t.r(x, 4, 3, 36, FER[2]), t.r(x, 4, 1, 36, FER[4])) for x in (2, 43)]; [(t.r(5, y, 38, 14, MDE[0] + 'c8'), livros(t, 5, y, 38, 13, rng, .12), t.r(3, y + 13, 42, 3, TEA[3]), t.r(3, y + 15, 42, 1, TEA[1])) for y in (6, 23)]; [t.el(x, 39, 6, 6, FES[1]) for x in (2, 40)]; return t
poe('carro-livros', carrolivro(), (24, 44), (42, 11))
def globo(q):
    t = Tela(28, 42); t.r(12, 26, 4, 8, MDE[2]); t.r(6, 34, 16, 3, MDE[3]); t.r(6, 37, 16, 3, MDE[1]); t.el(3, 4, 22, 22, AZU[2]); t.el(4, 5, 17, 17, AZU[3]); s = q * 4
    for x, y, w, h in ((2, 9, 6, 5), (6, 14, 4, 6), (13, 8, 7, 4), (17, 13, 4, 4), (24, 9, 6, 5)):
        X = (x + s) % 26 - 2
        for i in range(w):
            for j in range(h):
                a, b = X + i, y + j
                if (a - 11) ** 2 + (b - 11) ** 2 < 100: t.p(3 + a, 4 + b, FOL[3] if j < h - 1 else FOL[2])
    t.d.arc((1, 2, 26, 27), 200, 60, AMA[2]); return t
poe('globo', [globo(q) for q in range(6)], (14, 40), (14, 8), .7)
def relogiope(q):
    t = Tela(26, 74); rng = rg('rp'); t.caixa(3, 8, 20, 5, 59, MDE, rng); t.pol([(2, 9), (13, 1), (24, 9)], MDE[3]); t.el(5, 15, 16, 16, PAP[3]); t.d.arc((5, 15, 20, 30), 0, 360, AMA[2]); t.l([(13, 23), (13, 18)], FES[0]); t.l([(13, 23), (16, 24)], FES[0]); t.r(7, 36, 12, 24, MDE[0]); x = [-3, -1, 1, 3, 1, -1][q]; t.l([(13, 36), (13 + x, 52)], AMA[3]); t.el(10 + x, 51, 6, 6, AMA[3]); t.p(11 + x, 52, AMA[4]); return t
poe('relogio-pe', [relogiope(q) for q in range(6)], (13, 72), (20, 10), 5)

# academia
def saco(q):
    t = Tela(46, 84); s = [-4, -2, 0, 2, 4, 2, 0, -2][q]; t.r(5, 78, 36, 4, FES[2]); t.r(5, 78, 36, 1, FES[4]); t.r(6, 4, 4, 76, FES[2]); t.r(6, 4, 1, 76, FES[4]); t.r(6, 2, 24, 4, FES[3]); t.r(6, 2, 24, 1, FES[4]); X = 26; t.l([(X, 6), (X + s // 2, 22)], FER[4]); t.l([(X + 2, 6), (X + 2 + s // 2, 22)], FER[2])
    for y in range(22, 66): x = X - 7 + round(s * (y - 6) / 45); e = 1 if y in (22, 23, 64, 65) else 0; t.r(x + e, y, 16 - 2 * e, 1, VRM[2]); t.r(x + e, y, 4, 1, VRM[3]); t.r(x + 13 - e, y, 3, 1, VRM[1]); (y in (28, 29, 57, 58)) and t.r(x, y, 16, 1, FES[1]); (y % 7 == 0) and t.p(x + 5, y, VRM[4])
    return t
poe('saco', [saco(q) for q in range(8)], (22, 82), (36, 8), 6)
def supino(): t = Tela(60, 52); [(t.r(x, 6, 4, 42, FES[2]), t.r(x, 6, 1, 42, FES[4])) for x in (14, 42)]; t.r(1, 10, 58, 2, FER[4]); t.r(1, 12, 58, 1, FER[1]); [(t.r(x, 3, 4, 17, FES[1]), t.r(x, 3, 1, 17, FES[3])) for x in (3, 8, 48, 53)]; [t.r(x, 1, 3, 21, R[2]) for x, R in ((5, VRM), (52, VRM))]; t.r(21, 14, 18, 26, TEA[3]); t.r(21, 14, 18, 2, TEA[4]); t.r(37, 14, 2, 26, TEA[2]); t.r(21, 40, 18, 4, TEA[1]); t.r(23, 44, 3, 5, FES[2]); t.r(34, 44, 3, 5, FES[2]); return t
poe('supino', supino(), (30, 49), (34, 26))
def halteres():
    t = Tela(76, 44); t.r(2, 10, 72, 5, FES[3]); t.r(2, 10, 72, 1, FES[4]); t.r(2, 26, 72, 5, FES[3]); t.r(2, 26, 72, 1, FES[4]); [(t.r(x, 10, 4, 32, FES[2]), t.r(x, 10, 1, 32, FES[4])) for x in (2, 70)]
    for y, n, h in ((2, 5, 9), (19, 6, 8)):
        for i in range(n): x = 8 + i * (62 // n); R = [VRM, AZU, AMA, VER, LAR, ROX][i]; t.r(x, y, 3, h, R[2]); t.r(x, y, 1, h, R[4]); t.r(x + 3, y + h // 2 - 1, 4, 2, FER[4]); t.r(x + 7, y, 3, h, R[1]); t.r(x + 7, y, 1, h, R[3])
    return t
poe('halteres', halteres(), (38, 42), (70, 13))
def bicicleta(q):
    t = Tela(48, 46); a = q * math.pi / 4; t.r(3, 40, 42, 3, FES[3]); t.r(3, 42, 42, 1, FES[1]); t.el(26, 20, 20, 20, FES[2]); t.el(28, 22, 16, 16, FES[0]); [t.l([(36, 30), (36 + math.cos(a + k * 2.09) * 7, 30 + math.sin(a + k * 2.09) * 7)], FER[4]) for k in range(3)]; t.l([(12, 40), (18, 18)], TEA[3], 3); t.l([(18, 30), (36, 30)], TEA[2], 3); t.l([(34, 28), (38, 9)], TEA[3], 3); t.r(11, 13, 14, 4, MDE[2]); t.r(11, 13, 14, 1, MDE[4]); t.r(33, 6, 10, 3, FES[3]); t.r(35, 2, 6, 5, AZU[3]); b = -a; t.l([(21, 31), (21 + math.cos(b) * 5, 31 + math.sin(b) * 5)], FER[4], 2); return t
poe('bicicleta', [bicicleta(q) for q in range(8)], (24, 43), (40, 10), 0)
def armarios():
    t = Tela(68, 62); t.caixa(1, 1, 66, 6, 53, AZU)
    for i in range(4): R = AZU if i % 2 else TEA; x = 3 + i * 16; t.painel(x, 10, 15, 46, R); [t.r(x + 4, 15 + k * 3, 7, 1, R[1]) for k in range(3)]; t.r(x + 11, 32, 2, 5, AMA[3]); t.r(x + 4, 25, 6, 4, PAP[3])
    t.r(38, 50, 9, 7, PAP[3]); return t
poe('armarios', armarios(), (34, 60), (66, 12))
def bola(R, n): t = Tela(16, 16); t.el(1, 1, 14, 14, R[2]); t.el(2, 1, 10, 10, R[3]); t.r(4, 3, 3, 2, R[4]); t.d.arc((1, 1, 14, 14), 0, 360, R[1]); t.l([(8, 1), (8, 14)], R[1]) if n else 0; return t
poe('bola', bola(LAR, 1), (8, 14), None, sombra=(12, 5)); poe('bola-azul', bola(AZU, 0), (8, 14), None, sombra=(12, 5))
def bebedouro(q): t = Tela(20, 48); t.caixa(2, 17, 16, 5, 24, CRE); t.r(4, 1, 12, 17, AZU[3] + 'd8'); t.r(4, 1, 3, 17, AZU[4]); t.r(13, 1, 3, 17, AZU[2]); [t.p(8 + (i * 3) % 5, 15 - (q * 3 + i * 5) % 13, PAP[4]) for i in range(2)]; t.r(6, 26, 8, 6, FES[1]); t.r(7, 24, 2, 3, AZU[3]); t.r(11, 24, 2, 3, VRM[3]); return t
poe('bebedouro', [bebedouro(q) for q in range(5)], (10, 46), (16, 9), 3)

# administração e galeria
def arquivo(R): t = Tela(34, 56); t.caixa(1, 1, 32, 8, 45, R); [(t.painel(4, 11 + i * 14, 26, 13, R), t.r(11, 14 + i * 14, 11, 4, PAP[3]), t.r(13, 20 + i * 14, 7, 1, R[4])) for i in range(3)]; return t
poe('arquivo', arquivo(FER), (17, 54), (32, 12)); poe('arquivo2', arquivo(TEA), (17, 54), (32, 12))
def cafe(q): t = Tela(42, 54); t.caixa(1, 18, 40, 12, 22, MAD, rg('caf')); t.painel(4, 33, 16, 16, MAD); t.painel(22, 33, 16, 16, MAD); t.r(5, 6, 16, 18, FES[2]); t.r(5, 6, 16, 2, FES[4]); t.r(8, 13, 10, 9, FES[0]); t.r(9, 16, 7, 6, MDE[2]); t.r(17, 9, 2, 2, [VRM[3], VRM[4]][q % 2]); copo(t, 26, 20, PAP); copo(t, 32, 21, PAP); t.r(27, 17, 9, 2, LAR[3]); return t
poe('cafe', [cafe(q) for q in range(2)], (21, 52), (40, 13), 1.5)
def guarita(q):
    rng = rg('gu'); t = Tela(104, 62); t.caixa(1, 18, 102, 17, 24, VER, rng); [t.painel(5 + i * 24, 39, 22, 17, VER) for i in range(4)]; t.r(1, 34, 102, 2, AMA[2]); t.r(1, 34, 102, 1, AMA[3]); tela_pc(t, 8, 5, q); tela_pc(t, 35, 5, q + 2); t.r(66, 22, 17, 9, PAP[3]); [t.r(68, 24 + i * 2, 11, 1, PAP[1]) for i in range(3)]; t.r(88, 16, 9, 12, FES[2]); t.r(89, 10, 2, 7, FES[3]); t.r(90, 18, 5, 3, [VER[4], VER[3]][q % 2]); t.r(63, 28, 5, 4, VRM[3]); return t
poe('guarita', [guarita(q) for q in range(4)], (52, 60), (102, 18), 2)
def telefones(): t = Tela(70, 58); [(t.caixa(1 + i * 23, 3, 21, 4, 27, FER), t.r(5 + i * 23, 10, 6, 15, FES[1]), t.r(5 + i * 23, 10, 6, 4, FES[3]), t.r(5 + i * 23, 21, 6, 4, FES[3]), [t.r(14 + i * 23 + a * 2, 13 + b * 3, 1, 2, PAP[3]) for a in range(3) for b in range(3)], t.d.arc((6 + i * 23, 22, 14 + i * 23, 38), 0, 180, FES[3]), t.r(8 + i * 23, 34, 6, 22, FES[2]), t.r(8 + i * 23, 34, 1, 22, FES[4])) for i in range(3)]; return t
poe('telefones', telefones(), (35, 56), (64, 8))
def ventila(q): t = Tela(28, 56); t.r(12, 26, 4, 24, FER[2]); t.r(12, 26, 1, 24, FER[4]); t.r(6, 50, 16, 4, FES[3]); t.r(6, 50, 16, 1, FES[4]); t.el(2, 2, 24, 24, FES[1]); a = q * math.pi / 6; [t.pol([(14, 14), (14 + math.cos(a + k * 2.09) * 10, 14 + math.sin(a + k * 2.09) * 10), (14 + math.cos(a + .6 + k * 2.09) * 9, 14 + math.sin(a + .6 + k * 2.09) * 9)], TEA[3]) for k in range(3)]; t.d.arc((2, 2, 25, 25), 0, 360, FER[4]); t.el(12, 12, 5, 5, FER[4]); return t
poe('ventilador', [ventila(q) for q in range(4)], (14, 54), (14, 7), 14)
def camera(q): t = Tela(24, 18); t.r(10, 1, 4, 6, FES[3]); x = [-3, -1, 1, 3, 1, -1][q]; t.r(6 + x, 6, 12, 7, FER[3]); t.r(6 + x, 6, 12, 1, FER[4]); t.r(6 + x, 12, 12, 1, FER[1]); t.r(10 + x + (x > 0) * 2, 12, 5, 4, FES[0]); t.p(16 + x if x < 0 else 7 + x, 9, VRM[3]); return t
poe('camera', [camera(q) for q in range(6)], (12, 17), None, .9, sombra=(0, 0))
def relogio(q): t = Tela(20, 20); t.el(1, 1, 18, 18, FES[2]); t.el(3, 3, 14, 14, PAP[3]); [t.p(int(9.5 + math.cos(i * math.pi / 2) * 5.5), int(9.5 + math.sin(i * math.pi / 2) * 5.5), FES[0]) for i in range(4)]; t.l([(10, 10), (7, 7)], FES[0]); t.l([(10, 10), (10, 5)], FES[1]); a = q * math.pi / 6; t.l([(10, 10), (10 + math.cos(a) * 5, 10 + math.sin(a) * 5)], VRM[2]); return t
poe('relogio', [relogio(q) for q in range(12)], (10, 19), None, 1, sombra=(0, 0))
def poste(q): t = Tela(26, 92); t.r(11, 18, 4, 70, FES[2]); t.r(11, 18, 1, 70, FES[4]); t.r(7, 84, 12, 6, FES[1]); t.r(7, 84, 12, 1, FES[3]); t.pol([(5, 6), (21, 6), (18, 19), (8, 19)], AMA[4] if q % 5 else AMA[3]); t.r(8, 8, 4, 10, PAP[4]); t.r(3, 3, 20, 3, FES[2]); t.r(3, 3, 20, 1, FES[4]); t.r(10, 1, 6, 2, FES[2]); return t
poe('poste', [poste(q) for q in range(2)], (13, 90), (10, 7), .8)
def varal(q):
    t = Tela(110, 64); [(t.r(x, 4, 4, 58, MDE[2]), t.r(x, 4, 1, 58, MDE[4]), t.r(x - 5, 6, 14, 3, MDE[3])) for x in (8, 98)]; t.l([(10, 9), (55, 12), (100, 9)], PAP[1]); s = [0, 1, 2, 1][q]
    for i, (x, w, h, R) in enumerate(((17, 15, 25, LAR), (36, 19, 21, PAP), (59, 14, 26, AZU), (77, 17, 22, PAP))):
        for y in range(h): d = round(math.sin((y / h) * 2.4 + s * .8 + i) * (y / h) * 3); t.r(x + d, 11 + y, w, 1, R[3]); t.r(x + d + w - 3, 11 + y, 3, 1, R[2]); t.r(x + d + 4, 11 + y, 1, 1, R[4]); (y == h - 1) and t.r(x + d, 11 + y, w, 1, R[1])
        t.r(x + 2, 9, 1, 4, MAD[4]); t.r(x + w - 3, 9, 1, 4, MAD[4])
    return t
poe('varal', [varal(q) for q in range(4)], (55, 62), (96, 6), 2.6, (96, 8))
def cesta(): t = Tela(50, 98); t.r(22, 30, 6, 64, FES[2]); t.r(22, 30, 1, 64, FES[4]); t.r(16, 92, 18, 4, PED[2]); t.r(3, 2, 44, 30, PAP[3]); t.r(3, 2, 44, 2, PAP[4]); t.r(3, 29, 44, 3, PAP[1]); t.r(16, 12, 18, 13, VRM[3]); t.r(18, 14, 14, 9, PAP[3]); t.r(15, 28, 20, 3, LAR[3]); [t.l([(16 + i * 4, 31), (18 + i * 3, 42)], PAP[4]) for i in range(5)]; [t.l([(16, 34 + i * 3), (33, 34 + i * 3)], PAP[2]) for i in range(3)]; return t
poe('cesta', cesta(), (25, 96), (14, 8))

# passarela
def caixote(R, w=30): t = Tela(w + 2, 36); t.caixa(1, 1, w, 14, 19, R, rg('cx%d' % w)); t.r(1, 16, w, 3, R[3]); t.r(1, 30, w, 3, R[3]); t.l([(3, 19), (w - 2, 30)], R[1], 2); t.r(1, 1, 3, 14, R[2]); t.r(w - 2, 1, 3, 14, R[2]); return t
poe('caixote', caixote(MAD), (16, 34), (30, 15)); poe('caixote2', caixote(TEA, 40), (21, 34), (40, 15))
def tambor(): t = Tela(26, 38); t.r(2, 7, 22, 25, VRM[2]); t.r(2, 7, 5, 25, VRM[3]); t.r(19, 7, 5, 25, VRM[1]); [(t.r(2, y, 22, 2, VRM[1]), t.r(2, y - 1, 22, 1, VRM[4])) for y in (14, 24)]; t.el(2, 28, 21, 8, VRM[1]); t.el(1, 1, 24, 11, VRM[3]); t.el(3, 2, 20, 8, VRM[2]); t.r(15, 4, 3, 2, FES[1]); return t
poe('tambor', tambor(), (13, 36), (20, 11))
def corda(): t = Tela(32, 20); [(t.el(1 + i * 2, 1 + i * 2, 29 - i * 4, 16 - i * 4, CRE[2 + i % 2]), t.d.arc((1 + i * 2, 1 + i * 2, 29 - i * 2, 16 - i * 2), 180, 340, CRE[4])) for i in range(3)]; t.el(10, 7, 11, 5, PED[1]); return t
poe('corda', corda(), (16, 18), (24, 9))
def refletor(q): t = Tela(34, 48); t.r(8, 40, 18, 5, FES[1]); t.r(15, 24, 4, 18, FES[2]); t.r(15, 24, 1, 18, FES[4]); s = [0, 1, 2, 1][q]; t.r(5 + s, 5, 22, 20, FES[2]); t.r(5 + s, 5, 22, 2, FES[4]); t.el(8 + s, 8, 16, 15, AMA[3]); t.el(10 + s, 9, 11, 11, PAP[4]); return t
poe('refletor', [refletor(q) for q in range(4)], (17, 45), (18, 9), 1)
def mureta(w): t = Tela(w, 34); [(t.r(x, 3, 4, 30, FER[2]), t.r(x, 3, 1, 30, FER[4]), t.r(x + 3, 3, 1, 30, FER[0])) for x in range(0, w, 26)]; [(t.r(0, y, w, 3, FER[3]), t.r(0, y, w, 1, FER[4]), t.r(0, y + 2, w, 1, FER[1])) for y in (2, 12, 21)]; return t
poe('mureta', mureta(104), (52, 33), None, sombra=(0, 0))
def boia(): t = Tela(24, 26); t.el(1, 1, 22, 22, PAP[3]); [t.d.pieslice((1, 1, 22, 22), a, a + 45, VRM[3]) for a in (22, 112, 202, 292)]; t.d.arc((1, 1, 22, 22), 30, 150, VRM[1]); t.el(7, 7, 10, 10, (0, 0, 0, 0)); return t
poe('boia', boia(), (12, 24), None, sombra=(0, 0))
def bandeira(q):
    t = Tela(46, 100); t.r(6, 2, 3, 96, FER[3]); t.r(6, 2, 1, 96, FER[4]); t.r(4, 94, 8, 4, PED[2]); t.el(5, 0, 5, 5, AMA[3])
    for x in range(32): y = 6 + round(math.sin(x * .28 - q * math.pi / 3) * x * .09); c = TEA[3] if math.cos(x * .28 - q * math.pi / 3) > 0 else TEA[2]; t.r(9 + x, y, 1, 20, c); t.r(9 + x, y + 8, 1, 4, AMA[3 if c == TEA[3] else 2])
    return t
poe('bandeira', [bandeira(q) for q in range(6)], (8, 98), (8, 6), 6)

# ===== a cadeia de verdade: aço, concreto, grade e ferrugem no lugar de madeira nova e vasos =====
FRG = rampa('2a1a22 4d2c2c 78432f a5653c c99058')     # ferrugem
def gasta(t, seed, n=30):
    """Riscos, lascas e ferrugem por cima do que já está pintado, só dentro da silhueta."""
    r = Random(seed); a = t.im.getchannel('A')
    for _ in range(n):
        x, y = r.randrange(t.w - 4), r.randrange(t.h - 4)
        if a.getpixel((x, y)) < 200: continue
        c = r.choice([FRG[1], FRG[2], FRG[3], FES[1], FES[2]]); h = r.randint(1, 5) if r.random() < .5 else 1; w = 1 if h > 1 else r.randint(1, 4)
        for i in range(w):
            for j in range(h):
                if x + i < t.w and y + j < t.h and a.getpixel((x + i, y + j)) > 200: t.p(x + i, y + j, c)
    return t
def regasta(nome, n, seed=3):
    o = O[nome]
    for i, q in enumerate(o['q']): t = Tela(q.width, q.height); t.im = q.copy(); t.d = ImageDraw.Draw(t.im); o['q'][i] = gasta(t, seed, n).im
mesa('mesa-ref', 92, 24, 16, FER, lambda t, o, r: (prato(t, 9, o + 13, 0), prato(t, 37, o + 13, 1), copo(t, 28, o + 9, FER), copo(t, 56, o + 12, FER)))
mesa('mesa-ref2', 92, 24, 16, FER, lambda t, o, r: (prato(t, 60, o + 13, 2), copo(t, 34, o + 8, FER)))
poe('banco-ref', banco(84, FER), (43, 20), (80, 8)); poe('banco', banco(58, FER, 1), (30, 32), (54, 10)); poe('banco-verde', banco(58, PED, 1), (30, 32), (54, 10))
for n, k in (('estante', FER), ('estante2', FER), ('estante-baixa', FER)):
    MDE_, MDE[:] = MDE[:], k; w, h, p, c = {'estante': (66, 62, 4, .22), 'estante2': (50, 62, 4, .34), 'estante-baixa': (58, 34, 2, .3)}[n]; estante(n, w, h, p, c); MDE[:] = MDE_
def posto(q):   # posto de controle da galeria: base de concreto, grade em volta e monitores lá dentro
    r = Random(4); t = Tela(132, 112); t.caixa(3, 6, 126, 20, 80, FES, r, PED); t.r(3, 26, 126, 4, FES[1]); t.r(8, 32, 116, 42, FES[0])
    t.r(14, 52, 104, 22, FES[1]); t.r(14, 52, 104, 1, FES[3])
    for i, x in enumerate((20, 46, 82)): t.r(x, 40, 20, 14, FES[2]); t.r(x + 1, 41, 18, 11, TEA[1]); [t.r(x + 3, 43 + j * 2, [11, 7, 13, 5][(i + j + q) % 4], 1, TEA[3 + (j == q % 4)]) for j in range(4)]
    t.r(70, 60, 8, 3, VRM[3] if q % 4 < 2 else VRM[1])
    [(t.r(x, 32, 2, 42, FER[1]), t.r(x, 32, 1, 42, FER[3])) for x in range(8, 124, 7)]; [(t.r(6, y, 120, 3, FER[2]), t.r(6, y, 120, 1, FER[3])) for y in (31, 50, 72)]
    t.r(3, 75, 126, 31, PED[2]); t.r(3, 75, 126, 1, PED[4]); t.r(3, 98, 126, 8, PED[1])
    for x in range(3, 129, 12): t.pol([(x, 98), (x + 6, 98), (x + 1, 105), (x - 5, 105)], AMA[2]); 
    t.r(0, 98, 3, 8, (0, 0, 0, 0)); t.grao(5, 78, 118, 18, PED[1], 22, r); t.grao(5, 78, 118, 18, PED[1], 9, r, (3, 9), True)
    t.r(60, 1, 12, 7, FES[2]); t.r(62, 0, 8, 6, VRM[4] if q % 4 == 0 else VRM[2]); t.r(108, 0, 2, 12, FES[3]); t.r(100, 3, 18, 1, FES[3]); gasta(t, 9, 60); t.r(44, 80, 45, 12, PED[2]); t.texto(48, 84, 'CONTROLE', PED[0]); return t
poe('posto', [posto(q) for q in range(8)], (66, 106), (126, 30), 3)
def detector(q): t = Tela(58, 74); [(t.r(x, 6, 8, 64, FER[2]), t.r(x, 6, 2, 64, FER[3]), t.r(x + 7, 6, 1, 64, FER[0]), t.r(x, 60, 8, 8, AMA[2]), t.r(x + 2, 60, 3, 8, FES[1])) for x in (2, 48)]; t.r(2, 2, 54, 11, FER[2]); t.r(2, 2, 54, 1, FER[4]); t.r(2, 12, 54, 1, FER[0]); t.r(20, 4, 18, 6, FES[0]); t.r(22 + q * 4 % 14, 6, 3, 2, VER[4]); return gasta(t, 5, 16)
poe('detector', [detector(q) for q in range(4)], (29, 71), None, 3, sombra=(0, 0))
def arvoreseca(q):
    t = Tela(116, 122); r = Random(12); s = [0, 1, 1, 0][q]; g = lambda p, c, w: t.l([(x + (s if y < 40 else 0), y) for x, y in p], c, w)
    t.pol([(50, 118), (54, 66), (63, 66), (68, 118)], MDE[2]); t.pol([(61, 118), (60, 66), (63, 66), (68, 118)], MDE[1]); t.pol([(44, 118), (53, 107), (66, 107), (76, 118)], MDE[2])
    for p, w in (([(57, 72), (42, 50), (22, 38)], 5), ([(60, 72), (78, 46), (96, 38)], 5), ([(58, 70), (60, 40), (54, 16)], 5), ([(42, 50), (34, 26)], 3), ([(34, 40), (14, 46)], 2), ([(78, 46), (80, 20)], 3), ([(86, 42), (104, 50)], 2), ([(60, 42), (72, 22)], 2), ([(22, 38), (12, 26)], 2), ([(96, 38), (106, 24)], 2), ([(56, 26), (44, 8)], 2)): g(p, MDE[1], w); g([(x, y - 1) for x, y in p], MDE[2], max(1, w - 2))
    for x, y in ((14, 28), (34, 24), (20, 40), (55, 14), (80, 20), (104, 26), (98, 44), (46, 34), (72, 26)): folhagem(t, x + (s if y < 32 else 0), y, 9, 6, FOL, r, 34)
    return t
poe('arvore', [arvoreseca(q) for q in range(4)], (59, 118), (22, 12), 1.4, (60, 18))
def horta(q): r = Random(6); t = Tela(80, 34); t.caixa(1, 8, 78, 13, 11, PED, r); t.r(4, 10, 72, 9, MDE[0]); [(folhagem(t, 12 + i * 14, 11 + i % 2 * 3, 5, 4, FOL if i % 3 else FO2, r, 20, (q + i) % 2 * .8)) for i in range(5) if i != 3]; return gasta(t, 2, 18)
poe('horta', [horta(q) for q in range(2)], (40, 32), (78, 20), .9)
def matinho(q): t = Tela(20, 14); r = Random(2); [t.l([(9 + r.randint(-3, 3), 12), (9 + r.randint(-8, 8) + (q and i % 2), r.randint(2, 8))], FOL[1 + i % 3]) for i in range(9)]; return t
poe('mato', [matinho(q) for q in range(2)], (10, 13), None, 1.2, sombra=(0, 0))
def goteira(q):
    t = Tela(34, 74); t.el(3, 62, 28, 10, '#2b3950'); t.el(6, 63, 18, 6, '#40546e'); y = [2, 14, 34, 58, 99, 99, 99, 99][q]; y < 66 and (t.r(16, y, 1, 4, '#a9c4d4'), t.p(16, y + 4, '#dce9ee'))
    if q in (4, 5, 6): k = (q - 3) * 4; t.d.arc((16 - k, 66 - k // 3, 16 + k, 66 + k // 3), 0, 360, '#8aa6ba'); q == 4 and (t.p(13, 61, '#dce9ee'), t.p(19, 60, '#dce9ee'))
    return t
poe('goteira', [goteira(q) for q in range(8)], (16, 67), None, 7, sombra=(0, 0), contorno=False)
def balde(): t = Tela(34, 58); t.l([(24, 48), (29, 4)], MDE[3], 2); t.r(2, 34, 18, 19, FER[2]); t.r(2, 34, 5, 19, FER[3]); t.r(16, 34, 4, 19, FER[1]); t.el(1, 30, 20, 9, FER[3]); t.el(3, 32, 16, 5, '#33454f'); [t.l([(24, 46), (20 + i * 2, 55)], PAP[1 + i % 2]) for i in range(6)]; return t
poe('balde', balde(), (14, 54), (24, 9))
for n, k in dict(balcao=40, balcao2=30, geladeira=22, fogao=20, bandejas=16, beliche=26, beliche2=30, beliche3=26, grade=26, telefones=26, bebedouro=10, armarios=46, halteres=20, supino=14, saco=10, arquivo=18, arquivo2=20, guarita=24, tambor=26, caixote2=16, refletor=8, mureta=30, lixeira=14, lixeira2=14, poste=12, cesta=26, carrinho=12, bicicleta=12).items(): regasta(n, k, len(n))
