# EP 02 — Alvo Novo: personagens, objetos e mapas. Não mexe nos arquivos do EP 01. Grava temporada-1/ep-02-alvo-novo/dados.js
import json, random, sys
import atores as A1
from atores import *
from bonecos import boneco, PO, W as BW, H as BH
from cenas import luz, cidade
from mapas import novo as tela, m_, xadrez, borda
O = '/tmp/claude-0/s/517855248896/scratchpad/'; OW, OH = 128, 104
# ---- retratos grandes (só as poses usadas de perto)
POSES['dorme'] = q(1); P2 = ['id0', 'dorme', 'fa', 'an', 'av', 'am']
def boca_tensa(s): x, y = int(round(s.hx)), int(round(s.hy)); s.mapa(x - 2, y + 5, ['kkkkkk', 'kwkwkk', '.kkkk.'], dict(k='#5c2438', w='#f0ece8'))
def crianca(s, h, iris, br):
    c = '#8c9098'; s.bra(0, c); s.pernas2('#6c7078', '#30323a'); s.torso(c, 6.4); s.tp([(1, 18), (5.4, 18), (5.4, 13.6), (1, 13.6)], '#e4e4e4', linha=0); an = s.nome in ('an', 'av', 'am') and h != '#1e1f2a'; s.cabeca(); s.rosto(iris, 'bravo' if an else 'serio', 'nada' if an else 'reta', sobr=h if h == '#1e1f2a' else '#8c6c40', blush=0)
    if an: boca_tensa(s)
    s.topo(h, 1); s.franja(h, 'lado' if h == '#1e1f2a' else 'pontas'); s.brilhocab(br); s.bra(1, c)
def dezs(s, jaq=1, masc=1):  # 17 em casa (camiseta), de jaqueta e com a máscara
    c = '#24252e' if jaq else '#2c2d38'; h = '#1e1f2a'; pl = '#e8cdbb'; s.bra(0, c if jaq else pl, luva='#17171e' if jaq else pl); s.pernas2('#20212a', '#121218', e=(7.2, 5.2)); s.torso(c, 7.6 if jaq else 7)
    if jaq: s.lin([s.em(2, 22), s.em(1.6, 0)], 1, '#4c5064', linha=0); s.tp([(-6, 22.6), (6.4, 22.6), (5, 26), (-4, 26)], c)
    s.cabeca(); s.rosto('#808898', 'fecha' if s.nome == 'dorme' else 'serio', 'nada' if masc else 'reta', sobr=h, blush=0)
    if masc: s.cab([(-8.8, 4.8), (0, 5.6), (9, 4.6), (7.8, 8.6), (1, 10.8), (-6.8, 8.8)], '#17171e'); s.lin([(s.hx - 9, s.hy + 5), (s.hx - 9.6, s.hy + 1)], .8, '#17171e', linha=0)
    s.topo(h, .9); s.franja(h, 'lado'); s.brilhocab('#565c78'); s.bra(1, c if jaq else pl, luva='#17171e' if jaq else pl)
def doze(s):  # foto da ficha
    c = '#3c404c'; h = '#d0b078'; s.bra(0, c); s.pernas2(c, '#15151c'); s.torso(c, 7.6); s.tp([(-5, 22.6), (6, 22.6), (4.6, 25.6), (-3.4, 25.6)], '#2c2f3a'); s.cabeca(); s.rosto('#78b0d0', 'serio', 'reta', sobr='#94743c', blush=0); s.topo(h, 1); s.franja(h, 'meio'); s.brilhocab('#f4e4b4'); s.bra(1, c)
def guarda(s, v=0):
    c = '#4c5040' if not v else '#5c4c40'; h = '#2c2420' if not v else '#54382c'; s.bra(0, c, e=(6.4, 5)); s.pernas2('#30332e', '#15151c', e=(8, 6)); s.torso(c, 8.4); s.tp([(-7, 20), (7, 20), (7, 4), (-7, 4)], '#2c2f2a' if not v else '#34302c'); s.cara('#808070', h, 'serio'); s.topo(h, .3); s.franja(h, 'reta')
    if not v: s.cab([(-9.8, -3), (9.6, -3), (9, -9), (3, -11.4), (-5, -11.4), (-9.4, -9)], '#30332e')
    s.bra(1, c, e=(6.4, 5))
