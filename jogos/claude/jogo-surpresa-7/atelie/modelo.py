"""Ateliê: corpo humano (MakeHuman, CC0) vestido, penteado e posto em pose por código; o Blender só renderiza."""
import os, json, math, random, numpy as np, bpy, addon_utils
from mathutils import Matrix, Vector, Quaternion
from mathutils.bvhtree import BVHTree
MH = os.environ['MH']; addon_utils.enable('cycles')
def carrega_base():
    V = []; F = {}; cur = None
    for l in open(MH + '/3dobjs/base.obj'):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l[0] == 'g': cur = l.split()[1]; F.setdefault(cur, [])
        elif l[0] == 'f': F[cur].append([int(x.split('/')[0]) - 1 for x in l.split()[1:]])
    return np.array(V), F
BV, BF = carrega_base(); _tg = {}
def alvo(n):
    if n not in _tg:
        I = []; D = []
        for l in open(f'{MH}/targets/{n}.target'):
            if l[0] != '#' and l.strip(): q = l.split(); I.append(int(q[0])); D.append([float(x) for x in q[1:4]])
        _tg[n] = (np.array(I, int), np.array(D, float).reshape(-1, 3))
    return _tg[n]
SK = json.load(open(MH + '/rigs/default.mhskel')); SW = json.load(open(MH + '/rigs/default_weights.mhw'))['weights']
CT = ['pelve', 'sp1', 'sp2', 'peito', 'pesc', 'cabeca']
for s in 'ED': CT += [x + s for x in ('clav', 'braco', 'ante', 'ante2', 'mao', 'coxa', 'canela', 'pe', 'dedos')] + [f'd{a}{b}{s}' for a in range(1, 6) for b in range(1, 4)]
CI = {c: i for i, c in enumerate(CT)}
def ctrl(b):
    s = 'E' if b.endswith('.L') else 'D'; q = b.split('.')[0]
    if q in ('root', 'pelvis'): return 'pelve'
    if q in ('spine05', 'spine04'): return 'sp1'
    if q == 'spine03': return 'sp2'
    if q in ('spine02', 'spine01', 'breast'): return 'peito'
    if q.startswith('neck'): return 'pesc'
    if q in ('clavicle', 'shoulder01'): return 'clav' + s
    if q.startswith('upperarm'): return 'braco' + s
    if q == 'lowerarm01': return 'ante' + s
    if q == 'lowerarm02': return 'ante2' + s
    if q == 'wrist' or q.startswith('metacarpal'): return 'mao' + s
    if q.startswith('finger'): return f'd{q[6]}{q[8]}{s}'
    if q.startswith('upperleg'): return 'coxa' + s
    if q.startswith('lowerleg'): return 'canela' + s
    if q == 'foot': return 'pe' + s
    if q.startswith('toe'): return 'dedos' + s
    return 'cabeca'
n1 = lambda v: v / (np.linalg.norm(v) + 1e-9)
def base3(a, b):  # base ortonormal: a = direção, b = eixo da dobradiça
    a = n1(a); b = n1(b - a * np.dot(a, b)); return np.stack([a, b, np.cross(a, b)], 1)
def rot(eixo, g): return np.array(Matrix.Rotation(math.radians(g), 3, Vector(eixo)))
def meio(A, B, t): return np.array(Matrix(A.tolist()).to_quaternion().slerp(Matrix(B.tolist()).to_quaternion(), t).to_matrix())
def normais(V, F):
    N = np.zeros_like(V)
    for k in (3, 4):
        f = np.array([q for q in F if len(q) == k])
        if len(f):
            n = np.cross(V[f[:, 2]] - V[f[:, 0]], V[f[:, -1]] - V[f[:, 1]])
            for i in range(k): np.add.at(N, f[:, i], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)
