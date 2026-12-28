# Temporada 2 · EP 02 — QUEM É DANIEL? Daniel sem o chapéu, a prisão da cidade, o esgoto, as ruas e a praça à noite. Rode: python ep15.py
import json, os, random, sys, math
import porto14 as P14, bustos6, rig6, ep14
from porto14 import *
from ep12 import luzq, cl12, xadrez, letras, placa
import lutadores9 as L9
CX, CY = bustos6.CX, bustos6.CY
HC, HL = '#1c1416', '#3a2822'
# ---- bonecos ----
_cv = P14.cabeca_v
def cabeca15(s, x, y, sp, vis, ro, ex):  # cachos soltos: volume em cima, dos lados e na testa
    if not sp.get('cachos'): return _cv(s, x, y, sp, vis, ro, ex)
    m = -1 if vis == 'e' else 1; c, n = rig6.cs(ro), rig6.sn(ro); P = lambda a, b: (x + a * m * c - b * n, y + a * m * n + b * c)
    s.eli(*P(-.6 if vis == 'l' else 0, -3.4), 9.4, 7.8, HC)
    P14._c0(s, x, y, {**sp, 'h': None, 'tipo': None}, vis, ro, ex)
    topo = [(9.2 * math.cos(a), -3.6 + 7.8 * math.sin(a)) for a in [math.pi + k * math.pi / 8 for k in range(9)]]
    B = {'b': topo + [(-9, .6), (9, .6), (-8.4, 4), (8.4, 4), (-5, -5.4), (-1.6, -4.4), (2, -5.2), (5.2, -4.2), (0, -8)], 'c': topo + [(a, b) for a in (-6, -3, 0, 3, 6) for b in (-6, -2.6, .6, 3.8)] + [(-9, 1), (9, 1), (8.4, 4.4), (-8.4, 4.4)], 'l': topo + [(-8.8, .8), (-8, 4.4), (-5, 2.6), (-4.4, -1), (-5, 5.6), (-2, 1), (1, -5), (4.4, -4.6), (6.6, -3.8), (-2, -7), (-5.6, -4)]}['l' if vis == 'e' else vis]
    for k, (a, b) in enumerate(B): s.eli(*P(a, b), 2.5, 2.3, HL if k % 3 == 1 else HC, linha=0)
    if vis != 'c':
        for e in ((-2.7, 2.7) if vis == 'b' else (3.6,)): [s.px(*P(e, q), k) for q, k in ((0, '#241420'), (1, sp['olho']))]; s.px(*P(e + 1, 0), '#f4f0ec')
rig6.cabeca = cabeca15; figura.__globals__['cabeca'] = cabeca15
C = L9.PC; ALT = lambda k: {q: v for q, v in C[k].items() if q != 'rif'}
PO15 = {**P14.PO, **{f'r{i}': p for i, p in enumerate(L9.COR)}, 'p1': C['p1'], 'k1': C['k1'], 'hu': C['hu'], 'jo': C['jo'], 'guar': M(tw=16, ln=8, bd=(66, 8, 70, 10), be=(74, 6, 64, 10)),
  'val0': G(ln=22, bd=(74, 24, 16), be=(56, 16, 26), pd=(16, 9, 22), pe=(-16, 9, 8)), 'val1': G(ln=26, bd=(56, 8, 34), be=(78, 26, 8), pd=(16, 9, 22), pe=(-16, 9, 8)), 'sob0': G(ln=6, bd=(160, 10, 10), be=(120, 14, 50), pd=(60, 10, 80), pe=(10, 9, 20)), 'sob1': G(ln=6, bd=(120, 14, 50), be=(160, 10, 10), pd=(10, 10, 20), pe=(60, 9, 80)),
  'cans': G(ln=42, hd=-16, bd=(26, 12, 14), be=(26, 12, 14), pd=(26, 12, 34), pe=(20, 12, 28)), 'mao': M(bd=(66, 4, 14), be=(4, 12, 18)), 'mao2': M(bd=(54, 4, 30), be=(4, 12, 18), ln=4), 'soco': M(bd=(84, 6, 6), be=(6, 12, 18), ln=4), 'fala': M(bd=(48, 24, 62), be=(6, 12, 18)), 'fala2': M(bd=(40, 30, 60), be=(40, 30, 60)), 'nuca': M(bd=(128, 34, 128, 50), hd=6), 'apt2': M(bd=(92, 18, 2), ln=6), 'olhb': M(hd=18),
  'se0': G(ln=6, hd=2, pd=(78, 12, 74), pe=(82, 12, 78), bd=(44, 12, 34), be=(44, 12, 34)), 'se1': G(ln=16, hd=12, pd=(78, 12, 74), pe=(82, 12, 78), bd=(52, 6, 50, 10), be=(52, 6, 50, 10)), 'se2': G(ln=-2, hd=-12, pd=(78, 12, 74), pe=(82, 12, 78), bd=(50, 26, 60), be=(40, 14, 34)), 'se3': G(ln=4, hd=2, pd=(78, 12, 74), pe=(82, 12, 78), bd=(66, 30, 40), be=(66, 30, 40)), 'se4': G(ln=20, hd=20, pd=(78, 12, 74), pe=(82, 12, 78), bd=(50, 4, 50, 14), be=(50, 4, 50, 14))}
DH = {**DAN, 'v': 0}; LAR = dict(c='#b0682c', manga='#b0682c', pn='#935826', sap='#d8d0c0')  # roupa de detento, como a dos presos do mapa
DP = {k: v for k, v in DH.items() if k not in ('luva', 'bota', 'cargo', 'punho', 'aba', 'gola_alta', 'ante')}
SP15 = {'dab': {**DP, **LAR, 'bucket': 0, 'cachos': 1}, 'dac': {**DH, 'bucket': 0, 'cachos': 1}, 'bcx': {**L9.UNI, 'mask': None, 'fuzil': None}, 'l15': ep14.ANTIGO}
GU = dict(c='#46566a', manga='#46566a', pn='#23272f', sap='#15161b', bota=1, cinto='#15161b', ecinto=1.6)
SPG = {'pg1': dict(pele='#dcae8c', bone='#242e3c', h='#3c2c24', vol=.4, **GU), 'pg2': dict(pele='#86563a', h='#1a1412', tipo='crespo', vol=.8, barba='#1a1412', z=1.05, **GU), 'pg3': dict(pele='#eac4a6', bone='#242e3c', h='#8c5c34', tipo='preso', rabo=8, z=.96, **GU),
  'pg4': dict(pele='#b88058', c='#1d2026', manga='#1d2026', pn='#1a1c22', sap='#101115', bota=1, bone='#15171c', mask='#23262e', cinto='#4c525e', ecinto=2, z=1.18, alt=.5, h='#1a1412', vol=.3), 'pg5': dict(pele='#e0b494', c='#1d2026', manga='#1d2026', pn='#1a1c22', sap='#101115', bota=1, bone='#15171c', mask='#23262e', cinto='#4c525e', ecinto=2, h='#1a1412', vol=.3),
  'sil': dict(pele='#c89470', c='#5c2230', manga='#5c2230', camisa='#d8d0c0', lap='#7c3444', grav='#c89c4c', terno=1, pn='#cfc8b8', sap='#2c1c18', h='#8c8a90', tipo='curto', vol=.9, barba='#7c7a80', z=1.12, alt=.35)}
