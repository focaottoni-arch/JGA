from modelo import *
def macro(sexo, idade, musc, peso, raca, prop=1, alt=None, k=1):
    d = {f'macrodetails/{raca}-{sexo}-{idade}': 1, f'macrodetails/universal-{sexo}-{idade}-{musc}-{peso}': k, f'macrodetails/proportions/{sexo}-{idade}-{musc}-{peso}-idealproportions': prop}
    if k < 1: d[f'macrodetails/universal-{sexo}-{idade}-averagemuscle-averageweight'] = 1 - k
    if alt: d[f'macrodetails/height/{sexo}-{idade}-{musc}-{peso}-{"max" if alt > 0 else "min"}height'] = abs(alt)
    return d
def olhos(k): return {**{f'eyes/{l}-eye-scale-incr': k for l in 'lr'}, **{f'eyes/{l}-eye-height{i}-incr': k * .55 for l in 'lr' for i in (1, 2, 3)}}
def expr(r='caucasian'):
    try: l = os.listdir(f'{MH}/targets/expression/units/{r}')
    except Exception: return {}
    u = lambda *a: {f'expression/units/{r}/{n}': k for n, k in a if n + '.target' in l}
    return dict(normal=u(('eyebrows-left-down', .5), ('eyebrows-right-down', .5)), brava=u(('eyebrows-left-down', 1), ('eyebrows-right-down', 1), ('mouth-compression', .5), ('eye-left-slit', .4), ('eye-right-slit', .4)), grito=u(('mouth-open', .9), ('eyebrows-left-down', 1), ('eyebrows-right-down', 1), ('mouth-retraction', .5)), dor=u(('eye-left-closure', 1), ('eye-right-closure', 1), ('mouth-open', .5), ('mouth-retraction', .8), ('eyebrows-left-down', 1), ('eyebrows-right-down', 1)), feliz=u(('mouth-corner-puller', 1), ('mouth-elevation', .4)), triste=u(('eyebrows-left-inner-up', 1), ('eyebrows-right-inner-up', 1), ('mouth-depression', .5)))
# ---- medidas ----
def med(s):
    s.ey = (s.olhoc['E'][0][1] if hasattr(s, 'olhoc') else s.V[14599:14670, 1].mean()); s.ex = s.V[14599:14670, 0].mean(); s.top = s.alt; h = s.dom('cabeca')[:13380] > .5; s.hz = (s.V[:13380][h][:, 2].min(), s.V[:13380][h][:, 2].max()); c = np.abs(s.V[:13380, 1] - s.ey - .5) < .15; s.hx = np.abs(s.V[:13380][h & c][:, 0]).max()
    a = s.raio((0, s.ey + .6, 9)); s.testa = a[2] if a is not None else 1.1; s.Y = s.V[:, 1]; s.cint = s.piv['sp2'][1]
def couro(s, mat, h=(-.75, -.35, .38, .62), inf=.07, x=0):
    z = s.V[:, 2]; z0, z1 = s.hz; f = s.testa; yl = np.interp(z, [z0, z0 * .1, f * .55, f], h) + s.ey; m = (s.dom('cabeca') > .5) & (s.V[:, 1] > yl + x); m[13380:] = False; s.roupa('couro', m, inf, mat, 3, solid=.05)
def sobr(s, mat, w=.04, alto=.27, bravo=.13, l=.36):
    L = []
    for sg in (1, -1):
        pts = []
        for k in (0, .35, .7, 1): x = sg * (s.ex - .17 + k * l * 1.5); y = s.ey + alto + (k - .25) * bravo * 1.5 - max(0, k - .7) * .25; r = s.raio((x, y, 9)); pts.append(r + np.array([0, 0, .03]) if r is not None else (x, y, s.testa))
        L.append(dict(p=pts, w=w, e=.6, n=10, r0=.75, g=1.5, up=(0, 0, 1)))
    s.mechas('sobr', L, mat)
