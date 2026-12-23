"""Leva o modelo pronto (corpo, roupa, cabelo) para o jogo: malha única, pesos, cor, sombra de contato e expressões."""
import sys, base64; import modelo; from mathutils.bvhtree import BVHTree
META = {}; _n = modelo.nos
def nos(nome, base, rug=.5, esc=1, bump=.3, tipo='pano', cor2=None, metal=0, brilho=0): m = _n(nome, base, rug, esc, bump, tipo, cor2, metal, brilho); META[m.name] = dict(base=base, rug=rug, tipo=tipo, cor2=cor2, metal=metal, brilho=brilho); return m
modelo.nos = nos
from elenco import *; import poses, elenco; elenco.nos = nos
n = sys.argv[1]; D = sys.argv[2]; d = ELENCO[n]
u = lambda *a: {f'expression/units/caucasian/{x}': k for x, k in a}
d['expr'] = {**d['expr'], 'pisca': u(('eye-left-closure', 1), ('eye-right-closure', 1)), 'fala': u(('mouth-open', .55),)}
s = Lutador(d); EX = ['normal', 'brava', 'grito', 'dor', 'feliz', 'triste', 'pisca', 'fala']
hexc = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
CAD = {'rabo': 0, 'trancas': 0, 'fitas': 0, 'capa': 1, 'pontas': 2, 'barba': 3}; TI = dict(pano=0, pele=1, cabelo=2, olho=3, x=4)
P = []; N = []; W = []; C = []; M = []; X = []; T = []; E = []; b = 0; cad = {}
for o in s.obs:
    me = o['o'].data; nome = o['o'].name.split('.')[0]; F = [list(p.vertices) for p in me.polygons]; mt = META[me.materials[0].name]; p = o['P'].copy(); nn = normais(p, F); k = len(p); sol = next((m.thickness for m in o['o'].modifiers if m.type == 'SOLIDIFY'), 0); fio = np.zeros((k, 3)); w = o['W'].copy()
    if 'fio' in me.attributes: a = np.zeros(k * 3, np.float32); me.attributes['fio'].data.foreach_get('vector', a); fio = a.reshape(-1, 3).astype(float)
    ex = np.zeros((k, len(EX), 3)); idx = None
    if isinstance(o['ex'], str): idx = np.arange(k)
    elif o['ex'] is not None: idx = np.asarray(o['ex'])
    elif nome == 'sobr': cab = np.where(s.dom('cabeca')[:13380] > .5)[0]; idx = cab[np.argmin(((p[:, None] - s.V[cab][None]) ** 2).sum(2), 1)]
    if idx is not None:
        for j, e in enumerate(EX):
            if e in s.expr: ex[:, j] = s.expr[e][idx]
    if sol > .01:  # só a casca de fora, com a beirada
        cont = {}
        for f in F:
            for x, y in zip(f, f[1:] + f[:1]): cont.setdefault((min(x, y), max(x, y)), []).append((x, y))
        bd = [v[0] for v in cont.values() if len(v) == 1]; ids = sorted({x for e in bd for x in e}); mp = {v: k + i for i, v in enumerate(ids)}; pi = p[ids]; p = p + nn * sol; F += [[y, x, mp[x], mp[y]] for x, y in bd]; p = np.concatenate([p, pi]); nn = np.concatenate([nn, nn[ids]]); w = np.concatenate([w, w[ids]]); fio = np.concatenate([fio, fio[ids]]); ex = np.concatenate([ex, ex[ids]])
    mv = np.zeros(len(p)) if o['mov'] is None else o['mov']; mv = np.concatenate([mv, mv[ids]]) if len(mv) < len(p) else mv; c = np.repeat(hexc(mt['base'])[None], len(p), 0)
    if mt['tipo'] == 'cabelo': q = np.clip((fio[:, 1] - .55) / .45, 0, 1)[:, None]; c = c * (1 - q) + hexc(mt['cor2'] or clareia(mt['base'], .2)) * q
    g = CAD.get(nome, -1) if o['mov'] is not None and o['mov'].max() > 0 else -1
    if g >= 0:  # linha do meio da mecha: a física mexe nela
        t = fio[:, 1]; cad.setdefault(g, dict(p=[], w=w[0])); cad[g]['p'].append(([p[np.abs(t - x) < .06].mean(0) for x in (0, .34, .67, 1)], len(p)))
    for f in F:
        for i in range(2, len(f)): T.append([b + f[0], b + f[i - 1], b + f[i]])
    ti = TI[mt['tipo']] if not mt['brilho'] else 5; P.append(p); N.append(nn); W.append(w); E.append(ex); C.append(c); X.append(np.concatenate([np.clip(fio[:, :1], 0, 1), np.clip(fio[:, 1:2], 0, 1), (fio[:, 2:3] * .1) % 1, np.full((len(p), 1), (g + 1) / 255)], 1)); M.append(np.stack([np.full(len(p), ti / 255), np.full(len(p), mt['rug']), np.full(len(p), mt['metal']), np.clip(mv / 4, 0, 1) if g < 0 else 0 * mv], 1)); b += len(p)
