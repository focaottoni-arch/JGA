# EP 06 — esqueleto em três dimensões que vira pixel: uma pose só gera frente, costas e lado. Usado pelos lutadores, pelo 17 da arena e pela torcida.
from pixel import *
W, H, CX, PE = 84, 80, 42, 70; rd = math.radians; sn = lambda a: math.sin(rd(a)); cs = lambda a: math.cos(rd(a))
esc = lambda c, k: '#%02x%02x%02x' % tuple(int(v) for v in mist(hexc(c), (16, 10, 28), k)); cla = lambda c, k: '#%02x%02x%02x' % tuple(int(v) for v in mist(hexc(c), (255, 246, 230), k))
V_ = lambda *a: np.array(a, float)
# pose: h agacha · ln inclina · rl tomba para a direita · tw gira o tronco · yw gira o corpo · hd cabeça · ar no ar · inv roda de lado (aú) · pi roda para trás (deitar)
# pernas pd/pe (coxa para a frente, para fora, joelho) · braços bd/be (ombro para a frente, para fora, cotovelo, para dentro)
def interp(a, b, k):
    o = {}
    for q in set(a) | set(b):
        x, y = a.get(q, PAD.get(q, 0)), b.get(q, PAD.get(q, 0)); o[q] = tuple(m + (n - m) * k for m, n in zip(tuple(x) + (0,) * (4 - len(x)), tuple(y) + (0,) * (4 - len(y)))) if isinstance(x, tuple) else x if isinstance(x, str) else x + (y - x) * k
    return o
PAD = dict(h=0, ln=0, rl=0, tw=0, yw=0, hd=0, ar=0, inv=0, pi=0, pd=(2, 6, 4), pe=(-2, 6, 4), bd=(4, 12, 14, 0), be=(4, 12, 14, 0), exp='n')
def pontos(p, z=1., alt=0.):  # posições das juntas em (frente, lado, cima)
    g = lambda k: p.get(k, PAD.get(k)); c4 = lambda t: tuple(t) + (0,) * (4 - len(t)); LC, LS, LT, LB = 8.6 + alt, 8.8 + alt, 12.4 + alt, 6.7 + alt * .6; J = {'q': V_(0, 0, 0)}; ln, rl, tw = g('ln'), g('rl'), g('tw')
    e = V_(sn(ln) * cs(rl), sn(rl), cs(ln) * cs(rl)); J['t'] = e * LT; w = 5.9 * z
    for n, sd in (('d', 1), ('e', -1)):
        a, b, k, _ = c4(g('p' + n)); q = V_(0, sd * 2.7 * z, 0); u = lambda a: V_(sn(a), sd * sn(b), -cs(a) * cs(b)); v1, v2 = u(a), u(a - k); j = q + v1 / np.linalg.norm(v1) * LC; f = j + v2 / np.linalg.norm(v2) * LS; J['q' + n], J['j' + n], J['f' + n] = q, j, f; J['v' + n] = v2
        a, b, k, c = c4(g('b' + n)); R = lambda v: V_(v[0] * cs(tw) - v[1] * sn(tw), v[0] * sn(tw) + v[1] * cs(tw), v[2]); o = J['t'] + R(V_(0, sd * w, -.8 + sd * -sn(rl) * w * .5)); u = lambda a, b: V_(sn(a) * cs(b), sd * sn(b), -cs(a) * cs(b)); m = o + R(u(a, b)) * LB; J['o' + n], J['c' + n] = o, m; J['m' + n] = m + R(u(a + k, b - c)) * LB
    J['k'] = J['t'] + V_(sn(ln * .6 + g('hd')) * 7.6, sn(rl * .7) * 7.6, cs(ln * .6 + g('hd')) * 7.6)
    if g('inv') or g('pi'):
        a, b = g('inv'), g('pi')
        for q in J: f, s, u = J[q]; s, u = s * cs(a) + u * sn(a), u * cs(a) - s * sn(a); f, u = f * cs(b) - u * sn(b), u * cs(b) + f * sn(b); J[q] = V_(f, s, u)
    b_ = min(min(J[q][2] for q in ('fd', 'fe')) - 2.0, min(J[q][2] for q in ('md', 'me')) - 1.6, J['k'][2] - 6.4, J['q'][2] - 4) if not g('ar') or g('inv') or g('pi') else min(J[q][2] for q in ('fd', 'fe')) - 2
    for q in J:
        if q[0] != 'v': J[q] = J[q] + V_(0, 0, -b_ + g('ar'))
    return J
def faixa_(s, a, b, r, c):  # barra reta na boca do shorts
    d = np.array(b, float) - a; d /= max(.01, np.hypot(*d)); n = np.array([-d[1], d[0]]) * r; a = np.array(a); b = np.array(b); s.pol([a - n, a + n, b + n, b - n], c, linha=0)
