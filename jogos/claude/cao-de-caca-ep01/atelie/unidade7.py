"""Objetos próprios da Unidade 7: quadra, docas, cozinha, enfermaria, laboratório, vigilância e isolamento.

Entram na mesma tabela O de objetos16.py e seguem as regras de pincel16.py.
"""
import math
from random import Random
from pincel16 import *
from objetos16 import O, poe, mesa, rg

ENF = rampa('2a2e3c 5a6470 8d979c b9c1bf dfe3da')   # esmalte de hospital, encardido


# ---------- quadra ----------
def tabela(aro=0, rede=0):
    """Tabela de basquete velha. aro: pixels que o aro desce. rede: 0 parada, 1 a 3 balançando.
    O aro sai para a frente: centro 12 abaixo da linha da tabela, 58 de altura."""
    t = Tela(62, 112); cx = 31; chao = 104
    t.r(cx - 9, chao - 4, 18, 5, FES[2]); t.r(cx - 9, chao - 4, 18, 1, FES[4])
    t.r(cx - 3, 30, 6, chao - 33, FER[2]); t.r(cx - 3, 30, 1, chao - 33, FER[4]); t.r(cx + 2, 30, 1, chao - 33, FER[0])
    for y in (52, 71, 88): t.r(cx - 3, y, 6, 1, FER[1]); t.r(cx - 1, y + 2, 3, 4, '#78432f')
    y0 = 8; t.r(cx - 24, y0, 48, 32, PAP[1]); t.r(cx - 24, y0, 48, 1, PAP[3]); t.r(cx - 24, y0 + 30, 48, 2, PAP[0])
    r = Random(77)
    for _ in range(30): t.r(cx - 23 + r.randrange(42), y0 + 2 + r.randrange(26), r.randint(1, 4), 1, r.choice([PAP[0], '#8f8268', PAP[2]]))
    t.d.rectangle((cx - 24, y0, cx + 23, y0 + 31), None, VRM[1]); t.d.rectangle((cx - 9, y0 + 12, cx + 8, y0 + 25), None, VRM[2])
    t.l([(cx + 11, y0 + 2), (cx + 15, y0 + 9), (cx + 13, y0 + 15), (cx + 18, y0 + 22)], '#4a3c40'); t.pol([(cx - 24, y0 + 31), (cx - 24, y0 + 24), (cx - 18, y0 + 31)], FES[1])
    ya = 40 + aro   # borda de trás do aro
    t.r(cx - 3, ya - 3, 6, 4, FER[1])
    t.d.arc((cx - 10, ya - 1, cx + 9, ya + 11), 180, 360, LAR[1], 2)
    poe_rede(t, cx, ya + 5, rede)
    t.d.arc((cx - 10, ya - 1, cx + 9, ya + 11), 0, 180, LAR[3], 2); t.r(cx - 5, ya + 10, 10, 1, LAR[4])
    return t
