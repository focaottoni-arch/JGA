"""Gente em estilo anime: corpo do MakeHuman (CC0) afinado, cabeça própria (sem rosto realista), cabelo em mechas e roupa.
Uso: MH=<dados do MakeHuman> python gente.py <quem> <pasta de saída>"""
import sys, base64; import bpy; from mathutils.kdtree import KDTree; import modelo; from modelo import *
def macro(sexo, idade, musc, peso, raca='caucasian', prop=1, alt=None):
    d = {f'macrodetails/{raca}-{sexo}-{idade}': 1, f'macrodetails/universal-{sexo}-{idade}-{musc}-{peso}': 1, f'macrodetails/proportions/{sexo}-{idade}-{musc}-{peso}-idealproportions': prop}
    if alt: d[f'macrodetails/height/{sexo}-{idade}-{musc}-{peso}-{"max" if alt > 0 else "min"}height'] = abs(alt)
    return {k: v for k, v in d.items() if os.path.exists(f'{MH}/targets/{k}.target')}
def curva(l):  # curva suave por pontos (x, y)
    x = np.array([p[0] for p in l], float); y = np.array([p[1] for p in l], float); d = np.gradient(y, x)
    for i in range(1, len(x) - 1):
        if (y[i] - y[i - 1]) * (y[i + 1] - y[i]) <= 0: d[i] = 0
    def f(t):
        t = np.clip(t, x[0], x[-1]); i = np.clip(np.searchsorted(x, t) - 1, 0, len(x) - 2); h = x[i + 1] - x[i]; u = (t - x[i]) / h
        return (2 * u ** 3 - 3 * u ** 2 + 1) * y[i] + (u ** 3 - 2 * u ** 2 + u) * h * d[i] + (-2 * u ** 3 + 3 * u ** 2) * y[i + 1] + (u ** 3 - u ** 2) * h * d[i + 1]
    return f
# ---------- cabeça ---------- medidas em alturas de cabeça: y 0 queixo, 1 topo; z para a frente
class Cabeca:
    def __init__(s, homem=False, queixo=0., fino=0.):
        q = .02 if homem else 0; q += queixo
        s.lar = curva([(0, .03 + q), (.015, .085 + q), (.045, .155 + q), (.10, .238 + q), (.17, .312 + q * .8), (.26, .368 + q * .4), (.38, .397), (.56, .412), (.7, .398), (.82, .335), (.91, .24), (.97, .135), (1, 0)])
        if fino: l0 = s.lar; s.lar = lambda t: l0(np.asarray(t) * 1.0) * (1 - fino * np.exp(-((np.asarray(t) - .14) / .14) ** 2))
        s.fre = curva([(0, .275), (.025, .322), (.07, .338), (.115, .328), (.17, .345), (.25, .362), (.33, .366), (.41, .354), (.5, .372), (.6, .374), (.7, .345), (.8, .285), (.89, .195), (.95, .10), (1, -.04)])
        s.tra = curva([(0, .235), (.03, .16), (.08, .08), (.15, -.03), (.22, -.17), (.3, -.31), (.42, -.42), (.56, -.47), (.7, -.455), (.82, -.38), (.91, -.28), (.97, -.17), (1, -.04)])
    def ponto(s, az, v, fora=0.):  # az em graus: 0 frente, 90 lado esquerdo da pessoa, 180 atrás
        a = math.radians(az); v1 = min(1, max(0, v)); w = float(s.lar(v1)); f = float(s.fre(v1)); t = float(s.tra(v1)); m = t + (f - t) * .46; c = math.cos(a); k = math.sin(a); e = .86 if c > 0 else .95
        x = w * math.copysign(abs(k) ** e, k); z = m + (f - m) * math.copysign(abs(c) ** e, c) if c > 0 else m + (m - t) * c; p = np.array([x, v1, z]); n = n1(np.array([x / max(w, .05) ** 2, (v1 - .5) * 3.2, (z - m) / max(.05, (f - m if c > 0 else m - t)) ** 2])); return p + n * fora