def casco(C):  # contorno de vários círculos juntos
    P = [(x + r * math.cos(a * math.pi / 6), y + r * math.sin(a * math.pi / 6)) for x, y, r in C for a in range(12)]; P = sorted(set(P)); o = []
    for S in (P, P[::-1]):
        l = []
        for q in S:
            while len(l) > 1 and (l[-1][0] - l[-2][0]) * (q[1] - l[-2][1]) - (l[-1][1] - l[-2][1]) * (q[0] - l[-2][0]) <= 0: l.pop()
            l.append(q)
        o += l[:-1]
    return o
def cabeca(s, x, y, sp, vis, ro, ex):  # vis: 'b' frente, 'c' costas, 'l' lado (olhando para a direita), 'e' lado esquerdo
    g = sp.get; pl = sp['pele']; h = sp.get('h'); R = 6.7 * g('zc', 1); m = -1 if vis == 'e' else 1; lado = vis in 'le'; c, n = cs(ro), sn(ro); T = lambda a, b: (x + (a * m) * c - b * n, y + (a * m) * n + b * c); P = lambda l: [T(*q) for q in l]; px = lambda a, b, k: s.px(*T(a, b), k); K = '#241420'; olho = g('olho', '#4c3828')
    if g('rabo'):  # cabelo comprido preso
        r = g('rabo'); vb = g('vento', 0)
        if lado: s.lin(P([(-R + 1, -3), (-R - 3 - vb, 0), (-R - 3.4 - vb * 2, 6 - vb), (-R - 2 - vb * 2.4, r - vb)]), [4.4, 1.8], h)
        elif vis == 'b': s.lin(P([(3, -5), (R + 1.4, 1), (R + .6, r - 2)]), [3, 1.4], h)
    if g('coque'): s.eli(*T(*((-R + .6, -5.4) if lado else (0, -R - 1.4))), 4.4 if lado else 4.8, 4.2, h)
    s.eli(x, y, R, R * 1.0, pl)
    if vis == 'c': (s.eli(*T(-1.6 * m, -2), 2.2, 1.6, cla(pl, .22), linha=0) if not h else None)
    if lado: s.eli(*T(-1, 1.2), 1.2, 1.6, esc(pl, .22), linha=0)
    br = ex in 'gG'; do = ex in ('d', 'z'); ri = ex == 's'
    if vis == 'b' or lado:
        for q in ((-1, 1) if vis == 'b' else (1,)):
            e = q * 2.7 if vis == 'b' else 3.6
            if do: [px(e + i, 1, K) for i in (-1, 0, 1)]; px(e + q, 0, K)
            elif g('oculos'): pass
            else: px(e, 0, K); px(e, 1, olho); px(e + (q if vis == 'b' else 1), 0, '#f4f0ec'); px(e + (q if vis == 'b' else 1), 1, '#e4dcd8'); [px(e + i * (q if vis == 'b' else 1), -1.6 - (.8 if (br and i == 1) else 0) + (.8 if br and i == -1 else 0), g('sob', K)) for i in (-1, 0, 1, 1.9)]
        bx = 0 if vis == 'b' else 4.6
        if g('barba'): s.pol(P([(-R + .5, 1), (-3.4, 2.4), (3.4, 2.4), (R - .5, 1), (4.8, 6), (0, 7.6), (-4.8, 6)] if vis == 'b' else [(-1, .6), (1, 2.6), (R - .2, 2.6), (R - .6, 5.6), (3, 7.4), (0, 6)]), g('barba'), linha=0)
        if ex == 'G' or ex == 'd': [px(bx + i, 3.6, '#5c1c28') for i in (-1, 0, 1)[:3 if vis == 'b' else 2]]; [px(bx + i, 4.4, '#8c3038') for i in (-1, 0, 1)[:3 if vis == 'b' else 2]]
        elif ri: [px(bx + i, 3.4 + (0 if abs(i) < 2 else -.8), '#f4ece4' if abs(i) < 2 else K) for i in ((-2, -1, 0, 1, 2) if vis == 'b' else (-1, 0, 1))]
        else: [px(bx + i, 3.6, esc(pl, .42)) for i in ((-1, 0, 1) if vis == 'b' else (0, 1))]
        if g('oculos'):
            if vis == 'b': s.lin(P([(-R + .2, -.6), (R - .4, -.6)]), 1, '#101018', linha=0); [s.pol(P([(a, -1.4), (a + 4.8, -1.4), (a + 4.2, 1.9), (a + .8, 1.9)]), '#12121a', linha=0) for a in (-5.4, .7)]; [px(a, -.6, '#8894b0') for a in (-4, 2)]
            else: s.lin(P([(-3.4, -.6), (R, -.6)]), 1, '#101018', linha=0); s.pol(P([(1.6, -1.4), (6.8, -1.4), (6.2, 1.9), (2.2, 1.9)]), '#12121a', linha=0); px(3, -.6, '#8894b0')
        if g('mask'):  # máscara de pano cobrindo do nariz ao queixo (Brayan da CCA, EP 09)
            k = g('mask'); s.pol(P([(-R + .1, 1.6), (-3, 2), (0, 1.5), (3, 2), (R - .1, 1.6), (R - 1.4, 5.2), (2.6, R + .3), (-2.6, R + .3), (-R + 1.4, 5.2)] if vis == 'b' else [(-2, 1.6), (2, 2.2), (R + .2, 1.5), (R + .2, 3.4), (R - 1.4, 6), (2, R + .3), (-1.4, 5)]), k, linha=0); s.lin(P([(-3.4, 4), (0, 4.6), (3.4, 4)] if vis == 'b' else [(0, 4), (5, 4.2)]), .8, cla(k, .16), linha=0)
        if g('suor'): px(-4.4 if vis == 'b' else 0, -3, '#a8d8f0')
    if not h:  # careca
        [px(a, b, '#ffffff' if a > -3 else cla(pl, .5)) for a, b in ((-2, -5), (-3, -4.4), (-1.4, -5))]; return
    tp = g('tipo', 'curto'); v = g('vol', .8)
    if tp == 'moica':  # laterais raspadas e uma faixa curta e espetada em cima (17 do EP 08)
        ra = '#%02x%02x%02x' % mist(hexc(pl), hexc(h), .26 if lado else .36)
        if vis == 'c': s.pol(P([(-R, 0), (-R, -4), (-3.6, -R), (3.6, -R), (R, -4), (R, 0), (4, 3.6), (-4, 3.6)]), ra, linha=0); s.pol(P([(-2.8, 1), (-3.2, -4), (-3.2, -R - 1.6), (-1.6, -R - 3.4), (0, -R - 2.2), (1.6, -R - 3.6), (3.2, -R - 1.4), (3.2, -4), (2.8, 1), (0, 3)]), h)
        elif lado: s.pol(P([(1.4, -1.4), (3.4, -4.4), (0, -R), (-4.4, -R + 1), (-R, -3), (-R + .2, 1), (-4, 3), (-2.4, 0)]), ra, linha=0); (s.pol(P([(R - 2, -R + 2.6), (R - 2.6, -R + .2), (-4, -R + .2), (-R - .6, -2.6), (-R + 1, -2.2), (-3.4, -R + 2), (0, -R + 1.8)]), h, linha=0), [s.pol(P([(a + 1.5, -R + 1), (b, c), (a - 1.3, -R + 1)]), h, linha=0) for a, b, c in ((3.4, 4.6, -R - 4), (.6, 1, -R - 5), (-2.2, -2.8, -R - 4.4), (-4.6, -6.2, -R - 2.4))])
        else: [s.lin(P([(d * (R - .2), -.6), (d * (R - .4), -3.8), (d * (R - 2.6), -5.6)]), 1.6, ra, linha=0) for d in (-1, 1)]; s.pol(P([(-3.4, -3.8), (-3.8, -R - 1), (-2.4, -R - 3), (-1, -R - 2), (.4, -R - 3.8), (1.8, -R - 2.2), (3, -R - 3), (3.8, -R - 1), (3.4, -3.8), (1.6, -5), (0, -3.6), (-1.6, -5)]), h)
        [px(i, -R - .6, cla(h, .34)) for i in (-1, 1)]; return
    if tp == 'solto':  # cabelo solto e bagunçado (Brayan e o bêbado)
        if vis == 'c': s.pol(P([(-R - 1, 1.6), (-R - 1.8, -4), (-5.4, -R - 1), (-2.6, -R - 1.2), (-.6, -R - 3), (1.6, -R - 1.2), (5, -R - 1.8), (R + 1.8, -4), (R + 1, 1.6), (4.4, 3.6), (2.4, 6), (0, 4.4), (-2.6, 6), (-4.6, 3.6)]), h)
        elif lado: s.pol(P([(R + .8, -1.2), (4.8, -2.4), (3, -1), (1, -3), (-.8, -.2), (-2.4, 2), (-4.6, 3.8), (-R + .2, 1.4), (-R - 1, -2), (-R + .2, -4.6), (-4, -R - .8), (-1.8, -R - 1.4), (0, -R - 3), (2.6, -R - 1.4), (5.6, -R - 1), (R + .8, -4)]), h)
        else: s.pol(P([(-R - .4, 1), (-R - .8, -4), (-R + .2, -R + .8), (-3.6, -R - 1.6), (-1.6, -R - 1.2), (.6, -R - 3), (2.6, -R - 1.2), (R - 1.4, -R), (R + .8, -4), (R + .4, 1), (R - .8, -1.6), (4.4, -3.8), (2.6, -1), (.4, -3.6), (-2.2, -.6), (-3.8, -3.2), (-R + .4, 1)]), h)
        [px(a, b, cla(h, .36)) for a, b in ((-3, -5.6), (-2, -6), (0, -7), (3, -6))]; [px(a, b, esc(h, .34)) for a, b in ((-4, -3), (1, -5), (4, -5))]; return
    if vis == 'c': s.pol(P([(-R - v * .4, 1), (-R - v * .4, -4), (-3.6, -R - v), (3.6, -R - v), (R + v * .4, -4), (R + v * .4, 1), (4.6, 4.6), (0, 5.6), (-4.6, 4.6)]), h); (s.lin(P([(0, -5), (.6, 1), (0, g('rabo'))]), [4.8, 2], h) if g('rabo') else None)
    elif lado:
        F = {'curto': [(R - .2, -2.6), (2.6, -3.6), (0, -1.6), (-.6, .6), (-2.6, 2.6)], 'franja': [(R + .5, -1.6), (4, -2.6), (1.4, -2.8), (-1, -.4), (-2.4, 3.4)], 'preso': [(R - .8, -3.8), (1.6, -3), (-1, -.6), (-2.8, 1.8)], 'crespo': [(R - .4, -3.4), (2, -3.4), (-.4, -1), (-2.4, 1.8)]}[tp]
        s.pol(P(F + [(-5, 4.2), (-R - v * .4, 1), (-R - v * .4, -4), (-3.6, -R - v), (3, -R - v), (R - .2, -5)]), h)
    else:
        F = {'curto': [(R - .4, -2.4), (3, -4), (0, -4.2), (-3, -4), (-R + .4, -2.4)], 'franja': [(R - .3, -.6), (3, -3), (-1, -2), (-3.8, -.8), (-R + .3, 1.4)], 'preso': [(R - .3, -2.8), (3, -4.8), (0, -5.2), (-3, -4.8), (-R + .3, -2.8)], 'crespo': [(R - .4, -2), (3.6, -4), (1.4, -4.6), (-1, -4), (-3.6, -4.4), (-R + .4, -2)]}[tp]
        s.pol(P([(-R - v * .4, .6), (-R - v * .4, -4), (-3.8, -R - v), (3.8, -R - v), (R + v * .4, -4), (R + v * .4, .6)] + F), h)
    [px(i, -5.2, cla(h, .3)) for i in ((-3, -2, -1) if vis != 'c' else (-2, -1))]
    if tp == 'crespo': [px(a, b, cla(h, .34) if k % 2 else esc(h, .5)) for k, (a, b) in enumerate(((-4, -5), (0, -7), (3, -6), (-2, -7), (4, -4), (1, -5)))]
    if g('faixa'): s.lin(P([(-R, -3), (R, -3)]), 1.6, g('faixa'), linha=0)
