"""EP. 04 · animações do consultório. Cada linha é uma ação própria, com seus quadros-chave; as passagens entre eles também são desenhadas de novo."""
from elenco18 import *

# onde a mão pega cada instrumento: (frente, lado, altura do chão, inclinação do corpo). O cenário lê daqui para pôr o objeto na mesa.
LUGAR = dict(estetoscopio=(16, 5, 22, 13), lupa=(25, 3, 21.5, 24), lanterna=(15, 4, 15.5, 16), termometro=(23, 3, 15.5, 25), prancheta=(31, 2, 18, 34))
PEGA = 4   # neste quadro a mão fecha e o objeto passa da mesa para ela

SE = {**SENTADO, 'bd': (26, 9, 42, 10), 'be': (30, 8, 44, 10)}
DE = dict(pd=(4, 7, 5), pe=(-2, 7, 4), bd=(5, 12, 16, 0), be=(7, 9, 20, 0))


def corre(chaves, fecha=False):
    """[(pose, quadros até a próxima)] com entrada e saída suaves"""
    o = []; n = len(chaves)
    for i, (p, k) in enumerate(chaves):
        if i == n - 1 and not fecha: o.append(p); break
        b = chaves[(i + 1) % n][0]
        for j in range(k): e = j / k; o.append(solto(p, b, e * e * (3 - 2 * e)))
    return o


def anda(sp, crianca=0, cauteloso=0):
    """passo com apoio de calcanhar, joelho que dobra na passagem e quadril que sobe e desce"""
    o = []
    for i in range(8):
        a = math.tau * i / 8; A = 24 if not crianca else 27; f = math.sin(a); g = math.sin(a + math.pi); up = lambda x: max(0, math.cos(x)) ** 1.2
        o.append(dict(ln=3 if not cauteloso else 7, tw=f * 7, hd=(-3 if not cauteloso else 9) + math.sin(2 * a) * 1.5, rl=math.cos(a) * 1.6, pd=(A * f + 9 * up(a), 6, 7 + 32 * up(a)), pe=(A * g + 9 * up(a + math.pi), 6, 7 + 32 * up(a + math.pi)), bd=(-A * f * .8 + 4, 12, 20 + 10 * max(0, -f), 1), be=(-A * g * .8 + 4, 11, 20 + 10 * max(0, -g), 3)))
    return o


def pisca(p, n=6, ampl=None):
    b = {**p, **(ampl or {'ln': p.get('ln', 0) + 1.6, 'hd': p.get('hd', 0) - 2})}; o = [solto(p, b, (1 - math.cos(math.tau * i / n)) / 2) for i in range(n)]; o[-2] = {**o[-2], 'exp': 'd' if p.get('exp', 'n') != 'd' else 'n'}; return o


