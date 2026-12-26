# Elenco do Cão de Caça. Uma lista de poses serve para todos; cada personagem é uma função.
from corpo import *
from multiprocessing import Pool
W, H = 136, 116
AND = [(26, 14), (14, 2), (-2, -6), (-20, -32), (-14, -62), (12, -34)]; COR = [(48, 4), (26, -8), (-8, -22), (-36, -72), (-14, -104), (36, -58)]
q = lambda l=0, F=(4, 0), T=(-5, -8), A=(8, 16), B=(-8, 6), x=0, i=0, dy=0: dict(l=l, F=F, T=T, A=A, B=B, x=x, i=i, dy=dy)
POSES = dict(id0=q(1), id1=q(2, A=(9, 18), B=(-9, 6)), gd0=q(5, (26, 2), (-20, -32), (40, 130), (24, 140)), gd1=q(6, (30, -2), (-24, -36), (36, 124), (20, 134)))
for i in range(6): a, b = AND[i], AND[(i + 3) % 6]; POSES[f'w{i}'] = q(4, a, b, (-a[0] * .8, -a[0] * .8 + 14), (-b[0] * .8, -b[0] * .8 + 14))
for i in range(6): a, b = COR[i], COR[(i + 3) % 6]; POSES[f'r{i}'] = q(20, a, b, (-a[0] * 1.1, -a[0] * 1.1 + 82), (-b[0] * 1.1, -b[0] * 1.1 + 82), dy=-3 if i in (0, 3) else 0)
POSES.update(jp=q(8, (64, -30), (10, -50), (60, 120), (-30, 10), dy=-4), fl=q(2, (34, -10), (-10, -40), (100, 110), (-80, -60), dy=-2), p0=q(-6, (28, 6), (-14, -34), (-40, 70), (50, 128), x=-3), p1=q(14, (42, 4), (-36, -46), (93, 90), (10, 130), x=6, i=3), p2=q(24, (46, 2), (-40, -50), (20, 140), (95, 91), x=8, i=3), k0=q(-8, (84, -30), (-4, -6), (40, 130), (-20, 60), i=4), k1=q(-22, (101, 95), (-6, -7), (50, 140), (-50, 30), x=2, i=4), k2=q(-34, (128, 122), (-8, -8), (30, 120), (-70, -10), x=1, i=4), kn=q(10, (104, -24), (-10, -16), (70, 150), (50, 150), x=8, i=3), ak=q(-10, (88, 84), (56, -60), (50, 130), (-60, 20), i=4, dy=-6),
  ro=q(62, (112, -52), (84, -78), (70, 10), (60, 0)), bl=q(-5, (24, 0), (-20, -30), (62, 166), (48, 170)), hu=q(-22, (20, -4), (-14, -26), (-14, 30), (-62, -24), x=-6, i=5), si=q(1, (88, 2), (84, 0), (40, 84), (24, 80)), ta=q(3, A=(58, 104)), gl=q(1, A=(66, 176)), sl=q(-44, (84, 86), (104, -30), (-70, -80), (-30, 20)), wi=q(-14, (28, 8), (-16, -36), (166, 196), (40, 120), x=-3), sw=q(20, (44, 4), (-38, -48), (78, 62), (-20, 30), x=7, i=3), th=q(16, (40, 4), (-30, -44), (100, 96), (-50, -20), x=5, i=3), br=q(2, A=(70, 150), B=(60, 158)), aj=q(20, (84, -50), (20, -84), (30, 80), (10, 60), i=5))