_cab0 = cabeca
def cabeca(s, x, y, sp, vis, ro, ex):
    _cab0(s, x, y, sp, vis, ro, ex); k = sp.get('bone')
    if sp.get('balaclava'):
        r = 6.7 * sp.get('zc', 1); c, n = cs(ro), sn(ro)
        P = lambda l: [(x + a * c - b * n, y + a * n + b * c) for a, b in l]
        tecido = sp['balaclava']
        if vis == 'c': s.pol(P([(-r, -1), (r, -1), (r - 1, 4), (2.8, 7), (-2.8, 7), (-r + 1, 4)]), tecido, linha=0)
        else: s.lin(P([(-r + 1.2, -2.5), (-r + .5, 1), (-r + 1.7, 4)]), 1.5, tecido, linha=0)
    if not k: return
    R = 6.7 * sp.get('zc', 1); m = -1 if vis == 'e' else 1; c, n = cs(ro), sn(ro); P = lambda l: [(x + a * m * c - b * n, y + a * m * n + b * c) for a, b in l]
    if vis == 'b': s.pol(P([(-R - .4, -2.2), (-R + .2, -5.6), (-3, -R - 1.6), (3, -R - 1.6), (R - .2, -5.6), (R + .4, -2.2), (0, -3)]), k); s.lin(P([(-4.6, -2.2), (0, -1.7), (4.6, -2.2)]), 1.8, esc(k, .4), linha=0)
    elif vis == 'c': s.pol(P([(-R - .4, -1.4), (-R + .2, -5.6), (-3, -R - 1.6), (3, -R - 1.6), (R - .2, -5.6), (R + .4, -1.4)]), k)
    else: s.pol(P([(-R - .4, -1.6), (-R + .4, -5.6), (-3, -R - 1.6), (3, -R - 1.4), (R - .4, -5), (R, -2.6)]), k); s.lin(P([(3, -2.6), (R + 3, -2)]), 1.8, esc(k, .4), linha=0)