def franja(s, mat, xs, y=.2, w=.24, curv=.25, vira=0, n=None):
    L = []; T = s.top; f = s.testa
    for i, x in enumerate(xs):
        yy = s.ey + y + (.16 if i % 2 else 0) + abs(x) * -.5; z = f * math.sqrt(max(.1, 1 - (x / (s.hx * 1.25)) ** 2)) + .16; L.append(dict(p=[(x * .3, T - .02, f * .25), (x * .8, T + .1, f * .72), (x * 1.08, s.ey + .82, z + .14), (x + vira, yy, z)], w=w, e=.32, up=(x, .2, 1), g=2.0))
    s.mechas('franja', L, mat)
def nuca(s, mat, n=11, comp=1.2, w=.3, vira=.25, y0=.1):
    L = []
    for i in range(n):
        a = math.pi * (i / (n - 1)) ; x = math.cos(a); z = -math.sin(a); X = s.hx * 1.05; Z = abs(s.hz[0]) * .95; c = comp * (.8 + .4 * random.random()); L.append(dict(p=[(x * X * .5, s.top - .1, z * Z * .4), (x * X * 1.15, s.top - .1, z * Z * 1.1), (x * X * 1.15, s.ey + .1, z * Z * 1.15), (x * (X + vira), s.ey - c + y0, z * (Z + vira))], w=w, e=.35, up=(x, .1, z), m=.12))
    s.mechas('nuca', L, mat)
def saia(s, mat, y0, y1, r0, r1, a0=0, a1=360, onda=.12, nome='saia', cp=1, ab=None):
    P = []; F = []; W = []; n = 48; m = 12; cz = s.piv['pelve'][2]
    for i in range(m + 1):
        t = i / m
        for j in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * j / n); r = r0 + (r1 - r0) * t ** .9 + onda * t * math.sin(a * 9 + 1); P.append((math.sin(a) * r * 1.12, y0 + (y1 - y0) * t + .1 * t * math.sin(a * 5), cz + math.cos(a) * r * .92)); w = np.zeros(len(CT)); k = min(.82, t * 1.25) * cp; e = 1 / (1 + math.exp(-math.sin(a) * 5)); w[CI['pelve']] = 1 - k; w[CI['coxaE']] = k * e; w[CI['coxaD']] = k * (1 - e); W.append(w)
            if i and j: b = (i - 1) * (n + 1) + j; F.append([b - 1, b, b + n + 1, b + n])
    return s.malha(nome, np.array(P), F, np.array(W), mat, solid=.07, movel=np.repeat(np.linspace(0, 1, m + 1) ** 2 * .3, n + 1))
def pontas(s, mat, orig, comp, w=.3, n=2, prende='pelve', m=.9, ab=.25, cai=1, sg=-1, z=None):
    x, y, zz = orig; s.mechas('pontas', [dict(p=[(x, y, zz), (x * 1.15 - .05 * i, y - comp * .2, zz + (.5 if z is None else z)), (x * 1.25 + .2 * i, y - comp * .7 * cai, zz + .15 * i - .1), (x * 1.2 + .45 * i, y - comp * (1 - .18 * i) * cai, zz - .2 + .5 * i)], w=w, e=.14, fita=1, ab=ab, up=(sg, 0, 0.2), m=m, n=16) for i in range(n)], mat, prende)
def cachecol(s, mat, comp=5.5):
    p = s.piv['pesc']; L = []; R1 = 1.02
    for k, (r, dy) in enumerate(((.98, .55), (1.12, .25), (1.0, .02))):
        a = np.linspace(0, 2 * math.pi, 32, endpoint=False); P = []; F = []; X = []
        for i, q in enumerate(a):
            c = np.array([math.sin(q) * r * .95, p[1] + dy + .12 * math.sin(q * 2 + k) + .12 * -math.cos(q), p[2] + .12 + math.cos(q) * r * .88])
            for j in range(8): g = j / 8 * 2 * math.pi; P.append(c + np.array([math.sin(q), 0, math.cos(q)]) * math.cos(g) * .24 + np.array([0, 1, 0]) * math.sin(g) * .3)
            for j in range(8): A = i * 8; B = (i + 1) % 32 * 8; F.append([A + j, A + (j + 1) % 8, B + (j + 1) % 8, B + j])
        W = np.zeros((len(P), len(CT))); W[:, CI['pesc']] = .4; W[:, CI['peito']] = .6; s.malha('cach', np.array(P), F, W, mat)
    x, y, z = p; s.mechas('capa', [dict(p=[(-.35 + .5 * i, y + .3, z - .85), (-.5 + .5 * i, y + .5, z - 1.8), (-.4 + .9 * i, y - 1.2, z - 2.2), (-.3 + 1.2 * i, y - comp * (.62 + .2 * i), z - 1.9)], w=.42, e=.12, fita=1, ab=.35, up=(0, .2, 1), m=3.4, n=22) for i in range(2)], mat, 'peito')
