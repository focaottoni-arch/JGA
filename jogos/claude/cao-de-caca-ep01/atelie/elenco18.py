"""EP. 04 · personagens. Mesmo molde dos episódios anteriores (rig6: célula de 84 x 80, luz, contorno e proporção oficiais).
As mãos vão até um ponto marcado (alvo) e o instrumento é desenhado junto com a mão, no mesmo quadro."""
import math, numpy as np
from PIL import Image
import rig6
from rig6 import W, H, CX, PE, PAD, pontos, figura, esc, cla, V_
from ep16 import BASE, FANTASMA, passos
from pessoas_interno16 import SENTADO

CAB_OFICIAL = rig6.cabeca
rig6.VIS['e'] = 180   # lado esquerdo desenhado de verdade, sem espelhar a luz


def solto(a, b, k):
    """quadro de passagem entre duas poses"""
    o = {}
    for q in set(a) | set(b):
        x, y = a.get(q, PAD.get(q, 0)), b.get(q, PAD.get(q, 0))
        if isinstance(x, tuple) and isinstance(y, tuple): x, y = x + (0,) * (4 - len(x)), y + (0,) * (4 - len(y)); o[q] = tuple(m + (n - m) * k for m, n in zip(x, y))
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)): o[q] = x + (y - x) * k
        else: o[q] = x if k < .5 else y
    return o


def mira(sp, p, **alvos):
    """acha os ângulos do braço que levam a mão (bd, be) até o ponto (frente, lado, altura do chão)"""
    p = dict(p); z, alt = sp.get('z', 1), sp.get('alt', 0)
    for b, alvo in alvos.items():
        m = 'm' + b[1]; alvo = np.array(alvo, float); x0 = np.array((tuple(p.get(b, PAD[b])) + (0,))[:4], float); melhor = None
        for ini in (x0, np.array([60., 12, 60, 10]), np.array([95., 10, 40, 5])):
            x = ini.copy(); f = lambda x: np.concatenate([pontos({**p, b: tuple(x)}, z, alt)[m] - alvo, (x - ini) * .012, [max(0, 4 - x[2]) * .2, max(0, x[2] - 140) * .2]])
            for _ in range(24):
                r = f(x); D = np.stack([(f(x + np.eye(4)[i] * .5) - r) / .5 for i in range(4)], 1); x = x - np.clip(np.linalg.lstsq(D, r, rcond=None)[0], -30, 30)
            e = np.linalg.norm(f(x)[:3])
            if melhor is None or e < melhor[0] - .3: melhor = (e, x)
        p[b] = tuple(melhor[1])
    return p


