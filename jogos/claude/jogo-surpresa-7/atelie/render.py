"""Renderiza todos os quadros de um lutador: PNG recortado + posição das juntas (para o raio-X e os efeitos)."""
import sys; from elenco import *; from poses import *; from PIL import Image
n = sys.argv[1]; parte = sys.argv[2]; OUT = os.environ['OUT'] + '/' + n; os.makedirs(OUT, exist_ok=True); E = 22; W, H = 660, 580; CY = 12.0
if parte == 'golpes':
    L = Lutador(ELENCO[n]); c = cena(am=10); vis = {}; meta = {}; k = 0
    for a, l in anims(n).items():
        meta[a] = []
        for q in l:
            ch = repr(sorted(q.items()))
            if ch not in vis:
                L.pose(q); camera(c, (0, 0, CY), orto=W / E, w=W, h=H); f = f'{OUT}/_t{n}.png'; Q = np.concatenate([np.array([v.co for v in o['o'].data.vertices]) for o in L.obs]); x0 = int(max(0, (-Q[:, 1]).min() * E + W / 2 - 4)); x1 = int(min(W, (-Q[:, 1]).max() * E + W / 2 + 5)); y1 = int(min(H, H / 2 - (Q[:, 2].min() - CY) * E + 5)); y0 = int(max(0, H / 2 - (Q[:, 2].max() - CY) * E - 6)); rr = bpy.context.scene.render; rr.use_border = rr.use_crop_to_border = True; rr.border_min_x = x0 / W; rr.border_max_x = x1 / W; rr.border_min_y = 1 - y1 / H; rr.border_max_y = 1 - y0 / H; foto(f); im = Image.open(f).convert('RGBA'); b = im.getchannel('A').point(lambda v: 255 * (v > 6)).getbbox(); im.crop(b).save(f'{OUT}/{k}.png'); b = (b[0] + x0, b[1] + y0)
                pj = lambda p: [round(p[2] * E, 1), round(-p[1] * E, 1)]; O = L.O; J = {x: pj(O[y]) for x, y in dict(cab='cabeca', pesc='pesc', peito='sp2', pelve='pelve', oE='bracoE', oD='bracoD', cE='anteE', cD='anteD', mE='maoE', mD='maoD', qE='coxaE', qD='coxaD', jE='canelaE', jD='canelaD', pE='peE', pD='peD').items()}; J['topo'] = pj(O['cabeca'] + L.R['cabeca'] @ np.array([0, 1.3, .1])); vis[ch] = dict(i=k, ox=round(b[0] - W / 2), oy=round(b[1] - (H / 2 + (CY) * E)), j=J); k += 1
            meta[a].append(vis[ch])
    json.dump(meta, open(f'{OUT}/meta.json', 'w')); os.remove(f'{OUT}/_t{n}.png'); print(n, k, flush=True)
else:
    L = Lutador(ELENCO[n], sub=1); c = cena(am=28); R = P(G, pelve=(0, 7.7, 0, 40, 0, 0), peito=(46, 4, 0), cabeca=(46, 3, 0), vento=(-1.5, .7, 0), mE=(4.6, 11.9, -1.4, 40, 1), mD=(2.9, 10.6, 1.6, 40, 1))
    for e in ('normal', 'brava', 'grito', 'dor', 'feliz', 'triste'):
        L.pose({**R, 'ex': e, 'cabeca': (46, 26 if e == 'triste' else 12 if e == 'dor' else 3, -8 if e == 'dor' else 0)}); h = L.O['peito']; gr = n == 'touro'; fa = n == 'faisca'; camera(c, (h[0], -h[2] - (.9 if gr else .3), h[1] + (2.3 if gr else 3.7 if fa else 2.5)), w=520, h=520, dist=66 if gr else 54 if fa else 47, dirx=(-.8, -.6, .02), lente=165); foto(f'{OUT}/r_{e}.png')
    L.pose({**anims(n)['parado'][1], 'ex': 'brava'}); camera(c, (0, -.2, 8.9), w=620, h=800, dist=70, dirx=(-.9, -.43, .03), lente=118); foto(f'{OUT}/corpo.png'); print(n, 'retratos')