E2 = dict(k17=(lambda s: crianca(s, '#1e1f2a', '#808898', '#565c78'), '#ecd2c0', .9), k12=(lambda s: crianca(s, '#d0b078', '#78b0d0', '#f4e4b4'), '#f4dccc', .92), d17s=(lambda s: dezs(s, 0, 0), '#ecd2c0', 1), d17c=(lambda s: dezs(s, 1, 0), '#ecd2c0', 1), d17b=(dezs, '#ecd2c0', 1), d12=(doze, '#f6e0d2', 1), gua1=(guarda, '#a87450', 1.04), gua2=(lambda s: guarda(s, 1), PELE3, 1.04))
A1.E_.update(E2)
# ---- bonecos do mapa
base = dict(c='#8c9098', pn='#6c7078', num=1, z=.84, alt=-3); pr = dict(pele='#ecd2c0', h='#1f2029', olho='#808898', vol=1.5)
B2 = dict(k17={**base, 'h': '#23242f', 'vol': 1.2}, k12={**base, 'h': '#d0b078', 'olho': '#6ca4c8', 'pele': '#f4dccc', 'fr': 'meio'}, d17s=dict(**pr, c='#30313c', pn='#262731', sap='#e0c4b0', nu=1), d17c=dict(**pr, c='#24252e', lap='#4c5064', luva='#17171e', sap='#121218'), d17b=dict(**pr, c='#24252e', lap='#4c5064', luva='#17171e', sap='#121218', masc=1),
  gua1=dict(c='#5c6250', pn='#30332e', pele='#a87450', h='#2c2420', chapeu='#30332e', cam='#2c2f2a', fr='curto', vol=.3, z=1.12, alt=1, arma='bastao'), gua2=dict(c='#6c5848', pn='#34302c', pele='#f0ccb0', h='#54382c', cam='#34302c', fr='reta', z=1.06, arma='bastao'))