def poe_rede(t, cx, y, k):
    d = [0, 2, -2, 1][k]; h = [16, 20, 12, 18][k]
    for i in range(-3, 4):
        x0 = cx + i * 3; x1 = cx + i * 2 + d
        if i == 2: x1 = x1 + 2; h2 = h - 7   # fio arrebentado
        else: h2 = h
        t.l([(x0, y + 4 - abs(i)), (x1, y + h2)], PAP[1] if i % 2 else PAP[2])
    for j in (6, 10, 14): (j < h) and t.l([(cx - 8 + j // 3 + d * j // 16, y + j), (cx + 7 - j // 3 + d * j // 16, y + j)], PAP[1])
poe('tabela', [tabela(), tabela(0, 1), tabela(0, 2), tabela(0, 3), tabela(3, 1), tabela(1, 2), tabela(2, 3)], (31, 102), (18, 8), 0, (22, 8))

def alambrado(w, vao=False):
    t = Tela(w, 46); y0 = 3
    for x in range(0, w, 6): t.l([(x, y0), (x + 34, 42)], FES[3] + '99'); t.l([(x, 42), (x + 34, y0)], FES[3] + '99'); t.l([(x - 34, y0), (x, 42)], FES[3] + '99'); t.l([(x - 34, 42), (x, y0)], FES[3] + '99')
    t.r(0, y0, w, 2, FER[2]); t.r(0, y0, w, 1, FER[4]); t.r(0, 41, w, 2, FER[1])
    for x in range(0, w, 44): t.r(x, 0, 3, 45, FER[2]); t.r(x, 0, 1, 45, FER[4])
    t.r(w - 3, 0, 3, 45, FER[2]); t.r(w - 3, 0, 1, 45, FER[4])
    r = Random(w); [t.p(r.randrange(w), r.randrange(4, 42), '#8a4a34') for _ in range(w // 3)]
    return t
for w in (88, 132, 176): poe(f'alambrado{w}', alambrado(w), (w // 2, 44), (w, 5), sombra=(w, 3), contorno=False)
def alambrado_l(h):
    t = Tela(5, h + 44); t.r(1, 0, 3, h + 44, FER[1]); t.r(1, 0, 1, h + 44, FER[3])
    for y in range(0, h + 40, 5): t.r(3, y, 1, 3, FES[3])
    for y in range(0, h + 1, 44): t.r(0, y, 5, 44, FER[2]) if y == 0 else t.r(0, y + 40, 5, 4, FER[2]); t.r(0, y, 1, 4, FER[4])
    t.r(0, h, 5, 44, FER[2]); t.r(0, h, 1, 44, FER[4])
    return t
for h in (120, 200): poe(f'alambrado-l{h}', alambrado_l(h), (2, h + 43), None, sombra=(4, 3))

def poste_quadra(q):
    t = Tela(36, 126); t.r(16, 14, 4, 106, FES[2]); t.r(16, 14, 1, 106, FES[4]); t.r(12, 116, 12, 7, FES[1]); t.r(12, 116, 12, 1, FES[3])
    t.r(3, 6, 30, 12, FES[1]); t.r(3, 6, 30, 1, FES[4]); [(t.r(x, 8, 12, 8, '#f3f0dc' if not (q and x > 9) else '#7c7a70'), t.r(x, 14, 12, 2, '#bcb89f' if not (q and x > 9) else '#5a584f')) for x in (5, 19)]
    return t
poe('poste-quadra', [poste_quadra(0)] * 6 + [poste_quadra(1)], (18, 122), (10, 7), 5)

def barra_flexao():
    t = Tela(64, 62); [(t.r(x, 8, 4, 50, FER[2]), t.r(x, 8, 1, 50, FER[4]), t.r(x - 2, 56, 8, 4, FES[2])) for x in (4, 54)]; t.r(4, 8, 54, 3, FER[3]); t.r(4, 8, 54, 1, FER[4]); t.r(4, 28, 54, 2, FER[2]); [t.p(x, 9, '#8a4a34') for x in range(8, 54, 7)]; return t
poe('barra-flexao', barra_flexao(), (32, 59), (54, 6))


# ---------- docas ----------
def barco_docas(q):
    """Barco de suprimentos da prisão, de lado, preso no cais."""
    d = [0, 0, 1, 1, 1, 0][q]; t = Tela(214, 98)
    y = 40 + d
    t.pol([(4, y + 14), (24, y + 44), (188, y + 44), (209, y + 8), (150, y + 12), (30, y + 14)], FES[2]); t.pol([(10, y + 26), (24, y + 44), (188, y + 44), (199, y + 26)], '#5a2f35')
    t.l([(4, y + 14), (30, y + 14), (150, y + 12), (209, y + 8)], FER[4]); t.l([(5, y + 17), (150, y + 15), (207, y + 11)], FER[1])
    [t.r(20 + i * 26, y + 20, 9, 5, FES[0]) for i in range(6)]; [t.r(21 + i * 26, y + 21, 7, 1, FER[2]) for i in range(6)]
    t.texto(150, y + 19, 'CCA', PAP[2])
    t.r(98, y - 26, 58, 39, PED[2]); t.r(98, y - 26, 58, 1, PED[4]); t.r(98, y + 6, 58, 7, PED[1]); t.r(94, y - 30, 66, 5, FER[2]); t.r(94, y - 30, 66, 1, FER[4])
    [(t.r(x, y - 19, 14, 12, FES[0]), t.r(x + 1, y - 18, 12, 10, '#c9a867' if i < 2 else '#39485c'), t.r(x + 1, y - 18, 12, 2, '#ecd9a0' if i < 2 else '#50647a')) for i, x in enumerate((102, 119, 137))]
    t.r(126, 4 + d, 2, y - 34 - d + 4, FER[2]); t.r(118, 10 + d, 18, 2, FER[3]); t.r(125, 1 + d, 4, 3, VRM[3] if q < 3 else VRM[1])
    for x, h, R in ((32, 18, MAD), (52, 22, MDE), (70, 14, VER)): t.r(x, y + 13 - h, 18, h, R[2]); t.r(x, y + 13 - h, 18, 2, R[4]); t.r(x + 8, y + 13 - h, 2, h, R[1])
    for k in range(9): x = 14 + k * 21 + (q + k) % 3; t.r(x, 86 + (k + q) % 2, 13, 1, '#8fb4c9' if k % 2 else '#5d7f98')
    return t
poe('barco-docas', [barco_docas(q) for q in range(6)], (107, 84), None, 2.2, (0, 0))
def cabeco():
    t = Tela(20, 20); t.r(5, 8, 10, 10, FES[1]); t.r(5, 8, 2, 10, FES[3]); t.r(2, 3, 16, 6, FES[2]); t.r(2, 3, 16, 1, FES[4]); t.r(4, 11, 12, 4, TRR[2]); t.r(4, 11, 12, 1, TRR[4]); return t
poe('cabeco', cabeco(), (10, 18), (12, 7))
def guindaste():
    t = Tela(86, 118); t.r(14, 98, 34, 16, FES[1]); t.r(14, 98, 34, 2, FES[3]); t.r(18, 70, 26, 30, AMA[1]); t.r(18, 70, 26, 1, AMA[3]); t.r(24, 75, 14, 11, FES[0]); t.r(25, 76, 12, 9, '#4c6478'); [t.r(18 + i * 7, 94, 4, 5, FES[1]) for i in range(4)]
    for i in range(12): x, y = 34 + i * 4, 68 - i * 5; t.l([(x, y), (x + 4, y - 5)], AMA[2], 3); t.l([(x, y), (x + 4, y - 5)], AMA[3]); (i % 2) and t.l([(x - 4, y), (x + 4, y + 3)], AMA[1])
    t.l([(80, 10), (80, 46)], FER[3]); t.r(77, 46, 7, 4, FER[2]); t.d.arc((76, 48, 84, 57), 0, 270, FER[4], 2); [t.p(20 + i * 5, 90 + i % 3, '#7a3a30') for i in range(5)]
    return t
poe('guindaste', guindaste(), (31, 113), (34, 14))
def esteira(q):
    t = Tela(92, 58); t.r(4, 34, 84, 20, FES[1]); t.r(4, 34, 84, 1, FES[3]); t.r(2, 24, 88, 11, '#2c2e38'); t.r(2, 24, 88, 1, FER[3]); [t.r(2 + (i * 9 + q * 3) % 88, 26, 1, 7, FER[1]) for i in range(10)]
    t.r(26, 3, 40, 32, PED[2]); t.r(26, 3, 40, 2, PED[4]); t.r(26, 33, 40, 2, PED[1]); [t.r(28 + i * 4, 19, 3, 15, FES[0] if i % 2 else FES[2]) for i in range(9)]; t.r(31, 8, 14, 7, FES[0]); t.r(32, 9, 12, 5, ['#5fae8a', '#7fcaa0', '#5fae8a'][q]); t.r(57, 9, 4, 4, VRM[3] if q == 1 else VRM[1])
    t.r(72, 17, 14, 8, MDE[2]); t.r(72, 17, 14, 1, MDE[4]); return t
poe('esteira', [esteira(q) for q in range(3)], (46, 54), (86, 18), 3)


# ---------- cozinha ----------
def pia():
    t = Tela(84, 50); t.r(2, 18, 80, 28, FER[2]); t.r(2, 18, 80, 1, FER[4]); t.r(2, 10, 80, 9, FER[3]); [(t.r(x, 12, 28, 6, FES[1]), t.r(x + 1, 16, 26, 2, '#5b7a86')) for x in (8, 46)]; [(t.r(x, 1, 2, 10, FER[4]), t.r(x, 1, 8, 2, FER[4])) for x in (18, 56)]; [t.r(x, 23, 24, 19, FER[1]) for x in (6, 31, 56)]; [t.r(x + 20, 30, 2, 6, FER[4]) for x in (6, 31, 56)]; t.r(38, 8, 6, 5, PAP[2]); return t
poe('pia', pia(), (42, 47), (80, 16))
def panelas():
    t = Tela(74, 62); t.r(2, 6, 3, 53, FER[1]); t.r(69, 6, 3, 53, FER[1])
    for j, y in enumerate((18, 36, 54)): t.r(2, y, 70, 3, FER[2]); t.r(2, y, 70, 1, FER[4]); [(t.r(8 + i * 16, y - h, 13, h, R[2]), t.r(8 + i * 16, y - h, 13, 1, R[4]), t.r(5 + i * 16, y - h + 2, 3, 2, R[1])) for i, (h, R) in enumerate([(9, FER), (7, TRR), (11, FER), (6, FES)][j:] + [(9, FER), (7, TRR), (11, FER), (6, FES)][:j])]
    return t
poe('panelas', panelas(), (37, 59), (68, 12))
mesa('mesa-coz', 96, 24, 16, FER, lambda t, o, r: (t.r(10, o + 5, 26, 14, MAD[3]), t.r(10, o + 5, 26, 1, MAD[4]), t.r(14, o + 9, 8, 4, LAR[3]), t.r(24, o + 8, 3, 8, FOL[3]), t.r(30, o + 6, 2, 11, FER[4]), t.r(50, o + 4, 18, 10, FES[2]), t.r(51, o + 5, 16, 3, TRR[3]), t.r(76, o + 8, 12, 9, CRE[2]), t.r(76, o + 8, 12, 2, CRE[3])))
def sacos():
    t = Tela(48, 36); [(t.el(x, y, 22, 18, CRE[2]), t.el(x + 2, y + 1, 14, 8, CRE[3]), t.r(x + 8, y - 2, 6, 4, CRE[1]), t.r(x + 6, y + 9, 10, 1, TRR[2])) for x, y in ((3, 15), (23, 15), (13, 4))]; return t
poe('sacos', sacos(), (24, 33), (42, 13))


# ---------- enfermaria ----------
def maca(R):
    t = Tela(78, 46); [t.r(x, 24, 3, 18, FER[2]) for x in (5, 68)]; [t.el(x - 1, 39, 5, 5, FES[1]) for x in (5, 68)]; t.r(3, 12, 72, 16, ENF[3]); t.r(3, 12, 72, 1, ENF[4]); t.r(3, 26, 72, 4, ENF[1]); t.r(5, 14, 15, 11, PAP[3]); t.r(5, 14, 15, 1, PAP[4]); t.r(26, 13, 47, 15, R[2]); t.r(26, 13, 47, 2, R[3]); [t.r(30 + i * 11, 16, 1, 11, R[1]) for i in range(4)]; t.r(1, 5, 3, 24, FER[3]); t.r(74, 9, 3, 20, FER[3]); return t
poe('maca', maca(AZU), (39, 43), (70, 16)); poe('maca2', maca(VER), (39, 43), (70, 16))
def soro(q):
    t = Tela(20, 62); t.r(9, 6, 2, 50, FER[3]); t.r(3, 56, 14, 3, FES[2]); t.r(4, 5, 12, 2, FER[4]); t.r(3, 8, 7, 13, '#b8cdd0'); t.r(3, 14, 7, 7, '#8fb1b8'); t.l([(6, 21), (6, 34), (13, 40)], '#a9bdbc'); t.p(6, 23 + q * 3, '#e6f2f0'); return t
poe('soro', [soro(q) for q in range(4)], (10, 59), (12, 6), 3)
def armario_med():
    t = Tela(52, 64); t.r(2, 2, 48, 59, ENF[2]); t.r(2, 2, 48, 2, ENF[4]); t.r(47, 4, 3, 57, ENF[1]); t.r(5, 6, 40, 32, FES[0]); [(t.r(5, 6 + j * 11 + 9, 40, 2, ENF[1]), [t.r(7 + i * 6, 6 + j * 11 + 9 - h, 4, h, c) for i, (h, c) in enumerate([(7, '#b88a4a'), (5, '#dfe3da'), (6, '#6fa0a0'), (7, '#b05048'), (4, '#dfe3da'), (6, '#b88a4a')][j:] + [(5, '#6fa0a0')] * j)]) for j in range(3)]; t.l([(8, 34), (20, 8)], '#5c7078'); t.r(24, 42, 2, 18, ENF[1]); t.r(17, 47, 12, 4, VRM[2]); t.r(21, 43, 4, 12, VRM[2]); return t
poe('armario-med', armario_med(), (26, 61), (48, 12))
def biombo():
    t = Tela(66, 56); [(t.r(3 + i * 20, 3 + (i % 2) * 2, 19, 46, VER[3] if i % 2 else ENF[3]), t.r(3 + i * 20, 3 + (i % 2) * 2, 1, 50, FER[2]), t.r(3 + i * 20, 3 + (i % 2) * 2, 19, 2, FER[3]), [t.r(7 + i * 20 + k * 5, 7, 1, 40, VER[2] if i % 2 else ENF[2]) for k in range(3)]) for i in range(3)]; t.r(62, 3, 2, 50, FER[2]); t.r(26, 36, 7, 5, '#7c5a4c'); return t
poe('biombo', biombo(), (33, 53), (60, 6))


# ---------- laboratório ----------
def bancada(q):
    t = Tela(104, 56); t.r(2, 26, 100, 26, TEA[1]); t.r(2, 18, 100, 9, PED[3]); t.r(2, 18, 100, 1, PED[4]); [(t.r(x, 30, 22, 18, TEA[2]), t.r(x + 8, 36, 6, 2, FER[4])) for x in (6, 30, 54, 78)]
    t.r(10, 8, 4, 12, FES[1]); t.r(7, 18, 13, 3, FES[2]); t.l([(12, 9), (19, 3)], FES[3], 4); t.r(14, 13, 8, 2, FES[3])   # microscópio
    for i, (c, h) in enumerate((('#6fae8a', 8), ('#b8a04c', 11), ('#5d88ae', 7), ('#a8584c', 10))): x = 34 + i * 8; t.r(x, 20 - h, 5, h, '#9fb4b6'); t.r(x, 20 - h // 2, 5, h // 2, c); t.r(x + 1, 18 - h, 3, 2, PAP[2])
    y = [0, 1, 2, 1][q]; t.pol([(76, 20), (81, 10), (84, 10), (89, 20)], '#9fb4b6'); t.r(78, 15, 9, 5, '#5fa88a'); t.p(81, 14 - y, '#bfe8c9'); t.p(84, 12 + y, '#bfe8c9'); t.r(80, 4, 5, 6, '#9fb4b6')
    return t
poe('bancada-lab', [bancada(q) for q in range(4)], (52, 53), (100, 18), 4)
def centrifuga(q):
    t = Tela(40, 48); t.r(3, 14, 34, 31, ENF[2]); t.r(3, 14, 34, 1, ENF[4]); t.r(3, 34, 34, 11, ENF[1]); t.el(7, 5, 26, 16, FES[1]); t.el(9, 7, 22, 12, FER[2]); a = q * math.pi / 4; [t.r(int(19 + math.cos(a + k * math.pi / 2) * 7), int(12 + math.sin(a + k * math.pi / 2) * 3), 3, 2, FER[4]) for k in range(4)]; t.r(9, 25, 14, 6, FES[0]); t.r(10, 26, 5 + q * 2, 4, '#5fae8a'); t.r(27, 26, 4, 4, VRM[3]); return t
poe('centrifuga', [centrifuga(q) for q in range(4)], (20, 45), (34, 14), 9)


# ---------- vigilância ----------
def monitores(q):
    t = Tela(134, 70); r = Random(3); t.r(2, 44, 130, 23, FES[1]); t.r(2, 38, 130, 7, FES[3]); t.r(2, 38, 130, 1, FES[4])
    for j in range(2):
        for i in range(5):
            x, y = 5 + i * 25, 2 + j * 18; t.r(x, y, 24, 17, FES[0]); t.r(x, y, 24, 1, FES[3]); fora = (i, j) == (3, 0); t.r(x + 2, y + 2, 20, 12, '#101820' if fora else '#33505a')
            if fora: [t.r(x + 2 + r.randrange(16), y + 2 + (r.randrange(11) + q * 3) % 12, r.randint(2, 5), 1, '#6d7f86') for _ in range(9)]; continue
            t.r(x + 2, y + 9, 20, 5, '#24404a'); k = (i * 3 + j * 5) % 4; t.r(x + 4 + k * 3, y + 5, 7, 6, '#4d717a'); X = x + 3 + (q * (1 + (i + j) % 3) + i * 5) % 16; t.r(X, y + 7, 2, 5, '#a8c8bf'); t.r(x + 2, y + 2 + (q * 3 + i) % 12, 20, 1, '#4a6d76'); t.p(x + 20, y + 3, VRM[3] if q % 4 < 2 else VRM[1])
    [t.r(8 + i * 9, 40, 6, 2, [AMA, VRM, TEA, FER][i % 4][3]) for i in range(13)]; [t.r(8 + i * 31, 49, 26, 14, FES[2]) for i in range(4)]
    return t
poe('monitores', [monitores(q) for q in range(8)], (67, 67), (130, 20), 4)
def radio(q):
    t = Tela(46, 52); t.r(2, 24, 42, 25, MDE[2]); t.r(2, 24, 42, 1, MDE[4]); t.r(4, 8, 38, 17, FES[1]); t.r(4, 8, 38, 1, FES[3]); t.r(7, 11, 16, 7, '#3d5a44'); t.r(8 + q * 4, 12, 1, 5, '#cfe0a0'); [t.el(26 + i * 7, 12, 5, 5, FER[3]) for i in range(2)]; t.r(36, 1, 1, 8, FER[4]); t.r(8, 20, 28, 2, FER[1]); t.p(40, 11, AMA[3] if q % 2 else AMA[1]); return t
poe('radio', [radio(q) for q in range(4)], (23, 49), (42, 13), 2)


# ---------- isolamento ----------
def sirene(q):
    t = Tela(20, 18); t.r(3, 2, 14, 3, FES[2]); c = [VRM[1], VRM[2], VRM[3], VRM[4], VRM[3], VRM[2]][q]; t.r(5, 5, 10, 8, c); t.r(5, 5, 3, 8, cor2(c)); [t.r(4, y, 12, 1, FES[3]) for y in (7, 11)]; return t
def cor2(c): r, g, b = hx(c); return '#%02x%02x%02x' % (min(255, r + 26), min(255, g + 18), min(255, b + 16))
poe('sirene', [sirene(q) for q in range(6)], (10, 17), None, 4, (0, 0))
def porta_iso(n):
    t = Tela(48, 62); t.r(2, 2, 44, 57, FES[0]); t.r(5, 5, 38, 54, FER[1]); t.r(5, 5, 38, 1, FER[3]); t.r(5, 5, 1, 54, FER[2]); [t.p(x, y, FER[4]) for x in (8, 39) for y in range(9, 58, 8)]; t.r(14, 13, 20, 8, FES[0]); [t.r(15 + i * 4, 13, 1, 8, FER[3]) for i in range(5)]; t.r(12, 40, 24, 5, FES[0]); t.r(12, 40, 24, 1, FER[3]); t.r(37, 27, 5, 9, FER[4]); t.r(38, 30, 3, 3, FES[0]); t.r(17, 26, 14, 9, PAP[1]); t.texto(20, 28, n, FES[0]); [t.r(7 + (i * 11) % 32, 47 + (i * 5) % 10, 4, 1, '#6d3a2c') for i in range(6)]; return t
for i in range(4): poe(f'porta-iso{i}', porta_iso('ABCD'[i]), (24, 59), (44, 6))


# ---------- pistas à mostra ----------
def estante_dev():
    t = Tela(60, 46); t.r(2, 8, 56, 35, MDE[2]); t.r(2, 8, 56, 2, MDE[4]); t.r(5, 13, 50, 12, MDE[0]); t.r(5, 28, 50, 12, MDE[0]); r = rg('dev')
    X = 6
    while X < 50: R = r.choice(LIVROS); l = r.randint(3, 5); h = r.randint(8, 11); t.r(X, 25 - h, l, h, R[2]); t.r(X, 25 - h, 1, h, R[3]); X += l + r.randint(0, 2)
    [t.r(8 + i * 14, 34 - i % 2, 11, 6, PAP[1]) for i in range(3)]; t.r(14, 2, 32, 7, PAP[2]); t.texto(16, 3, 'DEVOL', FES[1]); return t
poe('devolucao', estante_dev(), (30, 43), (54, 11))
def fichario(q):
    t = Tela(64, 48); t.r(2, 18, 60, 27, FER[1]); t.r(2, 10, 60, 9, FER[3]); t.r(2, 10, 60, 1, FER[4]); [(t.r(5 + i * 19, 22, 17, 9, FER[2]), t.r(11 + i * 19, 25, 5, 2, FER[4]), t.r(5 + i * 19, 33, 17, 9, FER[2]), t.r(11 + i * 19, 36, 5, 2, FER[4])) for i in range(3)]; t.r(8, 4, 26, 11, PAP[2]); t.r(8, 4, 26, 1, PAP[4]); t.r(21, 4, 1, 11, PAP[0]); [t.r(10 + (i % 2) * 13, 6 + i // 2 * 3, 8, 1, PAP[0]) for i in range(6)]; t.r(42, 5, 12, 9, FES[1]); t.r(43, 6, 10, 6, '#5fae8a' if q else '#3f7a62'); return t
poe('fichario', [fichario(0), fichario(1)], (32, 45), (60, 15), 1)