POSES.update(fa=q(2, A=(30, 96), B=(-8, 8), i=6), av=q(6, (12, 0), (-12, -16), (88, 98), (-30, 70), i=3), an=q(3, (8, 0), (-9, -11), (-34, 74), (-40, 66), i=3), am=q(2, A=(44, 128), B=(30, 122), i=6))
NP = list(POSES)
class Ator(Lutador):
    def __init__(s, nome, pele, z=1.):
        Des.__init__(s, W, H); p = s.p = POSES[nome]; s.nome = nome; s.z = z; s.i = p['i']; s.pele = pele; s.P = dict(dy=0, x=p['x'] * .4, br=0, bt=0, q=0); s.t = {'r': -2.4, 'p': -1.2, 'k': 1, 'j': 2, 's': 1.4}.get(nome[0], .3) if nome not in ('si',) else 0
        if nome in ('id1', 'gd1'): s.t = .9
        s.co, s.ca = 16, 17; s.y0 = (H - 6) / z + p['dy']; v = lambda k: max(16 * C_(k[0]) + 17 * C_(k[1]), 16 * C_(k[0]), 0); s.qy = s.y0 - 2 - max(v(p['F']), v(p['T'])) + (1 if nome in ('id1', 'gd1') else 0); s.qx = 58 / z + p['x']; s.L = p['l']; s.sx = s.qx + S_(s.L) * 22; s.sy = s.qy - C_(s.L) * 22; s.bx = (s.qx + s.sx) / 2; s.ty = s.sy; s.hx = s.sx + S_(s.L) * 6 + 1.4; s.hy = s.sy - 10.2
    def terno(s, c, lap, cam, grav=None, w=7.4):
        s.torso(c, w); s.tp([(-1.6, 22.4), (4.4, 22.4), (1.6, 9)], cam, linha=0)
        if grav: s.tp([(.8, 22), (2.4, 22), (2.2, 11), (1.2, 11)], grav, linha=0)
        s.lin([s.em(-1.8, 22), s.em(1.5, 8.6), s.em(1.6, -1)], 1, lap, linha=0); s.lin([s.em(4.6, 22), s.em(1.8, 8.6)], 1, lap, linha=0); s.px(*s.em(2.6, 5), lap)
    def cara(s, iris, h, ex='serio', boca='reta', sob=None): s.cabeca(); s.rosto(iris, 'fecha' if s.i == 5 else ex if s.i == 6 else 'bravo' if s.i in (3, 4) else ex, 'grito' if s.i in (3, 4, 5, 6) and boca != 'nada' else boca, sobr=sob or h, blush=0)
def dezessete(s):
    c = '#262833'; L = '#5a6078'; h = '#1e1f2a'; s.bra(0, c, luva='#e8cdbb'); s.pernas2(c, '#15151c', e=(7.4, 5.4)); s.tp([(-7.6, 3), (7.4, 3), (8, -5), (-8.6 - s.t, -5)], c); s.terno(c, L, '#15151d', w=7.6); s.cabeca(); s.rosto('#808898', 'serio', 'reta', sobr=h, blush=0); s.topo(h, .9); s.franja(h, 'lado'); s.brilhocab('#565c78'); s.cab([(-8, 3), (-9.8, 6), (-10, -2)], h)
    s.cab([(-7, -.6), (-.6, -.6), (-1, 3.4), (-3, 4.4), (-6, 3.8)], '#0c0c12'); s.cab([(1.4, -.6), (8, -.6), (7.6, 3.6), (4, 4.4), (1.8, 3.4)], '#0c0c12'); s.lin([(s.hx - 9, s.hy - .2), (s.hx + 8, s.hy - .2)], .9, '#0c0c12', linha=0); s.px(s.hx - 5, s.hy + 1, '#8c98b8'); s.px(s.hx + 3.6, s.hy + 1, '#8c98b8'); s.px(s.hx - 4, s.hy + 1, '#5a6078'); s.bra(1, c, luva='#e8cdbb')
def novo(s):  # 17 antes da CCA terminar com ele
    c = '#8c9098'; h = '#1e1f2a'; s.bra(0, c); s.pernas2('#6c7078', '#30323a'); s.torso(c, 6.8); s.tp([(1, 18), (5.4, 18), (5.4, 13.6), (1, 13.6)], '#e4e4e4', linha=0); s.cabeca(); s.rosto('#808898', 'vazio' if s.nome == 'gl' else 'serio', 'reta', sobr=h, blush=0); s.topo(h, .9); s.franja(h, 'lado'); s.brilhocab('#565c78'); s.bra(1, c)
def moca(s): c = '#345c60'; h = '#2c2430'; s.longo(h, 14, 9.6); s.bra(0, s.pele, e=(4, 3.2)); s.pernas2(s.pele, '#24222c', e=(5.6, 3.8)); s.tp([(-5.4, 5), (5.4, 5), (18, 1), (18, -7), (-6, -7)] if s.nome == 'si' else [(-5.4, 5), (5.4, 5), (8, -22), (-8, -22)], c); s.torso(c, 6, 4.4); s.cara('#8c6848', h, 'normal', 'sorriso'); s.topo(h, 1.2); s.franja(h, 'reta'); s.brilhocab('#6c5c74'); s.bra(1, s.pele, e=(4, 3.2))
def senhor(s): c = '#5c4840'; h = '#c4c0bc'; s.bra(0, c); s.pernas2(c, '#24222c'); s.terno(c, '#907868', '#e4e0dc', '#44586c'); s.cara('#687c8c', h, 'normal', 'sorriso'); s.topo(h, .6); s.franja(h, 'meio'); s.brilhocab('#ecE8e4'); s.bra(1, c)
def mulher(s, mancha=0):
    c = '#ece6e2'; h = '#6c3428'; o = s.t; s.longo(h, 22, 10); s.bra(0, s.pele, e=(4, 3.2)); si = s.nome == 'si'; s.perna(0, s.pele, '#c8a060', e=(5.6, 3.6)); s.perna(1, s.pele, '#c8a060', e=(5.6, 3.6))
    s.tp([(-5.4, 5), (5.4, 5), (9 - o, -23), (2, -25), (-6, -24), (-10 - o, -21)] if not si else [(-5.4, 5), (5.4, 5), (18, 1), (18, -7), (-6, -7)], c); s.torso(c, 6, 4.4)
    if mancha: s.tp([(-1, 17), (4.6, 18), (5, 6), (6, -12), (3, -16), (2, -8), (-1, -18), (-2, -4), (-4, 4)], '#7c2450', linha=0)
    s.cara('#58a078', h, 'serio' if mancha else 'normal', 'sorriso' if not mancha else 'reta'); s.topo(h, 1.4); s.franja(h, 'lado'); s.brilhocab('#a8604c'); s.px(s.hx - 8.4, s.hy + 5, '#ffd880'); s.px(s.hx - 8.4, s.hy + 6, '#ffd880'); s.bra(1, s.pele, e=(4, 3.2))
