#!/usr/bin/env python3
"""Tira o espaço vazio em volta dos bonecos do EP 03 da Temporada 2, para o jogo gastar menos memória.
O ateliê desenha cada quadro numa célula de 84 x 80. Este arquivo corta todas as células de uma folha na mesma medida e anota o corte em recortes.js.
  python3 ferramentas/recorta.py          corta as folhas inteiras que encontrar (rode depois do ateliê)
  python3 ferramentas/recorta.py volta    devolve as folhas ao tamanho de 84 x 80 (rode antes de um arquivo do ateliê que leia folhas prontas)
  python3 ferramentas/recorta.py confere  só diz se alguma folha e o recortes.js não combinam"""
import json, re, sys
from pathlib import Path
from PIL import Image
EP = Path(__file__).resolve().parents[1] / 'temporada-2/ep-03-a-chegada-a-prisao'; ARQ = EP / 'recortes.js'; W, H = 84, 80
modo = sys.argv[1] if len(sys.argv) > 1 else 'corta'
R = json.loads(re.search(r'\{.*\}', ARQ.read_text(encoding='utf-8'), re.S)[0]) if ARQ.exists() else {}
usadas = set(re.findall(r'"([\w-]+16)"', ''.join((EP / f).read_text(encoding='utf-8') for f in ('dados.js', 'dados-basquete.js', 'dados-interior.js', 'dados-multidao.js'))))
ruim = 0
for n in sorted(usadas):
    f = EP / 'img' / (n + '.png')
    if not f.exists(): continue
    im = Image.open(f).convert('RGBA'); w, h = im.size; inteira = w % W == 0 and h % (H * 4) == 0 and [w // W, h // H] != R.get(n, [0] * 6)[4:]
    if n in R:
        x, y, cw, ch, co, li = R[n]
        if (w, h) == (cw * co, ch * li): inteira = False
        elif not inteira and (w, h) != (W * co, H * li): print('não combina:', n, w, h, R[n]); ruim = 1; continue
        else: inteira = True
    if modo == 'confere':
        if inteira or n not in R: print('falta cortar:', n); ruim = 1
        continue
    if modo == 'volta':
        if inteira: continue
        x, y, cw, ch, co, li = R[n]; o = Image.new('RGBA', (W * co, H * li))
        for l in range(li):
            for c in range(co): o.paste(im.crop((c * cw, l * ch, c * cw + cw, l * ch + ch)), (c * W + x, l * H + y))
        o.save(f, optimize=True); continue
    if not inteira: continue
    co, li = w // W, h // H; bs = [b for l in range(li) for c in range(co) if (b := im.crop((c * W, l * H, c * W + W, l * H + H)).getchannel('A').getbbox())]
    x, y = max(0, min(b[0] for b in bs) - 1), max(0, min(b[1] for b in bs) - 1); cw, ch = min(W, max(b[2] for b in bs) + 1) - x, min(H, max(b[3] for b in bs) + 1) - y
    o = Image.new('RGBA', (cw * co, ch * li))
    for l in range(li):
        for c in range(co): o.paste(im.crop((c * W + x, l * H + y, c * W + x + cw, l * H + y + ch)), (c * cw, l * ch))
    o.save(f, optimize=True); R[n] = [x, y, cw, ch, co, li]
if modo == 'corta':
    ARQ.write_text('// Gerado por ferramentas/recorta.py. Não edite à mão. Parte de cada célula de 84 x 80 que a folha guarda: [x, y, largura, altura, colunas, linhas].\nconst RECORTE16 = {\n' + ',\n'.join(f'  {json.dumps(k)}: {json.dumps(R[k])}' for k in sorted(R)) + '\n};\n', encoding='utf-8')
print(len(R), 'folhas', 'com problema' if ruim else 'OK'); sys.exit(ruim)