# ---- objetos
def objetos():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    M = '#6c5c4c'
    Q('cama', lambda s: (s.ret(ax - 50, ay - 14, 100, 14, '#3c3430'), s.ret(ax - 50, ay - 40, 100, 27, '#a8acb8'), s.ret(ax + 24, ay - 38, 22, 22, '#dcdce4'), s.ret(ax + 48, ay - 50, 5, 48, '#4c403a'), s.ret(ax - 53, ay - 44, 5, 42, '#4c403a')), [-52, -40, 52, 0])
    Q('manta', lambda s: s.pol([(ax - 49, ay - 41), (ax + 8, ay - 41), (ax + 12, ay - 30), (ax + 9, ay - 10), (ax - 49, ay - 10)], '#4c5468'))
    arm = lambda s, ab: (s.ret(ax - 26, ay - 74, 52, 74, '#54463c'), *([s.ret(ax - 22, ay - 68, 44, 60, '#1c1a20'), s.lin([(ax - 20, ay - 62), (ax + 20, ay - 62)], 1.4, '#8c8c98', linha=0), [s.pol([(ax + q - 5, ay - 60), (ax + q + 5, ay - 60), (ax + q + 6, ay - 30), (ax + q - 6, ay - 30)], c) for q, c in ((-12, '#2c2e3a'), (1, '#24252e'), (13, '#34363f'))], s.pol([(ax - 26, ay - 74), (ax - 38, ay - 68), (ax - 38, ay + 1), (ax - 26, ay - 4)], '#64544a'), s.pol([(ax + 26, ay - 74), (ax + 38, ay - 68), (ax + 38, ay + 1), (ax + 26, ay - 4)], '#64544a')] if ab else [s.ret(ax - 23, ay - 70, 22, 64, '#64544a'), s.ret(ax + 1, ay - 70, 22, 64, '#64544a'), s.eli(ax - 4, ay - 36, 1.4, 1.4, '#c8b890'), s.eli(ax + 4, ay - 36, 1.4, 1.4, '#c8b890')]))
    Q('armario', lambda s: arm(s, 0), [-26, -14, 26, 0]); Q('armarioA', lambda s: arm(s, 1), [-26, -14, 26, 0])
    Q('criado', lambda s: (s.ret(ax - 13, ay - 14, 26, 14, '#4c403a'), s.ret(ax - 14, ay - 24, 28, 11, '#64544a'), s.pol([(ax - 6, ay - 21), (ax + 1, ay - 21), (ax + 1, ay - 16), (ax - 6, ay - 16)], '#20242e')), [-13, -16, 13, 0])
    def palete(s, c, n=2):
        s.ret(ax - 36, ay - 7, 72, 6, '#7c6448'); [s.ret(ax + q, ay - 5, 6, 5, '#5c4834') for q in (-34, -3, 28)]
        for j in range(n):
            for i in range(3): x = ax - 34 + i * 23; y = ay - 8 - j * 17; s.ret(x, y - 14, 22, 14, esc_(c, .18)); s.ret(x, y - 24, 22, 11, c); s.lin([(x + 1, y - 7), (x + 21, y - 7)], 1.6, '#48a0a8' if (i + j) % 3 else '#c8b060', linha=0)
        s.lin([(ax - 10, ay - 26 - n * 8), (ax - 10, ay - 8)], 1, '#c8ccd4', linha=0); s.lin([(ax + 12, ay - 26 - n * 8), (ax + 12, ay - 8)], 1, '#c8ccd4', linha=0)
    esc_ = lambda c, k: '#%02x%02x%02x' % tuple(int(v) for v in mist(hexc(c), (16, 10, 28), k))
    Q('palete', lambda s: palete(s, '#8c8478'), [-36, -30, 36, 0]); Q('palete1', lambda s: palete(s, '#7c8488', 1), [-36, -28, 36, 0])
    Q('aberta', lambda s: (s.ret(ax - 22, ay - 20, 44, 20, '#6c6458'), s.ret(ax - 22, ay - 34, 44, 15, '#24202a'), [s.eli(ax + a, ay - b, 6, 5, c) for a, b, c in ((-14, 28, '#58b0b8'), (-2, 30, '#489ca8'), (11, 28, '#58b0b8'), (-8, 23, '#6cc4c8'), (5, 24, '#58b0b8'))], s.lin([(ax - 22, ay - 20), (ax + 22, ay - 20)], 1.6, '#8c8478'), s.brilho(ax, ay - 28, 26, '#48b0c0', .3)), [-22, -24, 22, 0])
    Q('tambor', lambda s: (s.ret(ax - 11, ay - 26, 22, 24, '#4c5c60'), s.eli(ax, ay - 2, 11, 4, '#4c5c60', linha=0), s.eli(ax, ay - 27, 11, 5, '#7c8c90'), s.lin([(ax - 11, ay - 14), (ax + 11, ay - 14)], 1.4, '#344044', linha=0)), [-11, -14, 11, 1])
    Q('bancada', lambda s: ([s.ret(ax + q, ay - 16, 4, 16, '#3c4048') for q in (-34, 30)], s.ret(ax - 38, ay - 34, 76, 19, '#6c7078'), [s.pol([(ax + a, ay - 32), (ax + a + 11, ay - 32), (ax + a + 11, ay - 20), (ax + a, ay - 20)], '#e4e0d4') for a in (-32, -17, 4)], [s.lin([(ax + a + 2, ay - 29 + k * 3), (ax + a + 9, ay - 29 + k * 3)], .7, '#8c8c98', linha=0) for a in (-32, -17, 4) for k in range(3)], s.lin([(ax + 28, ay - 24), (ax + 24, ay - 44), (ax + 16, ay - 48)], 1.6, '#3c4048'), s.pol([(ax + 19, ay - 51), (ax + 9, ay - 48), (ax + 12, ay - 42), (ax + 20, ay - 46)], '#a83c40')), [-38, -26, 38, 0])
    Q('empilha', lambda s: (s.ret(ax - 40, ay - 5, 30, 3, '#5c6068'), s.lin([(ax - 13, ay - 4), (ax - 13, ay - 58)], 3, '#4c5058'), s.lin([(ax - 7, ay - 4), (ax - 7, ay - 58)], 2, '#4c5058'), s.ret(ax - 6, ay - 30, 42, 24, '#b88c38'), s.ret(ax + 20, ay - 38, 18, 14, '#a07830'), s.ret(ax + 2, ay - 36, 14, 9, '#2c2c34'), s.lin([(ax - 3, ay - 28), (ax + 1, ay - 60), (ax + 24, ay - 60), (ax + 26, ay - 36)], 2, '#34363e'), s.eli(ax + 2, ay - 5, 7, 6, '#18181f'), s.eli(ax + 28, ay - 5, 7, 6, '#18181f'), s.eli(ax + 2, ay - 5, 3, 2.6, '#8c94a0', linha=0), s.eli(ax + 28, ay - 5, 3, 2.6, '#8c94a0', linha=0)), [-38, -22, 38, 0])
    Q('portao', lambda s: ([s.lin([(ax, ay - y), (ax, ay - y - 9)], 4.4, '#70787e') for y in range(2, 74, 12)], s.lin([(ax - 3.4, ay - 80), (ax - 3.4, ay)], 2.4, '#8c969c'), s.lin([(ax + 3.4, ay - 80), (ax + 3.4, ay)], 2.4, '#8c969c'), [s.lin([(ax - 3, ay - y), (ax + 3, ay - y - 4)], 2, '#c89838', linha=0) for y in range(6, 78, 24)]), [-8, -84, 8, 0])
    F = [v[0] for v in L.values()]; folha(F, 8, '../img/objetos2.png', OW, OH); return {n: v[1] for n, v in L.items()}