def faixa(s, mat, t0, t1, inf=.07, nome='faixa', alvo='ante', mao=True):
    for S in 'ED':
        t = s.tubo(s.V, 'ante' + S, 'mao' + S); m = ((s.dom('ante' + S, 'ante2' + S) > .4) & (t > t0) & (t < t1))
        if mao: m |= (s.dom('mao' + S) > .45) | ((s.dom('ante2' + S) + s.dom('mao' + S) > .5) & (t > t0))
        m[13380:] = False; g = lambda P, S=S: inf + .035 * np.sin(s.tubo(P, 'ante' + S, 'mao' + S) * 60); s.roupa(nome + S, m, g, mat, 0, solid=.03)
def botas(s, mat, alt=.45, inf=.14, sola=None):
    for S in 'ED':
        t = s.tubo(s.V, 'pe' + S, 'canela' + S); m = (s.lados('pe', 'dedos') > .5) | ((s.lados('canela') > .3) & (t < alt)); m &= (s.V[:, 0] > 0) == (S == 'E'); m[13380:] = False
        def fn(P, V, N): P = P.copy(); P[:, 1] = np.maximum(P[:, 1], -.02); return P
        s.roupa('bota' + S, m, inf, mat, 7, solid=.07, fn=fn)
        if sola:
            m2 = m & (s.V[:, 1] < .42); s.roupa('sola' + S, m2, inf + .09, sola, 6, solid=.05, fn=fn)
def calca(s, mat, ate=.12, larg=.45, topo=None, boca=None, base=.1):
    y1 = topo or s.cint; t = {S: s.tubo(s.V, 'pe' + S, 'canela' + S) for S in 'ED'}; tt = np.where(s.V[:, 0] > 0, t['E'], t['D']); m = (s.dom('pelve', 'sp1', 'sp2') + s.lados('coxa', 'canela') > .5) & (s.V[:, 1] < y1) & ((s.lados('coxa') + s.dom('pelve', 'sp1', 'sp2') > .5) | (tt > ate)) & (s.V[:, 1] > .6); m[13380:] = False; yq = s.piv['pelve'][1]; yb = s.piv['peE'][1]
    def inf(P):
        k = np.clip((yq - P[:, 1]) / (yq - yb), 0, 1); r = base + larg * np.sin(np.clip(k * 1.25, 0, 1) * math.pi / 2) * k ** .5
        if boca is not None: r = np.where(k > .8, r + (boca - r) * np.clip((k - .8) / .15, 0, 1), r)
        return r
    s.roupa('calca', m, inf, mat, 9)
def tronco(s, mat, y0=None, y1=None, inf=.1, manga=0, nome='tronco', suav=6, decote=None, solid=.07, cond=None):
    y0 = s.cint - .3 if y0 is None else y0; y1 = s.piv['pesc'][1] + .25 if y1 is None else y1; tb = np.maximum(s.tubo(s.V, 'bracoE', 'anteE') * (s.V[:, 0] > 0), s.tubo(s.V, 'bracoD', 'anteD') * (s.V[:, 0] < 0)); a = np.maximum(s.tubo(s.V, 'anteE', 'maoE') * (s.V[:, 0] > 0), s.tubo(s.V, 'anteD', 'maoD') * (s.V[:, 0] < 0)); cor = s.dom('sp1', 'sp2', 'peito', 'pesc', 'pelve') + s.lados('clav') > .5; br = s.lados('braco') >= .5; an = s.lados('ante', 'ante2') > .5; m = (cor & (s.V[:, 1] > y0) & (s.V[:, 1] < y1)) | (br & (tb < (manga if manga <= 1 else 9) + .12)) | (an & (a < manga - 1)); m[13380:] = False
    if decote: m &= ~((s.V[:, 2] > 0) & (s.V[:, 1] > y1 - decote + np.abs(s.V[:, 0]) * 1.5))
    if cond is not None: m &= cond
    s.roupa(nome, m, inf, mat, suav, solid=solid)