def nos(nome, base, rug=.5, esc=1, bump=.3, tipo='pano', cor2=None, metal=0, brilho=0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; T = m.node_tree; N = T.nodes; L = T.links; b = N['Principled BSDF']; rgb = lambda h: tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)) + (1,)
    b.inputs['Base Color'].default_value = rgb(base); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'rest'
    def ruido(e, d=6, dist=0, est=None):
        t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = e; t.inputs['Detail'].default_value = d; t.inputs['Distortion'].default_value = dist; v = at.outputs['Vector']
        if est: mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = est; L.new(v, mp.inputs['Vector']); v = mp.outputs['Vector']
        L.new(v, t.inputs['Vector']); return t.outputs['Fac']
    def rampa(f, cs):
        r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        while len(e) < len(cs): e.new(.5)
        for q, (p, c) in zip(e, cs): q.position = p; q.color = rgb(c)
        L.new(f, r.inputs['Fac']); return r.outputs['Color']
    if tipo == 'pano':
        a = ruido(1.1 * esc, 5, 1.6); L.new(rampa(a, [(.25, escurece(base, .78)), (.5, base), (.8, cor2 or clareia(base, .1))]), b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .35; L.new(ruido(1.5 * esc, 4, 2.2, (1, .55, 1)), bp.inputs['Height']); b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .18; b2.inputs['Distance'].default_value = .03; L.new(ruido(38, 2), b2.inputs['Height']); L.new(bp.outputs[0], b2.inputs['Normal']); L.new(b2.outputs[0], b.inputs['Normal']); b.inputs['Sheen Weight'].default_value = .25
    elif tipo == 'pele':
        c0 = rampa(ruido(2.2, 6), [(.3, escurece(base, .86)), (.52, base), (.8, clareia(base, .1))]); u = N.new('ShaderNodeAttribute'); u.attribute_name = 'fio'; sx = N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs['Vector'], sx.inputs[0])
        for k, cor in ((0, '#a8303c'), (1, '#e0584c')): mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(sx.outputs[k], mx.inputs[0]); L.new(c0, mx.inputs[6]); mx.inputs[7].default_value = rgb(cor); c0 = mx.outputs[2]
        L.new(c0, b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value = .18; b.inputs['Subsurface Radius'].default_value = (.5, .2, .12); b.inputs['Subsurface Scale'].default_value = .25; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; bp.inputs['Distance'].default_value = .02; L.new(ruido(60, 3), bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    elif tipo == 'cabelo':
        u = N.new('ShaderNodeAttribute'); u.attribute_name = 'fio'; t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1; t.inputs['Detail'].default_value = 3; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (26, .5, 9); L.new(u.outputs['Vector'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], t.inputs['Vector']); sx = N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs['Vector'], sx.inputs[0]); c1 = rampa(t.outputs['Fac'], [(.3, escurece(base, .45)), (.5, base), (.72, clareia(base, .35))]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .62; mr.inputs['From Max'].default_value = 1; L.new(sx.outputs[1], mr.inputs['Value']); L.new(mr.outputs[0], mx.inputs[0]); L.new(c1, mx.inputs[6]); mx.inputs[7].default_value = rgb(cor2 or clareia(base, .2)); L.new(mx.outputs[2], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .06; L.new(t.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    elif tipo == 'olho':
        u = N.new('ShaderNodeAttribute'); u.attribute_name = 'fio'; sx = N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs['Vector'], sx.inputs[0]); c = rampa(sx.outputs[0], [(0, '#080408'), (.17, '#080408'), (.2, escurece(base, .5)), (.32, base), (.43, clareia(base, .4)), (.5, '#20080c'), (.54, '#f4eef0'), (1, '#e0d0d4')]); L.new(c, b.inputs['Base Color']); L.new(c, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .35; b.inputs['Coat Weight'].default_value = 1
    if brilho: b.inputs['Emission Color'].default_value = rgb(base); b.inputs['Emission Strength'].default_value = brilho
    return m
def _m(h, f): return '#' + ''.join('%02x' % max(0, min(255, int(f(int(h[i:i + 2], 16))))) for i in (1, 3, 5))
def escurece(h, k): return _m(h, lambda v: v * k)
def clareia(h, k): return _m(h, lambda v: v + (255 - v) * k)
class Lutador:
    def __init__(s, d, sub=0):
        s.d = d; s.sub = sub; bpy.ops.wm.read_factory_settings(use_empty=True); s.obs = []; V = BV.copy()
        for n, k in d['alvos'].items(): i, D = alvo(n); V[i] += D * k
        chao = V[BF['joint-ground']].mean() if 0 else V[:13380, 1].min(); V[:, 1] -= chao; s.V = V; s.N = normais(V, BF['body'])
        s.expr = {}
        for e, l in d.get('expr', {}).items():
            q = np.zeros_like(V)
            for n, k in l.items(): i, D = alvo(n); q[i] += D * k
            s.expr[e] = q
        J = {k: V[v].mean(0) for k, v in SK['joints'].items()}; H = lambda b, p='head': J[SK['bones'][b][p]]
        W = np.zeros((len(V), len(CT)))
        for b, l in SW.items():
            if b in SK['bones'] or 1:
                a = np.array(l); W[a[:, 0].astype(int), CI[ctrl(b)]] += a[:, 1]
        W[W.sum(1) == 0, CI['cabeca']] = 1; W /= W.sum(1, keepdims=True); s.W = W
        s.piv = {'pelve': (H('upperleg01.L') + H('upperleg01.R')) / 2, 'sp1': H('spine05'), 'sp2': H('spine03'), 'peito': H('spine02'), 'pesc': H('neck01'), 'cabeca': H('head')}
        for S, x in (('E', '.L'), ('D', '.R')):
            for c, b in (('clav', 'clavicle'), ('braco', 'upperarm01'), ('ante', 'lowerarm01'), ('ante2', 'lowerarm01'), ('mao', 'wrist'), ('coxa', 'upperleg01'), ('canela', 'lowerleg01'), ('pe', 'foot')): s.piv[c + S] = H(b + x)
            s.piv['dedos' + S] = H('toe1-1' + x)
            for a in range(1, 6):
                for b in range(1, 4): s.piv[f'd{a}{b}{S}'] = H(f'finger{a}-{b}{x}')
        p = s.piv; s.esc = p['cabeca'][1] / 15; s.alt = V[:13380, 1].max(); s.L = {S: (np.linalg.norm(p['ante' + S] - p['braco' + S]), np.linalg.norm(p['mao' + S] - p['ante' + S]), np.linalg.norm(p['canela' + S] - p['coxa' + S]), np.linalg.norm(p['pe' + S] - p['canela' + S])) for S in 'ED'}
        s.tubo = lambda P, a, b: ((P - p[a]) @ (p[b] - p[a])) / np.dot(p[b] - p[a], p[b] - p[a])
        s.monta()
    def dom(s, *cs): return sum(s.W[:, CI[c]] for c in cs)
    def lados(s, *cs): return s.dom(*[c + S for c in cs for S in 'ED'])
    def malha(s, nome, P, F, W, mat, fio=None, solid=0, movel=None, sub=None, extra=None):
        me = bpy.data.meshes.new(nome); me.from_pydata(P.tolist(), [], F); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True] * len(F))
        a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', P.astype(np.float32).ravel())
        if fio is not None: a = me.attributes.new('fio', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', fio.astype(np.float32).ravel())
        o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
        if solid: m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = solid; m.offset = 1
        q = s.sub if sub is None else sub
        if q: m = o.modifiers.new('u', 'SUBSURF'); m.levels = m.render_levels = q
        s.obs.append(dict(o=o, P=P, W=W, mov=movel, ex=extra)); return o
    def roupa(s, nome, mask, inf, mat, suav=4, solid=.06, fn=None, sub=None):
        F = [f for f in BF['body'] if mask[f].all()]
        if not F: return
        ids = np.unique(np.concatenate([np.array(f) for f in F])); mp = -np.ones(len(s.V), int); mp[ids] = range(len(ids)); G = [[int(mp[i]) for i in f] for f in F]; P = s.V[ids].copy(); W = s.W[ids].copy(); viz = [set() for _ in ids]
        cont = {}
        for f in G:
            for a, b in zip(f, f[1:] + f[:1]): viz[a].add(b); viz[b].add(a); k = (min(a, b), max(a, b)); cont[k] = cont.get(k, 0) + 1
        bd = np.zeros(len(ids), bool)
        for (a, b), c in cont.items():
            if c == 1: bd[a] = bd[b] = True
        P += s.N[ids] * (inf(s.V[ids]) if callable(inf) else np.full(len(ids), inf))[:, None]
        k = max(len(v) for v in viz); Z = np.array([list(v) + [i] * (k - len(v)) for i, v in enumerate(viz)]); bz = [[j for j in viz[i] if bd[j]] for i in range(len(ids))]
        for _ in range(suav):
            Q = P[Z].mean(1); P = np.where(bd[:, None], P, P * .4 + Q * .6)
            for i in np.where(bd)[0]:
                if len(bz[i]) >= 2: P[i] = P[i] * .5 + P[bz[i]].mean(0) * .5
        if fn: P = fn(P, s.V[ids], s.N[ids])
        esc = np.zeros(len(s.V), bool); esc[ids[~bd]] = True; s.cob |= esc; return s.malha(nome, P, G, W, mat, solid=solid, sub=sub)
    def raio(s, o, d=(0, 0, -1)):
        if not hasattr(s, 'bvh'): s.bvh = BVHTree.FromPolygons(s.V[:13380].tolist(), BF['body'])
        q = s.bvh.ray_cast(Vector(o), Vector(d)); return np.array(q[0]) if q[0] else None
    # mecha de cabelo (ou fita): tubo achatado ao longo de uma curva
    def mechas(s, nome, L, mat, prende='cabeca', solid=0):
        P = []; F = []; X = []; M = []
        for c in L:
            pts = np.array(c['p'], float); w = c['w']; e = c.get('e', .35); n = c.get('n', 12); k = 8; b0 = len(P); up = np.array(c.get('up', (0, 0, 1)), float); sd = c.get('sd', random.random() * 9); mo = c.get('m', 0); af = c.get('af', .65)
            def cv(t):
                q = pts
                while len(q) > 1: q = q[:-1] * (1 - t) + q[1:] * t
                return q[0]
            for i in range(n + 1):
                t = i / n; a = cv(t); d = n1(cv(min(1, t + .02)) - cv(max(0, t - .02))); l = n1(np.cross(d, up)); u = np.cross(l, d); r = w * (c.get('r0', .6) + (1 - c.get('r0', .6)) * math.sin(min(1, t * 2) * math.pi / 2)) * max(0, 1 - t ** c.get('g', 2.4)) ** af
                if c.get('fita'): r = w * (1 + t * c.get('ab', 0))
                for j in range(k): g = j / k * 2 * math.pi; P.append(a + l * math.cos(g) * r + u * math.sin(g) * r * e); X.append((j / k if j <= k / 2 else 1 - j / k, t, sd)); M.append(mo * t ** 1.6)
                if i:
                    for j in range(k): A = b0 + (i - 1) * k; B = b0 + i * k; F.append([A + j, A + (j + 1) % k, B + (j + 1) % k, B + j])
            F.append([b0 + j for j in range(k)][::-1]); F.append([b0 + n * k + j for j in range(k)])
        P = np.array(P); W = np.zeros((len(P), len(CT)))
        for c, v in (prende if isinstance(prende, dict) else {prende: 1}).items(): W[:, CI[c]] = v
        return s.malha(nome, P, F, W, mat, fio=np.array(X), movel=np.array(M))
    def monta(s):
        s.cob = np.zeros(len(s.V), bool); random.seed(5); s.d['veste'](s)
        F = [f for f in BF['body'] if not s.cob[f].all()]; ids = np.arange(13380); V = s.V[ids]; q = s.raio((0, s.ey - .98, 9)); zb = q[2] if q is not None else 1; bx = [s.yb if hasattr(s, 'yb') else s.V[14992:15128, 1].mean()][0]; fr = V[:, 2] > zb - .55; lab = np.exp(-(((V[:, 0]) / .3) ** 2 + ((V[:, 1] - bx) / .13) ** 2) ** 2) * fr * s.d.get('labio', .55); ru = sum(np.exp(-(((V[:, 0] - g * s.ex * 1.25) / .22) ** 2 + ((V[:, 1] - s.ey + .48) / .16) ** 2)) for g in (1, -1)) * fr * s.d.get('rubor', .16)
        s.pele = s.malha('pele', V, F, s.W[ids], nos('pele', s.d['pele'], .48, tipo='pele'), extra='body', fio=np.stack([lab, ru, 0 * ru], 1))
        for S, g in (('E', 'helper-l-eye'), ('D', 'helper-r-eye')):
            i = np.unique(np.concatenate(BF[g])); P = s.V[i]; c = (P.max(0) + P.min(0)) / 2; r = (P.max(0) - P.min(0)).max() / 2 * 1.0; s.olhoc = getattr(s, 'olhoc', {}); s.olhoc[S] = (c, r); U = 28; Q = []; X = []; G = []
            for a in range(U + 1):
                for b in range(U):
                    t = a / U * math.pi; f = b / U * 2 * math.pi; Q.append(c + r * np.array([math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)])); X.append((t / 1.05, 0, 0))
                    if a: A = (a - 1) * U; B = a * U; G.append([A + b, B + b, B + (b + 1) % U, A + (b + 1) % U])
            W = np.zeros((len(Q), len(CT))); W[:, CI['cabeca']] = 1; s.malha('olho' + S, np.array(Q), G, W, nos('olho', s.d['olho'], .15, tipo='olho'), fio=np.array(X), sub=0)
        F = sum([BF[f'helper-{l}-eyelashes-{k}'] for l in 'lr' for k in (1, 2)], []); i = np.unique(np.concatenate([np.array(f) for f in F])); mp = {a: b for b, a in enumerate(i)}; s.malha('cilios', s.V[i], [[mp[a] for a in f] for f in F], s.W[i], nos('cil', '#140a10', .6, tipo='x'), solid=.003, extra=i, sub=0)
        F = BF['helper-upper-teeth'] + BF['helper-lower-teeth']; i = np.unique(np.concatenate([np.array(f) for f in F])); mp = {a: b for b, a in enumerate(i)}; W = np.zeros((len(i), len(CT))); W[:, CI['cabeca']] = 1; s.malha('dentes', s.V[i], [[mp[a] for a in f] for f in F], W, nos('dente', '#f4ece0', .3, tipo='x'), extra=i, sub=0)
    # ---------- pose ----------
    def pose(s, q):
        E = s.esc; p = s.piv; R = {}; O = {}; mu = lambda t: np.array([-t[2], t[1], t[0]], float) * E  # (frente, altura, lado da câmera)
        def giro(y, l, r): return rot((1, 0, 0), l) @ rot((0, 0, 1), r) @ rot((0, 1, 0), -y)
        Rp = giro(*q['pelve'][3:]); Rc = giro(*q['peito']); Rh = giro(*q['cabeca']); O['pelve'] = mu(q['pelve'][:3]); R['pelve'] = Rp
        def filho(c, pai, Rn): O[c] = O[pai] + R[pai] @ (p[c] - p[pai]); R[c] = Rn
        filho('sp1', 'pelve', meio(Rp, Rc, .3)); filho('sp2', 'sp1', meio(Rp, Rc, .65)); filho('peito', 'sp2', Rc); filho('pesc', 'peito', meio(Rc, Rh, .45)); filho('cabeca', 'pesc', Rh)
        def ik(A, T, a, b, polo):
            v = T - A; d = min(np.linalg.norm(v), (a + b) * .998); u = n1(v); d = max(d, abs(a - b) * 1.05 + .01); x = (a * a - b * b + d * d) / (2 * d); h = math.sqrt(max(0, a * a - x * x)); k = n1(polo - u * np.dot(polo, u)); M = A + u * x + k * h; return M, A + u * d
        for S in 'ED':
            sg = 1 if S == 'E' else -1; a, b, c, d = s.L[S]; T = mu(q['m' + S][:3]); po = mu(q.get('cot' + S, (-.35, -1, .35 if S == 'D' else -.35))); filho('clav' + S, 'peito', Rc); o0 = O['clav' + S] + Rc @ (p['braco' + S] - p['clav' + S]); v = n1(T - o0); rl = Rc @ np.array([sg, 0, 0.]); dl = n1(rl * .75 + v * .42); ax = np.cross(rl, dl); an = math.degrees(math.asin(min(1, np.linalg.norm(ax)))); R['clav' + S] = rot(n1(ax), an) @ Rc if an > .1 else Rc
            O['braco' + S] = O['clav' + S] + R['clav' + S] @ (p['braco' + S] - p['clav' + S]); M, Tm = ik(O['braco' + S], T, a, b, po); u = n1(M - O['braco' + S]); f = n1(Tm - M); hx = np.cross(u, f)
            if np.linalg.norm(hx) < .08: hx = np.cross(u, -n1(po))
            u0 = n1(p['ante' + S] - p['braco' + S]); f0 = n1(p['mao' + S] - p['ante' + S]); h0 = np.cross(u0, np.array([0, 0, 1.])); R['braco' + S] = base3(u, hx) @ base3(u0, h0).T; Rf = base3(f, hx) @ base3(f0, np.cross(f0, np.array([0, 0, 1.]))).T; tw = q['m' + S][3] if len(q['m' + S]) > 3 else 0; O['ante' + S] = O['ante2' + S] = M; R['ante' + S] = rot(f, tw * sg * .25) @ Rf; R['ante2' + S] = rot(f, tw * sg * .75) @ Rf; O['mao' + S] = Tm; Rm = rot(f, tw * sg) @ Rf; pu = q.get('pu' + S, 0); hxm = n1(Rm @ n1(p['d51' + S] - p['d21' + S])); Rm = rot(hxm, pu * sg) @ Rm; R['mao' + S] = Rm
            cu = q['m' + S][4] if len(q['m' + S]) > 4 else 1; e0 = n1(p['d51' + S] - p['d21' + S])
            for g in range(1, 6):
                pai = 'mao' + S; ac = 0
                for j in range(1, 4):
                    cc = f'd{g}{j}{S}'; O[cc] = O[pai] + R[pai] @ (p[cc] - p[pai])
                    if g == 1: ex = n1(np.cross(n1(p[f'd13{S}'] - p[f'd11{S}']), np.array([0, 0, -1.]) * 1)); ac = (18, 30, 45)[j - 1] * cu; R[cc] = R[pai] @ rot(e0 * .6 + ex * .0 + n1(p[f'd13{S}'] - p[f'd11{S}']) * .3, ac * sg)
                    else: R[cc] = R[pai] @ rot(e0, (78, 98, 62)[j - 1] * cu * sg)
                    pai = cc
            T = mu(q['p' + S][:3]); yw = q['p' + S][3] if len(q['p' + S]) > 3 else 20; pt = q['p' + S][4] if len(q['p' + S]) > 4 else 0; O['coxa' + S] = O['pelve'] + Rp @ (p['coxa' + S] - p['pelve']); fy = rot((0, 1, 0), -yw) @ np.array([0, 0, 1.]); po = mu(q['joe' + S]) if 'joe' + S in q else fy + np.array([0, .25, 0]); M, Tm = ik(O['coxa' + S], T + np.array([0, p['pe' + S][1], 0]), c, d, po); u = n1(M - O['coxa' + S]); f = n1(Tm - M); hx = np.cross(u, f)
            if np.linalg.norm(hx) < .08: hx = np.cross(n1(po), u) * -1
            u0 = n1(p['canela' + S] - p['coxa' + S]); f0 = n1(p['pe' + S] - p['canela' + S]); tr = np.array([0, 0, -1.]); R['coxa' + S] = base3(u, hx) @ base3(u0, np.cross(u0, tr)).T; R['canela' + S] = base3(f, hx) @ base3(f0, np.cross(f0, tr)).T; O['canela' + S] = M; O['pe' + S] = Tm; Rf = rot((0, 1, 0), -yw) @ rot((1, 0, 0), pt)
            if q.get('ponta' + S) is not None: Rf = R['canela' + S] @ rot((1, 0, 0), q['ponta' + S])
            R['pe' + S] = Rf; O['dedos' + S] = Tm + Rf @ (p['dedos' + S] - p['pe' + S]); R['dedos' + S] = Rf @ rot((1, 0, 0), q.get('dob' + S, 0))
        RR = np.stack([R[c] for c in CT]); OO = np.stack([O[c] - R[c] @ p[c] for c in CT]); s.O = O; s.R = R; ve = mu(q.get('vento', (-1.2, .3, 0))); ex = s.expr.get(q.get('ex', 'normal'))
        for o in s.obs:
            P = o['P']
            if ex is not None and o['ex'] is not None: P = P + (ex[:13380] if isinstance(o['ex'], str) else ex[o['ex']])
            A = np.einsum('vc,cij->vij', o['W'], RR); Q = np.einsum('vij,vj->vi', A, P) + o['W'] @ OO
            if o['mov'] is not None: Q = Q + o['mov'][:, None] * ve; 
            B = np.stack([Q[:, 0], -Q[:, 2], Q[:, 1]], 1).astype(np.float32); o['o'].data.vertices.foreach_set('co', B.ravel()); o['o'].data.update()
def cena(luz=('#fff0dc', '#7fb4ff', '#ff9a50'), am=16):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = am; c.use_denoising = True; c.max_bounces = 2; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.denoiser = 'OPENIMAGEDENOISE'; s.render.film_transparent = True; s.view_settings.view_transform = 'Standard'; s.render.use_persistent_data = True; s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('TH', 4)); s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .4, .6, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .5; rgb = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5))
    # câmera em -x olhando para +x; a frente do lutador (+z do corpo) é -y no Blender e fica à direita
    for cor, pos, e, tam in ((luz[0], (-26, -22, 34), 14500, 8), (luz[1], (22, 24, 26), 15000, 8), (luz[2], (20, -30, 14), 9000, 8), ('#ffffff', (-34, 6, 6), 1300, 16)):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.size = tam; l.color = rgb(cor); o = bpy.data.objects.new('l', l); o.location = pos; o.rotation_euler = (Vector((0, 0, 9)) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
    cam = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(o); s.camera = o; return o
def camera(o, alvo, dist=60, orto=None, w=560, h=560, dirx=(-1, 0, .06), lente=85):
    s = bpy.context.scene; d = Vector(dirx).normalized(); o.location = Vector(alvo) + d * dist; o.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); o.data.type = 'ORTHO' if orto else 'PERSP'; o.data.clip_end = 500
    if orto: o.data.ortho_scale = orto
    else: o.data.lens = lente
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
def foto(arq): bpy.context.scene.render.filepath = arq; bpy.ops.render.render(write_still=True)