# ---- mapas
def arena():
    w, h = 480, 380; im, g = tela(w, h, '#0c0c14'); r = random.Random(3); xadrez(g, 0, 60, w, h, '#14151f', '#11121a', 30); cx, cy = 240, 206
    for y in range(60): g.line([(0, y), (w, y)], fill=mist((6, 6, 10), (16, 17, 26), y / 60))
    ot = lambda R, k=.74, d=0: [(cx + R * math.cos(math.radians(22.5 + i * 45)), cy + d + R * k * math.sin(math.radians(22.5 + i * 45))) for i in range(8)]
    g.polygon(ot(150, d=14), fill=hexc('#0a0a10')); g.polygon(ot(142, d=10), fill=hexc('#3c2430')); g.polygon(ot(142), fill=hexc('#5c3440')); g.polygon(ot(134), fill=hexc('#b0b4c0')); g.polygon(ot(122), fill=hexc('#a0a5b4')); g.line(ot(122) + ot(122)[:1], fill=hexc('#8c3040'), width=2)
    for y in range(110, 310, 14): [g.point((x, y), fill=hexc('#949aa8')) for x in range(110, 370, 6) if im.getpixel((x, y)) == hexc('#a0a5b4')]
    for k, ch in enumerate(('0110 1001 1000 1001 0110', '0110 1001 1000 1001 0110', '0110 1001 1111 1001 1001')):
        for a, l in enumerate(ch.split()): [g.rectangle([cx - 38 + k * 28 + b * 5, cy - 14 + a * 6, cx - 34 + k * 28 + b * 5, cy - 9 + a * 6], fill=hexc('#8c909e')) for b, v in enumerate(l) if v == '1']
    V = ot(140); [(g.rectangle([x - 3, y - 34, x + 3, y + 2], fill=hexc('#24252f')), g.rectangle([x - 3, y - 34, x - 1, y + 2], fill=hexc('#4c5064'))) for x, y in V if y < cy]
    for i in range(8):
        a, b = V[i], V[(i + 1) % 8]
        if a[1] < cy and b[1] < cy: [g.line([(a[0], a[1] - q), (b[0], b[1] - q)], fill=hexc('#6c3440' if q == 32 else '#34363f')) for q in (32, 24, 16, 8)]
    SOL['arena'] = dict(w=w, h=h, s=[]); return im
