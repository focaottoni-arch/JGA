#!/usr/bin/env python3
"""Mostra uma animação antes de ela entrar no jogo: tira de quadros (PNG) e movimento (GIF), nos três lados.
Uso: python3 ferramentas/previa.py MODULO BONECO "pose:segundos pose:segundos ..." [saida]
Ex.: python3 ferramentas/previa.py lutadores12 l12o "ga0:.2 k1:.12 k3:.2 ga0:.3"
     python3 ferramentas/previa.py lutadores12 b12            (sem poses: mostra todas, com o nome)"""
import importlib, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sai = os.path.abspath(sys.argv[4] if len(sys.argv) > 4 else 'previa')
if len(sys.argv) < 3: sys.exit(__doc__)
os.chdir(os.path.join(R, 'atelie')); sys.path.insert(0, '.')
from PIL import Image, ImageDraw
import rig6
M = vars(importlib.import_module(sys.argv[1])); e = sys.argv[2]
acha = lambda pre: next((v[e] for k, v in reversed(list(M.items())) if k.startswith(pre) and isinstance(v, dict) and isinstance(v.get(e), dict)), None)
sp, po = acha('SP'), acha('POS')
if not sp or not po: sys.exit(f'{e} não está em {sys.argv[1]}. Tem: ' + ', '.join(sorted({n for k, v in M.items() if k.startswith('POS') and isinstance(v, dict) for n in v})))
L = [(q.split(':')[0], float((q.split(':') + ['.15'])[1])) for q in (sys.argv[3].split() if len(sys.argv) > 3 and sys.argv[3].strip() else po)]
falta = [k for k, _ in L if k not in po]
if falta: sys.exit(f'Poses que não existem: {falta}\nExistem: {" ".join(po)}')
W, H, Z = rig6.W, rig6.H, 2; Q = [[Image.fromarray(rig6.figura(sp, l, po[k])) for l in 'lbc'] for k, _ in L]; F = (112, 110, 118)
col = min(len(L), 8); lin = -(-len(L) // col); T = Image.new('RGB', (col * W * Z, lin * (3 * H * Z + 14)), F); d = ImageDraw.Draw(T)
for i, (k, t) in enumerate(L):
    x, y = i % col * W * Z, i // col * (3 * H * Z + 14); d.text((x + 4, y + 1), f'{k}  {t:g}s', fill='white')
    for j, im in enumerate(Q[i]): im = im.resize((W * Z, H * Z), 0); T.paste(im, (x, y + 14 + j * H * Z), im)
T.save(sai + '.png'); G = []
for q in Q:
    f = Image.new('RGB', (3 * W * 3, H * 3), F)
    for j, im in enumerate(q): im = im.resize((W * 3, H * 3), 0); f.paste(im, (j * W * 3, 0), im)
    G.append(f)
G[0].save(sai + '.gif', save_all=True, append_images=G[1:], duration=[max(20, round(t * 1000)) for _, t in L], loop=0, disposal=2); print(sai + '.png', sai + '.gif', len(L), 'poses')