def cinto(s, mat, y=None, h=.45, inf=.26, nome='cinto'):
    y = y or s.cint - .25; m = (np.abs(s.V[:, 1] - y) < h) & (s.dom('pelve', 'sp1', 'sp2', 'peito') + s.lados('coxa') > .5); m[13380:] = False; s.roupa(nome, m, inf, mat, 8, solid=.09)
def anel(s, mat, S, t, L, r, inc=.0, seg='ante', nome='anel', esc=(1, 1)):
    a = s.piv[seg + S]; b = s.piv[{'ante': 'mao', 'braco': 'ante', 'canela': 'pe', 'coxa': 'canela'}[seg] + S]; d = n1(b - a); c = a + (b - a) * t; u = n1(np.cross(d, (0, 0, 1))); v = np.cross(d, u); P = []; F = []; q = [(-L, r * .92), (-L * .7, r * 1.06), (L * .7, r * 1.06), (L, r * .92), (L * .6, r * .8), (-L * .6, r * .8)]; n = 24
    for i in range(n):
        g = i / n * 2 * math.pi
        for x, R in q: P.append(c + d * x + (u * math.cos(g) * esc[0] + v * math.sin(g) * esc[1]) * R)
        for j in range(6): F.append([i * 6 + j, i * 6 + (j + 1) % 6, ((i + 1) % n) * 6 + (j + 1) % 6, ((i + 1) % n) * 6 + j])
    W = np.zeros((len(P), len(CT))); W[:, CI[{'ante': 'ante2' if t > .5 else 'ante'}.get(seg, seg) + S]] = 1; s.malha(nome, np.array(P), F, W, mat)