def edgar():
    E = EDGAR_J; m = lambda p, **a: mira(E, p, **a); s = lambda **k: {**SE, **k}; A = {}; W_ = anda(E)
    A['parado'] = ('bcl', pisca(DE), 0); A['andando'] = ('bcl', W_, 0)
    ap = s(ln=26, hd=-6); A['sentar'] = ('l', corre([(DE, 2), ({**DE, 'ln': 12, 'hd': 8, 'pd': (22, 8, 34), 'pe': (18, 8, 32), 'bd': (-18, 14, 14, 0), 'be': (-14, 14, 14, 0)}, 2), ({**DE, 'ln': 30, 'hd': -8, 'pd': (62, 10, 74), 'pe': (58, 10, 72), 'bd': (-30, 16, 8, 0), 'be': (20, 12, 40, 6)}, 2), (s(ln=20, hd=-4, bd=(-6, 14, 24, 4)), 2), (s(ln=-2, hd=3), 1), (SE, 1)]), 1)
    A['levantar'] = ('l', corre([(SE, 2), (s(ln=30, hd=-14, bd=(46, 8, 20, 6), be=(46, 8, 20, 6)), 2), ({**DE, 'ln': 34, 'hd': -20, 'pd': (64, 10, 72), 'pe': (60, 10, 70), 'bd': (52, 8, 8, 6), 'be': (50, 8, 8, 6)}, 2), ({**DE, 'ln': 16, 'hd': -8, 'pd': (26, 8, 32), 'pe': (22, 8, 30), 'bd': (20, 10, 26, 4)}, 2), ({**DE, 'ln': -4, 'hd': -2}, 1), (DE, 1)]), 1)
    A['sentado'] = ('l', pisca(SE), 1)
    g1, g2 = m(s(exp='f', hd=-4, ln=8), bd=(17, 6, 27)), m(s(exp='n', hd=4, ln=6), bd=(15, 9, 22)); A['falando'] = ('l', corre([(s(exp='f'), 2), (g1, 2), ({**g2, 'exp': 'f'}, 2), (g2, 2)], 1), 1)
    o1 = m(s(hd=8, bd=(70, 10, 100, 10)), bd=(12, 5, 30)); o2 = m(s(hd=5, bd=(70, 10, 100, 10), exp='d'), bd=(11.5, 5, 33)); A['ajusta_oculos'] = ('l', corre([(SE, 2), (o1, 1), (o2, 2), ({**o2, 'hd': -2, 'exp': 'n'}, 2), (SE, 1)]), 1)
    for nome, k in dict(neutro=dict(), sorrindo=dict(exp='s', hd=-3, ln=4), serio=dict(exp='g', ln=9, hd=2), surpreso=dict(exp='a', ln=-6, hd=-8, bd=(46, 16, 70, 8), be=(40, 14, 66, 8)), preocupado=dict(exp='w', ln=10, hd=10)).items(): A['cara_' + nome] = ('l', pisca(s(**k), 4), 1)
    A['pensando'] = ('l', pisca(m(s(ln=12, hd=10, bd=(60, 6, 100, 10)), bd=(10, 3, 25.5), be=(9, 4, 16)), 4), 1)
    # ---- pegar e guardar: a mão vai até o lugar do instrumento na mesa, fecha, e só então ele sobe junto ----
    lug = LUGAR
    pr = dict(lupa=lambda: preso('lupa', 'd', (1, 0, .25)), estetoscopio=lambda: preso('esteto', 'd', (1, 0, -.15)), termometro=lambda: preso('termo', 'd', (.35, 0, 1)), lanterna=lambda a=1: preso('lanterna', 'd', (1, 0, .1), acesa=a), prancheta=lambda: varios(preso('prancheta', 'e', (1, 0, 0), frente=.4), preso('caneta', 'd', (.5, 0, -1), frente=6)))
    pronto = dict(lupa=m(s(ln=10, hd=2, exp='n'), bd=(19, 4, 27)), estetoscopio=m(s(ln=4, hd=0), bd=(16, 4, 21)), termometro=m(s(ln=4, hd=-2, bd=(60, 8, 80, 5)), bd=(17, 4, 26)), lanterna=m(s(ln=6, hd=0), bd=(18, 4, 25)), prancheta=m(s(ln=6, hd=16, exp='b'), bd=(16, 4, 21), be=(12, -4, 19)))
    for n, (f, l, mesa, inc) in lug.items():
        alto = m(s(ln=inc - 4, hd=13, exp='b'), bd=(f - 2, l, mesa + 6)); baixo = m(s(ln=inc, hd=15, exp='b'), bd=(f, l, mesa)); o = pr[n]; com = lambda p, **k: {**p, 'obj': o(), **k}
        if n == 'estetoscopio':   # vai ao pescoço com as duas mãos antes de ficar pronto
            poe = m(s(ln=6, hd=8, exp='d'), bd=(8, 6, 30), be=(8, -6, 30)); ch = [(SE, 2), (alto, 1), (baixo, 1), (com(baixo), 2), (com(poe), 2), (com(pronto[n]), 1)]
        elif n == 'termometro': sac = m(s(ln=6, hd=0), bd=(18, 6, 20)); ch = [(SE, 2), (alto, 1), (baixo, 1), (com(baixo), 2), (com(pronto[n]), 1), (com(sac), 1), (com(pronto[n]), 1)]
        elif n == 'lanterna': b2 = {**baixo, 'obj': o(0)}; ch = [(SE, 2), (alto, 1), (baixo, 1), (b2, 2), ({**pronto[n], 'obj': o(0), 'exp': 'b', 'hd': 10}, 1), (com(pronto[n]), 1)]
        elif n == 'prancheta': duas = m(s(ln=inc, hd=16, exp='b'), bd=(f - 1, l + 1, mesa), be=(f, l - 5, mesa)); ch = [(SE, 2), ({**duas, 'ln': 13}, 1), (duas, 1), (com(duas), 2), (com(m(s(ln=2, hd=4), bd=(14, 4, 26), be=(12, -4, 25))), 2), (com(pronto[n]), 1)]
        else: ch = [(SE, 2), (alto, 1), (baixo, 1), (com(baixo), 2), (com(m(s(ln=8, hd=4), bd=(15, 4, 28))), 2), (com(pronto[n]), 1)]
        A['pega_' + n] = ('l', corre(ch), 1)
        larga = duas if n == 'prancheta' else baixo; A['guarda_' + n] = ('l', corre([(com(pronto[n]), 2), (com(m(s(ln=13, hd=13, exp='b'), bd=(f - 2, l + 2, mesa + 7))), 1), (com(larga), 1), (larga, 1), (m(s(ln=8, hd=10), bd=(12, 7, mesa + 1)), 2), (SE, 1)]), 1)
    # ---- usar ----
    T = lambda f, u, **k: {**m(s(**{**dict(ln=5, hd=-3), **k}), bd=(f, 3, u), be=(10, -4, 16)), 'obj': preso('termo', 'd', (.1, 0, 1))}; A['usa_termometro'] = ('l', corre([(T(17, 26), 2), (T(15, 29, hd=-8, exp='g'), 2), (T(14, 28, hd=-4, exp='g', ln=8), 2), (T(16, 25, hd=4, exp='b'), 2)], 1), 1)
    D = {**DE, 'pd': (12, 9, 14), 'pe': (-12, 9, 10)};
    L = lambda f, u, **k: {**m({**D, **dict(ln=20, hd=8, exp='b'), **k}, bd=(f, 3, u), be=(8, -5, 18)), 'obj': preso('lupa', 'd', (.9, 0, -.35))}; A['usa_lupa'] = ('l', corre([(L(17, 26), 2), (L(19, 24, ln=24, hd=12), 2), (L(20, 27, ln=22, hd=6, exp='g'), 2), (L(17, 29, ln=16, hd=0, exp='n'), 2)], 1), 0)
    est = lambda f, u, **k: {**m({**D, **dict(ln=22, hd=-6), **k}, bd=(f, 2, u), be=(9, -5, 24)), 'obj': preso('esteto', 'd', (1, 0, -.1))}; A['usa_estetoscopio'] = ('l', corre([(est(22, 23), 2), (est(23, 22, exp='d', hd=4, ln=24), 3), (est(22, 24, exp='d', hd=7, ln=23), 2), (est(22, 21, exp='b', hd=8, ln=25), 2)], 1), 0)
    N = lambda f, u, dz, **k: {**m({**D, **dict(ln=16, hd=-2, exp='g'), **k}, bd=(f, 3, u), be=(5, -7, 20)), 'obj': preso('lanterna', 'd', (1, 0, dz))}; A['usa_lanterna'] = ('l', corre([(N(20, 30, 0), 2), (N(20, 34, -.35, hd=-7), 2), (N(21, 30, .05, ln=19), 2), (N(20, 26, .35, hd=5), 2)], 1), 0)
    esc_ = lambda f, u, **k: {**m(s(**{**dict(ln=8, hd=18, exp='b'), **k}), bd=(f, 3, u), be=(12, -4, 19)), 'obj': pr['prancheta']()}; A['escreve'] = ('l', [esc_(14.4, 23), esc_(16, 22.6), esc_(17.6, 22.4), esc_(15, 21, ln=9), esc_(16.6, 20.8, ln=9), esc_(18, 20.6, ln=9), esc_(16.4, 22, hd=6, ln=6, exp='n'), esc_(15, 23, hd=0, ln=5, exp='n')], 1)
    A['observa'] = ('l', pisca({**m(s(ln=2, hd=9, exp='b'), bd=(10, 4, 25), be=(15, -4, 20)), 'obj': preso('prancheta', 'e', (1, 0, 0), frente=.4)}, 6), 1)
    return E, A