def homem(s): c = '#4c5468'; h = '#b08c58'; s.bra(0, c); s.pernas2(c, '#3c2c24'); s.tp([(-7.6, 3), (7.4, 3), (8, -5), (-8.6, -5)], c); s.terno(c, '#7c869c', '#e4e0dc', '#8c2c38'); s.cara('#6888b0', h, 'serio'); s.topo(h, 1.2); s.franja(h, 'meio'); s.brilhocab('#e0c08c'); s.bra(1, c)
def garcom(s): c = '#e4e0dc'; h = '#3c2c28'; s.bra(0, c); s.pernas2('#24222c', '#15151c'); s.terno('#3c2430', '#8c6858', c, None, 7); s.tp([(-6.4, 2), (6.4, 2), (7, -13), (-7, -13)], '#ece8e4'); s.cara('#8c6848', h, 'normal', 'sorriso'); s.topo(h, .8); s.franja(h, 'meio'); s.brilhocab('#7c6058'); s.lin([s.em(-1, 21.4), s.em(4, 21.4)], 2, '#8c2c38'); s.bra(1, c)
def panela(s, X, Y, a, z=1): s.lam(X, Y, a, 10 * z, 2.2, '#3c2c28', 1); x, y = X + S_(a) * 16 * z, Y + C_(a) * 16 * z; s.eli(x, y, 7.6 * z, 6.8 * z, '#4c5060'); s.eli(x, y, 5.4 * z, 4.6 * z, '#30323e', linha=0)
ANG = dict(wi=200, sw=78, th=96, hu=20, ro=60, sl=-60, bl=170)
def chefe(s):
    c = '#e8e4e0'; h = '#4c3830'; a = ANG.get(s.nome, s.p['A'][1] + 20); s.bra(0, c, e=(7.4, 6), mao=3.4); s.pernas2('#4c5060', '#24222c', e=(9.4, 6.6)); s.torso(c, 10.4, 9); s.tp([(-9.4, 2), (9.4, 2), (9, -12), (-9, -12)], '#7c2430'); s.lin([s.em(-9, 2), s.em(9, 2)], 1.6, '#c8a060', linha=0); [s.px(*s.em(k, v), '#8c8894') for v in (18, 14, 10, 6) for k in (-2, 4)]; s.tp([(-7, 22.6), (7, 22.6), (2, 18.6)], '#7c2430')
    s.cara('#c89040', h, 'serio', 'nada'); s.cab([(-9.4, 1), (-6.6, 3), (0, 3.4), (6.6, 3), (9.2, 1), (8, 7), (0, 11.4), (-8, 7)], h); s.lin([(s.hx - 4.6, s.hy + 4.4), (s.hx, s.hy + 3.2), (s.hx + 5, s.hy + 4.4)], 2.4, '#6c5040'); s.cab([(-9.6, -2.6), (9.4, -2.6), (9.6, -7), (-9.8, -7)], '#f4f0ec'); s.cab([(-9, -6.6), (-13, -12), (-9, -18), (-3, -17), (1, -20), (7, -17), (12, -15), (12, -9.6), (9, -6.6)], '#f4f0ec', 1); X, Y = s.bra(1, c, e=(7.4, 6), mao=3.4); panela(s, X, Y, a, 1.15)