def bola(s, mat, c, r, prende, esc=(1, 1, 1), nome='bola'):
    P = []; F = []; n = 18
    for i in range(n // 2 + 1):
        for j in range(n): a = i / (n // 2) * math.pi; b = j / n * 2 * math.pi; P.append(np.array(c) + r * np.array([math.sin(a) * math.cos(b) * esc[0], math.cos(a) * esc[1], math.sin(a) * math.sin(b) * esc[2]]))
        if i:
            for j in range(n): A = (i - 1) * n; B = i * n; F.append([A + j, A + (j + 1) % n, B + (j + 1) % n, B + j])
    W = np.zeros((len(P), len(CT))); W[:, CI[prende]] = 1; s.malha(nome, np.array(P), F, W, mat)
# ---- lutadores ----
def v_rin(cab, ponta, top, det, calc, cach, faix, bot, elas):
    def f(s):
        med(s); C = nos('cab', cab, .34, tipo='cabelo', cor2=ponta); T = nos('top', top, .7); K = nos('calca', calc, .8, bump=.45); D = nos('det', det, .55); X = nos('cach', cach, .85, bump=.4); B = nos('bota', bot, .42); Z = nos('faixa', faix, .85, esc=2)
        calca(s, K, .22, .42, boca=.2); tronco(s, T, manga=.0, decote=.55); botas(s, B, .5, .12, nos('sola', '#1a1418', .8)); cinto(s, D, s.cint - .3, h=.42, inf=.36); pontas(s, D, (-.55, s.cint - .3, .95), 3.4, .2, 2); faixa(s, Z, .08, 2)
        for S in 'ED': anel(s, D, S, .06, .12, .56 * s.esc, nome='an')
        saia(s, T, s.cint - .35, s.cint - 3.1, 1.2, 1.75, 105, 255, cp=.9); cachecol(s, X)
        couro(s, C); y = s.ey; sobr(s, nos('sb', escurece(cab, .7), .6, tipo='x'), .042)
        franja(s, C, [-.78, -.55, -.34, -.12, .1, .3, .5, .74], .22, .23, vira=-.1); nuca(s, C, 11, .95, .3)
        s.mechas('lado', [dict(p=[(sg * s.hx * .5, s.top, .5), (sg * s.hx * 1.25, s.top - .1, .8), (sg * (s.hx + .12), y, .75), (sg * (s.hx + .02 - k * .1), y - 1.15 + k * .4, .72 + k * .2)], w=.2, e=.4, up=(sg, 0, .4), m=.15) for sg in (1, -1) for k in (0, 1)], C)
        t = np.array([-.62, s.top - .22, -.42]); L = []
        for i in range(24): a = random.random(); b = random.random() * 2 - 1; q = random.random(); L.append(dict(p=[t + (b * .08, a * .1, 0), t + (-.25 + b * .3, .95 + a * .3, -.75), t + (-.35 + b * .7, .35 - a * .9, -2.0 - q * .5), t + (-.2 + b * .9, -1.5 - a * 1.7, -1.9 - q * .9)], w=.26, e=.38, up=(b - .4, .4, .2), m=2.2, r0=.45, n=14))
        s.mechas('rabo', L, C); bola(s, nos('elas', elas, .3, tipo='x'), t, .27, 'cabeca', (1, .8, 1))
        s.mechas('topo', [dict(p=[(0, s.top - .1, .1), (.1, s.top + .5, .1), (.15 + k * .3, s.top + .7, .5 - k), (.1 + k * .5, s.top + .42, .9 - k * 1.9)], w=.07, e=.5) for k in (0, .5)], C)
    return f
def v_touro(s):
    med(s); G = nos('mask', '#1c7a48', .45, bump=.12); O = nos('ouro', '#f0b030', .3, tipo='x', metal=.75); K = nos('malha', '#17603a', .5, bump=.12, cor2='#249058'); B = nos('bota', '#c02c28', .4); Z = nos('fx', '#f0ece0', .8); P = nos('pr', '#101014', .6, tipo='x')
    calca(s, K, .3, .05, base=.05, topo=s.cint - .35); botas(s, B, .82, .12, P); cinto(s, B, s.cint - .45, .42, .22); m = np.zeros(1); faixa(s, Z, .55, 2)
    for S in 'ED': anel(s, B, S, .42, .22, .86 * s.esc, nome='mun'); anel(s, O, S, .85, .1, .86 * s.esc, seg='canela', nome='pb')
    z = s.raio((0, s.cint - .45, 9))[2]; bola(s, O, (0, s.cint - .45, z + .2), .72, 'pelve', (1, .72, .3), 'fivela'); bola(s, B, (0, s.cint - .45, z + .4), .3, 'pelve', (1, .8, .35))
    m = (s.dom('cabeca', 'pesc') > .5) & (s.V[:, 1] > s.piv['pesc'][1] + .55); V = s.V
    for sg in (1, -1): m &= ~((((V[:, 0] - sg * s.ex) / .37) ** 2 + ((V[:, 1] - s.ey) / .25) ** 2 < 1) & (V[:, 2] > .3))
    m &= ~(((V[:, 0] / .42) ** 2 + ((V[:, 1] - s.ey + .98) / .33) ** 2 < 1) & (V[:, 2] > .6)); m[13380:] = False; s.roupa('mascara', m, .06, G, 1, solid=.05)
    m2 = m & (np.abs(V[:, 0]) < .2) & (V[:, 1] > s.ey + .15); s.roupa('risca', m2, .12, O, 1, solid=.04)
    for sg in (1, -1): s.mechas('chifre', [dict(p=[(sg * .6, s.ey + .75, .25), (sg * 1.5, s.ey + .8, .3), (sg * 1.75, s.ey + 1.5, .55), (sg * 1.35, s.ey + 2.15, .95)], w=.27, e=.95, r0=1, g=1.4, af=.8)], nos('ch', '#f4e4c0', .3, tipo='x')); s.mechas('chama', [dict(p=[r + np.array([0, 0, .1]) for r in (s.raio((sg * (s.ex + .1), s.ey + .33, 9)), s.raio((sg * (s.ex + .32), s.ey + .5, 9)), s.raio((sg * (s.ex + .36), s.ey + .75, 9))) if r is not None], w=.12, e=.3)], O)
    s.mechas('fitas', [dict(p=[(.1 * k, s.ey, s.hz[0] - .05), (.2 * k, s.ey + .1, s.hz[0] - .7), (.4 * k, s.ey - .8, s.hz[0] - .9), (.6 * k, s.ey - 1.5, s.hz[0] - .8)], w=.13, e=.2, fita=1, m=1.3) for k in (-1, 0, 1)], O)
def v_dandara(s):
    med(s); C = nos('cab', '#2c1620', .45, tipo='cabelo', cor2='#a8501c'); K = nos('abada', '#f0ead8', .85, bump=.5); T = nos('top', '#18905c', .7); O = nos('ouro', '#f4b428', .28, tipo='x', metal=.8); Cd = nos('corda', '#f0a818', .8, esc=3); V = nos('verde', '#127848', .8)
    calca(s, K, .1, .5, topo=s.cint - .5, boca=.22); tronco(s, T, s.piv['peito'][1] + .1, manga=0, decote=.5, inf=.1); cinto(s, Cd, s.cint - .72, .2, .3); pontas(s, Cd, (-.75, s.cint - .7, .75), 3.6, .1, 2, m=1.1, ab=.1); pontas(s, V, (-.95, s.cint - .7, .55), 3.0, .1, 1, m=1.1, ab=.1)
    for S in 'ED': anel(s, O, S, .8, .1, .43 * s.esc); anel(s, O, S, .66, .06, .46 * s.esc); anel(s, O, S, .45, .1, .62 * s.esc, seg='braco'); anel(s, V, S, .93, .1, .5 * s.esc, seg='canela'); bola(s, O, ((1 if S == 'E' else -1) * (s.hx + .16), s.ey - .55, .1), .11, 'cabeca')
    couro(s, C, (-.7, -.3, .42, .66), .06); sobr(s, nos('sb', '#1a0c10', .6, tipo='x'), .042); L = []; t = np.array([0, s.top - .05, -.75])
    for i in range(34): a = random.random(); b = random.random() * 2 - 1; q = random.random(); L.append(dict(p=[t + (b * .3, a * .2, 0), t + (b * .7, .75, -.8), t + (b * 1.2, -.6 - a * .5, -1.5 - q * .4), t + (b * 1.3, -2.6 - a * 1.9, -1.3 - q * .7)], w=.105, e=.9, m=2.4, r0=.9, g=6, n=16))
    s.mechas('trancas', L, C); s.mechas('coroa', [dict(p=[(x * .9, s.ey + .62 - abs(x) * .2, s.testa * (1 - x * x * .8) + .02), (x * .95, s.top + .12, .5), (x * .5, s.top + .12, -.4), (x * .2, s.top, -.8)], w=.13, e=.7, r0=1, g=9) for x in np.linspace(-.8, .8, 9)], C)
    a = np.linspace(-1, 1, 3); s.mechas('faixat', [dict(p=[(-s.hx - .15, s.ey + .55, -.2), (-s.hx * .8, s.ey + .8, s.testa * 1.24), (s.hx * .8, s.ey + .8, s.testa * 1.24), (s.hx + .15, s.ey + .55, -.2)], w=.13, e=.3, fita=1, up=(0, 1, 0), n=20)], Cd); bola(s, O, t, .36, 'cabeca', (1, .6, 1))
def v_cha(s):
    med(s); J = nos('jade', '#1f7f78', .7, bump=.45, cor2='#49b0a0'); O = nos('ouro', '#e0a838', .4, tipo='x', metal=.6); W = nos('barba', '#e8e8ee', .5, tipo='cabelo', cor2='#ffffff'); K = nos('calca', '#2a3040', .85); B = nos('sap', '#2c2024', .7); F = nos('br', '#f0e8d4', .85); M = nos('marrom', '#7c3c20', .4)
    calca(s, K, .12, .35, boca=.12); botas(s, B, .12, .1, F); tronco(s, F, manga=0, inf=.07, nome='dentro', decote=.2); tronco(s, J, manga=1.72, inf=.2, suav=9, decote=1.6); saia(s, J, s.cint - .1, s.cint - 4.6, 1.3, 2.15, 28, 332, onda=.16); cinto(s, M, s.cint - .2, .4, .34); pontas(s, M, (-.4, s.cint - .2, 1.05), 2.6, .2, 2)
    for S in 'ED': anel(s, O, S, .72, .13, .78 * s.esc); anel(s, J, S, .52, .55, .76 * s.esc, nome='punho')
    bola(s, nos('chal', '#c8602c', .2, tipo='x', metal=.5), (-1.45, s.cint - 1.1, .2), .55, 'pelve', (.8, .9, .9)); bola(s, O, (-1.45, s.cint - .55, .2), .16, 'pelve'); s.mechas('bico', [dict(p=[(-1.5, s.cint - 1.2, .6), (-1.55, s.cint - 1.2, 1.1), (-1.6, s.cint - .8, 1.15)], w=.12, e=.9, r0=1, g=5)], O, 'pelve')
    b = s.raio((0, s.ey - 1.35, 9)); z = b[2] if b is not None else 1; y = s.ey; L = []
    for x in np.linspace(-.55, .55, 11):
        for k in (0, 1): r = s.raio((x * 1.1, y - 1.05 - k * .22 + abs(x) * .5, 9)); r = r if r is not None else np.array([x, y - 1.2, z * .7]); L.append(dict(p=[r - (0, 0, .05), r + (x * .1, -.3, .25), (x * .7, y - 2.3, z + .35), (x * .25, y - 3.3 + abs(x) * 1.2, z + .4)], w=.17, e=.5, up=(0, 0, 1), m=.7))
    for sg in (1, -1):
        r = s.raio((sg * .12, y - .72, 9)); L.append(dict(p=[r, r + (sg * .35, -.05, .16), r + (sg * .75, -.55, .05), r + (sg * .7, -1.6, .0)], w=.12, e=.6, m=.6)); r = s.raio((sg * .25, y + .3, 9)); L.append(dict(p=[r, r + (sg * .3, .22, .1), r + (sg * .62, .1, -.1), r + (sg * .85, -.75, -.1)], w=.1, e=.6, m=.5))
    s.mechas('barba', L, W); couro(s, W, (-.7, -.3, .55, .95), .05); bola(s, W, (0, s.top + .22, -.25), .42, 'cabeca', (1, .9, 1)); bola(s, M, (0, s.top + .0, -.22), .3, 'cabeca', (1, .4, 1)); s.mechas('gr', [dict(p=[(-.8, s.top + .25, -.25), (.8, s.top + .3, -.25)], w=.05, e=1, fita=1)], O); nuca(s, W, 9, 1.5, .26, .1)
def v_faisca(s):
    med(s); Y = nos('colete', '#f0c818', .6, cor2='#fff060'); K = nos('macac', '#28344c', .8, bump=.45); N = nos('neon', '#40e8ff', .4, tipo='x', brilho=3.2); C = nos('moic', '#18c8e8', .4, tipo='cabelo', cor2='#e0ffff'); G = nos('luva', '#30343c', .5); R = nos('refl', '#e8f0f8', .25, tipo='x', metal=.4); P = nos('pr', '#15161c', .5, tipo='x'); O = nos('lar', '#f07020', .6); W = nos('cam', '#d8dce8', .8)
    calca(s, K, .2, .26, boca=.16); botas(s, nos('bota', '#8c5428', .6), .42, .16, P); tronco(s, W, manga=.35, inf=.08, nome='camisa', decote=.15); fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .42)); tronco(s, Y, manga=.02, inf=.2, nome='colete', cond=fr, suav=5); cinto(s, P, s.cint - .3, .24, .3)
    for y in (s.cint + .45, s.piv['peito'][1] + .75): m = (np.abs(s.V[:, 1] - y) < .16) & (s.dom('sp1', 'sp2', 'peito') + s.lados('clav') > .5) & fr; m[13380:] = False; s.roupa('ref', m, .3, R, 2, solid=.03)
    faixa(s, G, .3, 2, .12, 'luva')
    for S in 'ED':
        for t in (.36, .54, .72): anel(s, N, S, t, .05, (.66 - t * .16) * s.esc)
        anel(s, O, S, .28, .12, .68 * s.esc); anel(s, P, S, .02, .5, .62 * s.esc, seg='canela', nome='joelh'); s.roupa('jn' + S, np.zeros(len(s.V), bool), .1, N)
    couro(s, nos('rasp', '#1c4454', .7, tipo='x'), (-.7, -.3, .4, .66), .03); sobr(s, nos('sb', '#14404c', .6, tipo='x'), .05); L = []
    for i in range(30): t = i / 29; z = .95 - t * 2.0; y = s.top - .05 - max(0, abs(t - .4) - .25) ** 2 * 2.6; b = random.random() * 2 - 1; L.append(dict(p=[(b * .12, y - .15, z), (b * .2, y + .6, z + .15), (b * .25, y + 1.0 + .25 * math.sin(t * 3), z - .05), (b * .3, y + 1.35 + .35 * math.sin(t * 3.1), z - .5)], w=.22, e=.55, m=.35))
    s.mechas('moic', L, C); a = [(-s.hx - .12, s.ey + .62, 0), (-s.hx * .8, s.ey + .95, s.testa * 1.5), (s.hx * .8, s.ey + .95, s.testa * 1.5), (s.hx + .12, s.ey + .62, 0)]; s.mechas('tira', [dict(p=a, w=.12, e=.3, fita=1, up=(0, 1, 0), n=20)], P)
    for sg in (1, -1): r = s.raio((sg * .36, s.ey + .72, 9)); bola(s, P, r + (0, 0, .1), .34, 'cabeca', (1, .85, .5)); bola(s, N, r + (0, 0, .2), .25, 'cabeca', (1, .85, .45))
