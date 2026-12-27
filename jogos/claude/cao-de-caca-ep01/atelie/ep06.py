# EP 06 — O Preço da Informação: figurantes, torcida, mapas (sala, rua à noite, bar, arena), corte do elevador e objetos. Grava temporada-1/ep-06-o-preco-da-informacao/dados.js
import json, sys, random
from multiprocessing import Pool
from lutadores6 import *
import bustos6
from rua3 import *
from mapas import novo as tela, xadrez, borda
S_ = '/tmp/claude-0/s/517855248896/scratchpad/t12/'
# ---- figurantes ----
N_ = G(); PG = {'id': N_, 'w0': AND[0], 'w1': AND[1], 'w2': AND[2], 'w3': AND[3], 'fa': G(bd=(46, 18, 70, 10), be=(8, 12, 16), exp='s'), 'fa2': G(bd=(30, 26, 90, -6), be=(34, 20, 60, 10), hd=4, exp='s'), 'ri': G(ln=-8, hd=-14, bd=(30, 12, 90, 40), be=(20, 16, 40), exp='s'), 'sen': G(pd=(86, 8, 86), pe=(84, 8, 86), ln=4, bd=(34, 10, 50, 10), be=(34, 10, 50, 10)), 'se1': G(pd=(86, 8, 86), pe=(84, 8, 86), ln=8, bd=(60, 20, 70, 0), be=(34, 10, 50, 10), exp='s'), 'be': G(pd=(86, 8, 86), pe=(84, 8, 86), ln=-4, hd=-10, bd=(70, 4, 120, 30), be=(34, 10, 50, 10)), 'li': G(ln=16, hd=10, bd=(56, 6, 40, 30), be=(40, 14, 40, 10)), 'li2': G(ln=16, hd=10, bd=(56, 30, 40, 0), be=(40, 14, 40, 10)), 'ban': G(bd=(60, 30, 110, -10), be=(4, 10, 14)),
  'ab': G(bd=(46, 44, 50, -10), be=(46, 44, 50, -10), exp='s'), 'ap': G(bd=(90, 6, 4), be=(6, 14, 20)), 'cr': G(bd=(54, 14, 94, 74), be=(46, 14, 92, 74)), 'mi': G(bd=(66, 4, 118, 34), be=(10, 14, 20)), 'mi1': G(ln=-6, hd=-8, bd=(66, 4, 118, 34), be=(120, 40, 20), exp='s'), 'cor': G(ln=10, bd=(110, 6, 4), be=(20, 20, 30), pd=(26, 8, 20), pe=(-16, 8, 14)), 'sep': G(bd=(70, 60, 10), be=(70, 60, 10), pd=(10, 14, 20), pe=(-6, 14, 16)), 'tr': G(ln=-8, hd=-6, bd=(30, 14, 100, 30), be=(34, 14, 104, 30))}
R_1 = dict(manga=None)
SG = {'bal': dict(pele='#e8c0a0', c='#26242e', manga='#efece6', pn='#1c1a22', h='#7c3430', tipo='franja', vol=1.7, camisa='#efece6', grav='#1c1a24', lap='#3c3a46', terno=1, sap='#17151c', olho='#3c6c64', z=.94, longo=1, sob='#5c2c28'), 'gar': dict(pele='#9c6a48', c='#26242e', manga='#efece6', pn='#1c1a22', h='#1c1614', vol=.6, camisa='#efece6', grav='#1c1a24', lap='#3c3a46', terno=1, sap='#17151c'),
  'org': dict(pele='#d8a67c', c='#5c2432', pn='#3c1a26', h='#a8a4ac', tipo='preso', vol=1, camisa='#e8e0d4', grav='#1c1a24', lap='#8c4454', terno=1, sap='#17151c', aba=1, barba=None, sob='#8c8890', z=1.02), 'nar': dict(pele='#c89470', c='#1c2440', pn='#161c30', h='#2c2020', tipo='curto', vol=1.4, camisa='#efece6', grav='#c8a040', lap='#c8a040', terno=1, sap='#17151c', aba=1), 'jui': dict(pele='#e0b490', c='#e8e6e2', pn='#1c1a22', h='#4c3828', manga='#1c1a22', sap='#17151c', risca=None), 'se6': dict(pele='#6c4430', c='#1a1a20', pn='#1a1a20', sap='#101014', oculos=1, terno=1, camisa='#e8e6e2', grav='#1a1a20', lap='#34343e', z=1.14, alt=.6, aba=1), 'se7': dict(pele='#e0b898', c='#1a1a20', pn='#1a1a20', h='#3c2c24', sap='#101014', oculos=1, terno=1, camisa='#e8e6e2', grav='#1a1a20', lap='#34343e', z=1.12, alt=.4, aba=1),
  'c1': dict(pele='#e0b490', c='#6c4438', pn='#2c3040', h='#4c3424', sap='#1c1a20', vol=1.2), 'c2': dict(pele='#8c5c40', c='#44586c', pn='#24242c', h='#1c1614', tipo='crespo', vol=1.6, sap='#1c1a20', z=.94), 'c3': dict(pele='#efc9ae', c='#74343c', pn='#24242c', h='#c8a468', tipo='franja', vol=1.7, sap='#1c1a20', z=.92), 'c4': dict(pele='#c89470', c='#4c5444', pn='#34302c', h='#8c8890', barba='#8c8890', sap='#1c1a20', z=1.06), 'c5': dict(pele='#d8a888', c='#2c2c3c', pn='#4c4438', h='#241c1c', tipo='franja', sap='#e0dcd8', faixa='#74343c'), 'c6': dict(pele='#efc9ae', c='#5c5468', pn='#24242c', h='#241c28', tipo='franja', rabo=9, vol=1, sap='#1c1a20', z=.92)}