def coz(s, v=0):
    c = '#d8d8d8' if not v else '#9ca4b0'; h = '#34303c' if not v else '#8c5038'; s.bra(0, c); s.pernas2('#5c6070' if not v else '#3c4050', '#24222c'); s.torso(c, 7); s.tp([(-6.2, 2), (6.2, 2), (7, -12), (-7, -12)], '#3c4454' if not v else '#c8c4bc'); s.tp([(-4, 22.6), (5, 22.6), (2, 18.6)], '#a83c40' if not v else '#3c4454'); s.cara('#7c8898', h, 'serio'); s.topo(h, .5); s.franja(h, 'pontas' if v else 'meio'); s.cab([(-9.8, -4), (9.6, -4), (9, -9.6), (3, -12), (-5, -12), (-9.4, -9.6)], '#f0ece8' if not v else '#3c4454'); X, Y = s.bra(1, c); a = ANG.get(s.nome, s.p['A'][1] + 20)
    if not v: panela(s, X, Y, a, .82)
    else: s.lam(X, Y, a, 17, 4, '#b88c5c', 5); s.lam(X, Y, a, 20, 1.8, '#8c6440', 8) if 0 else None
def seg(s, v=0):
    c = '#48505c' if not v else '#3c3040'; h = '#2c2420' if not v else '#c8b088'; s.bra(0, c, e=(6.4, 5)); s.pernas2('#2c3038', '#15151c', e=(8.4, 6)); s.terno(c, '#808c9c' if not v else '#8c7490', '#dcd8d8', '#24262e', 8.8 if not v else 7.8); s.cara('#808898', h, 'serio'); s.topo(h, .1 if not v else .7); s.franja(h, 'meio' if v else 'reta') if v else s.cab([(-9.4, -2), (-7, -6), (6, -7), (9, -3), (7, -9), (-6, -9)], h); s.lin([(s.hx - 8.6, s.hy + 3), (s.hx - 7.6, s.hy + 9)], 1, '#d8e0e8', linha=0); X, Y = s.bra(1, c, e=(6.4, 5), mao=3)
    if v: a = ANG.get(s.nome, s.p['A'][1] + 10); s.lam(X, Y, a, 20, 2.6, '#1c1c24', 4)
E_ = dict(novo=(novo, '#ecd2c0', .94), moca=(moca, '#c88c68', 1), senhor=(senhor, PELE3, 1), d17=(dezessete, '#ecd2c0', 1), mulher=(mulher, PELE, 1), mancha=(lambda s: mulher(s, 1), PELE, 1), homem=(homem, PELE3, 1), garcom=(garcom, '#c08c68', 1), chefe=(chefe, PELE3, 1.16), coz1=(coz, PELE3, 1), coz2=(lambda s: coz(s, 1), '#b88058', 1), seg1=(seg, '#a87450', 1.06), seg2=(lambda s: seg(s, 1), PELE, 1.04))
def um(a): n, p = a; f, pl, z = E_[n]; s = Ator(p, pl, z); f(s); return s.fim(cor='#14101c')
def exporta():
    with Pool() as po: L = po.map(um, [(n, p) for n in E_ for p in NP], 8)
    return folha(L, 21, '../img/atores.png', W, H)
if __name__ == '__main__':
    import json; 
    A = Image.fromarray(exporta()); F = Image.new('RGBA', (len(NP) * W, len(E_) * H)); [F.paste(A.crop((i % 21 * W, i // 21 * H, i % 21 * W + W, i // 21 * H + H)), (i % 42 * W, i // 42 * H)) for i in range(len(E_) * 42)]; import json
    def rosto(r): M = np.array(F.crop((0, r * H, W, r * H + H)))[..., 3] > 0; y = int(np.where(M.any(1))[0][0]); return [int(np.where(M[y:y + 24].any(0))[0].mean()), y]
    json.dump(dict(p=NP, e=list(E_), f=[rosto(r) for r in range(len(E_))]), open('../img/atores.json', 'w')); print(F.size, NP); n = len(NP); O = '/tmp/claude-0/s/517855248896/scratchpad/'
    a = Image.new('RGBA', (12 * 112, 4 * 116), (150, 128, 104, 255)); [a.alpha_composite(F.crop((i * W + 14, 0, i * W + 126, H)), (i % 12 * 112, i // 12 * 116)) for i in range(n)]
    b = Image.new('RGBA', (12 * 112, 5 * 116), (150, 128, 104, 255)); V = ['id0', 'si', 'fa', 'av', 'an', 'am']; [b.alpha_composite(F.crop((NP.index(p) * W + 14, r * H, NP.index(p) * W + 126, r * H + H)), ((k + (r % 2) * 6) * 112, r // 2 * 116)) for r in range(10) for k, p in enumerate(V)]
    R = Image.new('RGBA', (1344, 1050)); R.paste(a, (0, 0)); R.paste(b, (0, 468)); R.save(O + 'c11.png')