# ---- rostos ----
def rosto18(s, x, y, sp, vis, ro, ex):
    """rosto do Edgar jovem: o mesmo do Dr. Edgar do EP. 03 (armação e lentes), sem as marcas da idade. Os demais usam o rosto oficial."""
    if not sp.get('jovem'):
        CAB_OFICIAL(s, x, y, sp, vis, ro, 'n' if ex in 'afwbq' or ex[0] == 'o' else ex)
        if vis == 'c' or not (ex in 'afwbq' or ex[0] == 'o'): return
        m = -1 if vis == 'e' else 1; c, n = math.cos(math.radians(ro)), math.sin(math.radians(ro)); px = lambda a, b, cor: s.px(x + m * a * c - b * n, y + m * a * n + b * c, cor); lado = vis in 'le'; b0 = 5 if lado else 0; pl = sp['pele']; es = (3.6,) if lado else (-2.7, 2.7)
        if ex == 'a': [(px(e, -1, '#f4f0ec'), px(e, 0, '#1c1620'), px(e, 1, '#1c1620'), px(e + 1, 0, '#f4f0ec')) for e in es]; [px(b0 + i, 3.6 + j, '#5c1c28') for i in ((0, 1) if not lado else (0,)) for j in (0, 1)]
        elif ex == 'f': [px(b0 + i, 3.6, '#5c1c28') for i in ((-1, 0, 1) if not lado else (-1, 0))]; px(b0, 4.4, '#a4505a')
        elif ex == 'w': [px(e + i, -2.4 - (.9 if i * (1 if e > 0 else -1) < 0 else 0), sp.get('sob', '#241f28')) for e in es for i in (-1, 0, 1)]; [px(b0 + i, 3.6 + (.9 if i else 0), esc(pl, .5)) for i in ((-1, 0, 1) if not lado else (-1, 0))]
        elif ex == 'q': [px(e + i, j, pl) for e in es for i in (-1, 0, 1) for j in (-1, 0, 1)]; [px(e + i, .4, '#1c1620') for e in es for i in (-1, 0, 1)]; [px(e + i, -1.4, esc(pl, .3)) for e in es for i in (-1, 0, 1)]
        elif ex[0] == 'o': gx, gy = map(float, ex[1:].split(',')); [px(e + i, j, '#f1ece6') for e in es for i in (-1, 0, 1) for j in (-1, 0, 1)]; [px(e + gx, j, sp.get('olho', '#1c1620')) for e in es for j in ((-1, 0) if gy < 0 else (0, 1) if gy > 0 else (0, -1))]; [px(e + gx, gy or 0, '#17121c') for e in es]; [px(e + i, -2, '#2a2028') for e in es for i in (-1, 0, 1)]
        elif ex == 'b': [(px(e, 0, pl), px(e + 1, 0, pl), px(e, 1, '#1c1620'), px(e + 1, 1, '#1c1620')) for e in es]
        return
    CAB_OFICIAL(s, x, y, {**sp, 'h': None, 'oculos': None, 'olho': sp['pele'], 'sob': sp['pele']}, vis, ro, 'z')
    m = -1 if vis == 'e' else 1; c, n = math.cos(math.radians(ro)), math.sin(math.radians(ro)); p = lambda a, b: (x + m * a * c - b * n, y + m * a * n + b * c); l = lambda P, cor, w=1: s.lin([p(*v) for v in P], w, cor, linha=0); px = lambda a, b, cor: s.px(*p(a, b), cor); lado = vis in 'le'; h, pele = sp['h'], sp['pele']
    if vis != 'c': s.eli(*p(3 if lado else 0, 2.2), 4.2 if lado else 5.4, 3.6, pele, linha=0, base=.1)
    if vis == 'c': teto = [(-7, .6), (-6.9, -4), (-3.6, -7.7), (3.6, -7.7), (6.9, -4), (7, .6), (4.4, 4.4), (-4.4, 4.4)]
    elif lado: teto = [(5.9, -4.2), (3.2, -7.5), (-2.6, -7.8), (-6.4, -5), (-7.2, -1), (-6, 2.6), (-3.8, 3.6), (-2.6, .4), (-1.2, -1.8), (1.4, -4), (4.4, -3.4)]
    else: teto = [(-6.9, .4), (-7, -4), (-3.8, -7.7), (3.2, -7.9), (6.8, -4.4), (6.9, .4), (5.5, -2.6), (3, -4.7), (-1.6, -3.4), (-4.4, -3.4), (-5.6, -1.6)]
    s.pol([p(*v) for v in teto], h); [px(a, b, cla(h, .32)) for a, b in ((-3, -5.6), (-2, -6), (0, -6), (1, -5.6))]; [px(a, b, esc(h, .34)) for a, b in ((-4, -4), (3, -5), (4, -5))]
    if vis == 'c': return
    if lado: s.eli(*p(-1, 1.2), 1.2, 1.6, esc(pele, .22), linha=0)
    fecha = ex in 'dz'
    for e in ((3.6,) if lado else (-3.1, 3.1)):
        s.pol([p(e - 2.4, -1.9), p(e + 2.4, -1.9), p(e + 2.3, 2.1), p(e - 2.3, 2.1)], '#c3ccc4', linha=0, chapado=1); px(e - 1.4, -1, '#f2f5ee'); px(e - .5, -1, '#f2f5ee')
        l([(e - 2.4, -2), (e + 2.4, -2)], '#39424a', .8); l([(e - 1.8, 2.2), (e + 1.8, 2.2)], '#77838a', .7)
        if fecha: [px(e + i, .4, '#4c4440') for i in (-1, 0, 1)]
        else: px(e + .5, -.3 + (.7 if ex == 'b' else 0), '#2a3034'); px(e + .5, .6, '#2a3034')
        ar = dict(w=-3.4, a=-3.8, g=-2.3, s=-3.2).get(ex, -2.9); l([(e - 1.6, ar + (.7 if ex == 'w' else 0)), (e + 1.5, ar + (.7 if ex == 'g' else 0))], '#4d4038', .8)
    l([(-3.4, -.8), (1.5, -.8)] if lado else [(-.8, -.6), (.9, -.6)], '#343b40', .8); nx = 4.6 if lado else 0
    if ex in 'af': px(nx, 3.6, '#6a2c34'); px(nx, 4.4, '#8c3a40'); px(nx - 1, 3.6, '#6a2c34')
    elif ex == 's': [px(nx + i, 3.7 - (abs(i) > .5) * .9, '#7c4a44') for i in (-1, 0, 1)]
    elif ex == 'w': [px(nx + i, 3.7 + (abs(i) > .5) * .9, '#7c4a44') for i in (-1, 0, 1)]
    else: [px(nx + i, 3.7, '#8c5a4c') for i in ((-1, 0, 1) if not lado else (0, 1))]