def crianca(sp, sorri):
    """sorri: o #01-7 é aberto e se mexe mais; o #17-7 é fechado e se mexe pouco"""
    m = lambda p, **a: mira(sp, p, **a); alt = 3.4; C = dict(ln=3, pd=(80, 8, 80), pe=(79, 9, 82), bd=(24, 9, 34, 10), be=(26, 8, 36, 10), ar=alt); s = lambda **k: {**C, **k}; ex = 's' if sorri else 'n'; A = {}; k_ = 1. if sorri else .45
    A['parado'] = ('bcle', pisca(DE), 0); A['andando'] = ('bcle', anda(sp, 1, 0 if sorri else 1), 0)
    apoio = {**DE, 'ln': 10, 'hd': 4, 'pd': (14, 7, 22), 'pe': (12, 7, 20), 'bd': (-34, 12, 10, 0), 'be': (-30, 12, 10, 0)}; pulo = s(ln=18, hd=-8, pd=(58, 8, 66), pe=(50, 9, 60), bd=(-36, 14, 6, 0), be=(-32, 14, 6, 0), ar=2.4)
    A['sentar'] = ('e', corre([(DE, 2), (apoio, 2), (pulo, 1), (s(ln=10, hd=2, bd=(-24, 14, 10, 0), be=(-20, 14, 10, 0)), 2), (s(ln=-2, hd=4, pd=(84, 8, 72), pe=(82, 9, 76)), 1), (C, 1)]), 1)
    A['levantar'] = ('e', corre([(C, 1), (s(ln=16, hd=-10, bd=(-20, 14, 10, 0), be=(-16, 14, 10, 0)), 2), ({**DE, 'ln': 20, 'hd': -10, 'pd': (52, 7, 62), 'pe': (48, 7, 58), 'bd': (-10, 18, 20, 0), 'be': (10, 18, 20, 0), 'ar': 1}, 2), ({**DE, 'ln': 10, 'pd': (28, 7, 46), 'pe': (26, 7, 44), 'ar': 0}, 2), (DE, 1)]), 1)
    bal = lambda i: 12 * k_ * math.sin(math.tau * i / 8); A['sentado'] = ('e', [s(pd=(80, 8, 80 + bal(i)), pe=(79, 9, 82 - bal(i)), hd=-3 * k_ * math.sin(math.tau * i / 8), exp='d' if i == 6 else ex) for i in range(8)], 1)
    mao = lambda u, **k: m(s(**{**dict(ln=16, hd=14, exp='b'), **k}), be=(15.5, -2, u)); A['reage_lupa'] = ('e', corre([(mao(16.5), 2), (mao(17.5, hd=8, exp='a' if sorri else 'b'), 2), (mao(17, ln=13, hd=4, exp='s' if sorri else 'g'), 2)], 1), 1)
    r1 = s(ln=-8, hd=-6, exp='a' if sorri else 'g', bd=(50, 14, 66, 8), be=(48, 13, 66, 8)); r2 = s(ln=-3, hd=-10, exp='d', bd=(18, 12, 30, 6), be=(20, 12, 30, 6)); r3 = s(ln=9, hd=6, exp='o' if 0 else 'f'); A['reage_estetoscopio'] = ('e', corre([(C, 1), (r1, 2), (s(ln=2, exp=ex), 2), (r2, 3), (r3, 3)], 1), 1)
    ax = s(bd=(12, 3, 96, 22), be=(20, 6, 80, 20)); A['reage_termometro'] = ('e', corre([(ax, 2), ({**ax, 'hd': -14, 'exp': 'w' if sorri else 'n'}, 2), ({**ax, 'hd': 10, 'ln': 6, 'exp': 'b'}, 2)], 1), 1)
    A['reage_lanterna'] = ('e', corre([(s(ln=-2, hd=-2, exp='a' if sorri else 'n'), 2), (s(ln=-7, hd=-14, exp='d'), 2), (s(ln=0, hd=0, exp='n'), 2), (s(ln=4, hd=12, exp='b'), 2)], 1), 1)
    fr = lambda e, **k: s(**{**dict(ln=0, hd=0, exp=e, bd=(14, 14, 24, 8), be=(14, 14, 24, 8)), **k}); A['luz'] = ('b', [fr('o0,0'), fr('o-1,0', hy=-5), fr('o1,0', hy=5), fr('o0,-1', hd=-5), fr('o0,1', hd=6), fr('d'), fr('q', ln=-3), fr('w' if sorri else 'g', ln=-5), fr('s' if sorri else 'n', hd=-3)], 0)
    for nome, e, k in (('feliz', 's', dict(hd=-4)), ('triste', 'w', dict(hd=16, ln=9)), ('assustado', 'a', dict(ln=-7, hd=-6)), ('bravo', 'g', dict(hd=6, ln=6)), ('falando', 'f', dict(hd=-3, ln=5))): A['cara_' + nome] = ('e', pisca(s(exp=e, **k), 4), 1)
    if sorri: a1 = lambda x: {**DE, 'exp': 's', 'hd': -4, 'bd': (150, 30 + x, 30, 0)}; A['despede'] = ('b', corre([(DE, 2), (a1(-14), 2), (a1(18), 2), (a1(-14), 2), (DE, 1)]), 0)
    else: A['despede'] = ('b', corre([(DE, 2), ({**DE, 'hy': -22, 'hd': 4, 'exp': 'b'}, 3), ({**DE, 'exp': 'g', 'tw': 6}, 3), (DE, 1)]), 0)
    return sp, A


ELENCO = dict(edgar_jovem=edgar, c01=lambda: crianca(K01, 1), c17=lambda: crianca(K17, 0))


def desenha(args):
    sp, v, p, pes = args; p = dict(p); return np.array(q(sp, v, p, pes))


def tudo(nome):
    sp, A = ELENCO[nome](); return {a + ('_' + v if len(vs) > 1 else ''): [desenha((sp, v, p, pes)) for p in P] for a, (vs, P, pes) in A.items() for v in vs}