VIS = {'b': 90, 'c': 270, 'l': 0}
def figura(sp, L, p, w=W, h=H, cx=CX, pe=PE):
    s = Des(w, h); s.lim = 104; g = sp.get; z = g('z', 1.); J = pontos(p, z, g('alt', 0)); th = VIS[L] + p.get('yw', 0); ct, st = cs(th), sn(th)
    def pr(v): X = v[0] * ct - v[1] * st; Y = v[0] * st + v[1] * ct; return cx + X, pe - v[2] + Y * .42, Y  # tela x, tela y, profundidade
    Q = {k: pr(v) for k, v in J.items() if k[0] != 'v'}; F = []; pl = sp['pele']; pn = sp['pn']; c = g('c', pl); add = lambda d, f: F.append((d, len(F), f)); xy = lambda k: Q[k][:2]; md = lambda a, b, k=.5: tuple(Q[a][i] + (Q[b][i] - Q[a][i]) * k for i in range(2)); prof = lambda *k: sum(Q[q][2] for q in k) / len(k)
    for n in 'de':
        q, j, f = 'q' + n, 'j' + n, 'f' + n; canela = g('canela', pn); sh = g('short')
        def perna(q=q, j=j, f=f, n=n):
            if sh: s.lin([xy(q), xy(j)], [5.2 * z, 4.8 * z], canela); s.lin([xy(j), xy(f)], [4.8 * z, 3.6 * z], canela, linha=0); s.lin([xy(q), md(q, j, .86)], [6.2 * z, 6.6 * z], pn); (faixa_(s, md(q, j, .8), md(q, j, .98), 3.5 * z, g('barra')) if g('barra') else None)
            else: s.lin([xy(q), xy(j)], [5.6 * z, 5 * z], pn); s.lin([xy(j), xy(f)], [5 * z, g('boca', 4.2) * z], pn, linha=0)
            if g('risca') and not sh: s.lin([md(q, j, .3), xy(j), md(j, f, .8)], 1, g('risca'), linha=0)
            if g('cargo') and (abs(st) > .55 or (Q[q][2] > Q['q'][2])):
                s.lin([md(q, j, .36), md(q, j, .69)], [4.9 * z, 4.5 * z], g('cargo'), linha=0)
                faixa_(s, md(q, j, .39), md(q, j, .47), 2.5 * z, cla(g('cargo'), .14))
        # EP. 04 (roupa_cobre): com a coxa para baixo, a roupa passa por cima da perna. As folhas antigas não usam esta opção.
        cobre = g('roupa_cobre') and J[q][2] - J[j][2] > 3.6; fundo = min(prof('t', 'q'), prof('q')) - 2.2 + .05 * prof(q, j, f)
        add(fundo if cobre else prof(q, j, f) - .3, perna)
        def pe_(f=f, n=n):
            v = J['v' + n] / np.linalg.norm(J['v' + n]); d = V_(-v[2], 0, v[0]); d = d if d[0] > -.2 or v[2] > -.2 else -d; f0 = J[f]; a = pr(f0 + v * 1.2 - d * .8); b = pr(f0 + v * 1.4 + d * 3.); s.lin([a[:2], b[:2]], [3.8 * z, 3.2 * z], g('sap', pl)); (s.lin([xy(f), md(f, 'j' + n, .4)], 4.5 * z, g('sap')) if g('bota') else None)
        add(fundo + .02 if cobre else prof(f) - .2, pe_); o, m, h_ = 'o' + n, 'c' + n, 'm' + n; mg = g('manga', c)
        def braco(o=o, m=m, h_=h_, n=n):
            s.lin([xy(o), xy(m)], [4.8 * z * g('zb', 1), 4.2 * z * g('zb', 1)], mg); s.lin([xy(m), md(m, h_, .9)], [4.2 * z * g('zb', 1), g('mboca', 3.2) * z * g('zb', 1)], g('ante', mg), linha=0)
            if g('braca'): s.lin([md(o, m, .45), md(o, m, .7)], 4.6 * z, g('braca'), linha=0)
            if g('risca') and mg != pl: s.lin([md(o, m, .2), xy(m), md(m, h_, .7)], 1, g('risca'), linha=0)
            if g('pulso'): [s.lin([md(m, h_, .62 + .13 * i), md(m, h_, .66 + .13 * i)], 3.7, k_, linha=0) for i, k_ in enumerate(g('pulso'))]
            if g('gaze') and n in g('gazl', 'de'): s.lin([md(m, h_, .5), xy(h_)], 3.5 * z, g('gaze'), linha=0); s.lin([md(m, h_, .7), md(m, h_, .74)], 3.6 * z, esc(g('gaze'), .3), linha=0)
            if g('punho'): s.lin([md(m, h_, .8), md(m, h_, .86)], 3.4 * z, g('punho'), linha=0)
        add(prof(o, m, h_) + (.6 if prof(h_) > prof('t') else -.6), braco)
        mao = g('mao', 1)
        add(prof(h_) + (1.2 if prof(h_) > prof('t') else -.5), lambda h_=h_: s.eli(*xy(h_), *((4.1 * z * mao, 3.9 * z * mao) if g('luva') else (2.3 * z, 2.3 * z)), g('luva') or g('luv9') or (g('gaze') if h_[1] in g('gazl', 'de') else None) or pl))
    def tronco():
        X = lambda k, r: (*xy(k), r); T = [X('od', 2.3 * z), X('oe', 2.3 * z)]; b = [X('qd', 2.4 * z), X('qe', 2.4 * z)]; s.pol(casco(T + b), c); u = lambda f, l, k: pr(J['q'] + (J['t'] - J['q']) * k + (lambda r: V_(f * cs(p.get('tw', 0)) - l * sn(p.get('tw', 0)), f * sn(p.get('tw', 0)) + l * cs(p.get('tw', 0)), 0))(None))[:2]; fr = st > .3 or abs(st) < .7; de = st < -.7
        if c == pl and not de:  # peito e abdômen
            lin = lambda P, k=.3: s.lin([u(*q) for q in P], .9, esc(pl, k), linha=0); f_ = 3
            if abs(st) > .7: lin([(f_, -4.4, .62), (f_, -.6, .56), (f_, .6, .56), (f_, 4.4, .62)]); lin([(f_, 0, .86), (f_, 0, .12)], .22); lin([(f_, -2, .34), (f_, 2, .34)], .2); s.eli(*u(f_, 2.6, .76), 1.7, 1.2, cla(pl, .16), linha=0); s.eli(*u(f_, -2.6, .76), 1.7, 1.2, cla(pl, .16), linha=0)
            else: lin([(2.4, 2, .6), (3.6, 0, .58)]); lin([(2.6, 0, .4), (3, 0, .16)], .22)
        elif c == pl: s.lin([u(-3, 0, .9), u(-3, 0, .1)], .9, esc(pl, .3), linha=0); [s.lin([u(-3, a * 3.6, .86), u(-3, a * 1.8, .56)], .9, esc(pl, .24), linha=0) for a in (-1, 1)]
        if g('terno') and not de:
            a = 0 if abs(st) > .7 else None
            if a == 0: s.pol([u(3, -1.9, 1.0), u(3, 1.9, 1.0), u(3, 0, .42)], g('camisa'), linha=0); s.lin([u(3, 0, .98), u(3, 0, .46)], 1.3, g('grav'), linha=0); [s.lin([u(3, q * 2.3, 1.0), u(3, 0, .4)], .8, g('lap'), linha=0) for q in (-1, 1)]; s.px(*u(3, 0, .24), g('lap'))
            else: s.pol([u(2, 0, 1.02), u(3.4, 0, 1.0), u(3.6, 0, .5)], g('camisa'), linha=0); s.lin([u(1.2, 0, 1.02), u(3.4, 0, .42)], .9, g('lap'), linha=0)
        if g('amas') and not de: [s.lin([u(3, a, b), u(3.2, a + 1.6, b - .16), u(3, a - .4, b - .3)], .9, esc(c, .36), linha=0) for a, b in (((-3, .8), (1.4, .62), (-2, .36)) if abs(st) > .7 else ((0, .8), (1, .44)))]; s.px(*u(3, 2.4, .2), cla(c, .22))
        if g('gola_alta'):
            f = -2.4 if de else 2.8
            s.pol([u(f, -2.6, 1.10), u(f, 2.6, 1.10), u(f, 2.9, .92), u(f, -2.9, .92)], g('gola_alta'), linha=0)
            if not de: s.lin([u(f, 0, 1.06), u(f + .2, 0, .33)], .65, '#373737', linha=0)
        if g('tip') and not de: s.lin([u(3, -4, 1.02), u(3.4, 2.6, .3)], 1.6, '#c4ccd4', linha=0)
        if g('gi'):
            k = g('gi')
            if not de and abs(st) > .7: s.pol([u(3, -1.7, 1.0), u(3, 1.7, 1.0), u(3, 0, .6)], pl, linha=0); s.lin([u(3, -2.4, 1.02), u(3, .5, .44), u(3, 1.4, .14)], 1.6, k, linha=0); s.lin([u(3, 2.4, 1.02), u(3, .2, .56)], 1.6, k, linha=0)
            elif not de: s.lin([u(1, 0, 1.04), u(3.4, 0, .7), u(3, 0, .16)], 1.6, k, linha=0)
            else: s.lin([u(-3, -3, 1.0), u(-3, 3, 1.0)], 1.4, k, linha=0)
        if g('col9'):  # colete de agente: placa, bolsos, alças e identificação nas costas
            k = g('col9'); k2 = cla(k, .16); f_ = 3 * z; w_ = 4.6 * z
            if abs(st) > .7:
                m = -1 if de else 1; s.pol([u(m * f_, -w_ + 1, 1.0), u(m * f_, -2, .92), u(m * f_, 2, .92), u(m * f_, w_ - 1, 1.0), u(m * f_, w_, .6), u(m * f_, w_ - .6, .08), u(m * f_, -w_ + .6, .08), u(m * f_, -w_, .6)], k, linha=0)
                if de: q = u(m * f_, 0, .66); s.lin([(q[0] - 3, q[1]), (q[0] + 3, q[1])], 2.6, '#b8bcc8', linha=0); [s.px(q[0] + a, q[1], '#20222c') for a in (-3, -1, 1, 3)]; s.lin([u(m * f_, -3.4, .24), u(m * f_, 3.4, .24)], 1, esc(k, .4), linha=0)
                else: [s.pol([u(f_, a - 1.3, .4), u(f_, a + 1.3, .4), u(f_, a + 1.3, .1), u(f_, a - 1.3, .1)], k2, linha=0) for a in (-2.9, 0, 2.9)]; q = u(f_, 2.4, .72); s.lin([(q[0] - 1, q[1]), (q[0] + 1.6, q[1])], 1.6, '#b8bcc8', linha=0); s.px(*u(f_, -2.6, .72), '#c03850')
            else: s.pol([u(-3 * z, 0, .98), u(1, 0, 1.0), u(3.4 * z, 0, .86), u(3.6 * z, 0, .1), u(-3.2 * z, 0, .1)], k, linha=0); s.pol([u(.6, 0, .42), u(3.4, 0, .42), u(3.4, 0, .12), u(.6, 0, .12)], k2, linha=0); s.px(*u(2, 0, .74), '#b8bcc8'); s.px(*u(3, 0, .74), '#b8bcc8')
        if g('capa'): pass
        s.pol(casco([X('qd', 2.7 * z), X('qe', 2.7 * z)]), pn if not g('aba') else c, linha=0)
        if g('aba'): s.pol(casco([X('qd', 2.9 * z), X('qe', 2.9 * z), (*md('qd', 'jd', g('barra_aba', .34)), 2.7 * z), (*md('qe', 'je', g('barra_aba', .34)), 2.7 * z)]), c, linha=0)
        if g('cinto'):
            y = [u(0, -3.6 * z, .06), u(0, 3.6 * z, .06)] if abs(st) > .7 else [u(-3.2 * z, 0, .06), u(3.2 * z, 0, .06)]; s.lin(y, g('ecinto', 2.2), g('cinto'), linha=0)
            if not de: q = u(3, .6, .02); s.lin([q, (q[0] - 1.6, q[1] + 5)], 1.6, g('cinto'), linha=0); s.lin([q, (q[0] + 1.8, q[1] + 4.4)], 1.6, esc(g('cinto'), .16), linha=0)
    add(prof('t', 'q'), tronco)
    if g('capa'):
        def capa():
            k = g('capa'); a, b = xy('od'), xy('oe'); q = xy('q'); y0 = pe - 3; r = 3 * sn(p.get('pd', (0,))[0] * 3)
            if st < -.7: s.pol([(a[0] - 2, a[1] - 1) if a[0] < b[0] else (b[0] - 2, b[1] - 1), (q[0], a[1] - 4), (max(a[0], b[0]) + 2, a[1] - 1), (q[0] + 9, y0), (q[0] - 9, y0)], k); s.lin([(q[0] - 5, a[1] + 9), (q[0] + 5, a[1] + 9)], 1.4, g('capa2'), linha=0)
            elif st > .7: [s.pol([(q[0] + m * 9, a[1] - 1), (q[0] + m * 2.4, a[1] - 3), (q[0] + m * 3.4, q[1]), (q[0] + m * 4.6, y0), (q[0] + m * 10, y0)], k) for m in (-1, 1)]; [s.lin([(q[0] + m * 2.6, a[1] - 2), (q[0] + m * 3.6, q[1]), (q[0] + m * 4.8, y0 - 1)], 1.3, g('capa2'), linha=0) for m in (-1, 1)]
            else: s.pol([(a[0] - 6, a[1]), (a[0] + 1, a[1] - 2), (q[0] + 2.4, q[1]), (q[0] + 3, y0), (q[0] - 8 - r, y0)], k); s.lin([(a[0] + 1.4, a[1] - 1), (q[0] + 2.4, q[1]), (q[0] + 3, y0 - 1)], 1.3, g('capa2'), linha=0)
        add(99 if st > .7 else (50 if st < -.7 else 3), capa)
    rf = p.get('rif', 'c') if g('fuzil') else 0
    if rf and rf != '0':  # fuzil fictício: nas mãos ou atravessado nas costas
        if rf == 'm': v = J['me'] - J['md']; n_ = np.linalg.norm(v); v = v / max(n_, .1); a3, b3, m3 = J['md'] - v * 6.4, J['md'] + v * 18, J['md'] + v * 2
        else: e_ = J['t'] - J['q']; tw_ = p.get('tw', 0); r_ = lambda f, l: V_(f * cs(tw_) - l * sn(tw_), f * sn(tw_) + l * cs(tw_), 0); a3, b3 = J['q'] + r_(-4.4, 5) + e_ * .1, J['t'] + r_(-4.4, -4.6) + e_ * .34; v = (b3 - a3) / np.linalg.norm(b3 - a3); m3 = a3 + v * 7
        pa, pb, pm_ = pr(a3), pr(b3), pr(m3); k = g('fuzil')
        def arma():
            L_ = lambda i, j, e, c_, **q: s.lin([tuple(pa[t] + (pb[t] - pa[t]) * i for t in (0, 1)), tuple(pa[t] + (pb[t] - pa[t]) * j for t in (0, 1))], e, c_, **q); L_(0, 1, 1.5, k); L_(0, .22, 3.4, k); L_(.2, .7, 3, cla(k, .12)); L_(.34, .56, 1, '#c03850', linha=0)
            if rf == 'm': s.lin([(pm_[0], pm_[1] + 1), (pm_[0] + (pa[0] - pb[0]) * .05, pm_[1] + 4)], 1.8, k)
        add((max(prof('md'), prof('me')) + .9) if rf == 'm' else (pa[2] + pb[2]) / 2 + (.4 if st < 0 else -.4), arma)
    if g('pistolas') and p.get('pis'):  # pistolas (EP 12): saem da mão na direção do antebraço
        for n in p['pis']:
            v = J['m' + n] - J['c' + n]; v = v / max(.1, np.linalg.norm(v)); a_, b_ = J['m' + n] + v * .8, J['m' + n] + v * 6.4; k_ = g('pistolas')
            def pistola(a_=a_, b_=b_, m_=J['m' + n], k_=k_):
                A, B, M = pr(a_)[:2], pr(b_)[:2], pr(m_)[:2]; s.lin([A, B], 2.7, k_); s.lin([((A[0] + B[0]) / 2, (A[1] + B[1]) / 2 - .7), (B[0], B[1] - .7)], .9, cla(k_, .5), linha=0); s.lin([(M[0], M[1] + .6), (M[0] - v[0] * .6, M[1] + 3)], 1.8, esc(k_, .25), linha=0)
            add(pr(b_)[2] + (1.6 if pr(J['m' + n])[2] > prof('t') else -.6), pistola)
    if g('espada'):  # espada do Samurai (EP 11): bainha atravessada nas costas; p['lam'] = lâmina na mão direita, (para a frente, para fora)
        tw_ = p.get('tw', 0); r_ = lambda v: V_(v[0] * cs(tw_) - v[1] * sn(tw_), v[0] * sn(tw_) + v[1] * cs(tw_), v[2]); e_ = J['t'] - J['q']; top = J['t'] + r_(V_(-4.2, 6.2, 0)) + e_ * .12; bai = J['q'] + r_(V_(-5.2, -8.4, 0)) - e_ * .06; dv = (top - bai) / np.linalg.norm(top - bai); L2 = lambda A, B, e, c_, **q: s.lin([pr(A)[:2], pr(B)[:2]], e, c_, **q)
        def bainha(): L2(bai, top, 2.4, '#1c1a22'); L2(bai + dv * 1, bai + dv * 2, 2.4, '#c49a48', linha=0); (None if p.get('lam') else (L2(top + dv * .4, top + dv * 1.2, 4.6, '#c49a48'), L2(top + dv * 1.6, top + dv * 8, 2.2, '#e4dcc8'), [s.px(*pr(top + dv * k)[:2], '#2c3a40') for k in (3, 5, 7)]))
        add(pr((top + bai) / 2)[2] + (1.6 if st < 0 else -1.6), bainha)
        if p.get('lam'):
            a_, b_ = p['lam']; v = r_(V_(sn(a_) * cs(b_), sn(b_), -cs(a_) * cs(b_))); m_ = J['md']; ponta = m_ + v * 21
            def lamina(): L2(m_ - v * 4, m_ + v * 1.6, 2, '#e4dcc8'); L2(m_ + v * 2.6, ponta, 1.5, '#e8eef4'); L2(m_ + v * 1.8, m_ + v * 2.6, 3.8, '#c49a48', linha=0); s.px(*pr(ponta)[:2], '#ffffff')
            add(pr(m_ + v * 6)[2] + (1.4 if pr(m_)[2] > prof('t') else -.8), lamina)
    if p.get('obj'): p['obj'](s, J, pr, add, prof)   # objeto preso à mão, desenhado junto com o corpo (EP. 04)
    # cabeça: inclinação na tela e lado que ela mostra
    a, b = xy('t'), xy('k'); ro = math.degrees(math.atan2(b[0] - a[0], a[1] - b[1])) if abs(b[0] - a[0]) + abs(b[1] - a[1]) > 3 else 0; ro *= 1 if p.get('inv') or p.get('pi') or abs(ro) > 40 else .45; t2 = (th + p.get('tw', 0) * .3 + p.get('hy', 0)) % 360; vis = 'l' if t2 < 45 or t2 > 315 else 'b' if t2 < 135 else 'e' if t2 < 225 else 'c'
    add(prof('k') + (.9 if st > -.3 else .3), lambda: (s.lin([xy('t'), md('t', 'k', .5)], 4 * z, esc(pl, .12), linha=0), cabeca(s, *xy('k'), sp, vis, ro, p.get('exp', 'n')))); [f() for _, _, f in sorted(F, key=lambda q: q[:2])]; return s.fim(cor='#120c18')