rig6.cabeca = rosto18

# ---- instrumentos: s = desenho, a = ponto na tela, d = direção na tela ----
PELE = ['#cf9d7c']
nrm = lambda v: np.array(v, float) / max(.01, np.hypot(*v[:2]))


def preso(nome, mao='d', dire=None, frente=1.05, **o):
    """prende o instrumento à mão. dire = direção no corpo (frente, lado, altura); sem ela, segue o antebraço"""
    def f(s, J, pr, add, prof):
        m = J['m' + mao]; v = V_(*dire) if dire else m - J['c' + mao]; v = v / max(.1, np.linalg.norm(v)); a, b = pr(m), pr(m + v * 6); d = nrm((b[0] - a[0], b[1] - a[1])); k = max(prof('m' + mao), prof('o' + mao)) + frente + 1
        add(k, lambda: DESENHO[nome](s, a[:2], d, J, pr, **o)); add(k + .1, lambda: s.eli(a[0], a[1], 2.3, 2.3, PELE[0]))   # a mão fecha por cima do cabo
    return f


def d_lupa(s, a, d, J, pr, **o):
    A = np.array(a); s.lin([A - d * 1, A + d * 4.5], 1.9, '#6d4a34'); c = A + d * 8.4; s.eli(*c, 4.4, 4.4, '#c7a964'); s.eli(*c, 3.2, 3.2, '#a9d0d8', linha=0, chapado=1); s.px(c[0] - 1, c[1] - 1, '#ffffff'); s.px(c[0] - 2, c[1], '#e6f6f8')
def d_termo(s, a, d, J, pr, **o):
    A = np.array(a); s.lin([A - d * 2, A + d * 6], 2.1, '#e9eeea'); s.lin([A + d * 6, A + d * 8.6], 1.3, '#c8494a'); s.lin([A + d * 1.4, A + d * 4], 1, '#4d8f86', linha=0)
def d_lanterna(s, a, d, J, pr, acesa=1, **o):
    A = np.array(a); s.lin([A - d * 3, A + d * 3.4], 2.4, '#3f4650'); s.lin([A + d * 3.4, A + d * 5.4], 3.8, '#59626e'); s.lin([A + d * 5.8, A + d * 6.2], 3.2, '#fff2b4' if acesa else '#8d9690', linha=0)
def d_caneta(s, a, d, J, pr, **o): A = np.array(a); s.lin([A - d * 2.4, A + d * 3.6], 1.1, '#31598f')
def d_esteto(s, a, d, J, pr, **o):
    A = np.array(a); c = A + d * 3.4; k = pr(J['k'] + V_(1.4, 0, -4.4)); t = pr(J['t'] + V_(5, 0, -7)); P = [(k[0] - 2, k[1] + .5), (k[0] - .5, k[1] + 5), (t[0], t[1] + 4), tuple((np.array(t[:2]) + A) / 2 + np.array([0, 6])), tuple(A)]; s.lin(P, 1.3, '#3d6d72', linha=0); s.eli(*c, 2.4, 2.4, '#aeb9c0'); s.px(c[0] - .6, c[1] - .6, '#ffffff')
def d_prancheta(s, a, d, J, pr, **o):
    x, y = a[0] - 1, a[1] + 2; s.pol([(x - 3, y - 8), (x + 7, y - 9), (x + 10, y + 3), (x, y + 5)], '#7b5a40'); s.pol([(x - 1.4, y - 6.6), (x + 6, y - 7.4), (x + 8.4, y + 1.8), (x + 1, y + 3.4)], '#e6e2d0', linha=0, chapado=1); s.lin([(x + .6, y - 8.6), (x + 4, y - 9)], 1.5, '#9aa4a8', linha=0); [s.lin([(x + .4 + i * .7, y - 4.6 + i * 2.2), (x + 5.4 + i * .7, y - 5.1 + i * 2.2)], .8, '#8f9aa0', linha=0) for i in range(3)]


DESENHO = dict(lupa=d_lupa, termo=d_termo, lanterna=d_lanterna, caneta=d_caneta, esteto=d_esteto, prancheta=d_prancheta)