OG = list(SG); CG = ['pele', 'c', 'pn', 'h']
# ---- torcida: 14 pessoas, 9 movimentos, três vistas ----
r_ = random.Random(6); PELE = ['#efc9ae', '#e0b490', '#c89470', '#9c6a48', '#74462f']; ROU = ['#5c3440', '#34405c', '#4c4c54', '#64584c', '#3c4c48', '#2c2c38', '#746868', '#4c3450', '#8c7c6c', '#742c38']; CAB = ['#1c1614', '#2c2020', '#4c3424', '#7c4030', '#b08c58', '#8c8890', '#241c28']
ST = {f't{i}': dict(pele=PELE[i % 5], c=ROU[i % 10], pn=r_.choice(['#24242c', '#2c3040', '#34302c']), h=None if i == 7 else CAB[i % 7], tipo=['curto', 'franja', 'crespo', 'preso', 'franja'][i % 5], vol=1. + (i % 3) * .4, sap='#1c1a20', z=.92 + (i % 4) * .05, **({'rabo': 9} if i in (3, 10) else {}), **({'coque': 1} if i in (6, 12) else {}), **({'barba': CAB[i % 7]} if i in (5, 9) else {}), **({'faixa': '#a83040'} if i in (1, 8) else {}), **({'oculos': 1} if i == 11 else {})) for i in range(14)}
PT_ = {'a': G(bd=(10, 10, 60, 30), be=(8, 10, 50, 30)), 'b': G(ln=8, hd=4, bd=(20, 10, 60, 30), be=(20, 10, 60, 30)), 'x': G(bd=(54, 14, 94, 74), be=(46, 14, 92, 74)), 'p0': G(bd=(70, 26, 50, 10), be=(70, 26, 50, 10), exp='s'), 'p1': G(bd=(74, 4, 50, 16), be=(74, 4, 50, 16), exp='s'), 'g0': G(ar=3, bd=(168, 26, 10), be=(168, 26, 10), exp='G', pd=(10, 6, 20), pe=(-6, 6, 20)), 'g1': G(bd=(140, 30, 50), be=(140, 30, 50), exp='G', pd=(14, 6, 30), pe=(2, 6, 28), h=2), 's': G(ar=1, ln=10, bd=(150, 14, 20), be=(20, 20, 60), exp='G'), 'f': G(hd=4, bd=(80, 6, 60, 30), be=(76, 6, 66, 34))}
def cg(a): e, L, k = a; return figura(SG[e], L, PG[k])
def ct(a): e, L, k = a; return figura(ST[e], L, PT_[k], 48, 72, 24, 66)
# ---- cenários ----
def luzq(im, L, amb=(.5, .48, .6)):  # escurece tudo e soma luzes: [x, y, raio, (r,g,b), força, achatado]
    A = np.asarray(im).astype(float); yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]; K = np.ones(A.shape) * np.array(amb)
    for x, y, r, c, f, *q in L: d = np.hypot(xx - x, (yy - y) / (q[0] if q else .7)) / r; k = np.clip(1 - d, 0, 1) ** 1.5; k = np.floor(k * 9) / 9; K += k[..., None] * np.array(c) / 255 * f
    return Image.fromarray(np.clip(A * K, 0, 255).astype('uint8'))
def letras(g, x, y, t, tam, c, ax='l'):
    f = ImageFont.truetype(TTF[0], tam); g.fontmode = '1'; w = g.textlength(t, font=f); g.text((x - (w / 2 if ax == 'c' else 0), y), t, font=f, fill=hexc(c)); return w