class Pessoa(Lutador):
    def __init__(s, d):
        s.d0 = d; super().__init__(d)
    def proporcao(s, V):  # corpo de anime: perna mais comprida, mão e pé menores, ombro estreito
        d = s.d0; J = {k: V[v].mean(0) for k, v in SK['joints'].items()}; H = lambda b, p='head': J[SK['bones'][b][p]]; q = H('upperleg01.L')[1]; y = V[:, 1]; k = d.get('perna', 1.1); t = d.get('torso', .95); V = V.copy(); br = np.abs(V[:, 0])
        V[:, 1] = np.where(y < q, y * k, q * k + (y - q) * t); V[:, 0] *= d.get('fino', .93)
        if not d.get('homem'): y = V[:, 1]; m = H('shoulder01.L')[1]; m = q * k + (m - q) * t - 1.35; b = np.exp(-((y - m) / 1.05) ** 4) * (br < 1.75); z0 = .72; V[:, 2] = np.where(V[:, 2] > z0, z0 + (V[:, 2] - z0) * (1 - .62 * b), V[:, 2])  # busto discreto
        return V
    def malha(s, nome, P, F, W, mat, fio=None, solid=0, movel=None, sub=None, extra=None, N=None):
        o = dict(nome=nome, P=np.asarray(P, float), F=[list(f) for f in F], W=W, mat=mat, fio=fio, solid=solid, mov=movel, N=N); s.obs.append(o); return o
    def monta(s):
        s.cob = np.zeros(len(s.V), bool); random.seed(5); d = s.d0; s.hh = d['hh']; c = s.piv['cabeca']; s.c0 = np.array([0, c[1] - .30 * s.hh / 3, c[2] + d.get('cz', .18)]); s.cab = Cabeca(d.get('homem', False), d.get('queixo', 0), d.get('jfino', 0)); s.w = lambda p: s.c0 + s.hh * np.asarray(p, float)
        s.cint = s.piv['sp2'][1]; d['veste'](s); s.pele(); s.cabeca()
    def pele(s):
        ids = np.arange(13380); d = s.d0; fora = s.V[:13380, 1] > s.piv['pesc'][1] + d.get('corte', .12); V = s.V[:13380].copy(); p = s.piv['pesc']; k = s.dom('pesc')[:13380] * np.clip((V[:, 1] - p[1] + .2) / .5, 0, 1); V[:, 0] *= 1 - .16 * k; V[:, 2] = c0z(V[:, 2], p[2] + .1, 1 - .12 * k)
        F = [f for f in BF['body'] if not s.cob[f].all() and not fora[f].any()]; s.malha('pele', V, F, s.W[ids], mat(d['pele'], 'pele')); s.pescoco()
    def pescoco(s):  # pescoço liso, entra na roupa embaixo e na cabeça em cima
        d = s.d0; p = s.piv['pesc']; r = d.get('pesc', .52); y0 = p[1] - .75; y1 = s.c0[1] + .16 * s.hh; z0 = p[2] + .02; z1 = s.c0[2] - .10 * s.hh; P = []; F = []; W = []; n = 24; k = 9
        for i in range(k + 1):
            t = i / k; R = r * (1 + .55 * max(0, 1 - t * 3) ** 2 + .05 * t)
            for j in range(n): a = j / n * 2 * math.pi; P.append((math.sin(a) * R, y0 + (y1 - y0) * t, z0 + (z1 - z0) * t ** .8 + math.cos(a) * R * .95)); w = np.zeros(len(CT)); q = min(1, max(0, (t - .3) / .5)); b = max(0, 1 - t * 4); w[CI['cabeca']] = q; w[CI['peito']] = b * (1 - q); w[CI['pesc']] = (1 - b) * (1 - q); W.append(w)
            if i:
                for j in range(n): A = (i - 1) * n; B = i * n; F.append([A + j, A + (j + 1) % n, B + (j + 1) % n, B + j])
        s.malha('pescoco', np.array(P), F, np.array(W), mat(d['pele'], 'pele'))
    def cabeca(s):
        d = s.d0; na, nv = 60, 46; P = []; N = []; F = []
        for i in range(nv + 1):
            v = .5 - .5 * math.cos(math.pi * i / nv)
            for j in range(na):
                p = s.cab.ponto(j / na * 360, v); x, y, z = p
                if z > 0: p[2] += d.get('nariz', .036) * math.exp(-(x / .030) ** 2 - ((y - .262) / .030) ** 2) + .012 * math.exp(-(x / .022) ** 2) * math.exp(-((y - .33) / .05) ** 2) + .006 * math.exp(-(x / .05) ** 2 - ((y - .15) / .03) ** 2) - .012 * sum(math.exp(-((x - g * .18) / .1) ** 2 - ((y - .41) / .08) ** 2) for g in (1, -1))
                P.append(s.w(p)); N.append(n1(np.array([x / .41, (y - .46) / .82, (z + .04) / .40])))
                if i: a = (i - 1) * na; b = i * na; F.append([a + j, a + (j + 1) % na, b + (j + 1) % na, b + j])
        W = np.zeros((len(P), len(CT))); W[:, CI['cabeca']] = 1; s.malha('rosto', np.array(P), F, W, mat(d['pele'], 'rosto'), N=np.array(N))
        for g in (1, -1): s.bola(mat(d['pele'], 'pele'), s.w((g * .408, .375, -.05)), s.hh, 'cabeca', (.028, .088, .056), 'orelha', inc=g * 12); s.bola(mat(d['pele2'], 'pele', 0), s.w((g * .426, .378, -.036)), s.hh, 'cabeca', (.016, .056, .034), 'orelha', inc=g * 12)
    def bola(s, m, c, r, prende, esc=(1, 1, 1), nome='bola', inc=0, n=16):
        P = []; F = []; R = rot((0, 0, 1), -inc)
        for i in range(n // 2 + 1):
            for j in range(n): a = i / (n // 2) * math.pi; b = j / n * 2 * math.pi; P.append(np.array(c) + R @ (r * np.array([math.sin(a) * math.cos(b) * esc[0], math.cos(a) * esc[1], math.sin(a) * math.sin(b) * esc[2]])))
            if i:
                for j in range(n): A = (i - 1) * n; B = i * n; F.append([A + j, B + j, B + (j + 1) % n, A + (j + 1) % n][::-1])
        W = np.zeros((len(P), len(CT))); W[:, CI[prende]] = 1; return s.malha(nome, np.array(P), F, W, m)
    # tubo achatado por uma curva; serve para mecha, fita, cordão e arco
    def tubos(s, nome, L, m, prende='cabeca'):
        P = []; F = []; X = []; M = []
        for c in L:
            pts = np.array(c['p'], float); n = c.get('n', 12); k = c.get('k', 8); w = c['w']; e = c.get('e', .4); b0 = len(P); up = np.array(c.get('up', (0, 0, 1)), float); sd = c.get('sd', random.random() * 9); mo = c.get('m', 0); u0 = np.linspace(0, 1, len(pts)); cs = [curva(list(zip(u0, pts[:, i]))) for i in range(3)]; cv = lambda t: np.array([float(q(t)) for q in cs])
            for i in range(n + 1):
                t = i / n; a = cv(t); d = n1(cv(min(1, t + .03)) - cv(max(0, t - .03))); uu = up if up.ndim == 1 else up[0] * (1 - t) + up[1] * t; l = n1(np.cross(d, uu)); u = np.cross(l, d)
                if c.get('fita'): r = w * (1 + t * c.get('ab', 0))
                else: r0 = c.get('r0', .55); r = w * (r0 + (1 - r0) * math.sin(min(1, t * c.get('sobe', 2.2)) * math.pi / 2)) * max(0, 1 - t ** c.get('g', 2.2)) ** c.get('af', .72)
                for j in range(k): g = j / k * 2 * math.pi; P.append(a + l * math.cos(g) * r + u * math.sin(g) * r * e); X.append((j / k if j <= k / 2 else 1 - j / k, t, sd)); M.append(mo * t ** 1.6)
                if i:
                    for j in range(k): A = b0 + (i - 1) * k; B = b0 + i * k; F.append([A + j, B + j, B + (j + 1) % k, A + (j + 1) % k])
            F.append([b0 + j for j in range(k)]); F.append([b0 + n * k + j for j in range(k)][::-1])
        W = np.zeros((len(P), len(CT)))
        for c, v in (prende if isinstance(prende, dict) else {prende: 1}).items(): W[:, CI[c]] = v
        return s.malha(nome, np.array(P), F, W, m, fio=np.array(X), movel=np.array(M))
    # mecha que nasce no couro (az, v0), acompanha a cabeça e solta para baixo até v1
    def fio(s, az, v1, w, v0=.96, daz=0, alto=.05, abre=0., livre=.4, e=.42, **k):
        P = []; nn = k.pop('np', 7)
        for i in range(nn):
            t = i / (nn - 1); v = v0 + (v1 - v0) * t; a = az + daz * t ** 1.4; f = alto * (.55 + .45 * math.sin(min(1, t * 1.7) * math.pi / 2)); q = max(v, livre); p = s.cab.ponto(a, q, f)
            if v < livre: h = livre - v; p = p + np.array([math.sin(math.radians(a)), 0, math.cos(math.radians(a))]) * abre * h; p[1] = v
            P.append(s.w(p))
        a = math.radians(az + daz * .6); return dict(p=P, w=w * s.hh, e=e, up=(math.sin(a), .12, math.cos(a)), **k)
    def couro(s, m, linha, fora=.035):  # touca de cabelo: cobre a cabeça acima da linha
        na, nv = 64, 14; h = curva(linha); P = []; F = []
        for i in range(nv + 1):
            for j in range(na): az = j / na * 360; q = az if az <= 180 else 360 - az; v0 = float(h(q)); t = i / nv; P.append(s.w(s.cab.ponto(az, v0 + (1 - v0) * math.sin(t * math.pi / 2), fora * min(1, .25 + t * 4))))
            if i:
                for j in range(na): a = (i - 1) * na; b = i * na; F.append([a + j, a + (j + 1) % na, b + (j + 1) % na, b + j])
        W = np.zeros((len(P), len(CT))); W[:, CI['cabeca']] = 1; X = np.zeros((len(P), 3)); X[:, 0] = np.tile(np.arange(na) / na * 8 % 1, nv + 1); X[:, 1] = .15; X[:, 2] = np.tile(np.arange(na) // 8, nv + 1); s.malha('couro', np.array(P), F, W, m, fio=X)
    # ---------- roupa ----------
    def y_(s, *cs): return s.dom(*cs)
    def tronco(s, m, y0, y1=None, inf=.1, manga=0., nome='tronco', suav=6, cond=None, solid=.05):
        V = s.V; y1 = s.piv['pesc'][1] + .1 if y1 is None else y1; e = V[:, 0] > 0; tb = np.where(e, s.tubo(V, 'bracoE', 'anteE'), s.tubo(V, 'bracoD', 'anteD')); ta = np.where(e, s.tubo(V, 'anteE', 'maoE'), s.tubo(V, 'anteD', 'maoD')); cor = s.dom('sp1', 'sp2', 'peito', 'pesc', 'pelve') + s.lados('clav', 'coxa') > .5; br = s.lados('braco') >= .5; an = s.lados('ante', 'ante2', 'mao') > .5
        q = (cor & (V[:, 1] > y0) & (V[:, 1] < y1)) | (br & (tb < manga) & (manga > 0)) | (an & (ta < manga - 1)); q[13380:] = False
        if cond is not None: q &= cond
        return s.roupa(nome, q, inf, m, suav, solid=solid)
    def perna(s, m, y0, y1, inf=.08, nome='perna', suav=5, lado=None, solid=.04):
        V = s.V; q = (s.lados('coxa', 'canela', 'pe', 'dedos') + s.dom('pelve', 'sp1') > .5) & (V[:, 1] > y0) & (V[:, 1] < y1); q[13380:] = False
        if lado: q &= (V[:, 0] > 0) == (lado == 'E')
        return s.roupa(nome, q, inf, m, suav, solid=solid)
    def calca(s, m, y0, y1, largo=.35, boca=None, base=.08, nome='calca'):
        yq = s.piv['pelve'][1]
        def inf(P):
            k = np.clip((yq - P[:, 1]) / max(.5, yq - y0), 0, 1); r = base + largo * np.sin(np.clip(k * 1.3, 0, 1) * math.pi / 2) * k ** .5
            if boca is not None: r = np.where(k > .82, r + (boca - r) * np.clip((k - .82) / .14, 0, 1), r)
            return r
        return s.perna(m, y0, y1, inf, nome, 8)
    def tenis(s, m, sola, det=None, alto=.75):
        for S in 'ED':
            lado = (s.V[:, 0] > 0) == (S == 'E'); q = ((s.lados('pe', 'dedos') > .5) | ((s.lados('canela') > .3) & (s.V[:, 1] < s.piv['pe' + S][1] + alto))) & lado; q[13380:] = False; fn = lambda P, V, N: np.stack([P[:, 0], np.maximum(P[:, 1], .1), P[:, 2]], 1); s.roupa('tenis', q, .2, m, 9, solid=.05, fn=fn)
            q2 = q & (s.V[:, 1] < .5); f2 = lambda P, V, N: np.stack([P[:, 0], np.clip(P[:, 1], -.02, .42), P[:, 2]], 1); s.roupa('sola', q2, .3, sola, 8, solid=.05, fn=f2)
            if det: q3 = q & (s.V[:, 1] > s.piv['pe' + S][1] + alto - .5); s.roupa('cano', q3, .27, det, 3, solid=.04)
    def anel(s, m, S, t, L, r, seg='ante', nome='anel', n=20):
        a = s.piv[seg + S]; b = s.piv[{'ante': 'mao', 'braco': 'ante', 'canela': 'pe', 'coxa': 'canela'}[seg] + S]; d = n1(b - a); c = a + (b - a) * t; u = n1(np.cross(d, (0, 0, 1))); v = np.cross(d, u); P = []; F = []; q = [(-L, r * .9), (-L * .8, r * 1.05), (L * .8, r * 1.05), (L, r * .9)]; k = len(q)
        for i in range(n):
            g = i / n * 2 * math.pi
            for x, R in q: P.append(c + d * x + (u * math.cos(g) + v * math.sin(g)) * R)
            for j in range(k): F.append([i * k + j, i * k + (j + 1) % k, ((i + 1) % n) * k + (j + 1) % k, ((i + 1) % n) * k + j])
        W = np.zeros((len(P), len(CT))); W[:, CI[('ante2' if t > .5 else 'ante') + S if seg == 'ante' else seg + S]] = 1; return s.malha(nome, np.array(P), F, W, m)
    def gola(s, m, y, r, h, abre=.15, prende={'pesc': .3, 'peito': .7}, a0=0, a1=360, z=0, nome='gola', lx=1.12):  # aro em volta do pescoço
        c = s.piv['pesc']; P = []; F = []; n = 32; fe = a1 - a0 >= 360
        for i in range(n + (0 if fe else 1)):
            a = math.radians(a0 + (a1 - a0) * i / n)
            for t, e in ((0, 0), (1, 0), (1, .09), (0, .09)): R = r + abre * t + e; P.append((math.sin(a) * R * lx, y + h * t + .12 * -math.cos(a), c[2] + z + math.cos(a) * R))
        k = n if fe else n
        for i in range(k):
            A = i * 4; B = ((i + 1) % n if fe else i + 1) * 4
            for j in range(4): F.append([A + j, B + j, B + (j + 1) % 4, A + (j + 1) % 4])
        W = np.zeros((len(P), len(CT)));
        for q, v in prende.items(): W[:, CI[q]] = v
        return s.malha(nome, np.array(P), F, W, m)
    def saia(s, m, y0, y1, r0, r1, a0=0, a1=360, onda=.12, nome='saia', cp=1, pregas=9, solid=.05, mv=.3):
        P = []; F = []; W = []; n = 60; k = 12; cz = s.piv['pelve'][2]
        for i in range(k + 1):
            t = i / k
            for j in range(n + 1):
                a = math.radians(a0 + (a1 - a0) * j / n); r = r0 + (r1 - r0) * t ** .9 + onda * t * math.sin(a * pregas + 1); P.append((math.sin(a) * r * 1.12, y0 + (y1 - y0) * t, cz + math.cos(a) * r * .92)); w = np.zeros(len(CT)); q = min(.82, t * 1.25) * cp; e = 1 / (1 + math.exp(-math.sin(a) * 5)); w[CI['pelve']] = 1 - q; w[CI['coxaE']] = q * e; w[CI['coxaD']] = q * (1 - e); W.append(w)
                if i and j: b = (i - 1) * (n + 1) + j; F.append([b - 1, b, b + n + 1, b + n])
        return s.malha(nome, np.array(P), F, np.array(W), m, solid=solid, movel=np.repeat(np.linspace(0, 1, k + 1) ** 2 * mv, n + 1))
    def disco(s, m, o, d, r, prende, nome='disco', n=20, esp=.06, borda=0):  # botão, alto-falante, fone
        d = n1(np.asarray(d, float)); u = n1(np.cross(d, (0, 1, .1))); v = np.cross(u, d); P = []; F = []
        for z, R in ((0, r), (esp, r), (esp, r * (1 - borda) if borda else 0), (esp * .3, r * (1 - borda) * .98 if borda else 0), (esp * .3, 0)) if borda else ((0, r), (esp * .7, r), (esp, r * .86), (esp, 0)):
            for j in range(n): a = j / n * 2 * math.pi; P.append(np.asarray(o) + d * z + (u * math.cos(a) + v * math.sin(a)) * R)
        for i in range(len(P) // n - 1):
            for j in range(n): A = i * n; B = A + n; F.append([A + j, B + j, B + (j + 1) % n, A + (j + 1) % n])
        W = np.zeros((len(P), len(CT))); W[:, CI[prende]] = 1; return s.malha(nome, np.array(P), F, W, m)
    def frente(s, y, x=0, fora=.1):  # ponto na roupa, visto de frente
        q = s.raio((x, y, 9)); return (q if q is not None else np.array([x, y, 1.])) + np.array([0, 0, fora])
    def fone(s, m1, m2, m3, pescoco=False):
        if pescoco:
            c = s.piv['pesc']; y = c[1] + .02; P = [(math.sin(a) * 1.0, y + .2 + .1 * math.cos(a), c[2] - .1 + math.cos(a) * -.95) for a in np.linspace(-1.9, 1.9, 9)]; s.tubos('arco', [dict(p=P, w=.13, e=.8, fita=1, up=(0, 1, 0), n=24)], m1, {'pesc': .4, 'peito': .6})
            for g in (1, -1): p = np.array([g * .86, y - .02, c[2] + .62]); d = (g * .35, .25, 1); s.disco(m1, p, d, .42, 'peito', esp=.26); s.disco(m2, p + n1(np.array(d)) * .26, d, .3, 'peito', esp=.05); s.disco(m3, p - n1(np.array(d)) * .12, d, .36, 'peito', esp=.13)
        else:
            P = [s.w((math.sin(a) * .5, .42 + math.cos(a) * .665, -.05)) for a in np.linspace(-1.45, 1.45, 11)]; s.tubos('arco', [dict(p=P, w=.05 * s.hh, e=.5, fita=1, up=(0, 0, 1), n=30)], m1)
            for g in (1, -1): p = s.w((g * .445, .42, -.05)); d = (g, 0, 0.); s.disco(m3, p - np.array([g * .1, 0, 0]), d, .15 * s.hh, 'cabeca', esp=.2); s.disco(m1, p + np.array([g * .1, 0, 0]), d, .165 * s.hh, 'cabeca', esp=.24); s.disco(m2, p + np.array([g * .34, 0, 0]), d, .115 * s.hh, 'cabeca', esp=.05)
def c0z(z, c, k): return c + (z - c) * k
def alivia(o, r):  # menos triângulos na roupa e na pele, sem perder a forma
    P = o['P']; me = bpy.data.meshes.new('t'); me.from_pydata(P.tolist(), [], o['F']); ob = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(ob); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = r; m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg).to_mesh(); Q = np.array([v.co[:] for v in ev.vertices]); F = [list(p.vertices) for p in ev.polygons]; bpy.data.objects.remove(ob)
    t = KDTree(len(P))
    for i, p in enumerate(P): t.insert(p.tolist(), i)
    t.balance(); W = np.zeros((len(Q), o['W'].shape[1]))
    for i, q in enumerate(Q):
        l = t.find_n(q.tolist(), 3); a = np.array([1 / (x[2] + 1e-4) for x in l]); a /= a.sum(); W[i] = sum(k * o['W'][x[1]] for k, x in zip(a, l))
    o.update(P=Q, F=F, W=W)
TIPO = dict(pano=0, rosto=1, cabelo=2, metal=3, x=4, luz=5, pele=6)
def mat(cor, tipo='pano', cont=1., cor2=None): return dict(cor=cor, tipo=tipo, cont=cont, cor2=cor2)