def jaleco(sp, p):
    """abas do jaleco, por cima das coxas, acompanhando as pernas"""
    def f(s, J, pr, add, prof):
        th = p.get('_vis', 0) + p.get('yw', 0); st = math.sin(math.radians(th)); k = sp['c']; P = lambda n: np.array(pr(J[n])[:2]); q, od, oe = P('q'), P('qd'), P('qe'); senta = (J['qd'][2] - J['jd'][2]) < 3.5; barra = lambda n, a: P('q' + n) + (P('j' + n) - P('q' + n)) * a
        def frente():
            for n, sd in (('d', -1), ('e', 1)):
                a, b = P('q' + n), barra(n, 1.0); s.pol([(q[0] + sd * 5.8, q[1] - 4), (q[0] + sd * 1.6, q[1] - 4), (b[0] - sd * .4, b[1] + .6), (b[0] + sd * 4.2, b[1] - .2)], k)
        def costas():
            a, b = barra('d', 1.05), barra('e', 1.05); y = max(a[1], b[1]); s.pol([(q[0] - 5.6, q[1] - 5), (q[0] + 5.6, q[1] - 5), (q[0] + 6.8, y), (q[0] - 6.8, y)], k); s.lin([(q[0], q[1]), (q[0], y - 1)], .8, esc(k, .3), linha=0)
        def lado():
            if senta: a, b = P('qd'), barra('d', .62); s.pol([(q[0] - 3.6, q[1] - 5), (q[0] + 3, q[1] - 5), (b[0] + .6, b[1] - 2.8), (b[0] - .4, b[1] + .8), (q[0] - 1, q[1] + 2.6), (q[0] - 4.6, q[1] + 3.4), (q[0] - 5, q[1])], k)
            else: a, b = barra('d', 1.0), barra('e', 1.0); m = (a + b) / 2; tr = min(a[0], b[0]); fr = max(a[0], b[0]); s.pol([(q[0] - 3.8, q[1] - 5), (q[0] + 3.6, q[1] - 5), (q[0] + 3.8, q[1]), (min(fr + 1.8, q[0] + 5.4), m[1] - .6), (min(fr + .6, q[0] + 4), m[1] + .6), (max(tr - 2.6, q[0] - 7), m[1] + .8), (max(tr - 3.4, q[0] - 7.6), m[1] - .4), (q[0] - 4.4, q[1])], k)
        add(prof('jd', 'je') + 2.6 if st > .7 else 9 if st < -.7 else max(prof('qd'), prof('jd')) + .4, frente if st > .7 else costas if st < -.7 else lado)
    return f


varios = lambda *l: (lambda *a: [f(*a) for f in l])

# ---- fichas ----
EDGAR_J = dict(jovem=1, pele='#cf9d7c', h='#75665a', c='#dfe3dc', manga='#dfe3dc', ante='#d3d9d4', terno=1, camisa='#8fa7ae', grav='#466069', lap='#aab4b6', pn='#5d6471', sap='#2b2932', roupa_cobre=1, z=1.0, alt=.45, zc=1.0)
U7 = dict(c='#4a4c57', manga='#41434e', ante='#41434e', braca='#a8483c', gola_alta='#5a5c66', pn='#35363f', sap='#211f28', roupa_cobre=1, cinto='#2a2a33', z=.80, alt=-3.1)
K17 = dict(U7, pele=FANTASMA['pele'], h=FANTASMA['h'], tipo='franja', olho='#466a90', sob='#241f28', vol=.9)
K01 = dict(U7, pele='#a9704c', h='#35271f', tipo='curto', olho='#33231b', sob='#2a1d18')
K12 = dict(U7, pele='#e9c3a4', h='#d3a44e', tipo='solto', olho='#466a90', sob='#9c7434')


PES = 8.4   # ao sentar e levantar os pés ficam no mesmo lugar: quem se mexe é o quadril


def q(sp, lado, p, pes=False):
    PELE[0] = sp['pele']
    if sp.get('jovem'): p = {**p, '_vis': rig6.VIS[lado]}; p['obj'] = varios(jaleco(sp, p), p['obj']) if p.get('obj') else jaleco(sp, p)
    cx = CX
    if pes: J = pontos(p, sp.get('z', 1), sp.get('alt', 0)); cx = CX + (-1 if lado == 'e' else 1) * (PES * sp.get('z', 1) - (J['fd'][0] + J['fe'][0]) / 2)
    return Image.fromarray(figura(sp, lado, p, cx=cx))
