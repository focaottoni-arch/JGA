"""Junta os quadros de cada lutador em uma folha WebP e escreve js/atlas.js."""
import sys, os, json; from PIL import Image
S = sys.argv[1]; D = sys.argv[2]; os.makedirs(D + '/img', exist_ok=True); JN = ['cab', 'pesc', 'peito', 'pelve', 'oE', 'oD', 'cE', 'cD', 'mE', 'mD', 'qE', 'qD', 'jE', 'jD', 'pE', 'pD', 'topo']; so = [x for x in sys.argv[3:] if x != 'retratos']; ret = 'retratos' in sys.argv; arq = D + '/js/atlas.js'
A = json.loads(open(arq).read().split('=', 1)[1].rstrip(';\n')) if os.path.exists(arq) else {}
for n in ('rin', 'dandara', 'touro', 'cha', 'faisca', 'ninguem'):
    if so and n not in so: continue
    p = f'{S}/q7/{n}'
    if not os.path.exists(p + '/meta.json'): continue
    m = json.load(open(p + '/meta.json')); q = {}
    for l in m.values():
        for v in l: q[v['i']] = v
    im = {i: Image.open(f'{p}/{i}.png') for i in q}; ordem = sorted(q, key=lambda i: -im[i].height); W = 4096; x = y = h = 0; pos = {}
    for i in ordem:
        w, a = im[i].size
        if x + w + 2 > W: x = 0; y += h + 2; h = 0
        pos[i] = (x, y); x += w + 2; h = max(h, a)
    f = Image.new('RGBA', (W, y + h)); [f.paste(im[i], pos[i]) for i in q]; f.save(f'{D}/img/{n}.webp', quality=86, method=5, alpha_quality=92); A[n] = dict(a={a: [v['i'] for v in l] for a, l in m.items()}, q=[[*pos[i], *im[i].size, q[i]['ox'], q[i]['oy'], [[round(c) for c in q[i]['j'][j]] for j in JN]] for i in sorted(q)]); print(n, f.size, os.path.getsize(f'{D}/img/{n}.webp') // 1024, 'KB')
    if os.path.exists(f'{p}/corpo.png'):
        r = Image.new('RGBA', (1536, 1024)); [r.paste(Image.open(f'{p}/r_{e}.png').resize((512, 512), Image.LANCZOS), (k % 3 * 512, k // 3 * 512)) for k, e in enumerate(('normal', 'brava', 'grito', 'dor', 'feliz', 'triste'))]; r.save(f'{D}/img/r_{n}.webp', quality=88, method=5); Image.open(f'{p}/corpo.png').save(f'{D}/img/c_{n}.webp', quality=88, method=5)
for n in ('telhado', 'roda', 'arena', 'jardim', 'usina', 'vazio'):
    f = f'{S}/arf/{n}.png'
    if os.path.exists(f): Image.open(f).convert('RGB').save(f'{D}/img/ar_{n}.webp', quality=88, method=5)
open(arq, 'w').write('const ATLAS = ' + json.dumps(A, separators=(',', ':')) + ';\n')