def quarto():
    w, h, P = 400, 270, 104; r = random.Random(9); im, g = tela(w, h, '#4c4448')
    for y in range(P, h, 12): g.rectangle([0, y, w, y + 11], fill=hexc('#544840' if (y // 12) % 2 else '#4e433c')); g.line([(0, y), (w, y)], fill=hexc('#3c332f')); [g.line([(x + (y * 7) % 60, y), (x + (y * 7) % 60, y + 11)], fill=hexc('#3c332f')) for x in range(0, w, 74)]
    for y in range(P): g.line([(0, y), (w, y)], fill=mist(hexc('#24262f'), hexc('#4c505c'), min(1, y / 90)))
    g.rectangle([0, P - 9, w, P - 1], fill=hexc('#34363f')); g.line([(0, P - 9), (w, P - 9)], fill=hexc('#6c7080')); [g.line([(x, 14), (x + r.randrange(-4, 4), 60)], fill=hexc('#40444f')) for x in (40, 262, 372)]
    g.rectangle([148, 16, 252, 82], fill=hexc('#2c2e36')); g.rectangle([152, 20, 248, 78], fill=hexc('#141c34')); cidade(g, 152, 28, 248, 78, r); g.line([(200, 20), (200, 78)], fill=hexc('#2c2e36'), width=3); g.line([(152, 48), (248, 48)], fill=hexc('#2c2e36'), width=2); g.rectangle([144, 80, 256, 85], fill=hexc('#5c606c'))
    borda(g, w, h, '#24262f', (176, 224)); g.rectangle([176, h - 14, 224, h], fill=hexc('#3c4050')); SOL['quarto'] = dict(w=w, h=h, s=[]); return im
def bunker():
    w, h, P = 960, 640, 100; r = random.Random(21); im, g = tela(w, h, '#50565a'); xadrez(g, 0, P, w, h, '#555b60', '#4e5458', 40)
    for _ in range(1500): g.point((r.randrange(w), r.randrange(P, h)), fill=hexc(r.choice(['#464c50', '#60666a'])))
    for _ in range(26): x, y = r.randrange(20, w - 60), r.randrange(P + 20, h - 40); g.line([(x, y), (x + r.randrange(-20, 24), y + r.randrange(4, 16))], fill=hexc('#40464a'))
    def parede(x0, x1, y0, alt=48, topo=12): g.rectangle([x0, y0, x1, y0 + topo], fill=hexc('#2c3136')); g.line([(x0, y0), (x1, y0)], fill=hexc('#4c5258')); [g.line([(x0, y0 + topo + k), (x1, y0 + topo + k)], fill=mist(hexc('#6c7478'), hexc('#454c50'), k / alt)) for k in range(alt)]; [g.line([(x, y0 + topo), (x, y0 + topo + alt)], fill=hexc('#50585c')) for x in range(x0 + 30, x1, 44)]; g.line([(x0, y0 + topo + alt), (x1, y0 + topo + alt)], fill=hexc('#23282c'), width=2)
    for y in range(P): g.line([(0, y), (w, y)], fill=mist(hexc('#23282c'), hexc('#5c6468'), min(1, y / 90)))
    [g.line([(x, 0), (x, P)], fill=hexc('#3c4448')) for x in range(0, w, 60)]; g.rectangle([0, P - 6, w, P - 1], fill=hexc('#2c3136'))
    for y, c in ((8, '#4c585c'), (18, '#84583c')): g.rectangle([0, y, w, y + 5], fill=hexc(c)); g.line([(0, y), (w, y)], fill=hexc('#98a4a4'))
    # passarela no alto do salão, com escada
    g.rectangle([356, P, 946, 152], fill=hexc('#33393d')); [g.rectangle([x, 104, x + 6, 152], fill=hexc('#262b30')) for x in range(372, 946, 96)]; [g.line([(x, 104), (x + 48, 152)], fill=hexc('#2c3136')) for x in range(372, 900, 96)]
    g.rectangle([356, 66, 946, 98], fill=hexc('#6c7478')); [g.line([(x, 67), (x, 97)], fill=hexc('#586064')) for x in range(360, 946, 8)]; g.line([(356, 66), (946, 66)], fill=hexc('#98a0a4')); g.rectangle([356, 98, 946, 104], fill=hexc('#3c4448')); [g.polygon([(x, 99), (x + 8, 99), (x + 4, 103), (x - 4, 103)], fill=hexc('#b89040')) for x in range(364, 940, 18)]
    g.rectangle([866, 98, 869, 160], fill=hexc('#98a0a4')); g.rectangle([891, 98, 894, 160], fill=hexc('#98a0a4')); [g.rectangle([868, y, 892, y + 2], fill=hexc('#b4bcc0')) for y in range(100, 160, 8)]
    # quadro de força
    g.rectangle([102, 50, 140, 90], fill=hexc('#3c4448')); g.rectangle([104, 52, 138, 88], fill=hexc('#8c9498')); g.rectangle([108, 57, 120, 70], fill=hexc('#2c3136')); g.rectangle([126, 58, 130, 78], fill=hexc('#a83440')); g.line([(121, 0), (121, 50)], fill=hexc('#2c3136'), width=3)
    # paredes de dentro
    parede(14, 236, 262, 46); g.rectangle([340, 40, 356, 350], fill=hexc('#2c3136')); g.line([(340, 40), (340, 350)], fill=hexc('#4c5258')); parede(340, 356, 340, 46); g.rectangle([340, 478, 356, h], fill=hexc('#2c3136')); g.line([(340, 478), (356, 478)], fill=hexc('#4c5258')); g.line([(340, 478), (340, h)], fill=hexc('#4c5258'))
    for x, y0, y1 in ((332, 398, 478), (362, 398, 478)): [g.rectangle([x, y, x + 3, min(y + 9, y1)], fill=hexc('#a88840')) for y in range(y0, y1, 18)]
    g.rectangle([450, 270, 850, 530], outline=hexc('#8c7840'), width=2); borda(g, w, h, '#23282c', (60, 120)); g.rectangle([60, h - 14, 120, h], fill=hexc('#6c7478'))
    SOL['bunker'] = dict(w=w, h=h, s=[[0, 0, 356, P], [356, 0, w, 156], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 16, 60, h], [120, h - 16, w, h], [60, h - 4, 120, h], [14, 262, 236, 322], [340, 0, 356, 398], [340, 474, 356, h]]); return im
SOL = {}
if __name__ == '__main__':
    with Pool() as po: B = po.starmap(boneco, [(sp, L, p) for sp in B2.values() for L in 'bcl' for p in PO], 16); G = po.map(um, [(n, p) for n in E2 for p in P2], 4)
    folha(B, len(PO), '../img/bonecos2.png', BW, BH); folha(G, len(P2), '../img/atores2.png', W, H); ob = objetos(); M = dict(arena=arena(), quarto=quarto(), bunker=bunker())
    for n, i in M.items(): i.quantize(128, dither=0).save(f'../img/{n}.png', optimize=True)
    def rosto(m): K = m[..., 3] > 0; y = int(np.where(K.any(1))[0][0]); return [int(np.where(K[y:y + 24].any(0))[0].mean()), y]
    f = [rosto(G[i * len(P2)]) for i in range(len(E2))]
    open('../temporada-1/ep-02-alvo-novo/dados.js', 'w').write('// Gerado por atelie/ep02.py: personagens, objetos e mapas do EP 02.\nconst AT2 = ' + json.dumps(dict(p=P2, e=list(E2), f=f)) + ',\n OB2 = ' + json.dumps(dict(n=list(ob), s=ob)) + ',\n BN2 = ' + json.dumps(dict(e=list(B2))) + ';\nObject.assign(MP, ' + json.dumps(SOL) + '); Object.assign(OB.s, OB2.s);\n')
    R = Image.new('RGBA', (1500, 1330), (110, 104, 100, 255)); at = Image.open('../img/atores2.png').convert('RGBA'); bn = Image.open('../img/bonecos2.png').convert('RGBA'); o = Image.open('../img/objetos2.png').convert('RGBA')
    for e in range(8): [R.alpha_composite(at.crop((p * W + 14, e * H, p * W + 104, e * H + H)), (e % 4 * 370 + k * 88, e // 4 * 116)) for k, p in enumerate((0, 1, 3, 4))]
    for e in range(7):
        for k, (l, p) in enumerate(((0, 'id'), (1, 'id'), (2, 'r0'), (0, 'jo'), (0, 'ca'), (0, 'ou'), (2, 'ou'), (0, 'bl'))): R.alpha_composite(bn.crop((PO.index(p) * BW, (e * 3 + l) * BH, PO.index(p) * BW + BW, (e * 3 + l) * BH + BH)), (e % 2 * 700 + k * 80, 236 + e // 2 * 78))
    R.alpha_composite(o, (0, 550)); R.paste(M['arena'], (1020, 470)); R.paste(M['quarto'], (1050, 860)); R.paste(M['bunker'].resize((720, 480), 0), (0, 770)); R.save(O + 'e2.png')
