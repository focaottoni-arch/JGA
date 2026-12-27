#!/usr/bin/env python3
"""Imagens nas pastas dos episódios. O ateliê desenha tudo em img/, uma pasta de passagem que não vai para o GitHub.
  python3 ferramentas/pastas.py junta     copia todas as imagens para img/ (faça antes de rodar um arquivo do ateliê)
  python3 ferramentas/pastas.py separa    devolve cada imagem para a pasta dela, apaga img/ e refaz motor/pastas.js
Imagem nova vai para o episódio que a usa em motor/usos.js; se dois ou mais usam, ou nenhum, vai para motor/img."""
import glob, os, re, shutil, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); PAS = lambda: sorted(glob.glob('temporada-*/ep-*/img') + ['motor/img'])
def junta():
    os.makedirs('img', exist_ok=True); n = 0
    for d in PAS():
        for f in os.listdir(d): shutil.copy2(f'{d}/{f}', f'img/{f}'); n += 1
    print(n, 'arquivos em img/')
def separa():
    onde = {f: d for d in PAS() for f in os.listdir(d)}; uso = {}; pasta = {}
    for e, l in re.findall(r"'(\d+)\.\d+': '([^']*)'", open('motor/usos.js', encoding='utf-8').read()):
        for n in l.split(): uso.setdefault(n, set()).add(int(e))
    i = 0
    for t in sorted(glob.glob('temporada-*')):  # a ordem das pastas é a ordem da lista de episódios
        for d in sorted(glob.glob(t + '/ep-*')): i += 1; pasta[i] = d + '/img'
    for f in sorted(os.listdir('img')) if os.path.isdir('img') else []:
        u = uso.get(f.rsplit('.', 1)[0], ()); d = onde.get(f) or (pasta[list(u)[0]] if len(u) == 1 else 'motor/img')
        if f not in onde: print('nova:', f, '->', d)
        os.makedirs(d, exist_ok=True); shutil.move(f'img/{f}', f'{d}/{f}')
    if os.path.isdir('img'): os.rmdir('img')
    P = {d: ' '.join(sorted(f[:-4] for f in os.listdir(d) if f.endswith('.png'))) for d in PAS()}
    open('motor/pastas.js', 'w', encoding='utf-8').write('// Gerado por ferramentas/pastas.py: em que pasta está cada imagem.\nconst PASTAS = {\n' + ',\n'.join(f"  '{d}/': '{l}'" for d, l in P.items() if l) + "\n}, PASTA = {};\nfor (const d in PASTAS) for (const n of PASTAS[d].split(' ')) PASTA[n] = d;\n"); print(sum(len(l.split()) for l in P.values()), 'imagens no lugar')
{'junta': junta, 'separa': separa}.get((sys.argv + [''])[1], lambda: print(__doc__))()