FEM = {'head/head-scale-vert-decr': .1, 'chin/chin-width-decr': .5, 'chin/chin-triangle': .4, 'nose/nose-scale-horiz-decr': .5, 'nose/nose-scale-depth-decr': .4, 'nose/nose-scale-vert-decr': .4}
ok = lambda d: {k: v for k, v in d.items() if os.path.exists(f'{MH}/targets/{k}.target')}
ELENCO = {
 'rin': dict(alvos=ok({**macro('female', 'young', 'averagemuscle', 'averageweight', 'asian', alt=.25), **olhos(.8), **FEM}), pele='#e8a880', olho='#ffa418', expr=expr(), veste=v_rin('#2a1c3c', '#ff7a28', '#e85020', '#ffc040', '#26222e', '#ff8a1c', '#f0e6d2', '#5c2c20', '#ffd040')),
 'touro': dict(alvos=ok({**macro('male', 'young', 'maxmuscle', 'maxweight', 'caucasian', alt=.55, k=.8), 'chin/chin-width-incr': .8}), pele='#c88458', olho='#704018', expr=expr(), veste=v_touro),
 'dandara': dict(alvos=ok({**macro('female', 'young', 'maxmuscle', 'averageweight', 'african', alt=.4, k=.6), **olhos(.7), 'chin/chin-width-decr': .4}), pele='#7c4428', olho='#a05818', expr=expr(), veste=v_dandara),
 'cha': dict(alvos=ok({**macro('male', 'old', 'averagemuscle', 'minweight', 'asian', alt=-.15), **olhos(.3)}), pele='#dca880', olho='#386050', expr=expr(), veste=v_cha),
 'faisca': dict(alvos=ok({**macro('male', 'young', 'averagemuscle', 'minweight', 'caucasian', alt=.3), **olhos(.6), 'chin/chin-triangle': .3}), pele='#e0a47c', olho='#30b8d8', expr=expr(), veste=v_faisca),
}
ELENCO['ninguem'] = {**ELENCO['rin'], 'pele': '#b4acb8', 'olho': '#a8b0c8', 'veste': v_rin('#b8b4c4', '#5c5870', '#403c4c', '#787488', '#1c1a24', '#54506a', '#8c8898', '#242028', '#605c70')}