def sala6():
    w, h = 380, 260; im, g = tela(w, h, '#1c1a24'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); R(12, 0, 356, 110, '#4c4854'); [R(12, y, 356, 1, '#44404c') for y in range(8, 104, 12)]; R(12, 96, 356, 14, '#34303c'); R(12, 94, 356, 2, '#6c6474'); R(12, 110, 356, 138, '#5c4c44')
    for y in range(110, 248, 12): R(12, y, 356, 1, '#4c3e38'); [R(12 + (y // 12 % 2) * 34 + k * 68, y, 1, 12, '#4c3e38') for k in range(6)]
    R(40, 18, 40, 84, '#241e24'); R(44, 22, 32, 80, '#6c4438'); R(48, 28, 24, 30, '#5c382e'); R(48, 64, 24, 32, '#5c382e'); R(70, 60, 3, 6, '#e8c878')  # porta
    R(120, 24, 76, 44, '#241e28'); R(124, 28, 68, 36, '#182040'); r = random.Random(2); [R(124 + k * 6, 64 - q, 6, q, '#232c50') for k, q in ((k, r.randrange(8, 26)) for k in range(11))]; [R(126 + r.randrange(64), 44 + r.randrange(18), 1, 1, '#f0c878') for _ in range(26)]; R(157, 28, 2, 36, '#241e28'); R(116, 68, 84, 4, '#8c8490'); [R(120 + k * 0, 28 + k * 5, 76, 1, '#5c5868') for k in range(3)]
    R(232, 12, 40, 88, '#242028'); R(236, 16, 32, 80, '#7c94ac'); g.polygon([(238, 60), (262, 18), (268, 18), (268, 26), (244, 70), (238, 72)], fill=hexc('#a4bccc')); R(300, 8, 58, 98, '#241e24'); R(304, 12, 24, 90, '#4c3a38'); R(330, 12, 24, 90, '#4c3a38'); R(323, 54, 2, 10, '#c8a860'); R(333, 54, 2, 10, '#c8a860')  # espelho e armário
    R(120, 140, 130, 70, '#4c3040'); R(122, 142, 126, 66, '#5c3a4a'); R(128, 148, 114, 54, '#4c3040'); S = [[0, 0, 40, 112], [76, 0, w, 112], [40, 0, 76, 104], [0, 0, 12, h], [w - 12, 0, w, h], [0, 248, w, h], [296, 90, 362, 118]]; im = luzq(im, [[250, 60, 200, (255, 214, 160), .95], [158, 60, 120, (90, 120, 220), .5]], (.42, .4, .54)); return im, dict(w=w, h=h, s=S)
def rua6(LJ7=None, w=2360, PO=[180, 520, 860, 1200, 1540, 1880], porta=(2098, 2166), sem=11, dia=0):  # calçada larga: prédios, vitrines, letreiros. A luz fica no jogo
    h = 430; im, g = tela(w, h, '#1c1a28'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(sem); L = []; P = []
    LJ = [(0, 300, '#4c3c48', 'LAVANDERIA', '#8cd0e8', 1), (300, 250, '#3c4454', None, 0, 0), (550, 320, '#54404a', 'LIVRARIA', '#f0c878', 1), (870, 230, '#3a3c4c', None, 0, 0), (1100, 330, '#4a4448', 'FARMÁCIA', '#70e0a0', 1), (1430, 250, '#44384a', None, 0, 0), (1680, 270, '#3c4450', 'HOTEL', '#f07888', 0), (1950, 410, '#3c2c30', 'BAR MEIA-LUZ', '#ffc060', 2)]
    for x0, n, c, nome, cor, tp in LJ7 or LJ:
        R(x0, 0, n, 150, c); [R(x0, y, n, 1, '#%02x%02x%02x' % tuple(int(q * .88) for q in hexc(c))) for y in range(4, 146, 6)]; R(x0 + n - 3, 0, 3, 150, '#201c28'); R(x0, 146, n, 4, '#201c28'); q = (n % 58) // 2
        for i in range(n // 58): x = x0 + q + i * 58 + 14; on = r.random() < .42 and not dia; R(x - 2, 6, 32, 36, '#201c28'); R(x, 8, 28, 32, '#e0a860' if on else '#2c3450'); R(x + 13, 8, 2, 32, '#201c28'); R(x - 4, 42, 36, 3, '#6c6474')
        m = x0 + n // 2
        if tp == 1:
            R(x0 + 20, 74, n - 90, 66, '#201c28'); R(x0 + 24, 78, n - 98, 56, '#%02x%02x%02x' % mist(hexc(cor), (40, 34, 50), .35)); [R(x0 + 24 + k * ((n - 98) // 3), 78, 2, 56, '#201c28') for k in (1, 2)]; [R(x0 + 30 + k * 11, 134 - v, 8, v, r.choice(['#5c4048', '#40506c', '#8c7c6c', '#34404c'])) for k, v in ((k, r.randrange(10, 34)) for k in range((n - 108) // 11))]; R(x0 + n - 58, 74, 36, 76, '#201c28'); R(x0 + n - 55, 77, 30, 73, '#54424c'); R(x0 + n - 51, 81, 22, 34, '#c8b088'); R(x0 + 16, 54, n - 34, 17, '#241e2c'); letras(g, m - 6, 53, nome, 16, cor, 'c'); L.append([m, 100, 190, cor, .5]); P.append([m, cor])
        elif tp == 2:
            for k in (0, 1): X = x0 + 26 + k * 214; R(X - 3, 70, 116, 66, '#1c1418'); R(X, 73, 110, 60, '#d89040'); R(X, 73, 110, 18, '#f0b460'); [R(X + 8 + q * 14, 133 - v, 5, v, '#5c3420') for q, v in ((q, r.randrange(12, 30)) for q in range(8))]; [R(X + q * 27, 73, 2, 60, '#1c1418') for q in range(1, 4)]
            X = x0 + 148; R(X - 4, 60, 78, 90, '#1c1418'); R(X, 64, 70, 86, '#74402c'); R(X + 34, 64, 2, 86, '#4c2a20'); [R(X + a, 72, 22, 34, '#f0b460') for a in (6, 42)]; [R(X + a, 112, 3, 9, '#f0d890') for a in (28, 39)]; R(x0 + 70, 34, 236, 24, '#1c1418'); letras(g, x0 + 188, 32, nome, 24, cor, 'c'); g.arc([x0 + 40, 32, x0 + 64, 56], 60, 300, fill=hexc('#ffe0a0'), width=4); R(X - 10, 146, 90, 5, '#8c7470'); L.append([x0 + 188, 100, 260, cor, .8]); P.append([x0 + 188, cor])
        elif nome: R(x0 + 108, 66, 56, 84, '#201c28'); R(x0 + 112, 70, 48, 80, '#6c3c38'); R(x0 + 135, 70, 2, 80, '#3c2428'); [R(x0 + a, 78, 16, 34, '#f0c078') for a in (116, 140)]; R(x0 + 24, 50, 20, 88, '#241e2c'); [letras(g, x0 + 34, 50 + k * 17, ch, 17, cor, 'c') for k, ch in enumerate(nome)]; R(x0 + 100, 58, 72, 8, '#8c3444'); L.append([x0 + 130, 100, 180, cor, .5]); P.append([x0 + 130, cor])
        else:
            for i in range(n // 80): x = x0 + 24 + i * 80; R(x - 2, 72, 40, 50, '#201c28'); R(x, 74, 36, 46, '#2c3450' if i or dia else '#e0a860'); R(x + 17, 74, 2, 46, '#201c28')
            R(x0 + n - 62, 80, 34, 70, '#201c28'); R(x0 + n - 59, 83, 28, 67, '#4c3438')
    R(0, 150, w, 98, '#5c5868'); [g.line([(x, 150), (x - 14, 248)], fill=hexc('#504c5c')) for x in range(20, w, 44)]; [R(0, y, w, 1, '#504c5c') for y in (182, 214)]; R(0, 244, w, 7, '#8c8898'); R(0, 251, w, 3, '#24222e'); R(0, 254, w, 124, '#34333f'); [R(x, 314, 44, 3, '#a08c5c') for x in range(16, w, 96)]; R(0, 376, w, 6, '#8c8898'); R(0, 382, w, 48, '#504c5c'); [R(x, 254, 14, 122, '#c8c4cc') for x in range(1000, 1090, 24)]
    for _ in range(0 if dia else 26):  # poças
        x, y = r.randrange(w), r.randrange(262, 366); a = r.randrange(18, 60); g.ellipse([x, y, x + a, y + a // 5], fill=hexc('#454560')); g.line([(x + 6, y + 2), (x + a - 8, y + 2)], fill=hexc('#7078a0'))
    if dia: return im, dict(w=w, h=h, s=[[0, 0, porta[0], 152], [porta[1], 0, w, 152], [0, 372, w, h]], postes=PO)
    im = luzq(im, [[x, y, q, hexc(c), f] for x, y, q, c, f in L] + [[x, 214, 130, (255, 206, 140), .62] for x in PO], (.52, .54, .78)); return im, dict(w=w, h=h, s=[[0, 0, porta[0], 152], [porta[1], 0, w, 152], [0, 372, w, h]], postes=PO, neon=P)
def bar6():
    w, h = 580, 400; im, g = tela(w, h, '#1c1214'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(4); R(12, 0, w - 24, 112, '#6c3c30'); [R(x, 0, 2, 112, '#5c3228') for x in range(12, w - 12, 22)]; R(12, 72, w - 24, 40, '#4c2820'); [R(x + 3, 78, 24, 28, '#5a3026') for x in range(14, w - 30, 32)]; R(12, 70, w - 24, 3, '#b07c48'); R(12, 108, w - 24, 4, '#241210'); R(12, 112, w - 24, h - 124, '#6c4430')
    for y in range(112, h - 12, 11): R(12, y, w - 24, 1, '#5a3828'); [R(12 + (y // 11 % 2) * 40 + k * 80, y, 1, 11, '#5a3828') for k in range(7)]
    R(150, 6, 236, 84, '#341a16')  # prateleiras com garrafas
    for q in range(3):
        R(154, 30 + q * 26, 228, 4, '#8c5a38'); x = 158
        while x < 374: v = r.randrange(12, 21); a = r.randrange(4, 7); k = r.choice(['#4c6c4c', '#a86c30', '#6c2c30', '#8ca0a8', '#c89c50', '#44506c', '#5c3c28']); R(x, 30 + q * 26 - v + 5, a, v - 5, k); R(x + a // 2 - 1, 30 + q * 26 - v, 2, 6, k); R(x + 1, 30 + q * 26 - v + 8, 1, 5, '#f0dcb0'); x += a + r.randrange(2, 6)
    R(420, 14, 58, 98, '#201010'); R(424, 18, 50, 94, '#5c2c24'); R(430, 26, 38, 30, '#4c241e'); R(430, 62, 38, 42, '#4c241e'); R(464, 64, 4, 7, '#e8c878'); letras(g, 449, 0, 'PRIVADO', 12, '#e8c890', 'c')
    R(26, 18, 74, 50, '#241210'); R(30, 22, 66, 42, '#d8a058'); letras(g, 63, 24, 'HOJE', 13, '#4c2418', 'c'); letras(g, 63, 39, 'JAZZ AO VIVO', 11, '#4c2418', 'c'); R(506, 20, 50, 60, '#241210'); R(510, 24, 42, 52, '#e8d8b8'); g.polygon([(516, 70), (530, 40), (546, 70)], fill=hexc('#8c4434'))
    R(256, h - 14, 68, 14, '#8c5a38'); R(248, 300, 84, 86, '#5c2430'); R(252, 304, 76, 78, '#742c3c'); xadrez(g, 40, 300, 160, 372, '#7c5038', '#5c3828', 12)
    S = [[0, 0, 420, 114], [478, 0, w, 114], [420, 0, 478, 104], [0, 0, 12, h], [w - 12, 0, w, h], [0, h - 12, 256, h], [324, h - 12, w, h], [120, 134, 412, 164]]; im = luzq(im, [[270, 90, 240, (255, 190, 100), .85], [90, 230, 150, (255, 180, 90), .75], [470, 250, 160, (255, 180, 90), .75], [270, 300, 160, (255, 180, 90), .5], [100, 336, 110, (255, 120, 90), .4]], (.46, .36, .36)); return im, dict(w=w, h=h, s=S)
AX, AY, RX, RY = 400, 356, 176, 122
OCT = lambda k=1., dy=0: [(AX + math.sin(math.pi / 8 + i * math.pi / 4) * RX * k / math.cos(math.pi / 8), AY + dy - math.cos(math.pi / 8 + i * math.pi / 4) * RY * k / math.cos(math.pi / 8)) for i in range(8)]
def arena6():
    w, h = 800, 640; im, g = tela(w, h, '#14121c'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(9); R(0, 0, w, 120, '#24222e'); [R(x, 0, 6, 120, '#1c1a26') for x in range(0, w, 50)]; [g.line([(x, 0), (x + 50, 26), (x + 100, 0)], fill=hexc('#3c3a4a'), width=2) for x in range(0, w, 100)]; R(0, 26, w, 3, '#3c3a4a')
    for x, a, b in ((60, 170, 74), (270, 260, 84), (570, 170, 74)): R(x - 5, 32, a + 10, b + 10, '#101018'); R(x, 37, a, b, '#10182c'); R(x - 5, 32, a + 10, 2, '#4c4a5c')
    for i in range(3):  # arquibancada do norte
        y = 126 + i * 24; c = ['#3c3846', '#454050', '#4e485a'][i]; R(40, y, w - 80, 24, c); R(40, y, w - 80, 2, '#6c6478'); R(40, y + 20, w - 80, 4, '#2a2634')
    R(40, 198, w - 80, 8, '#1c1a26'); R(372, 124, 56, 84, '#14121c'); R(376, 128, 48, 80, '#0c0a12'); [R(368, 124 + 0, 4, 84, '#8c3040'), R(428, 124, 4, 84, '#8c3040')]
    for s_ in (0, 1):  # laterais
        for i in range(3): x = 26 + i * 26 if not s_ else w - 52 - i * 26; R(x, 206, 26, 330, ['#3c3846', '#454050', '#4e485a'][i]); R(x if s_ else x + 24, 206, 2, 330, '#6c6478')
    R(104, 206, w - 208, 330, '#2c2a36'); [R(x, 206, 1, 330, '#262430') for x in range(104, w - 104, 32)]; [R(104, y, w - 208, 1, '#262430') for y in range(206, 536, 24)]; R(376, 206, 48, 60, '#5c2434'); R(376, 206, 2, 60, '#b08858'); R(422, 206, 2, 60, '#b08858'); R(0, 536, w, 104, '#1c1a26'); [R(40, 548 + i * 30, w - 80, 30, ['#3c3846', '#34303e', '#2c2836'][i]) for i in range(3)]
    ft = lambda P: [tuple(p) for p in P]; g.polygon(ft(OCT(1.13, 12)), fill=hexc('#14121c')); g.polygon(ft(OCT(1.12, 4)), fill=hexc('#3c2430')); g.polygon(ft(OCT(1.1)), fill=hexc('#6c2c3c')); g.polygon(ft(OCT(1.03)), fill=hexc('#24222c')); g.polygon(ft(OCT(1.0)), fill=hexc('#c4bcb4'))
    A = np.asarray(im).copy(); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(ft(OCT(1.0)), fill=255); m = np.asarray(m) > 0; R2 = np.random.RandomState(5); n = R2.randint(-5, 6, (h // 2 + 1, w // 2 + 1)).repeat(2, 0).repeat(2, 1)[:h, :w]; A[m] = np.clip(A[m].astype(int) + n[m][:, None], 0, 255); im = Image.fromarray(A.astype('uint8')); g = ImageDraw.Draw(im)
    g.polygon(ft(OCT(.93)), outline=hexc('#a89c94')); g.ellipse([AX - 62, AY - 42, AX + 62, AY + 42], outline=hexc('#8c2c3c'), width=4); g.ellipse([AX - 54, AY - 36, AX + 54, AY + 36], outline=hexc('#b0a49c')); g.pieslice([AX - 30, AY - 21, AX + 30, AY + 21], 60, 300, fill=hexc('#8c2c3c')); g.ellipse([AX - 12, AY - 18, AX + 40, AY + 18], fill=hexc('#c4bcb4')); [g.line([(AX + d * 40, AY - 14), (AX + d * 40, AY + 14)], fill=hexc('#8c8078'), width=3) for d in (-1, 1)]
    for _ in range(70): x, y = AX + r.uniform(-.8, .8) * RX, AY + r.uniform(-.8, .8) * RY; g.line([(x, y), (x + r.randrange(-9, 10), y + r.randrange(-4, 5))], fill=hexc('#b4aaa2'))
    return luzq(im, [[AX, AY, 330, (255, 244, 224), .75, .74], [165, 80, 150, (90, 130, 255), .3], [635, 80, 150, (90, 130, 255), .3], [400, 90, 200, (255, 90, 90), .25]], (.42, .4, .5)), dict(w=w, h=h, s=[[0, 0, 372, 208], [428, 0, w, 208], [372, 0, 428, 124], [0, 200, 104, 540], [w - 104, 200, w, 540], [0, 536, w, h]], oct=[AX, AY, RX, RY])
def grade6():  # grade do octógono: fundo (0) e frente (1), separadas
    o = []
    for fr in (0, 1):
        im = Image.new('RGBA', (800, 640)); g = ImageDraw.Draw(im); P = OCT(1.02); al = 40 if fr else 30; E = [(i, (i + 1) % 8) for i in range(8)]; m = Image.new('L', im.size, 0); dm = ImageDraw.Draw(m)
        for a, b in E:
            y = (P[a][1] + P[b][1]) / 2; f = y > AY + 4
            if f != bool(fr): continue
            q = [P[a], P[b], (P[b][0], P[b][1] - al), (P[a][0], P[a][1] - al)]; dm.polygon(q, fill=255)
        M = np.asarray(m) > 0; yy, xx = np.mgrid[0:640, 0:800]; rede = M & (((xx + yy) % 7 == 0) | ((xx - yy) % 7 == 0)); A = np.asarray(im).copy(); A[rede] = (150, 146, 166, 58 if fr else 120); im = Image.fromarray(A); g = ImageDraw.Draw(im)
        for a, b in E:
            y = (P[a][1] + P[b][1]) / 2; f = y > AY + 4
            if f != bool(fr): continue
            for d, c, e in ((-al, '#8c3040', 6), (-al - 2, '#c04c5c', 2), (0, '#5c2434', 3)): g.line([(P[a][0], P[a][1] + d), (P[b][0], P[b][1] + d)], fill=(*hexc(c), 200 if fr else 255), width=e)
        for i in range(8):
            if (P[i][1] > AY + 4) != bool(fr) : continue
            x, y = P[i]; g.rectangle([x - 4, y - al - 6, x + 4, y + 3], fill=(*hexc('#1c1a24'), 235)); g.rectangle([x - 3, y - al - 5, x - 2, y + 2], fill=(*hexc('#5c5868'), 255))
        o.append(im)
    return o
def corte6():  # corte do prédio: a rua em cima, a terra, os canos e a arena no fundo
    w, h = 720, 1240; im, g = tela(w, h, '#101428'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(8); [R(0, y, w, 6, '#%02x%02x%02x' % mist((14, 16, 38), (60, 50, 90), y / 260)) for y in range(0, 260, 6)]; [R(r.randrange(w), r.randrange(120), 1, 1, '#c8d0f0') for _ in range(70)]
    for k in range(16): x = k * 46; v = r.randrange(60, 170); R(x, 260 - v, 44, v, '#1c1e38'); [R(x + 6 + a * 11, 266 - v + b * 14, 5, 7, r.choice(['#e0a860', '#282c4c', '#282c4c', '#282c4c'])) for a in range(3) for b in range(v // 15)]
    R(150, 96, 420, 164, '#3c2c30'); R(142, 88, 436, 12, '#5c4448'); [R(170 + k * 66, 108, 34, 26, '#e0a860' if k in (1, 4) else '#2c3450') for k in range(6)]; R(158, 150, 404, 104, '#241418'); R(162, 154, 396, 96, '#c88440'); R(162, 154, 396, 30, '#e8a858'); [R(180 + k * 52, 162, 30, 26, '#5c3020') for k in range(4)]; [R(184 + k * 13 % 200, 170 + k // 16 * 0, 4, 14, ['#4c6c4c', '#a86c30', '#6c2c30'][k % 3]) for k in range(14)]; R(180, 214, 150, 36, '#5c3020'); R(176, 210, 158, 6, '#8c5a38')
    for x in (206, 262, 400, 440): R(x, 218, 8, 24, '#2c1c1c'); g.ellipse([x - 1, 208, x + 9, 219], fill=hexc('#2c1c1c'))
    letras(g, 300, 132, 'BAR MEIA-LUZ', 16, '#ffd080', 'c'); R(0, 254, w, 14, '#5c5868'); R(0, 268, w, 8, '#34303e')
    for y in range(276, 960, 4): k = (y - 276) / 700; R(0, y, w, 4, '#%02x%02x%02x' % mist((74, 52, 46), (26, 22, 34), k))
    for _ in range(420): x, y = r.randrange(w), r.randrange(284, 950); a = r.randrange(4, 22); g.ellipse([x, y, x + a, y + a * .6], fill=hexc(r.choice(['#4c3834', '#3c2c30', '#5c4640', '#2c2430'])))
    for y, c, e in ((360, '#5c7074', 16), (392, '#8c5444', 10), (600, '#4c5c64', 22), (642, '#7c6c50', 8), (820, '#5c7074', 14)): R(0, y, w, e, c); R(0, y + 2, w, 2, '#a8b0b4'); R(0, y + e - 2, w, 2, '#241e28'); [R(x, y - 3, 8, e + 6, '#34303c') for x in range(r.randrange(60), w, 150)]
    X = 462; R(X - 10, 154, 76, 806, '#17141e'); R(X, 154, 56, 806, '#2c2834'); [R(X, y, 56, 2, '#3c3846') for y in range(170, 960, 26)]; [R(X + a, 154, 2, 806, '#5c5868') for a in (4, 50)]; [R(X + 60, y, 4, 8, '#e04848') for y in range(200, 960, 70)]
    R(0, 940, w, 300, '#16141e'); R(0, 936, w, 8, '#5c5868'); [g.line([(x, 944), (x + 40, 972), (x + 80, 944)], fill=hexc('#4c4a5c'), width=3) for x in range(0, w, 80)]; [g.polygon([(x - 6, 962), (x + 6, 962), (300 + (x - 300) * .5 + 80, 1180), (300 + (x - 300) * .5 - 80, 1180)], fill=hexc('#34303c')) for x in (150, 300, 450)]
    for i in range(4): R(0, 1080 + i * 26, 130 - i * 24, 26, '#3c3846'); R(480 + i * 24, 1080 + i * 26, w, 26, '#3c3846')
    for i in range(4):
        for x in list(range(4, 126 - i * 24, 13)) + list(range(486 + i * 24, w - 4, 13)): c = r.choice(['#5c3440', '#34405c', '#4c4c54', '#64584c']); R(x, 1066 + i * 26, 9, 16, c); g.ellipse([x + 1, 1057 + i * 26, x + 8, 1066 + i * 26], fill=hexc(r.choice(PELE)))
    R(150, 1176, 300, 14, '#6c2c3c'); R(156, 1166, 288, 12, '#d8d0c4'); [R(x, 1116, 4, 52, '#24222c') for x in range(156, 446, 47)]; [g.line([(156, 1118 + k * 12), (440, 1118 + k * 12)], fill=hexc('#7c7888')) for k in range(4)]; R(154, 1112, 292, 5, '#a83c50'); R(0, 1186, w, 54, '#1c1a24'); R(456, 1000, 68, 188, '#17141e'); return im
OW, OH = 128, 104; PNG = {}
def objetos6():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None, alto=0): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s, alto)
    Q('poste6', lambda s: (s.lin([(ax, ay - 2), (ax, ay - 82)], 3.6, '#3c3a48'), s.lin([(ax, ay - 82), (ax + 16, ay - 86)], 3, '#3c3a48'), s.pol([(ax + 8, ay - 88), (ax + 26, ay - 88), (ax + 23, ay - 81), (ax + 10, ay - 81)], '#ffe0a0'), s.eli(ax, ay - 2, 6, 3, '#2c2a36')), [-5, -5, 5, 0])
    Q('mesab', lambda s: (s.lin([(ax, ay - 16), (ax, ay)], 4, '#3c2018'), s.lin([(ax - 10, ay), (ax + 10, ay)], 3, '#3c2018'), s.eli(ax, ay - 20, 23, 9, '#8c5638'), s.ret(ax - 8, ay - 32, 4, 10, '#4c6c4c'), s.ret(ax - 7, ay - 36, 2, 4, '#4c6c4c'), s.ret(ax + 4, ay - 28, 5, 7, '#e8c070'), s.eli(ax, ay - 25, 2.4, 3, '#ffd080', linha=0)), [-20, -15, 20, 0])
    Q('banco6', lambda s: (s.lin([(ax, ay - 14), (ax, ay)], 3, '#3c3a44'), s.eli(ax, ay, 8, 3, '#2c2a34'), s.eli(ax, ay - 16, 9, 4.4, '#74303c')), [-6, -6, 6, 0])
    Q('cadb', lambda s: (s.lin([(ax - 8, ay - 28), (ax - 8, ay)], 3, '#4c2a20'), s.ret(ax - 10, ay - 32, 5, 18, '#5c3426'), s.ret(ax - 10, ay - 14, 19, 5, '#74303c'), s.lin([(ax + 7, ay - 10), (ax + 7, ay)], 3, '#4c2a20')))
    Q('juke', lambda s: (s.pol([(ax - 18, ay - 44), (ax - 12, ay - 58), (ax + 12, ay - 58), (ax + 18, ay - 44), (ax + 18, ay), (ax - 18, ay)], '#8c3a2c'), s.pol([(ax - 12, ay - 42), (ax - 8, ay - 52), (ax + 8, ay - 52), (ax + 12, ay - 42), (ax + 12, ay - 28), (ax - 12, ay - 28)], '#f0c060'), s.eli(ax, ay - 38, 8, 5, '#2c1c24'), [s.ret(ax - 12, ay - 22 + k * 6, 24, 3, '#e8a050' if k % 2 else '#c05848', linha=0) for k in range(3)]), [-18, -14, 18, 0], 1)
    Q('planta6', lambda s: (s.pol([(ax - 9, ay - 14), (ax + 9, ay - 14), (ax + 7, ay), (ax - 7, ay)], '#4c3a34'), [s.pol([(ax, ay - 12), (ax + d * 9, ay - 24 - abs(d) * 2), (ax + d * 15, ay - 36 + abs(d - .5) * 6), (ax + d * 5, ay - 26)], '#34503c', suave=1) for d in (-1, -.4, .5, 1)]), [-9, -9, 9, 0])
    Q('balcao6', lambda s: None if 0 else s.ret(ax - 60, ay - 30, 120, 30, '#5c3020'))
    Q('micro', lambda s: (s.lin([(ax, ay), (ax, ay - 34)], 2.4, '#5c5a68'), s.eli(ax, ay - 36, 3.4, 4, '#24222c'), s.eli(ax, ay, 7, 3, '#3c3a48')), [-5, -5, 5, 0])
    Q('moto6', lambda s: ([(s.eli(ax + d, ay - 10, 11, 11, '#1c1c24'), s.eli(ax + d, ay - 10, 5, 5, '#6c6878', linha=0)) for d in (-20, 20)], s.pol([(ax - 22, ay - 20), (ax - 6, ay - 26), (ax + 12, ay - 28), (ax + 22, ay - 16), (ax + 4, ay - 9), (ax - 14, ay - 10)], '#742c38'), s.pol([(ax - 24, ay - 26), (ax - 4, ay - 28), (ax - 4, ay - 23), (ax - 22, ay - 21)], '#24222c'), s.lin([(ax + 18, ay - 12), (ax + 11, ay - 36), (ax + 4, ay - 38)], 2.6, '#8c8898')), [-30, -9, 30, 0])
    Q('placa6', lambda s: (s.pol([(ax - 13, ay - 32), (ax + 13, ay - 32), (ax + 16, ay), (ax - 16, ay)], '#3c2a24'), s.pol([(ax - 10, ay - 29), (ax + 10, ay - 29), (ax + 12, ay - 5), (ax - 12, ay - 5)], '#24302c'), [s.lin([(ax - 7, ay - 24 + k * 6), (ax + 6 - k * 2, ay - 24 + k * 6)], 1.4, '#e8dcc0', linha=0) for k in range(3)]), [-14, -7, 14, 0])
    folha([v[0] for v in L.values()], 8, '../img/objetos6.png', OW, OH); return {n: v[1] for n, v in L.items()}, [n for n, v in L.items() if v[2]]
def balcao():  # tampo e frente do balcão do bar (296 x 60)
    im = Image.new('RGBA', (296, 62)); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); R(0, 0, 296, 16, '#a86c40'); R(0, 0, 296, 2, '#e8b070'); R(0, 7, 296, 1, '#945c36'); R(0, 14, 296, 3, '#4c2818'); R(2, 17, 292, 42, '#6c3828'); [(R(8 + k * 41, 22, 32, 32, '#5a2e22'), R(8 + k * 41, 22, 32, 2, '#8c5038')) for k in range(7)]; R(0, 57, 296, 5, '#2c1610'); R(6, 53, 284, 2, '#c8a050')
    for x, c, v in ((30, '#4c6c4c', 13), (118, '#e8c070', 8), (212, '#8ca0a8', 9), (262, '#6c2c30', 14)): R(x, 6 - v + 2, 6, v, c); R(x + 1, 7 - v + 2, 1, v - 3, '#f8ecd0')
    return im
if __name__ == '__main__':
    par = sys.argv[1:]
    with Pool() as po:
        K = list(PG); T = [(e, L, k) for e in OG for L in 'bcl' for k in K]; folha(po.map(cg, T, 16), len(K), '../img/gente6.png', W, H); K2 = list(PT_); T = [(e, L, k) for e in ST for L in 'bcl' for k in K2]; folha(po.map(ct, T, 16), len(K2), '../img/torcida.png', 48, 72)
    q = lambda im, n, c=200: im.quantize(c, dither=0).save(f'../img/{n}.png', optimize=True); M = {}
    for n, f in (('sala6', sala6), ('rua6', rua6), ('bar6', bar6), ('arena6', arena6)): im, m = f(); q(im, n); M[n] = m
    q(corte6(), 'corte6'); ga = grade6(); [x.save(f'../img/grade6{k}.png', optimize=True) for k, x in enumerate(ga)]; balcao().save('../img/balcao6.png', optimize=True); ob, alto = objetos6()
    for n, m, cx_ in (('bar6', 'fundobar', (60, 0, 500, 220)), ('arena6', 'fundoarena', (60, 0, 740, 340)), ('rua6', 'fundonoite', (1200, 0, 1900, 350))): Image.open(f'../img/{n}.png').convert('RGB').crop(cx_).filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(f'../img/{m}.png', optimize=True)
    F = [dict(p=list(POSES[e]), e=[e]) for e in POSES]
    open('../temporada-1/ep-06-o-preco-da-informacao/dados.js', 'w').write('// Gerado por atelie/ep06.py: folhas dos lutadores, figurantes, torcida, mapas e objetos do EP 06.\nconst F6 = ' + json.dumps([[dict(p=list(POSES[e]), e=[e]), 'lut_' + e] for e in POSES] + [[dict(p=list(PG), e=OG), 'gente6']]) + ', TOR = ' + json.dumps(dict(p=list(PT_), n=len(ST), w=48, h=72)) + ', BU6 = ' + json.dumps(bustos6.ORB) + ', OB6 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + ', ALTO6 = ' + json.dumps(alto) + '; Object.assign(OB.s, OB6.s); Object.assign(MP, ' + json.dumps(M) + ');\n')
    Z = Image.new('RGB', (1880, 1900), (110, 100, 108)); y = 0
    for n, x, y, k in (('sala6', 0, 0, 1), ('bar6', 400, 0, 1), ('arena6', 1000, 0, 1), ('rua6', 0, 660, .79)): a = Image.open(f'../img/{n}.png').convert('RGB'); a = a.resize((int(a.width * k), int(a.height * k))); Z.paste(a, (x, y))
    [Z.paste(x, (1000, 0), x) for x in ga]; a = Image.open('../img/corte6.png').convert('RGB').resize((420, 723)); Z.paste(a, (0, 1010)); a = Image.open('../img/gente6.png').crop((0, 0, 1700, 80 * 3 * 4)); Z.paste(a.crop((0, 0, 1400, 560)), (440, 1010), a.crop((0, 0, 1400, 560))); a = Image.open('../img/torcida.png').crop((0, 0, 432, 288)); Z.paste(a, (440, 1580), a); a = Image.open('../img/objetos6.png'); Z.paste(a, (880, 1580), a); a = Image.open('../img/balcao6.png'); Z.paste(a, (520, 130), a); Z.save(S_ + 'm.png')