PI15 = {**L9.PI9, 'jo': G(ln=20, hd=16, pd=(12, 12, 104), pe=(12, 12, 104), bd=(34, 2, 84, 30), be=(24, 16, 10), exp='d'), 'jo2': G(ln=27, hd=22, pd=(12, 12, 104), pe=(12, 12, 104), bd=(37, 2, 84, 30), be=(28, 16, 6), exp='d')}  # de joelhos, com os dois no chão
PO15.update(apoia=G(ln=12, hd=-6, bd=(16, 34, 4), be=(16, 34, 4)), joelho=G(ln=24, hd=2, pd=(76, 14, 84), pe=(0, 12, 94), bd=(26, 20, 16), be=(50, 10, 40)))  # sair de um buraco: braços firmes na borda, depois um joelho no chão
def cel15(a): t, e, L, k = a; return figura(SP15[e] if t else SPG[e], L, PO15[k] if t else PI15[k])
# ---- rostos ----
def cab_c(sp, v):
    if not sp.get('cachos'): return cab_d(sp, v)
    s = P14._cab({**sp, 'cab': None, 'h': None}, v); x, y = CX, CY; f = sp['D'] * v * 5.6; e = x + f * .4; w = sp['w']; R = np.random.RandomState(23); pl = sp['pele']; nx = x + f
    s.lin([(nx - 5.4, y + 8.4), (nx - 3.4, y + 10), (nx, y + 10.4), (nx + 3.4, y + 10), (nx + 5.4, y + 8.4)], 1.4, esc(pl, .3), linha=0); [s.px(nx + q, y + 9, esc(pl, .55)) for q in (-3, -2, 2, 3)]; [s.px(nx + q, y + 7, cla(pl, .28)) for q in (-1, 0)]; [s.px(nx + q, y + 12 + (abs(q) > 5), mist_(pl, '#2a1818', .34)) for q in range(-8, 9) if q % 3]
    for d in (-1, 1):
        for i in range(48): a = R.uniform(0, 1); lx = 4 + 12.5 * math.sin(.35 + a * 2.5); s.eli(x + f * .2 + d * (w - 2.2 + R.uniform(0, 1) * lx), y - 20 + a * 38, R.uniform(2.6, 3.7), R.uniform(2.4, 3.5), (HL, HC, HC)[i % 3], linha=1 if i % 2 else 0)
    s.eli(e, y - 21, w + 6, 13, HC)
    for i in range(104): a = R.uniform(math.pi, 2 * math.pi); q = R.uniform(.25, 1.04); s.eli(e + math.cos(a) * (w + 9) * q, y - 15 + math.sin(a) * 21.5 * q, R.uniform(2.8, 4), R.uniform(2.6, 3.7), (HL, HC, HC, HC)[i % 4], linha=1 if i % 2 else 0)
    for i in range(26): a = i / 25 * 2 - 1; s.eli(e + a * (w + 1), y - 14 + R.uniform(-3, 2.4) + abs(a) * 2, 3.2, 3.1, (HL, HC, HC)[i % 3], linha=1 if i % 2 else 0)
    for a, b in ((-15, -8.2), (-9.6, -8.6), (-4, -9.4), (1.6, -8), (7, -9), (12, -7.6), (-7, -24), (5, -28), (13, -21), (-15, -19), (0, -19)): s.eli(e + a, y + b, 2.3, 2.3, HC); s.lin([(e + a - 1.2, y + b), (e + a, y + b - 1.2), (e + a + 1.2, y + b)], .9, '#6c4c3c', linha=0)
    return s
_t6 = bustos6.tras6
BC = {k: v for k, v in BD.items() if k != 'bucket'}
BP = {**{k: v for k, v in BC.items() if k not in ('gola_alta', 'lap', 'ziper')}, 'b': 'camiseta', 'c': '#b0682c', 'texto': '#e4d8c0'}
BU15 = {'dac': {**BC, 'cachos': 1}, 'dacr': {**BC, 'cachos': 1, 'feliz': 1}, 'dacs': {**BC, 'cachos': 1, 'sor': 0}, 'dap': {**BP, 'cachos': 1}, 'dapr': {**BP, 'cachos': 1, 'feliz': 1}, 'sil': dict(pele='#c89470', D=-1, w=19.6, qx=12.4, b='terno', c='#5c2230', lap='#7c3444', cam='#d8d0c0', grav='#c89c4c', olho='#4c5c4c', sob='#6c6a70', gsob=3, cab='tras', h='#8c8a90', barba='#7c7a80', forte=1.12, olheira=1)}
# ---- cenários ----
CRE, VER, VES, CAP = '#a8a48e', '#5c7468', '#42564c', '#1a1d20'
def face(R, x0, x1, y, h, a=CRE, b=VER):  # parede de frente: creme em cima, faixa verde embaixo
    R(x0, y, x1 - x0, h, a); m = y + int(h * .46); R(x0, m, x1 - x0, y + h - m, b); R(x0, m, x1 - x0, 2, '#d0ccb4'); R(x0, y + h - 7, x1 - x0, 7, '#2c3632'); [R(x, y, 1, h - 7, esc(a if 1 else b, .12)) for x in range(x0 + 40, x1, 64)]; R(x0, y, x1 - x0, 5, esc(a, .45))
