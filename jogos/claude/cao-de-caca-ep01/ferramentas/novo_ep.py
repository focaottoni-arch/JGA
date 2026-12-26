#!/usr/bin/env python3
"""Cria o esqueleto jogável de um episódio e liga no jogo.  Uso: python3 ferramentas/novo_ep.py 13 "TÍTULO DO EPISÓDIO"
Para desfazer antes do commit: git checkout . && git clean -fd  (dentro da pasta do jogo; apaga o que não foi salvo)."""
import os, re, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
if len(sys.argv) != 3 or not sys.argv[1].isdigit(): sys.exit(__doc__)
N, T = int(sys.argv[1]), sys.argv[2].replace("'", '’'); ler = lambda f: open(f, encoding='utf-8').read(); novos = [f'js/ep{N:02d}.js', f'js/ep{N}.js', f'atelie/ep{N}.py', f'js/dados{N}.js']
# js/dados13.js já é do EP 12 (os números não batem), então o EP 13 em diante usa dados_ep13.js
D = f'dados_ep{N}'; novos[3] = f'js/{D}.js'
if any(os.path.exists(f) for f in novos) or f'{{ n: {N},' in ler('js/episodios.js'): sys.exit(f'O EP {N} já existe. Nada foi mudado.')
troca = lambda s: s.replace('__TITULO__', T).replace('js/dados__N__.js', f'js/{D}.js').replace('__N__', str(N))
def muda(s, a, b, f):
    if s.count(a) != 1: sys.exit(f'{f}: não achei o ponto de ligação ({a[:50]}). Nada foi gravado: ligue à mão seguindo o guia.')
    return s.replace(a, b)
ts, ep, us, ix, ba = (ler(f) for f in ('js/tela.js', 'js/episodios.js', 'js/usos.js', 'index.html', 'js/base.js'))
fol = re.findall(r'(?:, \.\.\.F\d+)+\]\.forEach\(\(\[B, n\]\)', ts)
if len(fol) != 1: sys.exit('js/tela.js: não achei a lista FOL. Nada foi gravado.')
ts = ts.replace(fol[0], fol[0].replace('].forEach', f', ...F{N}].forEach')); ts = muda(ts, 'o[1-6]|', f'o[1-6]|n{N}|', 'js/tela.js')
ep = muda(ep, '\n];\n', f"\n  {{ n: {N}, titulo: '{T}', cont: 1, caps: ['Abertura', 'A missão', 'Encerramento'], semFita: [1], cenas: () => [abertura{N}, missao{N}, final{N}] }},\n];\n", 'js/episodios.js')
com = f'objetos12 lut_l12 gente{N} sala{N}'; us = muda(us, "\n};\nfor (const k in USOS)", f",\n  '{N}.0': '{com} bustos8 bustos8r fundoarm12',\n  '{N}.1': '{com}',\n  '{N}.2': '{com} bustos8 bustos8r fundoarm12'\n}};\nfor (const k in USOS)", 'js/usos.js')
ix = muda(ix, '<script src="js/usos.js">', f'<script src="js/{D}.js"></script><script src="js/usos.js">', 'index.html'); ix = muda(ix, '<script src="js/galeria.js">', f'<script src="js/ep{N}.js"></script><script src="js/galeria.js">', 'index.html')
ba = muda(ba, "const carrega = Promise.all([", f"const carrega = Promise.all(['gente{N}', 'sala{N}', ", 'js/base.js')
arte, cenas = troca(ler('ferramentas/modelo/arte.py')), troca(ler('ferramentas/modelo/cenas.js'))
for f, s in ((f'atelie/ep{N}.py', arte), (f'js/ep{N}.js', cenas), ('js/tela.js', ts), ('js/episodios.js', ep), ('js/usos.js', us), ('index.html', ix), ('js/base.js', ba)): open(f, 'w', encoding='utf-8').write(s)
subprocess.run([sys.executable, f'ep{N}.py'], cwd='atelie', check=True)
print(f'EP {N} criado e ligado. Edite atelie/ep{N}.py e js/ep{N}.js.\nTeste: node ferramentas/robo.js {N} 0')