P, N, W, C, M, X, E = map(np.concatenate, (P, N, W, C, M, X, E)); T = np.array(T); us = np.zeros(len(P), bool); us[T.ravel()] = True
# sombra de contato: quanto do redor de cada ponto está tapado
bvh = BVHTree.FromPolygons(P.tolist(), T.tolist()); rg = np.random.default_rng(3); S = 40; G = rg.normal(size=(S, 3)); G /= np.linalg.norm(G, axis=1, keepdims=True); ao = np.ones(len(P))
for i in np.where(us)[0]:
    v = G + N[i]; v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-9; a = Vector(P[i] + N[i] * .04); h = 0
    for q in v:
        r = bvh.ray_cast(a, Vector(q), 3.2)
        if r[0] is not None: h += 1 - (r[3] / 3.2) ** .7
    ao[i] = 1 - h / S
# ordem: primeiro o que a expressão mexe
mx = np.abs(E - 0).max((1, 2)) > .003; ordem = np.concatenate([np.where(us & mx)[0], np.where(us & ~mx)[0]]); inv = np.zeros(len(P), int); inv[ordem] = np.arange(len(ordem)); ne = int((us & mx).sum()); T = inv[T]; P, N, W, C, M, X, E, ao = (z[ordem] for z in (P, N, W, C, M, X, E, ao))
bi = np.argsort(-W, 1)[:, :4]; bw = np.take_along_axis(W, bi, 1); bw /= bw.sum(1, keepdims=True); q8 = np.round(bw * 255).astype(int); q8[:, 0] += 255 - q8.sum(1)
b64 = lambda a: base64.b64encode(a.tobytes()).decode(); esc = 32767 / 32
r = lambda v: [round(float(x), 4) for x in v]
j = dict(n=len(P), t=len(T), ne=ne, piv={c: r(s.piv[c]) for c in CT}, L={S: r(s.L[S]) for S in 'ED'}, esc=round(float(s.esc), 5), alt=round(float(s.alt), 3), olho=r([s.ex, s.ey, s.testa]), cad={g: dict(p=[r(sum(np.array(x[0][i]) * x[1] for x in v['p']) / sum(x[1] for x in v['p'])) for i in range(4)], b=CT[int(np.argmax(v['w']))]) for g, v in cad.items()},
 P=b64(np.round(P * esc).astype('<i2')), N=b64(np.round(N * 127).astype('i1')), I=b64(bi.astype('u1')), W=b64(q8.astype('u1')), C=b64(np.round(np.concatenate([C, ao[:, None] * 255], 1)).astype('u1')), M=b64(np.round(M * np.array([255, 255, 255, 255])).astype('u1')), X=b64(np.round(X * 255).astype('u1')), T=b64(T.astype('<u2')), E=b64(np.round(E[:ne].transpose(1, 0, 2) * 8000).clip(-32767, 32767).astype('<i2')))
assert len(P) < 65536; os.makedirs(D, exist_ok=True); open(f'{D}/m_{n}.js', 'w').write(f'MODELO.{n}={json.dumps(j, separators=(",", ":"))};\n')
# conferência: as juntas de algumas poses, para comparar com a conta feita no jogo
if len(sys.argv) > 3:
    A = poses.anims(n); out = {}
    for a, k in (('parado', 1), ('socof', 2), ('gancho', 2), ('chutef', 2), ('voa', 1), ('esp2', 2), ('chao', 0), ('esp3', 1)): q = A[a][k]; s.pose(q); out[f'{a}{k}'] = {c: r(s.O[c]) for c in CT}
    json.dump(out, open(sys.argv[3], 'w'))
print(n, 'pontos', len(P), 'triângulos', len(T), 'rosto', ne, 'cadeias', list(cad), os.path.getsize(f'{D}/m_{n}.js') // 1024, 'KB')