def ladr(R, r, x0, y0, x1, y1, a, b, q=32):
    [R(x, y, min(q, x1 - x), min(q, y1 - y), a if ((x - x0) // q + (y - y0) // q) % 2 else b) for y in range(y0, y1, q) for x in range(x0, x1, q)]; [R(x, y0, 1, y1 - y0, esc(a, .16)) for x in range(x0, x1, q)]; [R(x0, y, x1 - x0, 1, esc(a, .16)) for y in range(y0, y1, q)]
    for _ in range((x1 - x0) * (y1 - y0) // 2600): R(r.randrange(x0, x1 - 8), r.randrange(y0, y1 - 2), r.randrange(2, 8), 1, esc(a, .22))
def grades(R, x, y, w, h, c='#7c868c'): [(R(q, y, 4, h, '#15181b'), R(q, y, 2, h, c)) for q in range(x, x + w, 11)]; [(R(x, y + k, w, 4, '#15181b'), R(x, y + k, w, 2, c)) for k in (0, h // 2, h - 4)]
PRESO = lambda i: dict(pele=('#dcae8c', '#86563a', '#b88058', '#eac4a6')[i % 4], c='#a8642c', manga='#a8642c', pn='#8c5426', sap='#d8d0c0', h=('#1a1412', '#5c3c28', '#8c8890')[i % 3], tipo=('curto', 'crespo', 'curto')[i % 3], vol=.8, barba='#3c2c24' if i % 3 == 0 else None)
def cela(im, R, r, x, w, h, i, gente=1):
    R(x - 4, 14, w + 8, h - 14, '#22282a'); R(x, 18, w, h - 18, '#4c5450'); R(x, h - 26, w, 26, '#3c4240'); R(x + w // 2 - 11, 24, 22, 12, '#141a28'); [R(x + w // 2 - 11 + q, 24, 2, 12, '#7c868c') for q in (5, 10, 15)]
    R(x + 5, 54, 36, 5, '#6c747a'); R(x + 5, 48, 36, 6, '#b0ac98'); R(x + 5, h - 22, 36, 5, '#6c747a'); R(x + 5, h - 28, 36, 6, '#8c8878'); [R(x + q, 48, 2, h - 62, '#6c747a') for q in (5, 39)]; R(x + w - 20, h - 26, 13, 10, '#c8c8c0'); R(x + w - 18, h - 16, 9, 7, '#a8a8a0')
    [R(x + 46 + q * 3, 44 + q % 5 * 3 % 7, 1, 6, '#8c948c') for q in range(i % 5 + 4)]
    if gente and i % 4 != 2:
        k = ('id', 'cr', 'sen', 'bo0', 'olh')[i % 5]; f = Image.fromarray(figura(PRESO(i), 'b', L9.PI9[k])); im.alpha_composite(f, (x + w // 2 - 36, h - 82))
    grades(R, x, 16, w, h - 18)
def parede(R, x, y0, y1, gaps):  # parede vertical vista de cima, com vãos
    y = y0
    for a, b in gaps + [(y1, y1)]: R(x - 8, y, 16, a - y, CAP); R(x - 6, y, 12, a - y, '#6c7468'); R(x - 6, y, 3, a - y, '#8c9484'); a < y1 and R(x - 6, a - 5, 12, 5, VES); y = b
    return [[x - 8, p, x + 8, q] for p, q in zip([y0] + [b for _, b in gaps], [a for a, _ in gaps] + [y1])]
def divh(R, x0, x1, y, h, vaos, nomes=()):  # parede horizontal: tampo escuro, face e portas
    R(x0, y, x1 - x0, 12, CAP); R(x0, y + 2, x1 - x0, 6, '#6c7468'); face(R, x0, x1, y + 12, h - 12); S = []; a = x0
    for c in vaos: R(c - 34, y + 6, 68, h - 6, '#15181b'); R(c - 28, y + 12, 56, h - 12, '#3c423f'); R(c - 28, y + 12, 56, 10, '#22272a'); S.append([a, y, c - 28, y + h + 2]); a = c + 28
    S.append([a, y, x1, y + h + 2]); return S
def prisao15():
    w, h = 1520, 980; im, g = tela(w, h, '#101314'); im = im.convert('RGBA'); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: g.rectangle((x, y, x + a - 1, y + b - 1), fill=c) if a > 0 and b > 0 else None; r = random.Random(15); S = []
    # pisos
    ladr(R, r, 14, 112, 752, 330, '#6c7068', '#666a62'); ladr(R, r, 752, 112, 1506, 330, '#64605a', '#5e5a55'); ladr(R, r, 14, 400, 492, 640, '#7c7060', '#756a5b', 40); ladr(R, r, 492, 400, 928, 640, '#525c64', '#4c565e', 28); ladr(R, r, 928, 400, 1506, 640, '#80806c', '#74745f', 36); ladr(R, r, 14, 710, 568, 966, '#80786c', '#787064', 44); R(568, 710, 340, 256, '#54585a'); ladr(R, r, 908, 710, 1506, 966, '#6c787c', '#657175', 30)
    for x0, x1 in ((14, 752), (752, 1506)): R(x0, 132, x1 - x0, 4, '#b89038'); R(x0, 316, x1 - x0, 4, '#b89038')
    # ala A e ala especial
    face(R, 14, 1506, 0, 112); R(0, 0, w, 6, CAP)
    for i in range(7): cela(im, R, r, 26 + i * 103, 88, 112, i); placa(R, g, 70 + i * 103, 2, f'A{i + 1}', '#3c4c44', 26, 12)
    for i in range(4): cela(im, R, r, 776 + i * 118, 100, 112, i + 8); placa(R, g, 826 + i * 118, 2, f'E{i + 1}', '#5c2c30', 26, 12)
    # a cela do dono da ala: aberta, com tapete, TV, abajur e quadro
    R(1258, 10, 236, 102, '#22282a'); R(1262, 14, 228, 98, '#5c3038'); [R(x, 14, 1, 84, '#542a32') for x in range(1270, 1490, 12)]; R(1262, 96, 228, 16, '#3c2024'); R(1282, 60, 74, 12, '#c8c0ac'); R(1282, 70, 74, 24, '#7c3444'); R(1282, 48, 8, 46, '#4c3020'); R(1296, 56, 26, 9, '#ece4d0'); R(1376, 26, 44, 28, '#a88840'); R(1379, 29, 38, 22, '#4c6c74'); g.polygon([(1384, 50), (1398, 36), (1412, 50)], fill='#8c9c7c'); R(1438, 60, 40, 34, '#4c3020'); R(1441, 42, 34, 20, '#15181b'); R(1443, 44, 30, 15, '#6c9cac'); R(1364, 66, 8, 28, '#4c3020'); R(1360, 52, 16, 14, '#e8c070')
    R(1300, 118, 160, 60, '#5c2230'); R(1304, 122, 152, 52, '#74303e'); R(1312, 130, 136, 36, '#5c2230'); placa(R, g, 1376, 0, 'E5', '#5c2c30', 26, 12)
    S += [[0, 0, 1258, 114], [1258, 0, 1506, 98]]
    S += parede(R, 752, 0, 330, [(196, 280)]); S += divh(R, 0, w, 330, 72, [620, 1200]); S += parede(R, 492, 400, 640, [(490, 574)]); S += parede(R, 928, 400, 640, [(490, 574)]); S += divh(R, 0, w, 640, 72, [240, 1180]); S += parede(R, 568, 710, 966, [(800, 884)]); S += parede(R, 908, 710, 966, [(800, 884)])
    # administração
    placa(R, g, 120, 348, 'ADMINISTRAÇÃO', '#3c4c5c', 112, 13); [R(x, 350, 46, 30, '#141a28') or [R(x + q, 350, 2, 30, '#7c868c') for q in (11, 22, 33)] for x in (230, 300)]; R(392, 348, 66, 36, '#7c5c40'); [R(396 + (q * 13) % 50, 352 + (q * 7) % 22, 9, 7, ('#e8e4d4', '#d8c080', '#c0d0d8')[q % 3]) for q in range(9)]
    # controle: parede de monitores
    placa(R, g, 716, 346, 'CONTROLE', '#3c4c5c', 74, 13)
    for i in range(5): x = 664 + i * 50; R(x, 366, 44, 26, '#101416'); R(x + 2, 368, 40, 22, ('#2c4c50', '#34585c', '#28444c')[i % 3]); R(x + 6 + i * 3, 378, 14, 10, '#5c8c8c'); R(x + 2, 372 + i * 2, 40, 1, '#7cb0ac')
    # refeitório
    placa(R, g, 1020, 348, 'REFEITÓRIO', '#3c4c44', 88, 13); R(1270, 362, 200, 40, '#8c949a'); R(1270, 362, 200, 4, '#c0c8cc'); [R(1282 + q * 46, 350, 34, 14, '#5c646a') or R(1286 + q * 46, 353, 26, 6, ('#a86c3c', '#8c9c5c', '#c8b080', '#a84c3c')[q]) for q in range(4)]
    # recepção
    placa(R, g, 90, 660, 'RECEPÇÃO', '#3c4c5c', 74, 13); R(330, 660, 180, 34, '#15181b'); R(334, 664, 172, 26, '#5c8090'); [R(334 + q, 664, 2, 26, '#7c868c') for q in range(20, 172, 22)]; R(214, 946, 100, 20, '#7c2c34'); R(204, 962, 120, 18, '#3c4a5c'); [R(x, 712, 3, 6, '#b89038') for x in range(20, 560, 12)]
    # pátio: cimento, quadra e cerca
    for _ in range(240): x, y = r.randrange(576, 896), r.randrange(716, 960); R(x, y, r.randrange(2, 9), 1, r.choice(('#4a4e50', '#5e6264')))
    g.ellipse((682, 790, 792, 890), outline='#a8a48e', width=3); R(596, 836, 296, 3, '#a8a48e'); R(576, 652, 324, 60, '#22303c'); [R(x, 652, 1, 58, '#7c868c') for x in range(578, 900, 9)]; [R(576, y, 324, 1, '#7c868c') for y in range(656, 710, 9)]; R(576, 650, 324, 4, '#8c949a'); [R(576 + q * 9, 645 + q % 2 * 3, 8, 2, '#a0a8ac') for q in range(36)]; g.polygon([(576, 700), (640, 684), (700, 694), (770, 680), (840, 692), (900, 682), (900, 711), (576, 711)], fill='#1a2430'); [R(590 + (q * 37) % 300, 688 + q % 4 * 5, 2, 2, '#e8c070') for q in range(16)]; R(576, 704, 324, 8, '#4c5254')
    # lavanderia
    placa(R, g, 990, 660, 'LAVANDERIA', '#3c4c44', 88, 13); R(1330, 652, 130, 60, '#22272a'); [R(1334, y, 122, 5, '#7c8488' if y % 14 else '#6a7276') for y in range(656, 710, 7)]; R(1330, 708, 130, 8, '#b89038'); [R(1330 + q, 708, 10, 8, '#22272a') for q in range(0, 130, 20)]; [R(x, 664, 40, 3, '#7c868c') or R(x + 4, 667, 10, 24, '#b0ac98') or R(x + 20, 667, 14, 20, '#a8642c') for x in (1060, 1250)]
    for x, y in ((60, 260), (400, 200), (1010, 250), (640, 900), (1040, 900), (1420, 560)): g.ellipse((x, y, x + 60, y + 14), fill='#%02x%02x%02x' % tuple(mist(hexc('#5c605a'), (120, 130, 140), .15)))
    [R(x, 966, 0, 0, '#000') for x in ()]; R(0, 0, 14, h, CAP); R(w - 14, 0, 14, h, CAP); R(0, 966, 204, 14, CAP); R(324, 966, w, 14, CAP); S += [[0, 0, 14, h], [w - 14, 0, w, h], [0, 966, w, h]]
    L = [[x, 190, 150, (232, 240, 214), .5] for x in (120, 330, 540)] + [[x, 190, 150, (240, 220, 200), .42] for x in (850, 1080)] + [[1376, 130, 190, (255, 190, 120), .8], [250, 500, 210, (255, 226, 170), .6], [760, 440, 190, (140, 220, 224), .7], [1080, 510, 190, (240, 240, 210), .5], [1370, 480, 190, (240, 240, 210), .5], [264, 820, 230, (255, 226, 176), .6], [738, 830, 210, (150, 180, 240), .5], [1050, 820, 190, (214, 234, 240), .55], [1390, 800, 190, (214, 234, 240), .55]]
    return luzq(im.convert('RGB'), L, (.7, .73, .84)), dict(w=w, h=h, s=S)
VIG = [180, 300, 410, 520]
def esgoto15():
    w, h = 2560, 460; im, g = tela(w, h, '#0c1010'); R = lambda x, y, a, b, c: g.rectangle((x, y, x + a - 1, y + b - 1), fill=c) if a > 0 and b > 0 else None; r = random.Random(77); S = [[0, 0, w, 100], [0, 0, 14, h], [w - 14, 0, w, h], [0, 446, w, h]]
    def tij(x0, y0, x1, y1, c): [R(x, y, 18, 6, r.choice((c, cla(c, .06), esc(c, .08), c))) for k, y in enumerate(range(y0, y1, 7)) for x in range(x0 - (k % 2) * 10, x1, 19)]
    R(0, 0, w, 100, '#1c2422'); tij(0, 0, w, 94, '#4a564c'); R(0, 0, w, 8, '#0c1010'); R(0, 90, w, 10, '#26302c')
    for x in range(120, w, 320): g.pieslice((x - 44, 12, x + 44, 110), 180, 360, fill='#161c1a'); R(x - 44, 60, 88, 34, '#161c1a'); g.arc((x - 48, 8, x + 48, 112), 180, 360, fill='#6c7868', width=5); [R(x - 36 + q, 30, 3, 64, '#5c6660') for q in range(0, 76, 14)]; R(x - 10, 92, 20, 8, '#5c7c4c')
    R(0, 40, w, 9, '#7c5434'); R(0, 40, w, 2, '#a87c50'); [R(x, 36, 8, 17, '#5c3c28') for x in range(60, w, 140)]; R(0, 56, w, 5, '#5c6c70'); R(0, 56, w, 1, '#8c9ca0')
    for y in range(100, 446, 24):
        for x in range(-(y // 24 % 2) * 22, w, 44): c = r.choice(('#525a50', '#4d554b', '#575f54')); R(x, y, 43, 23, c); R(x, y, 43, 1, cla(c, .12))
    for _ in range(420): x, y = r.randrange(w), r.randrange(104, 440); R(x, y, r.randrange(3, 16), r.randrange(1, 4), r.choice(('#3c4a3a', '#48603c', '#3f473f')))
    # canal com pontes
    def canal(a, b): R(a, 232, b - a, 68, '#141c1a'); R(a, 238, b - a, 58, '#2c4438'); R(a, 228, b - a, 5, '#7c8474'); R(a, 298, b - a, 5, '#6c7466'); S.append([a, 234, b, 296])
    canal(14, 590); canal(670, 1000); [R(590 + q * 10, 226, 8, 80, '#7c868c' if q % 2 else '#6c767c') for q in range(8)]; R(590, 226, 80, 3, '#a8b0b4'); R(590, 303, 80, 3, '#a8b0b4')
    for x in VIG: R(x - 13, 74, 26, 22, '#1c1410'); R(x - 10, 77, 20, 16, '#8c4c30'); [R(x - 8 + q * 5, 79, 2, 12, '#2c1814') for q in range(4)]; R(x - 24, 104, 48, 126, '#4a4c42'); [R(x - 24 + q, y, 5, 3, '#a88840') for y in (104, 224) for q in range(0, 48, 10)]
    # parede com portão, câmara e passagem
    S += parede(R, 1008, 0, 446, [(150, 240)]); S += parede(R, 1600, 0, 446, [(180, 264)])
    R(1080, 150, 440, 250, '#3c443e'); [R(x, 150, 3, 250, '#5c665e') for x in range(1080, 1520, 12)]; [R(1080, y, 440, 3, '#5c665e') for y in range(150, 400, 12)]; [R(1080, y, 440, 4, '#8c8458') for y in (148, 398)]; [R(x, 148, 4, 254, '#8c8458') for x in (1080, 1518)]
    for x in (1130, 1470): R(x - 14, 8, 4, 104, '#8c949a'); R(x + 12, 8, 4, 104, '#8c949a'); [R(x - 14, y, 28, 3, '#b0b8bc') for y in range(14, 112, 12)]; R(x - 24, 0, 50, 10, '#e0d4a0')
    # o trecho da enchente: entulho e canos caídos, em zigue-zague
    for x, a, b in ((1790, 100, 290), (1960, 220, 446), (2120, 100, 290), (2280, 220, 446)):
        S.append([x - 24, a, x + 24, b]); R(x - 27, a, 54, b - a, '#15191a')
        for y in range(a, b - 8, 22): c = ('#7c5434', '#6c7478', '#5c4630')[(y // 22) % 3]; R(x - 24, y, 48, 19, c); R(x - 24, y, 48, 4, cla(c, .22)); R(x - 24, y + 15, 48, 4, esc(c, .35)); g.ellipse((x + 8, y + 2, x + 23, y + 17), fill=esc(c, .5)) if (y // 22) % 2 else None
        R(x - 27, b - 8, 54, 8, '#1c2220')
    [g.polygon([(x, 200), (x + 26, 214), (x, 228), (x, 219), (x - 22, 219), (x - 22, 209), (x, 209)], fill='#a88840') for x in (1690,)]
    R(2470, 8, 4, 108, '#a8b0b4'); R(2502, 8, 4, 108, '#a8b0b4'); [R(2470, y, 36, 3, '#c8d0d4') for y in range(14, 116, 12)]; R(2456, 0, 64, 10, '#fff0c0')
    return luzq(im, [[120, 170, 170, (214, 240, 190), .5], [620, 200, 170, (214, 240, 190), .55], [900, 260, 190, (255, 210, 140), .5], [1130, 120, 190, (255, 230, 170), .7], [1470, 120, 190, (255, 230, 170), .7], [1300, 300, 200, (190, 230, 200), .4], [1700, 220, 170, (255, 200, 130), .5], [2050, 250, 170, (190, 230, 200), .4], [2488, 90, 230, (255, 238, 190), .95]], (.62, .72, .72)), dict(w=w, h=h, s=S)
def rua15(noite):  # rua de lado (760x180, dobra na tela): noite azul ou manhã dourada
    N = noite; im, g, R = nova(760, 180); r = random.Random(5 if N else 9)
    degrade(R, 760, 0, 110, ['#0a1020', '#101a34', '#1c2844', '#2c3854'] if N else ['#5c6c94', '#a08ca0', '#e0a88c', '#ffdca4'])
    if N: [R(r.randrange(760), r.randrange(50), 1, 1, '#a8b4d0') for _ in range(50)]
    x = -10
    while x < 760: a = r.randrange(26, 60); b = r.randrange(40, 86); R(x, 110 - b, a, b, r.choice(('#141c30', '#182238') if N else ('#a88c94', '#b8988f'))); [R(p, q, 2, 3, '#d8b060') for p in range(x + 4, x + a - 3, 7) for q in range(115 - b, 106, 9) if r.random() < (.3 if N else .06)]; x += a
    x = 0; i = 0
    while x < 760:
        a = (118, 96, 134, 104, 122, 110, 90)[i % 7]; b = (84, 98, 76, 104, 88, 96, 80)[(i + (0 if N else 3)) % 7]; c = (('#2c2c3c', '#30303a', '#2a3440', '#382e38') if N else ('#b07c5c', '#a89478', '#94887c', '#b8906c'))[i % 4]; y = 122 - b
        R(x, y - 3, a, b + 3, esc(c, .5)); R(x + 2, y, a - 4, b, c); R(x + 2, y, a - 4, 3, cla(c, .2)); [R(x + 2, q, a - 4, 1, esc(c, .14)) for q in range(y + 8, 122, 7)]
        for p in range(x + 12, x + a - 18, 24):
            for q in range(y + 12, 78, 22): l = r.random() < (.22 if N else .1); R(p - 1, q - 1, 14, 16, esc(c, .5)); R(p, q, 12, 14, '#e8b868' if l else ('#1a2236' if N else '#7c94a0')); R(p, q + 6, 12, 1, esc(c, .5)); R(p - 2, q + 15, 16, 2, cla(c, .16)); not l and R(p + 2, q + 1, 3, 4, '#2c3a54' if N else '#b8d0d0')
        ab_ = i % 3 == 1; t = ('#7c2c34', '#2c5a50', '#3c4c7c', '#8c6a38')[i % 4]; R(x + 8, 88, a - 16, 34, esc(c, .55))
        if N and not ab_: [R(x + 10, q, a - 20, 2, '#4c5260' if q % 6 else '#3c414e') for q in range(90, 122, 3)]
        else: R(x + 10, 92, a - 36, 24, '#f0c878' if N else '#c8dce0'); R(x + 14, 94, 10, 20, '#ffe4a8' if N else '#e4f0f0'); R(x + a - 24, 92, 13, 30, esc(t, .3))
        [R(x + 6 + k * 8, 82, 8, 9, t if k % 2 else '#d8d0c0' if not N else '#6c7080') for k in range((a - 12) // 8)]; R(x + 6, 81, (a - 12) // 8 * 8, 2, cla(t, .25)); x += a; i += 1
    R(0, 122, 760, 20, '#3c4254' if N else '#c0a890'); [R(q, 122, 1, 20, '#333848' if N else '#a89078') for q in range(0, 760, 26)]; R(0, 122, 760, 2, '#5c6478' if N else '#e8cca8'); R(0, 131, 760, 1, '#333848' if N else '#a89078'); R(0, 142, 760, 5, '#6c7488' if N else '#d8c4ac'); R(0, 146, 760, 1, '#14161e')
    R(0, 147, 760, 33, '#1c2030' if N else '#5c5860'); [R(r.randrange(760), r.randrange(148, 180), r.randrange(2, 9), 1, '#262b3c' if N else '#66626a') for _ in range(260)]; [R(q, 170, 34, 2, '#5c6070' if N else '#d8c890') for q in range(6, 760, 64)]
    for q in (90, 330, 570): R(q, 40, 3, 92, '#12151c'); R(q + 1, 40, 1, 92, '#4c5468'); R(q - 14, 38, 18, 4, '#12151c'); R(q - 13, 41, 9, 2, '#ffe4a0' if N else '#d8d0c0'); R(q - 3, 128, 9, 5, '#12151c')
    for q in (210, 470, 690): R(q, 118, 14, 15, '#12151c'); R(q + 1, 119, 12, 13, '#3c5a4c' if N else '#5c7c64'); R(q - 1, 116, 16, 3, '#22282c')
    if N:
        L = Image.new('L', im.size, 0); d = ImageDraw.Draw(L)
        for q in (82, 322, 562): [d.polygon([(q - 4 - k, 42), (q + 4 + k, 42), (q + 58 - k * 3, 150), (q - 58 + k * 3, 150)], fill=18 + k * 6) for k in range(0, 9, 2)]; d.ellipse((q - 62, 126, q + 62, 150), fill=70)
        im.alpha_composite(Image.merge('RGBA', [Image.new('L', im.size, v) for v in (255, 214, 140)] + [L.point(lambda v: v // 1)]))
        for q in range(30, 760, 90): R(q, 158 + q % 3 * 5, 30, 1, '#4c587c')
    return im
def praca15():  # a mesma praça, de noite: tudo azulado, janelas acesas e o chão claro sob os postes
    im = Image.open(D + 'praca9.png').convert('RGB'); a = np.asarray(im).astype(float); lu = a.mean(2, keepdims=True); jan = (a[:, :, 0] > 225) & (a[:, :, 1] > 170) & (a[:, :, 2] < 190); jan[118:] = 0
    a = (lu * .55 + a * .45) * np.array([.30, .38, .62]) + np.array([4, 6, 14]); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; o = np.asarray(im).astype(float)
    for x, y in ((330, 214), (630, 214), (330, 446), (630, 446), (480, 330)): q = 210 if x == 480 else 128; k = np.clip(1 - np.hypot((xx - x), (yy - y) * 1.5) / q, 0, 1); k = np.floor(k * 9) / 9; a += (o * np.array([1, .84, .6]) * (.42 if x == 480 else .5) * k[..., None])
    a[jan] = (232, 184, 104); return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
def avenida15():  # a avenida de manhã, com ponto de fuga em (240, 78): a câmera fica parada e o carro vai embora (480x180)
    im, g, R = nova(480, 180); r = random.Random(4); degrade(R, 480, 0, 84, ['#5c6c94', '#a08ca0', '#e0a88c', '#ffe0ac']); F = (240, 78); g.ellipse((222, 58, 258, 94), fill='#fff0c4'); [R(x, 78 - b, 9, b + 4, '#b0909a') for x, b in ((196, 12), (206, 20), (264, 16), (274, 24))]
    P = lambda x, y, k: (F[0] + (x - F[0]) * k, F[1] + (y - F[1]) * k)
    g.polygon([P(-400, 230, .06), P(880, 230, .06), (880, 230), (-400, 230)], fill='#c0a890'); g.polygon([P(-10, 230, .05), P(490, 230, .05), (490, 230), (-10, 230)], fill='#5c5860')
    for e in (-14, 494): g.polygon([P(e, 230, .05), P(e + (6 if e > 0 else -6), 230, .05), (e + (22 if e > 0 else -22), 230), (e, 230)], fill='#e0cdb4')
    for k in range(9): a, b = .07 * 1.44 ** k, .07 * 1.44 ** (k + .55); g.polygon([P(236, 230, a), P(244, 230, a), P(244, 230, b), P(236, 230, b)], fill='#e8d8a0')
    for d in (-1, 1):
        ks = [1.7 * .72 ** i for i in range(11)]
        for i in range(9, -1, -1):
            b, a = ks[i], ks[i + 1]; X = 240 + d * 250; alt = (-190, -150, -230, -170, -210)[(i + (d > 0) * 2) % 5]; c = ('#b07c5c', '#a89478', '#94887c', '#b8906c', '#a87468')[(i * 2 + (d > 0)) % 5]; c = esc(c, .2) if d > 0 else c; c = mist_(c, '#f0c4a0', min(.55, i * .06)); g.polygon([P(X, alt, a), P(X, alt, b), P(X, 200, b), P(X, 200, a)], fill=c); g.line([P(X, alt, a), P(X, alt, b)], fill=cla(c, .3), width=2); g.line([P(X, alt, a), P(X, 200, a)], fill=esc(c, .3))
            for u in range(4):
                for v in range(7): k0 = a + (b - a) * (u * .24 + .06); k1 = k0 + (b - a) * .13; y = alt + 34 + v * 44; (g.polygon([P(X, y, k0), P(X, y, k1), P(X, y + 26, k1), P(X, y + 26, k0)], fill='#f0c878' if r.random() < .16 else mist_('#6c8898', '#e8c8b0', min(.5, i * .06))) if y + 26 < 130 else None)
            t = ('#7c2c34', '#2c5a50', '#3c4c7c', '#8c6a38')[i % 4]; g.polygon([P(X, 138, a), P(X, 138, b), P(X - d * 26, 152, b), P(X - d * 26, 152, a)], fill=mist_(t, '#f0c4a0', min(.5, i * .06)))
    for k in (.16, .24, .37, .56, .86):
        for x in (-2, 482): a, b, c = P(x, 200, k), P(x, -40, k), P(240 + (x - 240) * .84, -44, k); w = max(1, int(5 * k)); g.line([a, b], fill='#2c2a34', width=w); g.line([b, c], fill='#2c2a34', width=w)
    return im
def carro15():  # o carro do Daniel: o mesmo desenho de lado, em azul gasto
    a = np.asarray(Image.open(D + 'carlado14.png').convert('RGBA')).copy(); rgb = a[:, :, :3].astype(float); m = (np.abs(rgb - np.array(hexc('#2a2a38'))).sum(2) < 14); n = (np.abs(rgb - np.array(hexc('#34343f'))).sum(2) < 14); q = (np.abs(rgb - np.array(hexc('#15151d'))).sum(2) < 8); a[m, :3] = hexc('#3c6484'); a[n, :3] = hexc('#4c7494'); a[q, :3] = hexc('#24405c'); return Image.fromarray(a)
def carta15():  # a carta fechada na mão dele (120x90)
    im, g, R = nova(120, 90); K = '#100c14'; g.polygon([(18, 16), (94, 8), (100, 56), (24, 64)], fill=K); g.polygon([(20, 18), (92, 10), (98, 54), (26, 62)], fill='#e4dcc8'); g.line([(20, 18), (60, 40), (92, 10)], fill='#a89c84', width=2); g.line([(26, 62), (54, 38)], fill='#c8bca4'); g.line([(98, 54), (66, 36)], fill='#c8bca4'); g.ellipse((54, 32, 68, 46), fill='#5c1820'); g.ellipse((56, 34, 66, 44), fill='#8c2c34')
    g.polygon([(60, 90), (62, 66), (72, 50), (92, 44), (104, 52), (112, 72), (116, 90)], fill=K); g.polygon([(64, 90), (65, 68), (74, 53), (91, 47), (101, 54), (109, 73), (112, 90)], fill='#b87c54'); [g.line([(74 + k * 9, 54 + k), (70 + k * 9, 66)], fill='#8c5a3c') for k in range(3)]; g.polygon([(58, 90), (62, 80), (116, 80), (118, 90)], fill='#16161c'); return im
def objetos15():
    L = {}; OW, OH = 128, 104; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    Q('gr15', lambda s: ([s.lin([(ax + q, ay - 88), (ax + q, ay)], 2.4, '#8c969c') for q in (-4, 1, 6)], [s.lin([(ax - 7, ay - k), (ax + 8, ay - k)], 2.4, '#6c767c') for k in (4, 44, 84)], s.ret(ax - 5, ay - 52, 11, 12, '#a84038')), [-8, -84, 8, 2]); Q('grab15', lambda s: s.ret(ax - 6, ay - 88, 12, 8, '#6c767c'))
    Q('po15', lambda s: (s.ret(ax - 28, ay - 60, 56, 60, '#5c6a70'), s.ret(ax - 23, ay - 54, 46, 22, '#6c7c82', linha=0), s.ret(ax - 14, ay - 50, 28, 14, '#1c2830'), [s.lin([(ax + q, ay - 50), (ax + q, ay - 37)], 1.4, '#8c969c', linha=0) for q in (-7, 0, 7)], s.ret(ax + 14, ay - 26, 6, 10, '#c89c3c'), s.ret(ax - 24, ay - 8, 48, 4, '#b89038', linha=0)), [-30, -60, 30, 2])
    Q('lav15', lambda s: (s.ret(ax - 22, ay - 46, 44, 46, '#b0b8bc'), s.ret(ax - 22, ay - 46, 44, 9, '#8c969c', linha=0), s.eli(ax, ay - 19, 14, 14, '#5c666c'), s.eli(ax, ay - 19, 10, 10, '#24343c'), s.lin([(ax - 6, ay - 23), (ax - 1, ay - 27)], 1.8, '#a8c8d0', linha=0), s.px(ax + 14, ay - 42, '#78d890'), s.px(ax + 9, ay - 42, '#e8c050')), [-23, -16, 23, 0])
    Q('ces15', lambda s: (s.pol([(ax - 24, ay - 32), (ax + 24, ay - 32), (ax + 20, ay - 6), (ax - 20, ay - 6)], '#7c8890'), s.eli(ax - 8, ay - 34, 12, 7, '#d8d4c4'), s.eli(ax + 9, ay - 33, 11, 6, '#a8642c'), [s.eli(ax + q, ay - 3, 3, 3, '#1c1d22') for q in (-16, 16)]), [-24, -16, 24, 0])
    Q('mre15', lambda s: (s.ret(ax - 46, ay - 10, 92, 6, '#4c5458'), s.ret(ax - 42, ay - 34, 84, 14, '#9ca49c'), s.ret(ax - 42, ay - 20, 84, 4, '#6c746c', linha=0), [s.ret(ax + q, ay - 18, 5, 16, '#4c5458') for q in (-34, 29)], s.ret(ax - 28, ay - 31, 18, 7, '#c89c5c'), s.ret(ax + 8, ay - 32, 18, 7, '#8ca8b0')), [-46, -26, 46, 0])
    Q('bal15', lambda s: (s.ret(ax - 56, ay - 34, 112, 10, '#a08058'), s.ret(ax - 56, ay - 24, 112, 24, '#6c5438'), [s.ret(ax - 50 + q * 28, ay - 20, 22, 15, '#7c6244', linha=0) for q in range(4)], s.ret(ax - 40, ay - 50, 24, 17, '#23262c'), s.ret(ax + 14, ay - 38, 20, 5, '#e8e4d4')), [-57, -20, 57, 0])
    for n, a in (('val15a', 0), ('val15b', .52)): Q(n, lambda s, a=a: (s.ret(ax - 5, ay - 22, 10, 22, '#6c5438'), s.ret(ax - 16, ay - 8, 32, 8, '#5c6c70'), s.eli(ax, ay - 34, 16, 14, '#a83c34'), s.eli(ax, ay - 34, 11.5, 9.6, '#26302c'), [s.lin([(ax - 13 * math.cos(q + a), ay - 34 - 11 * math.sin(q + a)), (ax + 13 * math.cos(q + a), ay - 34 + 11 * math.sin(q + a))], 3, '#c85044', linha=0) for q in (0, 1.05, 2.1)], s.eli(ax, ay - 34, 3.4, 3.4, '#e8c050')), [-17, -10, 17, 0])
    Q('bue15a', lambda s: (s.eli(ax, ay - 12, 30, 15, '#5c666a'), s.eli(ax, ay - 12, 26, 12, '#6c777c', linha=0), [s.lin([(ax - 20 + q * 8, ay - 18), (ax - 20 + q * 8, ay - 6)], 2, '#3c464a', linha=0) for q in range(6)])); Q('bue15b', lambda s: (s.eli(ax, ay - 12, 30, 15, '#5c666a'), s.eli(ax, ay - 11, 26, 12, '#070a0a'), s.lin([(ax - 12, ay - 16), (ax - 12, ay - 4)], 2, '#5c666a', linha=0), s.lin([(ax + 4, ay - 18), (ax + 4, ay - 4)], 2, '#5c666a', linha=0), s.eli(ax + 40, ay - 20, 18, 9, '#6c777c')))
    Q('cam15', lambda s: (s.ret(ax - 52, ay - 62, 74, 54, '#d0d4d0'), s.ret(ax - 52, ay - 40, 74, 7, '#4c6c84', linha=0), s.pol([(ax + 22, ay - 50), (ax + 42, ay - 48), (ax + 54, ay - 28), (ax + 54, ay - 8), (ax + 22, ay - 8)], '#d0d4d0'), s.pol([(ax + 28, ay - 45), (ax + 40, ay - 43), (ax + 48, ay - 28), (ax + 28, ay - 28)], '#24303c'), [s.eli(ax + q, ay - 6, 8, 8, '#1a1b20') for q in (-34, 38)]), [-54, -20, 56, 0])
    Q('arm15', lambda s: (s.ret(ax - 24, ay - 62, 48, 62, '#5c6c64'), [s.ret(ax - 21 + q * 15, ay - 58, 13, 54, '#6c7e74') for q in range(3)], [s.lin([(ax - 18 + q * 15, ay - 50), (ax - 11 + q * 15, ay - 50)], 1.4, '#3c4a42', linha=0) for q in range(3)]), [-25, -14, 25, 0]); Q('ces15b', lambda s: (s.lin([(ax, ay), (ax, ay - 74)], 4, '#5c666a'), s.ret(ax - 20, ay - 88, 40, 26, '#c8ccc8'), s.ret(ax - 8, ay - 78, 16, 11, '#a84038'), s.eli(ax, ay - 60, 9, 3, '#d87038')), [-6, -6, 6, 0]); Q('crac15', lambda s: (s.ret(ax - 6, ay - 9, 12, 8, '#e8e4d4'), s.ret(ax - 4, ay - 7, 4, 4, '#4c6c84', linha=0), s.lin([(ax - 5, ay - 9), (ax, ay - 16), (ax + 5, ay - 9)], 1.4, '#a84038')))
    folha([v[0] for v in L.values()], 8, D + 'objetos15.png', OW, OH); return {n: v[1] for n, v in L.items()}
if __name__ == '__main__':
    from multiprocessing import Pool; so = sys.argv[1:]; q = lambda im, n, c=200: im.convert('RGB').quantize(c, dither=0).save(D + n + '.png', optimize=True)
    F = []; T = {}
    for t, S_, K, n in ((1, {k: SP15[k] for k in ('dab', 'bcx')}, PO15, 'gente15'), (1, {k: SP15[k] for k in ('dac', 'l15')}, PO15, 'gente15b'), (0, SPG, PI15, 'prisao15g')): F.append([dict(p=list(K), e=list(S_)), n]); T[n] = [(t, e, l, k) for e in S_ for l in 'bcl' for k in K]
    if not so or 'gente' in so:
        with Pool() as po: [folha(po.map(cel15, T[n], 12), len(f['p']), D + n + '.png', SW, SH) for f, n in F]
    if not so or 'rostos' in so:
        bustos6.cabeca6, bustos6.olhos6, bustos6.boca6, bustos6.corpo6 = cab_c, olh_d, boc_d, cor_d; BU = {k: ({**v, 'gola_alta': True} if k[:3] == 'dac' else v) for k, v in BU15.items()}; bustos6.grava(BU, 'bustos15')
    a, ma = prisao15(); b, mb = esgoto15(); q(a, 'prisao15'); q(b, 'esgoto15'); c = praca15(); q(c, 'praca15'); rn, rd = rua15(1), rua15(0); q(rn, 'rua15n'); q(rd, 'rua15d'); ob = objetos15(); [f().save(D + n + '.png', optimize=True) for n, f in (('avenida15', avenida15), ('carlado15', carro15), ('carta15', carta15))]
    for n, i, cx_ in (('fundopris15', a, (780, 20, 1240, 250)), ('fundoesg15', b, (1040, 20, 1540, 270)), ('fundopraca15', c, (240, 40, 720, 280)), ('fundorua15', rn, (60, 10, 340, 150)), ('fundomanha15', rd, (60, 10, 340, 150)), ('fundolav15', a, (930, 650, 1330, 850))): i.convert('RGB').crop(cx_).filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(D + n + '.png', optimize=True)
    mp = json.load(open('../js/mapas15.tmp')) if 0 else None
    pr = {**ma}; pc = {**dict(w=960, h=500)}
    open('../temporada-2/ep-02-quem-e-daniel/dados.js', 'w').write('// Gerado por atelie/ep15.py: folhas, mapas e objetos da Temporada 2 · EP 02.\nF14.push(' + ', '.join(json.dumps(f) for f in F) + ');\nconst OB15 = ' + json.dumps(dict(n=list(ob), s={k: v for k, v in ob.items() if v})) + ', VIG15 = ' + json.dumps(VIG) + '; Object.assign(OB.s, OB15.s); Object.assign(MP, ' + json.dumps(dict(prisao15=ma, esgoto15=mb)) + ', { praca15: MP.praca9 });\n'); print('ok', len(PO15))
