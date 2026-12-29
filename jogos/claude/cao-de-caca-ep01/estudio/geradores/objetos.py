"""Gerador de objetos. OFICIAIS: os 113 já feitos à mão para a prisão, usados como estão. MODELOS: desenhos novos com cor, tamanho e texto à escolha, nos mesmos pincéis."""
from .comum import *
from objetos16 import O as OFICIAIS
import unidade7

# ajudantes
def R5(c, k='cor'): return rampa5(c.get(k) or 'aco')
def pe(t, base=None): bb = t.im.getchannel('A').getbbox(); return ((bb[0] + bb[2]) // 2, bb[3])
def T(w, h): return Tela(int(w), int(h))
def var(c): return Random(int(c.get('semente', 1)) * 7919 + 13)
def sombra_(t, x, y, w, h=3): t.r(x, y, w, h, '#1a1626aa')
VID = ['#16233c', '#2b4668', '#4f7a96', '#9cc3cc', '#e4f3ee']      # vidro


# ---------- móveis ----------
def mesa(c):
    w, R = int(c['largura']), R5(c); r = var(c); t = T(w + 2, 54); t.r(5, 34, 4, 17, R[1]); t.r(w - 7, 34, 4, 17, R[1]); t.r(5, 34, 1, 17, R[2]); t.r(w - 7, 34, 1, 17, R[2]); t.r(9, 34, w - 16, 9, R[0] + 'aa'); t.topo(1, 12, w, 20, R, r); t.r(1, 32, w, 5, R[2]); t.r(1, 36, w, 1, R[1]); return [t], (w - 2, 18), 0
def escrivaninha(c):
    w, R = int(c['largura']), R5(c); r = var(c); t = T(w + 2, 58); t.caixa(1, 14, w, 18, 24, R, r); g = max(18, w // 3); [(t.painel(w - g, 35 + i * 10, g - 3, 9, R), t.r(w - g + (g - 3) // 2 - 3, 38 + i * 10, 6, 1, FER[4])) for i in range(2)]; t.r(6, 35, w - g - 12, 21, R[0]); t.r(8, 18, 16, 9, PAP[3]); [t.r(10, 20 + i * 2, 11, 1, PAP[1]) for i in range(3)]; t.r(w - 20, 15, 5, 7, rampa5(c['cor2'])[3]); [t.r(w - 19 + i * 2, 11, 1, 5, [AMA, AZU][i][3]) for i in range(2)]; return [t], (w - 2, 18), 0
def estante(c):
    w, h, R = int(c['largura']), int(c['altura']), R5(c); r = var(c); t = T(w + 2, h + 2); t.caixa(1, 1, w, 6, h - 6, R, r); n = max(2, h // 15); v = (h - 12) // n; D = rampa5(c['cor2'])
    for i in range(n):
        y = 9 + i * v; t.r(4, y, w - 6, v - 3, R[0]); x = 5
        while x < w - 6:
            if r.random() < .14: x += r.randint(3, 8); continue
            k = r.random(); l = min(w - 4 - x, r.randint(2, 4) if k < .75 else r.randint(5, 8)); a = r.randint(max(2, v - 9), v - 4); C = r.choice([D, D, MAD, AZU, CRE, VER]); (t.r(x, y + v - 3 - a, l, a, C[2]), t.r(x, y + v - 3 - a, 1, a, C[3]), t.r(x, y + v - 3 - a, l, 1, C[4 if k > .75 else 3])); x += l
        t.r(3, y + v - 3, w - 4, 2, R[3]); t.r(3, y + v - 1, w - 4, 1, R[1])
    return [t], (w, 13), 0
def armario(c):
    w, h, R = int(c['largura']), int(c['altura']), R5(c); r = var(c); t = T(w + 2, h + 6); t.caixa(1, 1, w, 7, h - 8, R, r); [t.painel(3 + i * (w - 4) // 2, 11, (w - 4) // 2 - 1, h - 15, R) for i in (0, 1)]; [t.r(w // 2 + d, h // 2, 2, 7, AMA[3]) for d in (-3, 3)]; t.r(3, h, 5, 3, R[0]); t.r(w - 6, h, 5, 3, R[0]); return [t], (w - 2, 14), 0
def cama(c):
    R, D = R5(c), rampa5(c['cor2']); w = 40 if c['tamanho'] == 'solteiro' else 58; t = T(w + 4, 82); t.r(2, 2, w, 22, R[2]); t.r(2, 2, w, 3, R[4]); t.r(2, 22, w, 2, R[1]); t.r(4, 20, w - 4, 52, CRE[3]); t.r(4, 36, w - 4, 34, D[2]); t.r(4, 36, w - 4, 5, D[4]); t.r(4, 41, w - 4, 1, D[1]); r = var(c); t.grao(8, 44, w - 14, 24, D[1], w // 3, r, (3, 9)); t.grao(8, 44, w - 14, 24, D[3], w // 4, r, (3, 8))
    for i in range(1 if w < 50 else 2): x = 8 + i * (w - 8) // 2; l = (w - 12) if w < 50 else (w - 16) // 2; t.r(x, 24, l, 10, PAP[3]); t.r(x, 24, l, 2, PAP[4]); t.r(x, 32, l, 2, PAP[1])
    t.r(2, 68, w, 10, R[2]); t.r(2, 68, w, 2, R[4]); t.r(2, 76, w, 2, R[1]); return [t], (w, 56), 0
def sofa(c):
    w, R = int(c['largura']), R5(c); r = var(c); t = T(w + 2, 40); t.r(3, 2, w - 4, 18, R[2]); t.r(3, 2, w - 4, 3, R[4]); n = max(1, w // 30); [(t.r(9 + i * (w - 16) // n, 7, (w - 16) // n - 1, 12, R[3]), t.r(9 + i * (w - 16) // n, 18, (w - 16) // n - 1, 9, R[4]), t.r(9 + i * (w - 16) // n, 26, (w - 16) // n - 1, 2, R[2])) for i in range(n)]; [(t.r(x, 10, 8, 24, R[2]), t.r(x, 10, 8, 3, R[4]), t.r(x, 30, 8, 4, R[1])) for x in (1, w - 7)]; t.r(9, 28, w - 16, 6, R[1]); [t.r(x, 34, 3, 4, R[0]) for x in (3, w - 5)]; D = rampa5(c['cor2']); t.r(11, 12, 10, 8, D[2]); t.r(11, 12, 10, 2, D[4]); return [t], (w, 18), 0
def televisao(c):
    q = []; R = R5(c); w = int(c['largura'])
    for k in range(4):
        t = T(w + 2, 62); t.caixa(1, 36, w, 8, 15, MDE, var(c)); t.r(6, 47, w - 10, 7, MDE[0]); t.r(9, 49, 12, 3, FES[3]); t.r(w // 2 - 6, 34, 13, 5, FES[1]); l = w - 14; t.r(8, 5, l, 30, FES[1]); t.r(8, 5, l, 1, FES[3]); t.r(10, 7, l - 4, 25, ['#2d4c70', '#3a5f7c', '#2a4666', '#46708a'][k]); t.r(10, 24, l - 4, 8, ['#1f3a4a', '#28483f', '#203c4c', '#2e5148'][k]); x = 16 + (k * 5) % (l - 24); t.el(x, 13, 8, 8, CRE[3]); t.r(x + 1, 20, 6, 8, R[2]); [t.r(10, 9 + (k + i * 3) % 22, l - 4, 1, '#ffffff22') for i in range(3)]; q.append(t)
    return q, (w, 14), 5
def geladeira(c): R = R5(c); t = T(32, 68); t.caixa(1, 1, 30, 7, 56, R, None); t.r(1, 28, 30, 2, R[1]); t.r(25, 14, 2, 9, FER[4]); t.r(25, 33, 2, 13, FER[4]); t.r(5, 34, 7, 8, PAP[3]); t.p(8, 34, VRM[3]); t.r(3, 64, 4, 2, FES[1]); t.r(25, 64, 4, 2, FES[1]); return [t], (30, 14), 0
def pia(c): w, R = int(c['largura']), R5(c); t = T(w + 2, 52); t.topo(1, 12, w, 14, FER); t.frente(1, 26, w, 24, R); t.r(1, 26, w, 2, R[1]); n = max(2, w // 24); [(t.painel(3 + i * (w - 4) // n, 30, (w - 4) // n - 2, 17, R), t.r(5 + i * (w - 4) // n, 33, 2, 5, FER[4])) for i in range(n)]; x = w // 2 - 10; t.r(x, 15, 22, 8, FES[1]); t.r(x + 1, 16, 20, 5, FER[1]); t.r(x + 10, 4, 2, 11, FER[4]); t.r(x + 10, 4, 6, 2, FER[4]); t.r(x + 15, 6, 2, 3, FER[3]); return [t], (w, 14), 0
def fogao(c):
    q = []; R = R5(c)
    for k in range(4):
        t = T(40, 54); t.caixa(1, 14, 38, 14, 24, R, None); [(t.el(x, y, 12, 5, FES[1]), t.r(x + 2 + k % 2, y + 1, 7, 1, '#4f8fc8')) for x, y in ((4, 15), (23, 15), (4, 21), (23, 21))]; t.r(6, 34, 28, 12, FES[1]); t.r(7, 35, 26, 9, '#5a2f28'); t.r(9, 41, 22, 2, LAR[2 + k % 2]); [t.r(6 + i * 6, 30, 3, 2, FER[4]) for i in range(5)]; t.r(6, 6, 14, 9, FER[2]); t.r(6, 6, 14, 1, FER[4]); t.r(3, 8, 3, 2, FER[1]); [t.r(10 + (k + i) % 3, 2 - i, 2, 1, '#d8dcd8') for i in range(2)]; q.append(t)
    return q, (38, 14), 6
def luminaria(c): R = R5(c); t = T(22, 58); t.r(10, 16, 2, 36, FES[2]); t.r(4, 52, 14, 4, FES[1]); t.r(4, 52, 14, 1, FES[3]); t.pol([(6, 2), (15, 2), (20, 17), (1, 17)], R[3]); t.r(6, 2, 10, 1, R[4]); t.r(2, 16, 18, 2, AMA[4]); return [t], (12, 6), 0
def tapete(c):
    w, h, R, B = int(c['largura']), int(c['altura']) // 2 + 14, R5(c), rampa5(c['cor2']); t = T(w, h + 4); t.r(0, 2, w, h - 2, R[2]); t.r(3, 5, w - 6, h - 8, B[2]); t.r(5, 7, w - 10, h - 12, R[1]); [t.pol([(x, y - 3), (x + 5, y), (x, y + 3), (x - 5, y)], B[3] if (x // 16 + y // 10) % 2 else R[3]) for x in range(14, w - 10, 16) for y in range(13, h - 8, 10)]; [t.r(x, y, 1, 2, B[3]) for x in range(1, w, 3) for y in (0, h)]; return [t], None, 0
# ---------- instrumentos médicos ----------
def monitor_cardiaco(c):
    q = []; R = R5(c)
    for k in range(8):
        t = T(30, 62); t.r(13, 28, 3, 28, FER[2]); t.r(13, 28, 1, 28, FER[4]); t.r(6, 55, 18, 3, FER[1]); [t.r(x, 57, 4, 3, FES[0]) for x in (4, 22)]; t.r(2, 4, 26, 24, R[2]); t.r(2, 4, 26, 2, R[4]); t.r(2, 26, 26, 2, R[1]); t.r(4, 7, 18, 15, '#0f2420'); P = [0, 0, 0, -1, 0, 5, -5, 2, 0, 0, 0, 0, 0, -1, 0, 5, -5, 2]; [t.p(4 + i, 14 - P[i], '#7ce0a0' if (i - k * 2) % 18 > 4 else '#2c6a50') for i in range(18)]; t.r(5, 19, 5, 1, AMA[3]); t.r(24, 9, 2, 2, VRM[3] if k in (0, 4) else VRM[1]); t.r(24, 14, 2, 2, VER[3]); t.r(24, 19, 2, 2, AZU[3]); q.append(t)
    return q, (20, 9), 8
def microscopio(c): R = R5(c); t = T(26, 32); t.r(4, 26, 18, 4, FES[2]); t.r(4, 26, 18, 1, FES[4]); t.r(16, 9, 4, 17, R[2]); t.r(16, 9, 1, 17, R[4]); t.r(6, 20, 13, 2, FER[3]); t.r(9, 19, 6, 1, VID[3]); t.pol([(7, 4), (11, 2), (16, 12), (12, 14)], R[3]); t.r(6, 2, 6, 3, FES[1]); t.r(11, 14, 4, 4, FER[2]); t.r(20, 17, 3, 3, FER[3]); return [t], (20, 7), 0
def cama_hospital(c): R, D = R5(c), rampa5(c['cor2']); t = T(88, 48); [(t.r(x, 26, 2, 16, FER[2]), t.el(x - 1, 41, 5, 5, FES[1])) for x in (6, 78)]; t.r(3, 22, 82, 5, FER[2]); t.r(3, 22, 82, 1, FER[4]); t.r(5, 11, 78, 12, CRE[3]); t.r(5, 11, 78, 1, CRE[4]); t.r(28, 10, 55, 13, D[2]); t.r(28, 10, 55, 2, D[4]); t.r(28, 21, 55, 2, D[1]); t.r(8, 8, 17, 8, PAP[4]); t.r(8, 15, 17, 1, PAP[1]); t.r(2, 4, 3, 24, R[2]); t.r(2, 4, 1, 24, R[4]); t.r(83, 9, 3, 19, R[2]); t.r(42, 26, 22, 3, FER[1]); return [t], (82, 14), 0
def soro_(c):
    q = []
    for k in range(4): t = T(20, 62); t.r(9, 6, 2, 48, FER[3]); t.r(4, 5, 12, 2, FER[4]); t.r(3, 54, 14, 2, FER[2]); [t.r(x, 56, 3, 3, FES[0]) for x in (3, 14)]; t.r(3, 8, 6, 11, '#dcecec'); t.r(4, 11 + k % 2, 4, 7, rampa5(c['cor'])[3]); t.l([(6, 19), (6, 30 + k), (12, 40)], '#c6dcd8'); t.p(6, 21 + k * 2, PAP[4]); q.append(t)
    return q, (12, 6), 4
def raio_x(c):
    q = []
    for k in range(2): t = T(54, 42); t.r(1, 1, 52, 38, FER[2]); t.r(1, 1, 52, 2, FER[4]); t.r(4, 5, 46, 30, ['#cfe6ea', '#bcd8e0'][k]); [(t.r(x, 7, 20, 26, '#1b2c3c'), t.r(x + 9, 9, 2, 22, '#a9c4cc'), [t.r(x + 4, 11 + i * 4, 12, 1, '#87a5b0') for i in range(5)]) for x in (6, 28)]; q.append(t)
    return q, None, 1
def cilindro(c): R = R5(c); t = T(16, 44); t.r(6, 2, 4, 5, FER[3]); t.r(4, 4, 8, 2, FER[1]); t.r(2, 9, 12, 31, R[2]); t.r(3, 7, 10, 3, R[3]); t.r(3, 9, 2, 30, R[4]); t.r(12, 9, 2, 31, R[1]); t.r(2, 18, 12, 4, PAP[3]); t.r(5, 19, 6, 1, VRM[2]); return [t], (12, 6), 0
def kit(c): R = R5(c); t = T(28, 22); t.caixa(1, 5, 26, 4, 12, R, None); t.r(10, 1, 8, 2, FES[2]); t.r(10, 1, 1, 5, FES[2]); t.r(17, 1, 1, 5, FES[2]); t.r(12, 10, 4, 9, VRM[2]); t.r(9, 13, 10, 3, VRM[2]); return [t], (24, 7), 0
def bandeja_medica(c): t = T(34, 48); [(t.r(x, 16, 2, 26, FER[2]), t.el(x - 1, 41, 4, 4, FES[1])) for x in (4, 27)]; t.r(2, 30, 30, 3, FER[2]); t.r(2, 30, 30, 1, FER[4]); t.r(1, 10, 32, 6, FER[3]); t.r(1, 10, 32, 1, FER[4]); t.r(1, 15, 32, 2, FER[1]); t.r(4, 11, 7, 1, PAP[4]); t.r(4, 13, 9, 1, FES[2]); t.r(16, 8, 4, 5, rampa5(c['cor'])[3]); t.r(22, 7, 3, 6, AMA[3]); t.r(6, 25, 9, 5, PAP[3]); t.r(18, 26, 8, 4, rampa5(c['cor'])[2]); return [t], (28, 8), 0
# ---------- computadores e livros ----------
def computador(c):
    q = []; R = R5(c); r = var(c); L = [r.randint(4, 15) for _ in range(12)]
    for k in range(4): t = T(40, 34); t.r(5, 1, 28, 21, R[2]); t.r(5, 1, 28, 1, R[4]); t.r(7, 3, 24, 16, '#0f2028'); [t.r(9, 5 + i * 2, L[(i + k) % 12], 1, '#6fc7a0' if i % 3 else '#c7dcd0') for i in range(6)]; (k % 2) and t.r(9, 17, 2, 1, '#c7dcd0'); t.r(16, 22, 7, 3, R[1]); t.r(11, 25, 17, 2, R[2]); t.r(3, 28, 25, 4, R[3]); [t.r(5 + i * 3, 29, 2, 1, R[1]) for i in range(7)]; t.r(32, 28, 4, 4, R[3]); t.r(32, 28, 4, 1, R[4]); q.append(t)
    return q, (30, 8), 3
def servidor(c):
    q = []; R = R5(c); r = var(c); P = [[r.random() < .5 for _ in range(24)] for _ in range(4)]
    for k in range(4): t = T(34, 66); t.caixa(1, 1, 32, 6, 57, FES, None); [(t.r(4, 10 + i * 9, 26, 7, FES[0]), t.r(4, 10 + i * 9, 26, 1, FES[3]), [t.r(6 + j * 4, 12 + i * 9, 2, 2, (R[4] if P[k][i * 4 + j] else R[1])) for j in range(4)], t.r(24, 12 + i * 9, 4, 3, FES[2])) for i in range(6)]; q.append(t)
    return q, (32, 13), 4
def livros(c): r = var(c); t = T(26, 24); [(lambda R, d: (t.r(3 + d, 19 - i * 4, 18, 4, R[2]), t.r(3 + d, 19 - i * 4, 18, 1, R[3]), t.r(17 + d, 20 - i * 4, 4, 2, PAP[3])))(rampa5(c['cor']) if i == 1 else r.choice(LIVROS), r.randint(-1, 2)) for i in range(int(c.get('quantidade', 4)))]; return [t], (18, 5), 0
def livro_aberto(c): R = R5(c); t = T(26, 16); t.r(1, 4, 24, 10, R[2]); t.r(2, 3, 11, 9, PAP[3]); t.r(13, 3, 11, 9, PAP[4]); t.r(12, 3, 2, 9, PAP[1]); [t.r(x, 5 + i * 2, 8, 1, PAP[1]) for x in (4, 15) for i in range(3)]; return [t], None, 0
# ---------- veículos ----------
def carro(c):
    R = R5(c); t = T(112, 56); van = c['tipo_v'] in ('van', 'ambulancia'); pol = c['tipo_v'] == 'policia'; tx = c['tipo_v'] == 'taxi'
    if van: t.pol([(4, 8), (78, 8), (96, 24), (107, 28), (107, 44), (4, 44)], R[2]); t.r(5, 8, 73, 3, R[4]); t.pol([(80, 11), (93, 24), (80, 24)], VID[2]); t.pol([(82, 13), (86, 17), (82, 22)], VID[4]); t.r(56, 12, 20, 12, VID[1]); t.r(56, 12, 20, 2, VID[3]); t.r(53, 11, 1, 33, R[1]); t.r(78, 11, 1, 33, R[1])
    else: t.pol([(4, 24), (22, 22), (34, 9), (72, 9), (86, 22), (104, 26), (108, 32), (108, 44), (4, 44)], R[2]); t.pol([(34, 9), (72, 9), (74, 11), (33, 11)], R[4]); t.pol([(27, 22), (36, 12), (52, 12), (52, 22)], VID[1]); t.pol([(56, 12), (71, 12), (81, 22), (56, 22)], VID[1]); t.pol([(37, 13), (43, 13), (34, 21), (29, 21)], VID[3]); t.pol([(60, 13), (66, 13), (60, 21), (56, 21), (56, 18)], VID[3]); t.r(53, 12, 2, 32, R[1]); t.r(5, 24, 100, 2, R[4])
    t.r(4, 36, 104, 3, R[1]); t.r(4, 42, 104, 3, FES[1]); t.r(60, 28, 6, 2, FER[4]); t.r(33, 28, 6, 2, FER[4]); t.r(103, 29, 5, 5, AMA[4]); t.r(4, 28, 4, 6, VRM[3])
    if van and c['tipo_v'] == 'ambulancia': t.r(4, 27, 104, 4, VRM[2]); t.r(26, 14, 5, 15, VRM[2]); t.r(21, 19, 15, 5, VRM[2]); t.r(66, 4, 12, 4, VRM[3]); t.r(66, 4, 6, 4, AZU[3])
    if pol: t.r(4, 30, 100, 8, PAP[3]); t.texto(38, 32, 'POLICIA', AZU[1]); t.r(48, 5, 7, 4, VRM[3]); t.r(55, 5, 7, 4, AZU[3])
    if tx: t.r(46, 3, 18, 6, AMA[3]); t.texto(48, 4, 'TAXI', FES[0])
    for x in (16, 80): t.el(x, 34, 19, 19, FES[0]); t.el(x + 4, 38, 11, 11, FER[2]); t.el(x + 7, 41, 5, 5, FER[4])
    if c.get('lado') == 'esquerda' and not (pol or tx): t.im = t.im.transpose(0); t.d = ImageDraw.Draw(t.im)
    return [t], (102, 16), 0
def bicicleta(c): R = R5(c); t = T(46, 34); [(t.el(x, 14, 17, 17, FES[0]), t.im.paste((0, 0, 0, 0), (x + 3, 17, x + 14, 28)), t.el(x + 7, 21, 3, 3, FER[3])) for x in (1, 27)]; t.l([(9, 22), (18, 10), (32, 10), (22, 23), (9, 22)], R[3], 2); t.l([(18, 10), (22, 23)], R[3], 2); t.l([(35, 22), (31, 6)], R[2], 2); t.r(14, 6, 9, 3, FES[1]); t.l([(28, 5), (34, 4)], FER[4], 2); return [t], (38, 6), 0
def bote(c): R = R5(c); t = T(76, 32); t.pol([(2, 8), (74, 8), (64, 26), (12, 26)], R[2]); t.pol([(2, 8), (74, 8), (72, 12), (5, 12)], R[4]); t.pol([(8, 11), (68, 11), (63, 16), (13, 16)], R[0]); [t.r(x, 10, 5, 7, MAD[3]) for x in (24, 46)]; t.r(9, 20, 58, 1, R[1]); t.l([(14, 4), (38, 14)], MAD[3], 2); return [t], (68, 12), 0
# ---------- esporte ----------
def bola_(c): R = R5(c); q = []; [(lambda t: (t.el(1, 1, 11, 11, R[2]), t.el(2, 1, 7, 6, R[3]), t.p(4, 3, R[4]), t.l([(6, 1), (6 + [0, 2, 0, -2][k], 11)], R[0]), t.l([(1, 6 + [0, 1, 0, -1][k]), (11, 6)], R[0]), q.append(t)))(T(13, 13)) for k in range(4)]; return q, (8, 4), 0
def gol(c): R = R5(c); t = T(98, 58); [t.l([(8 + i * 5, 6), (3 + i * 5, 50)], PAP[3] + '66') for i in range(18)]; [t.l([(6, 10 + i * 5), (92, 10 + i * 5)], PAP[3] + '66') for i in range(9)]; t.r(4, 3, 90, 4, R[4]); t.r(4, 6, 90, 1, R[2]); t.r(4, 3, 4, 52, R[4]); t.r(90, 3, 4, 52, R[4]); t.r(7, 7, 1, 48, R[2]); t.r(93, 7, 1, 48, R[2]); return [t], (92, 6), 0
def trofeu(c): R = R5(c); t = T(20, 28); t.r(5, 2, 10, 10, R[2]); t.r(5, 2, 3, 10, R[4]); t.r(4, 1, 12, 2, R[3]); t.d.arc((1, 3, 7, 10), 90, 270, R[3]); t.d.arc((13, 3, 19, 10), 270, 90, R[3]); t.r(7, 12, 6, 3, R[2]); t.r(9, 15, 2, 5, R[1]); t.r(4, 20, 12, 6, MDE[2]); t.r(4, 20, 12, 1, MDE[4]); t.r(7, 22, 6, 2, R[3]); return [t], (12, 5), 0
def prancha(c): R, B = R5(c), rampa5(c['cor2']); t = T(16, 64); t.pol([(8, 1), (13, 10), (14, 30), (12, 54), (8, 62), (4, 54), (2, 30), (3, 10)], R[3]); t.r(7, 3, 2, 58, R[1]); t.r(3, 22, 11, 5, B[2]); t.r(3, 30, 11, 2, B[3]); t.l([(4, 12), (3, 40)], R[4]); return [t], (10, 5), 0
# ---------- rua ----------
def poste(c):
    R = R5(c); t = T(40, 104); t.r(18, 14, 4, 84, R[2]); t.r(18, 14, 1, 84, R[4]); t.r(21, 14, 1, 84, R[0]); t.r(14, 96, 12, 6, R[1]); t.r(14, 96, 12, 1, R[3]); t.l([(20, 14), (24, 8), (32, 7)], R[2], 3); t.r(26, 5, 12, 4, R[1]); t.r(27, 9, 10, 2, AMA[4]); return [t], (8, 6), 0
def semaforo(c):
    q = []
    for k in range(3): t = T(22, 92); t.r(9, 34, 4, 54, FES[2]); t.r(9, 34, 1, 54, FES[4]); t.r(6, 86, 10, 5, FES[1]); t.r(4, 2, 14, 34, FES[1]); t.r(4, 2, 14, 1, FES[3]); [t.el(7, 5 + i * 10, 8, 8, C[3] if i == k else C[0]) for i, C in enumerate((VRM, AMA, FO2))]; q.append(t)
    return q, (8, 5), .5
def placa_rua(c): R = R5(c); s = texto_(c['texto'], 14); w = max(26, largura(s) + 12); t = T(w + 2, 60); t.r(w // 2, 18, 3, 40, FER[2]); t.r(w // 2, 18, 1, 40, FER[4]); t.r(1, 3, w, 17, R[2]); t.r(1, 3, w, 1, R[4]); t.r(3, 5, w - 4, 13, R[3]); t.r(4, 6, w - 6, 11, R[2]); t.texto(1 + (w - largura(s)) // 2, 9, s, PAP[4]); return [t], (6, 5), 0
def letreiro(c):
    s = texto_(c['texto'], 18); w = largura(s) + 18; q = []
    for k in range(2): t = T(w + 2, 24); t.r(1, 1, w, 22, FES[1]); t.r(1, 1, w, 1, FES[3]); R = R5(c); t.r(3, 4, w - 4, 16, R[1]); t.texto(1 + (w - largura(s)) // 2, 10, s, R[4] if k == 0 else '#ffffff'); [t.p(4 + i * 4, 3 + 17 * (i % 2), AMA[4 if (i + k) % 2 else 2]) for i in range((w - 4) // 4)]; q.append(t)
    return q, None, 2
def hidrante(c): R = R5(c); t = T(18, 28); t.r(5, 8, 8, 16, R[2]); t.r(5, 8, 2, 16, R[4]); t.r(4, 5, 10, 3, R[3]); t.r(7, 2, 4, 3, R[2]); t.r(2, 12, 14, 5, R[2]); t.r(2, 12, 14, 1, R[4]); t.r(3, 24, 12, 3, R[1]); return [t], (12, 5), 0
def maquina(c):
    q = []; R = R5(c); r = var(c); K = [r.choice([VRM, AZU, AMA, VER, LAR])[3] for _ in range(20)]
    for k in range(2): t = T(38, 68); t.caixa(1, 1, 36, 6, 59, R, None); t.r(4, 10, 22, 36, VID[0]); [(t.r(6 + j * 5, 13 + i * 8, 3, 5, K[i * 4 + j]), t.p(6 + j * 5, 13 + i * 8, PAP[4])) for i in range(4) for j in range(4)]; t.l([(6, 40), (18, 12)], VID[3]); t.r(28, 14, 6, 10, FES[1]); t.r(29, 16, 4, 2, [AMA, VER][k][3]); t.r(6, 51, 18, 8, FES[0]); t.r(4, 7, 30, 2, [R[4], AMA[4]][k]); q.append(t)
    return q, (36, 13), 1.5
def lixeira(c): R = R5(c); t = T(20, 30); t.r(3, 8, 14, 20, R[2]); t.r(3, 8, 3, 20, R[3]); t.r(14, 8, 3, 20, R[1]); t.r(2, 4, 16, 5, R[3]); t.r(2, 4, 16, 1, R[4]); t.r(6, 6, 8, 2, FES[0]); [t.r(8 + i * 3, 12, 1, 13, R[1]) for i in range(2)]; return [t], (14, 7), 0
def banco(c): w, R = int(c['largura']), R5(c); r = var(c); t = T(w + 2, 32); [(t.r(1, 2 + i * 5, w, 4, R[3]), t.r(1, 2 + i * 5, w, 1, R[4]), t.r(1, 5 + i * 5, w, 1, R[1])) for i in range(2)]; [(t.r(1, 14 + i * 4, w, 3, R[3]), t.r(1, 14 + i * 4, w, 1, R[4])) for i in range(2)]; t.r(1, 21, w, 2, R[1]); [t.r(x, 22, 4, 9, FES[1]) for x in (5, w - 8)]; return [t], (w, 11), 0
def cerca(c): w, R = int(c['largura']), R5(c); r = var(c); t = T(w + 2, 32); [t.r(1, y, w, 4, R[2]) or t.r(1, y, w, 1, R[4]) for y in (9, 20)]; [(t.r(x, 4, 5, 26, R[3]), t.r(x, 4, 1, 26, R[4]), t.r(x + 4, 4, 1, 26, R[1]), t.r(x + 1, 3, 3, 1, R[4])) for x in range(1, w - 3, 10)]; return [t], (w, 6), 0
def ponto_onibus(c): R = R5(c); t = T(96, 76); [t.r(x, 14, 3, 58, FER[2]) or t.r(x, 14, 1, 58, FER[4]) for x in (4, 89)]; t.r(1, 6, 94, 8, R[2]); t.r(1, 6, 94, 2, R[4]); t.r(1, 13, 94, 1, R[0]); t.r(8, 18, 54, 34, VID[2] + 'aa'); t.l([(12, 48), (34, 20)], VID[4] + 'aa', 2); t.r(66, 18, 20, 34, FES[1]); t.r(68, 20, 16, 30, rampa5(c['cor2'])[2]); t.el(71, 24, 10, 10, AMA[3]); t.r(70, 38, 12, 1, PAP[3]); t.r(70, 41, 9, 1, PAP[3]); t.r(10, 56, 50, 4, MAD[3]); t.r(10, 56, 50, 1, MAD[4]); [t.r(x, 60, 3, 11, FES[1]) for x in (14, 53)]; return [t], (90, 10), 0
# ---------- natureza ----------
def arvore(c):
    r = var(c); g = {'pequena': .7, 'media': 1, 'grande': 1.25}[c['tamanho']]; w, h = int(84 * g), int(104 * g); t = T(w + 8, h + 6); x = w // 2 + 4; F = rampa5(c['cor']); b = int(6 * g)
    t.pol([(x - b, h), (x - b + 3, h - int(34 * g)), (x + b - 3, h - int(34 * g)), (x + b, h)], MDE[2]); t.r(x - b + 2, h - int(32 * g), 2, int(30 * g), MDE[3]); t.r(x + b - 4, h - int(32 * g), 2, int(31 * g), MDE[1]); [t.l([(x, h - int(30 * g)), (x + d * int(18 * g), h - int(50 * g))], MDE[2], 4) for d in (-1, 1)]; [t.pol([(x + d * b, h), (x + d * (b + 5), h + 1), (x + d * 2, h - 5)], MDE[2]) for d in (-1, 1)]
    [folhagem(t, x + int(dx * g), int(dy * g), int(rx * g), int(ry * g), F, r) for dx, dy, rx, ry in ((-20, 50, 21, 16), (21, 52, 20, 15), (0, 56, 24, 15), (-12, 30, 22, 17), (14, 28, 22, 18), (0, 16, 18, 14))]; return [t], (int(14 * g), 8), 0
def pinheiro(c):
    r = var(c); g = {'pequena': .7, 'media': 1, 'grande': 1.25}[c['tamanho']]; w, h = int(60 * g), int(112 * g); t = T(w + 6, h + 4); x = w // 2 + 3; F = rampa5(c['cor']); t.r(x - 4, h - 20, 8, 20, MDE[2]); t.r(x - 4, h - 20, 2, 20, MDE[3]); t.r(x + 2, h - 20, 2, 20, MDE[1])
    for i in range(6):
        y = h - 14 - int(i * 16 * g); l = int((28 - i * 4.3) * g); a = int(26 * g); t.pol([(x, y - a), (x + l, y), (x - l, y)], F[1]); t.pol([(x - 1, y - a), (x + l // 3, y - 5), (x - l + 3, y - 2)], F[2])
        for _ in range(l * 2): k = r.random(); px = x + int(r.uniform(-1, 1) * l * k); py = y - int((1 - k) * a); t.l([(px, py), (px - (1 if px < x else -1), py + 3)], F[3] if px < x - 2 else F[1] if px > x + 4 else F[2])
        for j in range(-l, l, 4): t.l([(x + j, y - 1), (x + j - 1, y + 2)], F[1])
    return [t], (12, 7), 0
def coqueiro(c):
    r = var(c); q = []; F = rampa5(c['cor'])
    for k in range(4):
        v = [0, 1, 2, 1][k]; t = T(92, 104); pts = [(46 + int(10 * math.sin(i / 22 * 1.5)) - 8 + v * i // 26, 102 - i * 3) for i in range(24)]
        for i, (x, y) in enumerate(pts): t.r(x - 3, y - 3, 7 - i // 10, 4, TRR[2]); t.r(x - 3, y - 3, 2, 3, TRR[3]); t.r(x - 3, y, 7 - i // 10, 1, TRR[1])
        X, Y = pts[-1]; [t.el(X - 5 + i * 5, Y - 1, 6, 6, MDE[2 + i % 2]) for i in range(3)]
        for a in (-172, -148, -112, -68, -32, -8, 18, 162):
            A = math.radians(a + v * 1.6); L = 38; P = [(X + math.cos(A) * L * s, Y - 2 + math.sin(A) * L * .62 * s + 17 * s * s) for s in [i / 9 for i in range(10)]]; t.l([(int(u), int(w)) for u, w in P], F[1], 3)
            for i, (u, w) in enumerate(P[1:]): l = 9 - abs(i - 3); t.l([(u, w), (u - 2 * math.copysign(1, math.cos(A)), w + l)], F[2 if math.sin(A) > -.2 else 3], 2); t.l([(u, w), (u + math.copysign(3, math.cos(A)), w - l // 3)], F[4 if i % 2 else 3])
        q.append(t)
    return q, (12, 6), 3
def arbusto(c): r = var(c); g = {'pequena': .7, 'media': 1, 'grande': 1.3}[c['tamanho']]; w, h = int(46 * g), int(30 * g); t = T(w + 6, h + 6); F = rampa5(c['cor']); folhagem(t, w // 2 + 3, h // 2 + 4, w // 2, h // 2, F, r); [t.r(r.randint(8, w - 6), r.randint(6, h - 6), 2, 2, rampa5(c['cor2'])[3]) for _ in range(int(7 * g))]; return [t], (int(w * .8), 8), 0
def pedra(c):
    r = var(c); g = {'pequena': .6, 'media': 1, 'grande': 1.6}[c['tamanho']]; R = R5(c); w, h = int(36 * g), int(24 * g); t = T(w + 4, h + 4); P = lambda L: [(2 + int(a * w), 2 + int(b * h)) for a, b in L]; j = lambda: r.uniform(-.05, .05)
    t.pol(P([(.02, .86), (.06, .45 + j()), (.24, .14 + j()), (.52, .02), (.8, .16 + j()), (.97, .55 + j()), (.98, .9), (.7, 1), (.2, 1)]), R[2]); t.pol(P([(.1, .5), (.26, .18), (.52, .06), (.74, .18), (.5, .36), (.24, .46)]), R[4]); t.pol(P([(.74, .18), (.94, .55), (.96, .88), (.7, .96), (.6, .5)]), R[1]); t.l(P([(.5, .36), (.58, .62), (.5, .9)]), R[1]); t.grao(int(w * .15), int(h * .5), int(w * .4), int(h * .4), R[3], int(8 * g), r, (2, 5)); [t.r(2 + r.randrange(int(w * .7)) + 2, h - r.randint(0, 3), 3, 2, FOL[2]) for _ in range(int(4 * g))]; return [t], (int(w * .9), int(9 * g)), 0
def tronco(c): R = rampa5(c['cor']) if c.get('cor') else MAD; r = var(c); t = T(68, 24); t.r(8, 5, 52, 15, R[2]); t.r(8, 5, 52, 4, R[3]); t.r(8, 17, 52, 3, R[1]); t.grao(10, 7, 46, 11, R[1], 16, r, (5, 16)); t.el(2, 4, 13, 17, R[4]); t.d.ellipse((5, 8, 11, 16), None, R[2]); t.p(8, 12, R[1]); t.r(30, 3, 12, 3, FOL[3]); t.r(33, 2, 6, 1, FOL[4]); return [t], (58, 9), 0
def flores(c): r = var(c); t = T(34, 18); R = R5(c); [(t.l([(x, 16), (x + d, 16 - h)], FOL[2]), t.r(x + d - 1, 14 - h, 3, 3, R[3]), t.p(x + d, 15 - h, AMA[4])) for x, d, h in [(r.randint(3, 30), r.randint(-1, 1), r.randint(5, 10)) for _ in range(9)]]; [t.l([(x, 16), (x + r.choice([-2, 2]), 11)], FOL[3]) for x in range(3, 32, 3)]; return [t], None, 0
def fogueira(c):
    q = []; r = var(c)
    for k in range(6):
        t = T(36, 44); [t.el(x, y, 7, 5, PED[2 + i % 2]) for i, (x, y) in enumerate(((3, 34), (9, 38), (16, 39), (23, 37), (27, 33), (6, 30), (24, 30)))]; t.l([(9, 36), (26, 29)], MDE[2], 4); t.l([(9, 29), (26, 36)], MDE[3], 4)
        for R, e in ((LAR[2], 1), (LAR[3], .72), (AMA[3], .5), (AMA[4], .28)): s = math.sin(k * math.tau / 6); t.pol([(18 - 9 * e, 32), (18 - 10 * e, 24 + s), (18 - 5 * e + s, 16 + (1 - e) * 12), (18 + 2 * s, 4 + (1 - e) * 24 + abs(s) * 2), (18 + 5 * e + s, 15 + (1 - e) * 12), (18 + 10 * e, 24 - s), (18 + 9 * e, 32)], R)
        t.p(12 + (k * 5) % 13, 10 - k, AMA[4]); t.p(22 - (k * 3) % 9, 6 - k // 2, LAR[3]); q.append(t)
    return q, (26, 10), 9
def barraca(c): R, B = R5(c), rampa5(c['cor2']); t = T(82, 56); t.pol([(40, 3), (78, 50), (4, 50)], R[2]); t.pol([(40, 3), (62, 10), (78, 50), (56, 50)], R[1]); t.pol([(40, 3), (4, 50), (20, 50)], R[3]); t.pol([(39, 16), (52, 50), (27, 50)], B[0]); t.pol([(39, 16), (27, 50), (33, 50)], B[2]); t.l([(40, 3), (4, 50)], R[4]); t.l([(4, 50), (0, 54)], PAP[2]); t.l([(78, 50), (81, 54)], PAP[2]); return [t], (74, 18), 0
def guarda_sol(c): R, B = R5(c), rampa5(c['cor2']); t = T(66, 66); t.r(32, 18, 2, 44, PAP[2]); t.r(32, 18, 1, 44, PAP[4]); t.pol([(33, 2), (52, 7), (64, 20), (2, 20), (14, 7)], R[2]); [t.pol([(33, 2), (a, 20), (a + 12, 20)], B[3]) for a in (8, 34)]; t.pol([(33, 2), (14, 7), (2, 20), (8, 20)], R[3]); t.r(2, 20, 62, 2, R[1]); return [t], (8, 5), 0
def toalha(c): R, B = R5(c), rampa5(c['cor2']); t = T(52, 24); t.pol([(6, 2), (50, 2), (45, 21), (1, 21)], R[3]); [t.pol([(6 + a, 2), (12 + a, 2), (7 + a, 21), (1 + a, 21)], B[3]) for a in (8, 24, 38)]; return [t], None, 0
def boia_mar(c):
    q = []
    for k in range(4): t = T(26, 42); y = [0, 1, 2, 1][k]; R = R5(c); t.r(11, 4 + y, 3, 12, FES[2]); t.r(9, 1 + y, 7, 5, AMA[4 if k % 2 else 3]); t.pol([(6, 16 + y), (19, 16 + y), (23, 34), (2, 34)], R[2]); t.pol([(6, 16 + y), (10, 16 + y), (7, 34), (2, 34)], R[4]); t.r(4, 24 + y, 18, 4, PAP[3]); t.r(1, 34, 24, 2, '#cfe4e4'); t.r(4 + k, 37, 14, 1, '#7fa6bd'); q.append(t)
    return q, (18, 8), 3
# ---------- decoração, portas e outros ----------
def quadro(c):
    w, h = 40, 30; R, B = R5(c), rampa5(c['cor2']); r = var(c); t = T(w, h); t.r(0, 0, w, h, R[1]); t.r(0, 0, w, 1, R[4]); t.r(2, 2, w - 4, h - 4, R[3]); t.r(4, 4, w - 8, h - 8, B[4]); m = int(c.get('semente', 1)) % 3
    if m == 0: t.r(4, 16, 32, 10, B[1]); t.pol([(4, 18), (14, 8), (22, 18)], B[2]); t.pol([(16, 18), (27, 10), (36, 18)], B[1]); t.el(26, 6, 5, 5, AMA[3])
    elif m == 1: t.r(4, 15, 32, 11, AZU[2]); [t.r(r.randint(5, 28), 17 + i * 3, 6, 1, AZU[4]) for i in range(3)]; t.pol([(14, 15), (26, 15), (23, 19), (16, 19)], MDE[2]); t.r(19, 7, 1, 8, MDE[1]); t.pol([(20, 7), (26, 14), (20, 14)], PAP[4])
    else: t.r(4, 4, 32, 22, B[0]); t.el(14, 6, 11, 12, CRE[2]); t.r(11, 18, 17, 8, B[2]); t.r(14, 5, 11, 5, MDE[1])
    return [t], None, 0
def planta(c): r = var(c); t = T(34, 46); R = R5(c); t.pol([(9, 30), (25, 30), (23, 44), (11, 44)], R[2]); t.r(8, 28, 18, 4, R[3]); t.r(8, 28, 18, 1, R[4]); [t.l([(17, 28), (17 + int(a * .6), 28 - int(h * .7)), (17 + a, 30 - h)], FOL[2 + i % 3], 3) for i, (a, h) in enumerate(((-14, 18), (13, 20), (-8, 26), (9, 27), (0, 29), (-15, 9), (15, 10)))]; return [t], (16, 7), 0
def porta(c):
    q = []; R = R5(c); e = c['estilo']
    for k in range(5):
        t = T(48, 66); t.r(2, 2, 44, 62, R[1]); t.r(2, 2, 44, 2, R[3]); t.r(5, 5, 38, 59, '#120e18'); a = k / 4; w = max(5, int(36 * (1 - a * .82)))
        if e == 'correr': [(t.r(6 + i * (18 + int(17 * a)) - (int(17 * a) if not i else 0), 6, 18, 58, R[2])) for i in (0, 1)]; t.im.paste((0, 0, 0, 0), (0, 0, 2, 66)); [t.r(x, y, 3, 62, R[1]) for x, y in ((2, 2), (43, 2))]
        else:
            t.r(6, 6, w, 58, R[2]); t.r(6, 6, 1, 58, R[4]); t.r(5 + w, 6, 2, 58, R[0])
            if w > 14:
                if e == 'grade': t.r(6, 6, w, 58, '#120e18'); [t.r(x, 6, 2, 58, FER[3]) for x in range(7, 6 + w, 5)]; [t.r(6, y, w, 3, FER[2]) for y in (6, 34, 61)]
                elif e == 'vidro': t.r(9, 10, w - 6, 48, VID[2]); t.l([(12, 50), (12 + w // 3, 14)], VID[4], 2)
                else: t.painel(10, 11, w - 8, 20, R); t.painel(10, 37, w - 8, 22, R)
                t.r(w, 34, 3, 4, AMA[3])
        q.append(t)
    return q, None, 0
def placa(c): R = R5(c); s = texto_(c['texto'], 22); w = largura(s) + 14; t = T(w + 2, 15); t.placa(w // 2 + 1, 1, s, R, w); return [t], None, 0
def caixote(c): R = R5(c); r = var(c); t = T(36, 40); t.caixa(1, 4, 34, 11, 24, R, r); t.r(1, 15, 34, 3, R[3]); t.r(1, 36, 34, 3, R[1]); t.l([(3, 35), (32, 19)], R[1], 3); t.l([(3, 34), (32, 18)], R[3]); [t.r(x, 15, 3, 24, R[3]) for x in (1, 32)]; return [t], (34, 13), 0
def bau(c):
    q = []
    for k in range(4): t = T(38, 40); R = R5(c); y = 16; t.r(2, y + 6, 34, 16, R[2]); t.r(2, y + 6, 34, 1, R[4]); t.r(2, y + 18, 34, 4, R[1]); h = [10, 8, 5, 4][k]; b = y + 6 - k * 4; (k and t.r(4, b, 30, k * 4 + 1, '#1a1216')); (k > 1 and t.r(8, y + 3, 20, 3, AMA[3])); t.r(2, b - h, 34, h, R[3]); t.r(2, b - h, 34, 2, R[4]); [t.r(x, y + 6, 3, 16, FER[2]) for x in (6, 29)]; [t.r(x, b - h, 3, h, FER[3]) for x in (6, 29)]; t.r(16, y + 6, 6, 6, AMA[3]); t.r(18, y + 8, 2, 3, FES[0]); q.append(t)
    return q, (34, 12), 0
def cofre(c): R = R5(c); t = T(36, 42); t.caixa(1, 2, 34, 8, 30, R, None); t.painel(4, 13, 27, 24, R); t.d.ellipse((12, 18, 24, 30), FER[2], FER[4]); t.l([(18, 19), (18, 29)], FER[4]); t.l([(13, 24), (23, 24)], FER[4]); t.r(27, 21, 2, 7, AMA[3]); return [t], (34, 12), 0
def relogio(c):
    q = []
    for k in range(8): R = R5(c); t = T(22, 22); t.el(1, 1, 20, 20, R[1]); t.el(2, 2, 18, 18, PAP[4]); [t.p(int(10.5 + 7.5 * math.sin(i * math.pi / 6)), int(10.5 - 7.5 * math.cos(i * math.pi / 6)), FES[1]) for i in range(12)]; t.l([(10, 10), (13, 14)], FES[0], 2); t.l([(10, 10), (10, 5)], FES[1]); t.l([(10, 10), (int(10.5 + 6 * math.sin(k * math.pi / 4)), int(10.5 - 6 * math.cos(k * math.pi / 4)))], VRM[2]); q.append(t)
    return q, None, 1
def lousa(c): w, R = int(c['largura']) + 20, R5(c); t = T(w, 42); t.r(0, 0, w, 40, MAD[2]); t.r(0, 0, w, 1, MAD[4]); t.r(3, 3, w - 6, 33, R[1]); t.grao(5, 5, w - 10, 28, R[2], w // 3, var(c), (4, 14)); s = texto_(c['texto'], 16); t.texto(8, 9, s, PAP[3]); [t.r(8, 18 + i * 5, w // 2 - i * 9, 1, PAP[1]) for i in range(3)]; t.d.arc((w - 32, 10, w - 14, 28), 0, 360, PAP[2]); t.l([(w - 23, 19), (w - 15, 13)], PAP[2]); t.r(3, 37, w - 6, 2, MAD[3]); t.r(12, 36, 5, 2, PAP[4]); return [t], None, 0
def carteira(c): R = R5(c); t = T(36, 40); t.r(4, 22, 3, 16, FER[2]); t.r(28, 22, 3, 16, FER[2]); t.r(4, 30, 26, 2, FER[1]); t.topo(1, 8, 34, 12, R, var(c)); t.r(1, 20, 34, 3, R[1]); t.r(8, 10, 12, 7, PAP[4]); t.r(10, 12, 7, 1, PAP[1]); t.r(10, 14, 5, 1, PAP[1]); t.l([(24, 11), (29, 15)], AMA[3]); return [t], (32, 12), 0
def chuveiro(c):
    q = []
    for k in range(4): t = T(30, 66); t.r(13, 3, 3, 22, FER[3]); t.r(6, 3, 10, 3, FER[4]); t.r(2, 6, 11, 3, FER[2]); [t.r(3 + i * 3, 11 + (k * 9 + i * 13) % 44, 1, 6, '#a8cfd8') for i in range(4)]; t.r(1, 60, 28, 4, R5(c)[2]); t.r(1, 60, 28, 1, R5(c)[4]); q.append(t)
    return q, (22, 8), 9
def vaso_sanitario(c): R = R5(c); t = T(24, 36); t.r(4, 2, 16, 13, R[3]); t.r(4, 2, 16, 2, R[4]); t.r(4, 14, 16, 1, R[1]); t.el(3, 14, 18, 14, R[4]); t.el(6, 17, 12, 8, VID[2]); t.r(7, 26, 10, 8, R[2]); t.r(17, 5, 3, 1, FER[2]); return [t], (18, 12), 0
def bilhar(c): R = R5(c); t = T(92, 56); [t.r(x, 38, 6, 16, MDE[1]) for x in (6, 80)]; t.r(1, 6, 90, 34, MAD[2]); t.r(1, 6, 90, 1, MAD[4]); t.r(5, 10, 82, 24, R[2]); t.r(5, 10, 82, 2, R[1]); t.r(1, 36, 90, 6, MAD[1]); [t.el(x, y, 5, 4, FES[0]) for x in (3, 43, 84) for y in (8, 32)]; [(t.el(x, y, 4, 4, C[3]), t.p(x + 1, y + 1, PAP[4])) for x, y, C in ((26, 18, VRM), (34, 24, AMA), (52, 16, AZU), (60, 26, CRE), (30, 28, ROX))]; t.l([(48, 32), (80, 15)], MAD[4]); return [t], (88, 26), 0


def texto_(s, n): return ''.join(ch for ch in str(s or 'CCA').upper() if ch == ' ' or ch in LETRAS or ch in ACENTO)[:n].replace(' ', ' ') if ' ' in LETRAS else ''.join(ch if ch in LETRAS or ch in ACENTO else '' for ch in str(s or 'CCA').upper())[:n]
C_ = lambda p='madeira': dict(tipo='cor', nome='Cor', padrao=p); C2 = lambda p='vermelho', n='Segunda cor': dict(tipo='cor', nome=n, padrao=p); LG = lambda a, b, p: dict(tipo='num', nome='Largura', min=a, max=b, padrao=p); AL = lambda a, b, p: dict(tipo='num', nome='Altura', min=a, max=b, padrao=p); TX = lambda p: dict(tipo='texto', nome='Texto', padrao=p); TM = lambda *l: dict(tipo='lista', nome='Tamanho', opcoes={k: v for k, v in l}, padrao=l[min(1, len(l) - 1)][0]); PMG = TM(('pequena', 'Pequena'), ('media', 'Média'), ('grande', 'Grande'))
MODELOS = {   # id: (nome, categoria, função, opções, ação padrão para o jogador)
    'mesa': ('Mesa', 'Móveis', mesa, dict(cor=C_(), largura=LG(34, 130, 72)), ''), 'escrivaninha': ('Escrivaninha', 'Móveis', escrivaninha, dict(cor=C_(), cor2=C2(), largura=LG(56, 120, 78)), 'OLHAR'), 'estante': ('Estante', 'Móveis', estante, dict(cor=C_('madeira_escura'), cor2=C2('vermelho', 'Cor dos livros'), largura=LG(30, 110, 60), altura=AL(34, 72, 62)), 'LER'), 'armario': ('Armário', 'Móveis', armario, dict(cor=C_('madeira_escura'), largura=LG(30, 80, 46), altura=AL(44, 72, 62)), 'ABRIR'),
    'cama': ('Cama', 'Móveis', cama, dict(cor=C_('madeira_escura'), cor2=C2('azul', 'Cor da coberta'), tamanho=TM(('solteiro', 'Solteiro'), ('casal', 'Casal'))), ''), 'sofa': ('Sofá', 'Móveis', sofa, dict(cor=C_('turquesa'), cor2=C2('laranja', 'Cor da almofada'), largura=LG(36, 110, 78)), ''), 'televisao': ('Televisão', 'Móveis', televisao, dict(cor=C_('vermelho'), largura=LG(48, 90, 64)), 'LIGAR'), 'geladeira': ('Geladeira', 'Móveis', geladeira, dict(cor=C_('creme')), 'ABRIR'), 'pia': ('Pia de cozinha', 'Móveis', pia, dict(cor=C_('turquesa'), largura=LG(44, 120, 74)), ''), 'fogao': ('Fogão', 'Móveis', fogao, dict(cor=C_('creme')), ''), 'carteira': ('Carteira escolar', 'Móveis', carteira, dict(cor=C_()), 'OLHAR'),
    'monitor_cardiaco': ('Monitor cardíaco', 'Instrumentos médicos', monitor_cardiaco, dict(cor=C_('creme')), 'OLHAR'), 'microscopio': ('Microscópio', 'Instrumentos médicos', microscopio, dict(cor=C_('creme')), 'OLHAR'), 'cama_hospital': ('Cama de hospital', 'Instrumentos médicos', cama_hospital, dict(cor=C_('aco'), cor2=C2('turquesa', 'Cor da coberta')), ''), 'soro': ('Suporte de soro', 'Instrumentos médicos', soro_, dict(cor=C_('turquesa')), ''), 'raio_x': ('Negatoscópio (raio X)', 'Instrumentos médicos', raio_x, dict(cor=C_('aco')), 'OLHAR'), 'cilindro': ('Cilindro de oxigênio', 'Instrumentos médicos', cilindro, dict(cor=C_('verde')), ''), 'kit': ('Maleta de primeiros socorros', 'Instrumentos médicos', kit, dict(cor=C_('creme')), 'PEGAR'), 'bandeja_medica': ('Carrinho de instrumentos', 'Instrumentos médicos', bandeja_medica, dict(cor=C_('turquesa')), 'OLHAR'),
    'computador': ('Computador', 'Computadores e livros', computador, dict(cor=C_('aco')), 'USAR'), 'servidor': ('Servidor', 'Computadores e livros', servidor, dict(cor=C_('folha_fria')), 'USAR'), 'livros': ('Pilha de livros', 'Computadores e livros', livros, dict(cor=C_('vermelho'), quantidade=dict(tipo='num', nome='Quantidade', min=1, max=5, padrao=4)), 'LER'), 'livro_aberto': ('Livro aberto', 'Computadores e livros', livro_aberto, dict(cor=C_('vermelho')), 'LER'), 'lousa': ('Lousa', 'Computadores e livros', lousa, dict(cor=C_('verde'), texto=TX('AULA'), largura=LG(60, 130, 90)), 'LER'),
    'carro': ('Carro', 'Veículos', carro, dict(cor=C_('vermelho'), tipo_v=dict(tipo='lista', nome='Modelo', opcoes=dict(sedan='Sedã', van='Van', ambulancia='Ambulância', policia='Viatura', taxi='Táxi'), padrao='sedan'), lado=dict(tipo='lista', nome='Virado para', opcoes=dict(direita='Direita', esquerda='Esquerda'), padrao='direita')), 'ENTRAR'), 'bicicleta': ('Bicicleta', 'Veículos', bicicleta, dict(cor=C_('vermelho')), 'PEGAR'), 'bote': ('Bote', 'Veículos', bote, dict(cor=C_('madeira')), 'ENTRAR'),
    'bola': ('Bola', 'Esporte', bola_, dict(cor=C_('laranja')), 'PEGAR'), 'gol': ('Gol', 'Esporte', gol, dict(cor=C_('papel')), ''), 'trofeu': ('Troféu', 'Esporte', trofeu, dict(cor=C_('amarelo')), 'OLHAR'), 'prancha': ('Prancha de surfe', 'Esporte', prancha, dict(cor=C_('creme'), cor2=C2('turquesa')), 'PEGAR'), 'bilhar': ('Mesa de bilhar', 'Esporte', bilhar, dict(cor=C_('verde')), 'JOGAR'),
    'poste': ('Poste de luz', 'Rua', poste, dict(cor=C_('ferro')), ''), 'semaforo': ('Semáforo', 'Rua', semaforo, dict(), ''), 'placa_rua': ('Placa de rua', 'Rua', placa_rua, dict(cor=C_('azul'), texto=TX('RUA 17')), 'LER'), 'letreiro': ('Letreiro', 'Rua', letreiro, dict(cor=C_('vermelho'), texto=TX('BAR')), ''), 'hidrante': ('Hidrante', 'Rua', hidrante, dict(cor=C_('vermelho')), ''), 'maquina': ('Máquina de vendas', 'Rua', maquina, dict(cor=C_('vermelho')), 'USAR'), 'lixeira': ('Lixeira', 'Rua', lixeira, dict(cor=C_('verde')), 'OLHAR'), 'banco': ('Banco', 'Rua', banco, dict(cor=C_(), largura=LG(36, 90, 58)), ''), 'cerca': ('Cerca', 'Rua', cerca, dict(cor=C_(), largura=LG(31, 151, 71)), ''), 'ponto_onibus': ('Ponto de ônibus', 'Rua', ponto_onibus, dict(cor=C_('azul'), cor2=C2()), 'ESPERAR'),
    'arvore': ('Árvore', 'Natureza', arvore, dict(cor=C_('folha'), tamanho=PMG), ''), 'pinheiro': ('Pinheiro', 'Natureza', pinheiro, dict(cor=C_('folha_fria'), tamanho=PMG), ''), 'coqueiro': ('Coqueiro', 'Natureza', coqueiro, dict(cor=C_('folha')), ''), 'arbusto': ('Arbusto', 'Natureza', arbusto, dict(cor=C_('folha'), cor2=C2('vermelho', 'Cor das flores'), tamanho=PMG), ''), 'pedra': ('Pedra', 'Natureza', pedra, dict(cor=C_('pedra'), tamanho=PMG), ''), 'tronco': ('Tronco caído', 'Natureza', tronco, dict(cor=C_()), ''), 'flores': ('Flores', 'Natureza', flores, dict(cor=C_('vermelho')), ''), 'fogueira': ('Fogueira', 'Natureza', fogueira, dict(), 'AQUECER'), 'barraca': ('Barraca', 'Natureza', barraca, dict(cor=C_('verde'), cor2=C2('amarelo')), 'ENTRAR'), 'guarda_sol': ('Guarda-sol', 'Natureza', guarda_sol, dict(cor=C_('vermelho'), cor2=C2('creme')), ''), 'toalha': ('Toalha de praia', 'Natureza', toalha, dict(cor=C_('turquesa'), cor2=C2('creme')), ''), 'boia_mar': ('Boia de sinalização', 'Natureza', boia_mar, dict(cor=C_('vermelho')), ''),
    'luminaria': ('Luminária de pé', 'Decoração', luminaria, dict(cor=C_('amarelo')), 'LIGAR'), 'tapete': ('Tapete', 'Decoração', tapete, dict(cor=C_('vermelho'), cor2=C2('amarelo'), largura=LG(40, 150, 90), altura=AL(30, 100, 60)), ''), 'quadro': ('Quadro', 'Decoração', quadro, dict(cor=C_(), cor2=C2('azul')), 'OLHAR'), 'planta': ('Vaso de planta', 'Decoração', planta, dict(cor=C_('barro')), ''), 'relogio': ('Relógio de parede', 'Decoração', relogio, dict(cor=C_('madeira_escura')), 'OLHAR'), 'placa': ('Placa de parede', 'Decoração', placa, dict(cor=C_('verde'), texto=TX('SALA 1')), 'LER'), 'porta': ('Porta', 'Decoração', porta, dict(cor=C_('madeira'), estilo=dict(tipo='lista', nome='Estilo', opcoes=dict(comum='Comum', vidro='De vidro', grade='De grade', correr='De correr'), padrao='comum')), 'ENTRAR'),
    'caixote': ('Caixote', 'Outros', caixote, dict(cor=C_()), ''), 'bau': ('Baú', 'Outros', bau, dict(cor=C_()), 'ABRIR'), 'cofre': ('Cofre', 'Outros', cofre, dict(cor=C_('aco')), 'ABRIR'), 'chuveiro': ('Chuveiro', 'Outros', chuveiro, dict(cor=C_('creme')), ''), 'vaso_sanitario': ('Vaso sanitário', 'Outros', vaso_sanitario, dict(cor=C_('papel')), '')}


NOMES_OF = {'mesa-ref': 'Mesa do refeitório', 'mesa-ref2': 'Mesa do refeitório 2', 'mesa-adm': 'Mesa com computador', 'mesa-edgar': 'Mesa do Edgar', 'mesa-coz': 'Mesa de preparo', 'mesa-leitura': 'Mesa de leitura', 'cadeira-d': 'Cadeira virada para a direita', 'cadeira-e': 'Cadeira virada para a esquerda', 'cadeira-c': 'Cadeira de costas', 'cadeira-f': 'Cadeira de frente', 'relogio-pe': 'Relógio de pé', 'armario-med': 'Armário de remédios', 'bancada-lab': 'Bancada de laboratório', 'ilha': 'Canteiro com árvore'}
def lista(): return [dict(id='of:' + n, nome=NOMES_OF.get(n, n.replace('-', ' ').capitalize()), cat='Do jogo', oficial=1) for n in OFICIAIS] + [dict(id=i, nome=v[0], cat=v[1], ops=v[3], acao=v[4]) for i, v in MODELOS.items()]
def limpa(cfg):
    c = dict(cfg or {}); m = c.get('modelo', 'mesa')
    if m.startswith('of:') and m[3:] in OFICIAIS: return dict(modelo=m, nome=str(c.get('nome') or NOMES_OF.get(m[3:], m[3:]))[:40], acao=str(c.get('acao') or '')[:12], solido=int(bool(c.get('solido', 1))))
    if m not in MODELOS: raise ValueError('Objeto desconhecido: ' + str(m)[:40])
    o = dict(modelo=m, nome=str(c.get('nome') or MODELOS[m][0])[:40], semente=int(num(c.get('semente'), 0, 9999, 1)), acao=str(MODELOS[m][4] if c.get('acao') is None else c['acao'])[:12], solido=int(bool(c.get('solido', 1))))
    for k, d in MODELOS[m][3].items(): v = c.get(k); o[k] = (v if v in PALETAS else cor(v, d['padrao'])) if d['tipo'] == 'cor' else int(num(v, d['min'], d['max'], d['padrao'])) if d['tipo'] == 'num' else (v if v in d['opcoes'] else d['padrao']) if d['tipo'] == 'lista' else str(v if v is not None else d['padrao'])[:24]
    o.setdefault('cor', 'aco'); return o
_c = {}
def desenha(cfg, ajustes=None):
    """{q: [imagens], pe: (x, y), base: (largura, fundo) ou None, fps}"""
    c = limpa(cfg); k = chave({a: b for a, b in c.items() if a not in ('nome', 'acao', 'solido')})
    if k not in _c:
        if c['modelo'].startswith('of:'): v = OFICIAIS[c['modelo'][3:]]; o = dict(q=[i if isinstance(i, Image.Image) else Image.fromarray(i) for i in v['q']], pe=tuple(v['pe']), base=v['base'], fps=v['fps'])
        else: q, base, fps = MODELOS[c['modelo']][2](c); q = [t.contorna() for t in q]; bb = q[0].im.getchannel('A').getbbox(); o = dict(q=[t.im for t in q], pe=((bb[0] + bb[2]) // 2, bb[3] - 1), base=base, fps=fps)
        _c[k] = o; len(_c) > 400 and _c.pop(next(iter(_c)))
    o = dict(_c[k])
    if ajustes: o['q'] = [ajustes.get(str(i), im) for i, im in enumerate(o['q'])]
    if not c['solido']: o['base'] = None
    return o
