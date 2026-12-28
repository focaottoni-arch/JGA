"""Fundos das cenas novas do EP 03: a prisão vista do mar, a lembrança do treino na CCA e a mesa do Edgar de perto."""
from random import Random
from pathlib import Path

import numpy as np
from PIL import Image
from pincel16 import *

IMG = Path(__file__).resolve().parents[1] / 'temporada-2/ep-03-a-chegada-a-prisao/img'
def salva(t, n): t.im.save(IMG / (n + '16.png'), optimize=True)
def pedra(t, x0, y0, x1, y1, R, r, l=17, a=7):
    t.r(x0, y0, x1 - x0, y1 - y0, R[0])
    for j, y in enumerate(range(y0, y1, a)):
        for x in range(x0 - (j % 2) * (l // 2), x1, l):
            u, z = max(x0, x), min(x1, x + l - 1)
            if z > u: t.r(u, y, z - u, min(a - 1, y1 - y), R[r.choice([1, 2, 2, 2])]); t.r(u, y, z - u, 1, R[3])


# ---------- a prisão ao nível do mar ----------
def prisao_do_mar():
    """640 x 240, com a linha d'água embaixo. As torres são as mesmas do mapa: fuste de pedra e uma cabine pequena no alto."""
    t = Tela(640, 240); r = Random(16); agua = 226
    L = rampa('1a2532 2b3947 384757 48596a 5e7080'); F = rampa('151f2b 212d3a 293644 334251 42525f'); LUZ = '#d9ac62'; LUZ2 = '#f0d596'
    def torre(cx, larg, topo, R, k=1.):
        m = larg // 2; pedra(t, cx - m, topo + int(46 * k), cx + m, agua, R, r, max(9, int(17 * k)), max(5, int(7 * k)))
        t.r(cx - m, topo + int(46 * k), max(2, int(4 * k)), agua - topo, R[4] if k == 1 else R[3]); t.r(cx + m - max(3, int(8 * k)), topo + int(46 * k), max(3, int(8 * k)), agua - topo, R[0])
        for i in range(3): t.r(cx - 2, topo + int((68 + i * 34) * k), max(3, int(5 * k)), int(12 * k), F[0])
        w = int(larg * .62); t.r(cx - w, topo + int(38 * k), w * 2, int(9 * k), R[3]); t.r(cx - w, topo + int(38 * k), w * 2, 1, R[4]); t.r(cx - w, topo + int(46 * k), w * 2, 2, F[0])
        c = int(larg * .46); t.r(cx - c, topo + int(12 * k), c * 2, int(27 * k), R[1]); t.r(cx - c + 3, topo + int(17 * k), c * 2 - 6, int(14 * k), LUZ); t.r(cx - c + 3, topo + int(17 * k), c * 2 - 6, 2, LUZ2)
        for x in range(cx - c + 3, cx + c, max(6, int(11 * k))): t.r(x, topo + int(17 * k), max(1, int(2 * k)), int(14 * k), F[0])
        t.r(cx - c - 4, topo + int(7 * k), c * 2 + 8, int(6 * k), R[2]); t.r(cx - c - 4, topo + int(7 * k), c * 2 + 8, 1, R[4]); t.r(cx, topo, 1, int(7 * k), R[4]); t.p(cx, topo, VRM[3])
        return cx + c, topo + int(24 * k)
    v = [torre(196, 26, 46, F, .62), torre(452, 26, 46, F, .62)]
    # pavilhões atrás da muralha, com janelas gradeadas acesas aqui e ali
    for x0, x1, y0 in ((86, 236, 112), (222, 420, 92), (404, 556, 112)):
        t.r(x0, y0, x1 - x0, agua - y0, F[2]); t.r(x0, y0, x1 - x0, 4, F[4]); t.r(x0, y0 + 4, x1 - x0, 2, F[0]); [t.r(x, y0 + 6, 1, 60, F[1]) for x in range(x0 + 18, x1, 26)]
        for j in range(2):
            for x in range(x0 + 9, x1 - 9, 13):
                a = r.random() < .3; t.r(x, y0 + 13 + j * 18, 6, 9, F[0]); a and (t.r(x + 1, y0 + 14 + j * 18, 4, 7, r.choice([LUZ, '#a8854f', LUZ])), t.r(x + 2, y0 + 14 + j * 18, 1, 7, F[0]))
    t.r(300, 74, 40, 18, F[2]); t.r(300, 74, 40, 2, F[4]); t.r(306, 80, 28, 7, F[0]); t.r(330, 52, 2, 22, F[3]); t.r(329, 51, 4, 2, VRM[2])   # caixa d'água e antena
    pedra(t, 62, 160, 578, agua, L, r, 21, 8)
    for x in range(62, 578, 14): t.r(x, 153, 9, 8, L[3]); t.r(x, 153, 9, 1, L[4])
    t.r(62, 160, 516, 2, L[4]); [t.r(x, 162, 5, 62, L[1]) for x in range(112, 560, 58)]; [t.r(x, 162, 1, 62, L[3]) for x in range(112, 560, 58)]
    for x in range(82, 570, 29): (abs(x - 320) > 50) and (t.r(x, 180, 5, 8, F[0]), r.random() < .35 and t.r(x + 1, 181, 3, 6, LUZ))
    [t.r(r.randrange(62, 570), 206 + r.randrange(16), r.randint(4, 16), 1, r.choice(['#2f473f', '#2a3d42'])) for _ in range(130)]
    # docas no centro, com a porta de carga e a luz
    t.r(288, 178, 64, 48, F[0]); t.r(292, 182, 56, 44, '#4a5560'); [t.r(292, y, 56, 1, '#333d48') for y in range(186, 226, 5)]; t.r(286, 174, 68, 5, L[4]); t.r(317, 166, 6, 4, LUZ2)
    t.r(262, 216, 116, 6, '#5a4038'); t.r(262, 216, 116, 1, '#7d5b4b'); [t.r(x, 222, 4, 12, '#38292a') for x in range(266, 378, 18)]; t.r(272, 200, 2, 17, L[4]); t.r(269, 197, 8, 4, LUZ2); t.r(366, 200, 2, 17, L[4]); t.r(363, 197, 8, 4, LUZ2)
    v += [torre(58, 46, 14, L), torre(582, 46, 14, L)]
    for _ in range(80):   # pedras do quebra-mar
        x = r.randrange(6, 630); (258 < x < 376) or t.el(x, 220 + r.randrange(9), r.randint(9, 25), r.randint(5, 9), r.choice([F[1], F[2], L[1]]))
    for _ in range(110): t.r(r.randrange(4, 628), 230 + r.randrange(9), r.randint(4, 16), 1, r.choice(['#7f9cae', '#59768c', '#3d566c']))
    salva(t, 'prisao-do-mar'); return [list(p) for p in v]


# ---------- treinamento da CCA ----------
PA = rampa('20242f 343b4a 4a5465 646f7e 87919b')
def parede_cca(t, y1, r):
    t.r(0, 0, 480, y1, PA[1])
    for x in range(0, 480, 60): t.r(x, 0, 58, y1, PA[2]); t.r(x, 0, 1, y1, PA[3]); t.r(x + 57, 0, 1, y1, PA[1]); t.r(x + 2, y1 - 26, 54, 1, PA[1])
    t.r(0, y1 - 7, 480, 7, PA[0]); t.r(0, y1 - 7, 480, 1, PA[3]); t.r(0, 0, 480, 9, PA[0])
    for x in range(24, 480, 108): t.r(x, 9, 48, 3, '#dfe6df'); t.r(x, 12, 48, 1, '#8b98a0')
def cartaz_cca(t, x, y): t.r(x, y, 58, 30, FES[0]); t.r(x + 2, y + 2, 54, 26, '#3a2330'); t.r(x + 2, y + 2, 54, 2, '#7c3440'); t.texto(x + 20, y + 10, 'CCA', PAP[3]); t.r(x + 12, y + 20, 34, 1, '#8f7f6a')
def futebol():
    t = Tela(480, 180); r = Random(2); [t.r(0, i * 9, 480, 9, c) for i, c in enumerate(['#1a2233', '#1c2537', '#1f293c', '#232e41', '#283446', '#2d3a4b', '#33404f'])]
    t.r(0, 44, 480, 30, PA[1]); t.r(0, 44, 480, 2, PA[3]); [t.r(x, 52, 9, 11, '#caa35e' if r.random() < .3 else PA[0]) for x in range(12, 470, 24)]; cartaz_cca(t, 210, 40)
    t.r(0, 72, 480, 108, '#3c5642')
    for i in range(6): t.pol([(i * 90 - 40, 72), (i * 90 + 6, 72), (i * 100 - 20, 180), (i * 100 - 76, 180)], '#435f49')
    t.grao(0, 74, 480, 106, '#4b6850', 700, r, (1, 5)); t.grao(0, 74, 480, 106, '#334a3a', 600, r, (1, 5)); [t.grao(x, y, 60, 18, '#5b5546', 90, r, (1, 5)) for x, y in ((60, 128), (330, 100), (210, 150))]
    t.r(0, 82, 480, 1, '#a9b3a1'); t.l([(150, 180), (212, 83)], '#a9b3a1'); t.r(66, 66, 2, 37, '#c9ccc4'); t.r(10, 66, 58, 2, '#dcded6'); t.r(10, 66, 2, 37, '#c9ccc4'); [t.l([(x, 68), (x - 6, 100)], '#8c9790' + '99') for x in range(14, 68, 6)]; [t.r(10, y, 57, 1, '#8c9790' + '99') for y in range(72, 100, 6)]
    for x in (96, 420): t.r(x, 6, 3, 70, FES[2]); t.r(x - 13, 2, 29, 9, FES[1]); [t.r(x - 11 + i * 9, 4, 7, 5, '#f3f0dc') for i in range(3)]
    for x, y in ((250, 128), (286, 134), (322, 140), (358, 146)): t.pol([(x, y), (x + 8, y), (x + 5, y - 9), (x + 3, y - 9)], '#b8673a'); t.r(x - 1, y, 10, 2, '#7a4430')
    salva(t, 'treino-futebol')
def quadra_cca():
    t = Tela(480, 180); r = Random(4); parede_cca(t, 86, r); cartaz_cca(t, 96, 22); cartaz_cca(t, 236, 22)
    for j in range(3): t.r(20, 58 + j * 9, 300, 5, ['#4c4048', '#564852', '#60505a'][j]); t.r(20, 58 + j * 9, 300, 1, '#7a6672')   # arquibancada
    t.r(0, 86, 480, 94, '#8a5a3c')
    for j, y in enumerate(range(86, 180, 6)):
        x = -(j * 37) % 60 - 60
        while x < 480: l = r.choice([44, 58, 70]); t.r(x, y, l - 1, 5, r.choice(['#8f5f40', '#96664a', '#875739', '#8f5f40'])); t.r(x, y, l - 1, 1, '#a67657'); x += l
    t.r(0, 96, 480, 2, '#d8d2c0'); t.l([(318, 97), (286, 180)], '#d8d2c0'); t.l([(319, 97), (287, 180)], '#d8d2c0'); t.pol([(372, 112), (480, 112), (480, 150), (356, 150)], '#6b3540'); t.l([(372, 112), (356, 150)], '#d8d2c0'); t.r(356, 150, 124, 1, '#d8d2c0'); t.r(372, 112, 108, 1, '#d8d2c0'); [t.r(r.randrange(480), 100 + r.randrange(78), r.randint(10, 40), 1, '#b58a6a') for _ in range(40)]
    # tabela de lado: o aro fica em x 412, a 63 do chão
    t.r(452, 40, 7, 96, FER[2]); t.r(452, 40, 2, 96, FER[4]); t.r(446, 132, 20, 7, FES[2]); t.l([(454, 60), (428, 66)], FER[3], 3); t.r(424, 38, 5, 38, '#d9dcd4'); t.r(424, 38, 1, 38, '#f4f3ea'); t.r(424, 58, 5, 12, '#a5484c')
    salva(t, 'treino-quadra')
def aro():
    """Aro do ginásio, à parte, para a rede balançar: repouso, puxada e volta."""
    t = Tela(26 * 4, 26)
    for q, (d, h) in enumerate(((0, 15), (0, 21), (-3, 17), (2, 13))):
        x = q * 26; t.r(x + 2, 3, 22, 2, '#d8683c'); t.r(x + 2, 5, 22, 1, '#8a3c2c')
        for i in range(6): t.l([(x + 4 + i * 4 - (i > 2), 6), (x + 8 + i * 2 + d, 6 + h)], '#d9d6c8' if i % 2 else '#a9a698')
        [t.r(x + 6 + d // 2, 6 + j, 14 - j // 3, 1, '#bdbaac') for j in range(4, h, 4)]
    salva(t, 'aro-treino')
def piscina():
    t = Tela(480, 180); r = Random(6); parede_cca(t, 62, r); cartaz_cca(t, 210, 18); t.r(0, 62, 480, 14, '#8b9aa0'); [t.r(x, 62, 1, 14, '#6d7c84') for x in range(0, 480, 12)]; t.r(0, 74, 480, 3, '#b9c6c6')
    t.r(0, 77, 480, 103, '#2e5f78'); [t.r(0, 77 + i * 13, 480, 13, c) for i, c in enumerate(['#3a7088', '#376c85', '#346881', '#31647d', '#2e6079', '#2b5b74', '#28566f', '#254f68'])]
    for y in (102, 130, 160): t.r(0, y, 480, 3, '#c9c7bb'); [t.r(x, y, 7, 3, '#a2434a') for x in range(3, 480, 16)]; t.r(0, y + 3, 480, 1, '#1f465c')
    for _ in range(230): t.r(r.randrange(480), 80 + r.randrange(98), r.randint(4, 18), 1, r.choice(['#5b93a8', '#4a8198', '#7db0bf']))
    for x in range(30, 470, 90): t.r(x, 56, 26, 9, PED[3]); t.r(x, 56, 26, 2, PED[4]); t.r(x + 4, 65, 18, 9, PED[1])
    salva(t, 'treino-piscina')
def tenis():
    t = Tela(480, 180); r = Random(8); parede_cca(t, 74, r); cartaz_cca(t, 60, 22); cartaz_cca(t, 360, 22)
    t.r(0, 74, 480, 106, '#4a5f58'); t.grao(0, 76, 480, 104, '#546b63', 600, r, (1, 6)); t.pol([(70, 92), (410, 92), (470, 172), (10, 172)], '#3f5876'); t.grao(60, 94, 360, 76, '#48628180'[:7], 360, r, (1, 6))
    for p in ([(70, 92), (410, 92), (470, 172), (10, 172), (70, 92)], [(162, 92), (132, 172)], [(318, 92), (348, 172)], [(150, 126), (332, 126)]): t.l(p, '#d8dacf', 2)
    [t.r(x, 98 + (x - 238) * 0, 1, 40, '#1c222b' + 'aa') for x in range(236, 245, 3)]; t.pol([(234, 80), (246, 80), (250, 178), (230, 178)], '#20262f' + '88'); [t.l([(234 - i * .05, y), (246, y)], '#7b858b') for i, y in enumerate(range(84, 178, 6))]; t.r(232, 76, 16, 4, '#dfe0d6'); t.r(230, 174, 20, 5, FES[1])
    salva(t, 'treino-tenis')


# ---------- a mesa do fundo, de perto ----------
def mesa_de_perto():
    """320 x 180. A luminária acende o canto direito; o caderno não está lá, só o lugar dele na poeira."""
    t = Tela(320, 180); r = Random(20); t.r(0, 0, 320, 180, '#1c1420')
    t.r(0, 26, 320, 154, '#573527')
    for j, y in enumerate(range(26, 180, 19)):
        t.r(0, y, 320, 18, ['#6b4331', '#643d2d', '#70482f'][j % 3]); t.r(0, y, 320, 1, '#87573d'); t.r(0, y + 17, 320, 2, '#3f2620')
        for _ in range(26): t.r(r.randrange(320), y + 3 + r.randrange(13), r.randint(8, 46), 1, r.choice(['#5a3628', '#7a4c36']))
    t.r(0, 18, 320, 9, '#7d5039'); t.r(0, 18, 320, 1, '#a06a4a')
    for _ in range(1500): t.p(r.randrange(320), 30 + r.randrange(150), r.choice(['#8d7566', '#7f685b']))   # poeira
    t.r(120, 84, 62, 46, '#6a4231'); [t.r(120, 84 + i * 9, 62, 1, '#5c392b') for i in range(5)]; t.d.rectangle((119, 83, 182, 130), None, '#a08a78')   # lugar limpo do caderno
    # luminária
    t.el(224, 38, 54, 20, FES[1]); t.el(226, 38, 50, 15, VER[2]); t.r(248, 10, 4, 36, AMA[1]); t.r(248, 10, 1, 36, AMA[3]); t.pol([(222, 16), (278, 16), (266, 0), (234, 0)], VER[2]); t.pol([(222, 16), (278, 16), (277, 13), (223, 13)], VER[4]); t.r(230, 17, 40, 3, '#ffe9a8')
    # caneca, com a marca redonda do lado
    t.d.ellipse((36, 104, 66, 120), None, '#442820', 2); t.r(62, 66, 34, 34, PED[3]); t.el(62, 58, 34, 15, PED[4]); t.el(65, 60, 28, 10, '#3a2320'); t.el(69, 62, 14, 4, '#5c3a30'); t.r(62, 66, 5, 32, PED[4]); t.r(89, 66, 7, 34, PED[2]); t.el(62, 92, 34, 13, PED[2]); t.d.arc((92, 70, 110, 90), 270, 90, PED[3], 4)
    # pano de limpar lente
    t.pol([(206, 104), (246, 96), (258, 124), (222, 136), (202, 126)], '#8a9aa6'); t.pol([(206, 104), (246, 96), (240, 112), (214, 118)], '#a9b7bf'); t.l([(214, 118), (222, 136)], '#6c7c88'); t.l([(240, 112), (258, 124)], '#6c7c88')
    # atlas de marés e lápis
    t.r(20, 128, 78, 44, AZU[1]); t.r(22, 126, 76, 42, AZU[2]); t.r(22, 126, 76, 1, AZU[4]); t.r(30, 134, 58, 12, PAP[2]); t.texto(36, 137, 'ATLAS DE MARES', FES[1]) if 0 else t.texto(38, 137, 'MARÉS', FES[1]); t.r(22, 164, 76, 4, PAP[2])
    t.l([(130, 158), (188, 148)], AMA[2], 3); t.l([(130, 158), (188, 148)], AMA[3]); t.r(187, 146, 5, 4, FES[1]); t.r(280, 84, 28, 38, PAP[1]); t.r(280, 84, 28, 1, PAP[3]); [t.r(284, 90 + i * 5, 20 - i % 3 * 4, 1, PAP[0]) for i in range(6)]
    a = np.asarray(t.im).astype(float); yy, xx = np.mgrid[0:180, 0:320]; k = np.clip(1.25 - np.hypot((xx - 250) / 230, (yy - 60) / 150) * .95, .2, 1.18)[..., None]; a[..., :3] = np.clip(a[..., :3] * k * (1.06, .97, .84), 0, 255); t.im = Image.fromarray(a.astype('uint8'))
    t.im.save(IMG / 'mesa-de-perto16.png', optimize=True)


if __name__ == '__main__':
    print('VIGIAS_MAR16', prisao_do_mar()); futebol(); quadra_cca(); aro(); piscina(); tenis(); mesa_de_perto()
