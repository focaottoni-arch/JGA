# EP 03 — Primeiro, o Tráfico: homem careca, pistolas douradas, atirador, escudeiro e a nova ala. Grava temporada-1/ep-03-primeiro-o-trafico/dados.js
import json, random
import atores as A1
from atores import *
from bonecos import boneco, PO3, W as BW, H as BH
from mapas import novo as tela, xadrez, borda
from ep02 import dezs, guarda, boca_tensa
O = '/tmp/claude-0/s/517855248896/scratchpad/'; OW, OH = 128, 104
POSES.update(mao=q(-2, A=(120, 172), B=(-8, 6)), ri=q(-9, (6, 0), (-8, -10), (40, 100), (-20, 30)), gu=q(7, (22, 0), (-16, -28), (44, 146), (30, 140)), md=q(-13, (20, 4), (-18, -34), (58, 132), (44, 126)), me=q(-8, (14, 4), (-14, -26), (80, 120), (60, 130)), so=q(1, A=(10, 18)), cs=q(26, (30, 4), (-14, -30), (20, 30), (8, 12)), mi=q(4, (16, 0), (-14, -20), (87, 90), (80, 88)))
P3 = ['id0', 'fa', 'mao', 'ri', 'br', 'gu', 'md', 'me', 'so', 'cs', 'av', 'an', 'mi']
def careca(s):
    p = s.nome; pl = s.pele; c = '#34363f'; medo = p in ('md', 'me', 'cs'); s.i = 0; bo = lambda M, d: s.mapa(int(round(s.hx)) - 2, int(round(s.hy)) + 5, M, d)
    def luva(X, Y): s.eli(X, Y, 3.9, 3.6, '#202128'); a, b = s.p['A']; s.lin([(X - S_(b) * 4 - 1.6, Y - C_(b) * 4), (X - S_(b) * 4 + 1.6, Y - C_(b) * 4)], 2.4, '#a03040'); s.eli(X + S_(b) * 2.2, Y + C_(b) * 2.2, 1.7, 1.6, pl)
    X, Y = s.bra(0, pl, e=(8.4, 6.4), mao=3.4); s.eli(X, Y, 3.6, 3.4, '#202128'); s.pernas2('#4a4640', '#1c1a20', e=(9.6, 6.6)); s.torso(pl, 10.6, 7.6); s.lin([s.em(-7, 1), s.em(7, 1)], 1.8, '#20201e', linha=0); so = '#c08c70'; s.lin([s.em(-5, 14.4), s.em(-1, 12.8), s.em(1, 13.4)], .8, so, linha=0); s.lin([s.em(2, 13.4), s.em(4, 12.8), s.em(8, 14.4)], .8, so, linha=0); s.lin([s.em(1.6, 19), s.em(1.4, 3)], .7, so, linha=0); [s.lin([s.em(-2.6, v), s.em(5, v)], .6, so, linha=0) for v in (9.6, 6.4)]
    s.cabeca(); s.cab([(-5.4, 9), (5.6, 9), (6, 13), (-5, 13)], pl, linha=0); x, y = int(round(s.hx)), int(round(s.hy)); s.rosto('#6c7c50', 'vazio' if medo else 'feliz' if p == 'ri' else 'bravo' if p in ('gu', 'av', 'an', 'mao') else 'serio', 'nada', sobr=None, blush=0); B = '#6c4c38'
    for k in range(4):  # sobrancelhas: arrogante (uma erguida) ou de medo (inclinadas)
        if medo: s.px(x - 5 + k, y - 1 - k // 2, B); s.px(x + 3 + k, y - 3 + k // 2, B)
        else: s.px(x - 5 + k, y - 2 + k // 2, B); s.px(x + 3 + k, y - (3 if p in ('id0', 'fa', 'so', 'br') else 1) - k // 2, B); s.px(x + 3 + k, y - (2 if p in ('id0', 'fa', 'so', 'br') else 0) - k // 2, B)
    K = dict(k='#4c1c28', w='#f4ece4', r='#a83c50'); bo({'id0': ['....kk', 'kkkk..'], 'br': ['....kk', 'kkkk..'], 'so': ['k...k.', 'kwwwk.', '.kkk..'], 'ri': ['kkkkkk', 'kwwwwk', 'krrrrk', '.kkkk.'], 'fa': ['kkkkk.', 'kwwwk.', '.kkk..'], 'gu': ['kkkkk.', 'kwkwk.'], 'mao': ['.kkkk.', 'krrrrk', '.kkkk.'], 'av': ['.kkkk.', 'krrrrk', '.kkkk.'], 'an': ['kkkkkk', 'kwwwwk', 'krrrrk', '.kkkk.'], 'md': ['kwkwkk', 'kkwkwk'], 'me': ['.kkkk.', 'krrrrk', 'krrrrk', '.kkkk.'], 'cs': ['.kk...', 'kr.k..']}.get(p, ['kkkk..']), K)
    if medo: [s.px(x + a, y + b, '#a8dcf4') for a, b in ((9, -3), (9, -2), (-8, 0), (-8, 1), (8, 3), (-6, -6), (-6, -5))]
    s.cab([(-6, -8), (-1, -9.4), (0, -8.4), (-5, -6.6)], '#fff0e0', linha=0); s.cab([(-9.6, 0), (-7.6, -.6), (-7.6, 4), (-9.2, 4)], pl)
    X, Y = s.bra(1, pl, e=(8.4, 6.4), mao=3.4); luva(X, Y)
def atirador(s): guarda(s, 1); s.cab([(-9.6, 4.6), (0, 5.4), (9, 4.4), (8, 9), (0, 11), (-7, 9)], '#34302c')
def escudeiro(s): guarda(s, 0); s.cab([(-9.4, -1.6), (9.6, -1.6), (9, 3.4), (-8, 3.4)], '#6c8494', chapado=1); s.lin([(s.hx - 6, s.hy), (s.hx + 1, s.hy)], 1, '#b8d4e0', linha=0)
def d17g(s):
    dezs(s)
    if s.nome == 'mi': [(s.lam(X, Y, 90, 13, 3.6, '#d8a838', 2)) for X, Y in [(s.sx + 24, s.sy + 3)]]
E3 = dict(d17g=(d17g, '#ecd2c0', 1), careca=(careca, '#f2cdb0', 1.16), gua3=(atirador, PELE3, 1.02), gua4=(escudeiro, '#a87450', 1.1))
A1.E_.update(E3)
ca = dict(c='#eec4a4', pn='#4a4640', pele='#f0c8a8', h='#f0c8a8', luva='#24252c', careca=1, z=1.34, alt=3, sap='#1c1a20', olho='#5c6c44')
B3 = dict(d17g=dict(pele='#ecd2c0', h='#1f2029', olho='#808898', vol=1.5, c='#24252e', lap='#4c5064', luva='#17171e', sap='#121218', masc=1, duas=1), careca=ca, careca2={**ca, 'medo': 1}, gua3=dict(c='#4c4450', pn='#2c2a32', pele='#f0ccb0', h='#54382c', cam='#2c2a32', fr='reta', masc=1, z=1.02), gua4=dict(c='#50586a', pn='#2c3038', pele='#a87450', h='#2c2420', chapeu='#3c4454', fr='curto', vol=.3, z=1.16, alt=1, escudo=1))
def objetos():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    Q('porta3', lambda s: (s.ret(ax - 22, ay - 52, 44, 52, '#4c5458'), s.ret(ax - 17, ay - 47, 34, 47, '#7c868c'), s.lin([(ax, ay - 46), (ax, ay - 1)], 1.4, '#2c3236', linha=0), [s.lin([(ax - 15 + k * 8, ay - 8), (ax - 11 + k * 8, ay - 3)], 2, '#c89838', linha=0) for k in range(4)], s.ret(ax - 6, ay - 58, 12, 5, '#a83040')))
    Q('porta3A', lambda s: (s.ret(ax - 22, ay - 52, 44, 52, '#4c5458'), s.pol([(ax - 17, ay - 47), (ax + 17, ay - 47), (ax + 17, ay), (ax - 17, ay)], '#0c0e12', chapado=1), s.ret(ax - 6, ay - 58, 12, 5, '#58b878')))
    Q('tambor2', lambda s: (s.ret(ax - 11, ay - 26, 22, 24, '#a03c34'), s.eli(ax, ay - 2, 11, 4, '#a03c34', linha=0), s.eli(ax, ay - 27, 11, 5, '#c86c58'), s.lin([(ax - 11, ay - 13), (ax + 11, ay - 13)], 3, '#e0b040', linha=0)), [-11, -14, 11, 1])
    Q('gerador', lambda s: (s.ret(ax - 40, ay - 44, 80, 44, '#4c5a64'), s.ret(ax - 40, ay - 60, 80, 18, '#74848e'), [s.lin([(ax - 32 + k * 8, ay - 34), (ax - 32 + k * 8, ay - 10)], 2.4, '#2c343c', linha=0) for k in range(5)], s.ret(ax + 12, ay - 36, 22, 26, '#1c242c'), s.eli(ax + 23, ay - 23, 8, 8, '#e0903c'), s.eli(ax + 23, ay - 23, 4.6, 4.6, '#ffe0a0', linha=0), s.lin([(ax - 30, ay - 60), (ax - 30, ay - 84)], 6, '#5c6870'), s.lin([(ax - 14, ay - 60), (ax - 14, ay - 80)], 5, '#5c6870'), s.brilho(ax + 23, ay - 23, 26, '#ff9840', .3)), [-40, -34, 40, 0])
    Q('saida3', lambda s: (s.ret(ax - 40, ay - 74, 80, 74, '#40484e'), [s.ret(ax - 34, ay - 68 + k * 11, 68, 11, '#8c959a') for k in range(6)], s.ret(ax - 15, ay - 88, 30, 11, '#24583c'), s.pol([(ax - 8, ay - 85), (ax + 2, ay - 85), (ax + 2, ay - 87), (ax + 8, ay - 82.6), (ax + 2, ay - 79), (ax + 2, ay - 81), (ax - 8, ay - 81)], '#b8f0c8', linha=0)))
    Q('mureta', lambda s: (s.ret(ax - 30, ay - 16, 60, 16, '#5c6468'), s.ret(ax - 30, ay - 24, 60, 9, '#8c969a'), [s.lin([(ax - 26 + k * 14, ay - 4), (ax - 20 + k * 14, ay - 12)], 3, '#b89040', linha=0) for k in range(4)]), [-30, -20, 30, 0])
    F = [v[0] for v in L.values()]; folha(F, 8, '../img/objetos3.png', OW, OH); return {n: v[1] for n, v in L.items()}
def pistola():  # de perto, para a cena em que elas aparecem
    s = Des(64, 44); s.lim = 120; g = '#d8a030'; s.pol([(14, 20), (24, 20), (20, 39), (9, 39)], '#3c2c28'); [s.lin([(12.4 - k * .7, 25 + k * 4), (20 - k * .8, 25 + k * 4)], .8, '#6c4c3c', linha=0) for k in range(4)]; s.pol([(24, 20), (33, 20), (32, 28), (23, 28)], '#8c6820'); s.pol([(26, 21), (31, 21), (30, 26), (25, 26)], '#0c0a12', chapado=1, linha=0); s.ret(10, 14, 46, 8, g); s.ret(8, 6, 50, 9, '#ecc050'); s.ret(10, 7.4, 46, 1.6, '#fff4c0', linha=0); [s.lin([(12 + k * 3, 9.6), (12 + k * 3, 13)], 1, '#8c6820', linha=0) for k in range(5)]; s.ret(30, 9.4, 11, 3, '#8c6820', linha=0); s.ret(56, 8, 4, 5, '#8c6820'); s.ret(52, 3.6, 3, 3, '#8c6820'); s.ret(9, 3.6, 4, 3, '#8c6820'); Image.fromarray(s.fim(cor='#1a1020')).save('../img/pistola.png')
def ala():
    w, h, P = 1760, 420, 100; r = random.Random(33); im, g = tela(w, h, '#4c5254'); xadrez(g, 0, P, w, h, '#52585a', '#4a5052', 40)
    for _ in range(2200): g.point((r.randrange(w), r.randrange(P, h)), fill=hexc(r.choice(['#424849', '#5c6264'])))
    for y in range(P): g.line([(0, y), (w, y)], fill=mist(hexc('#22262a'), hexc('#5a5f62'), min(1, y / 90)))
    [g.line([(x, 0), (x, P)], fill=hexc('#3a4042')) for x in range(0, w, 55)]; g.rectangle([0, P - 6, w, P - 1], fill=hexc('#2a2e31'))
    for y, c in ((6, '#7c5038'), (15, '#4c585c'), (24, '#4c585c')): g.rectangle([0, y, w, y + 5], fill=hexc(c)); g.line([(0, y), (w, y)], fill=hexc('#a09c94'))
    g.rectangle([0, 172, 420, 174], fill=hexc('#8c7840')); g.rectangle([0, 356, 420, 358], fill=hexc('#8c7840'))
    for x in range(876, 1240, 26): g.line([(x, P + 2), (x + 12, P + 14)], fill=hexc('#a08038'), width=3)
    for k in range(5): g.rectangle([900 + k * 66, 236, 950 + k * 66, 286], fill=hexc('#34393c')); [g.line([(902 + k * 66, 240 + q * 6), (948 + k * 66, 240 + q * 6)], fill=hexc('#6c7478')) for q in range(8)]
    cx, cy = 1500, 262; g.ellipse([cx - 168, cy - 118, cx + 168, cy + 118], fill=hexc('#5c5450')); g.ellipse([cx - 162, cy - 113, cx + 162, cy + 113], fill=hexc('#6c625c')); g.ellipse([cx - 162, cy - 113, cx + 162, cy + 113], outline=hexc('#a04040'), width=3); g.ellipse([cx - 60, cy - 42, cx + 60, cy + 42], outline=hexc('#8c4444'), width=2)
    S = [[0, 0, w, P], [0, 0, 14, h], [w - 14, 0, w, h], [0, h - 16, w, h]]
    for x in (420, 860, 1240):
        for y0, y1 in ((40, 214), (300, h)): g.rectangle([x, y0, x + 16, y1], fill=hexc('#2c3136')); g.line([(x, y0), (x, y1)], fill=hexc('#4c5258')); S.append([x, 0 if y0 < 100 else y0 - 4, x + 16, y1 if y1 < 400 else h])
        for y in range(166, 214): g.line([(x, y), (x + 16, y)], fill=mist(hexc('#6c7478'), hexc('#454c50'), (y - 166) / 48))
        for a in (x - 9, x + 22): [g.rectangle([a, y, a + 3, y + 9], fill=hexc('#a88840')) for y in range(218, 298, 18)]
    borda(g, w, h, '#23282c'); return im, dict(w=w, h=h, s=S)
if __name__ == '__main__':
    with Pool() as po: B = po.starmap(boneco, [(sp, L, p) for sp in B3.values() for L in 'bcl' for p in PO3], 16); G = po.map(um, [(n, p) for n in E3 for p in P3], 4)
    folha(B, len(PO3), '../img/bonecos3.png', BW, BH); folha(G, len(P3), '../img/atores3.png', W, H); ob = objetos(); pistola(); im, m = ala(); im.quantize(128, dither=0).save('../img/ala.png', optimize=True)
    def rosto(m): K = m[..., 3] > 0; y = int(np.where(K.any(1))[0][0]); return [int(np.where(K[y:y + 24].any(0))[0].mean()), y]
    f = [rosto(G[i * len(P3)]) for i in range(len(E3))]
    # no careca cada pose move a cabeça: guarda a posição de cada uma
    fp = {n: {p: (lambda K: K)(rosto(G[i * len(P3) + k])) for k, p in enumerate(P3) if p not in ('mao',)} for i, n in enumerate(E3)}
    open('../temporada-1/ep-03-primeiro-o-trafico/dados.js', 'w').write('// Gerado por atelie/ep03.py: personagens, objetos e mapa do EP 03.\nconst AT3 = ' + json.dumps(dict(p=P3, e=list(E3), f=f, fp=fp)) + ',\n OB3 = ' + json.dumps(dict(n=list(ob), s=ob)) + ',\n BN3 = ' + json.dumps(dict(p=PO3, e=list(B3))) + ';\nObject.assign(MP, ' + json.dumps(dict(ala=m)) + '); Object.assign(OB.s, OB3.s);\n')
    R = Image.new('RGBA', (1500, 1500), (110, 104, 100, 255)); at = Image.open('../img/atores3.png').convert('RGBA'); bn = Image.open('../img/bonecos3.png').convert('RGBA'); o = Image.open('../img/objetos3.png').convert('RGBA')
    [R.alpha_composite(at.crop((k * W + 14, H, k * W + 126, 2 * H)).resize((224, 232), 0), (k % 6 * 240, k // 6 * 236)) for k in range(12)]
    for e in (0, 2, 3): R.alpha_composite(at.crop((14, e * H, 126, e * H + H)), (0 + e * 100, 476)); R.alpha_composite(at.crop((12 * W + 14, e * H, 12 * W + 126, e * H + H)), (400 + e * 100, 476))
    T = ['id', 'w0', 't1', 't2', 'ga', 'gb', 'gc', 'up', 'mp', 'ch', 'md', 'me', 'k1', 'sw', 'bl', 'hu', 'jo', 'r0']
    for n, (e, l) in enumerate(((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (3, 2), (4, 0), (4, 2))): [R.alpha_composite(bn.crop((PO3.index(p) * BW, (e * 3 + l) * BH, PO3.index(p) * BW + BW, (e * 3 + l) * BH + BH)), (n % 1 + k * 80, 590 + n * 66)) for k, p in enumerate(T)]
    R.alpha_composite(o, (0, 1240)); R.alpha_composite(Image.open('../img/pistola.png').resize((256, 176), 0), (1100, 480)); R.save(O + 'e3.png'); im.resize((1760, 420)).save(O + 'e3m.png')
