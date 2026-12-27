#!/usr/bin/env python3
"""Cria a pasta jogável de um episódio novo e liga no jogo.  Uso: python3 ferramentas/novo_ep.py TEMPORADA EPISODIO "TÍTULO"   (ex.: 2 3 "O DESTINO")
Para desfazer antes do commit: git checkout . && git clean -fd  (dentro da pasta do jogo; apaga o que não foi salvo)."""
import os, re, subprocess, sys, unicodedata
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
if len(sys.argv) != 4 or not (sys.argv[1] + sys.argv[2]).isdigit(): sys.exit(__doc__)
TP, EP, T = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3].replace("'", '’'); ler = lambda f: open(f, encoding='utf-8').read()
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()).strip('-')
N = max(map(int, re.findall(r'\{ n: (\d+),', ler('motor/episodios.js')))) + 1  # número interno: a posição na lista do jogo
P = f'temporada-{TP}/ep-{EP:02d}-{slug(T)}'; import glob
if glob.glob(f'temporada-{TP}/ep-{EP:02d}-*') or os.path.exists(f'atelie/ep{N}.py'): sys.exit('Esse episódio já existe. Nada foi mudado.')
troca = lambda s: s.replace('__TITULO__', T).replace('__PASTA__', P).replace('EP __N__', f'EP {EP:02d}').replace('__N__', str(N))
def muda(s, a, b, f):
    if s.count(a) != 1: sys.exit(f'{f}: não achei o ponto de ligação ({a[:50]}). Nada foi gravado: ligue à mão seguindo o guia.')
    return s.replace(a, b)
ts, ep, us, ix = (ler(f) for f in ('motor/tela.js', 'motor/episodios.js', 'motor/usos.js', 'index.html'))
fol = re.findall(r'(?:, \.\.\.F\d+)+\]\.forEach\(\(\[B, n\]\)', ts)
if len(fol) != 1: sys.exit('motor/tela.js: não achei a lista FOL. Nada foi gravado.')
ts = ts.replace(fol[0], fol[0].replace('].forEach', f', ...F{N}].forEach')); ts = muda(ts, 'o[1-6]|', f'o[1-6]|n{N}|', 'motor/tela.js')
CAPS = [('Abertura', f'abertura{N}'), ('A missão', f'missao{N}'), ('Encerramento', f'final{N}')]
ep = muda(ep, '\n];\n', f"\n  {{ n: {N}, temporada: {TP}, episodio: {EP}, titulo: '{T}', cont: 1, caps: [{', '.join(repr(c) for c, _ in CAPS)}], semFita: [1], cenas: () => [{', '.join(f for _, f in CAPS)}] }},\n];\n", 'motor/episodios.js')
com = f'objetos12 lut_l12 gente{N} sala{N}'; us = muda(us, "\n};\nfor (const k in USOS)", f",\n  '{N}.0': '{com} bustos8 bustos8r fundoarm12',\n  '{N}.1': '{com}',\n  '{N}.2': '{com} bustos8 bustos8r fundoarm12'\n}};\nfor (const k in USOS)", 'motor/usos.js')
cenas = troca(ler('ferramentas/modelo/cenas.js')); corte = re.split(r'(?=^// ==== )', cenas, flags=re.M); novos = {f'{P}/pecas.js': corte[0]}
for i, ((c, _), s) in enumerate(zip(CAPS, corte[1:])): novos[f'{P}/cap-{i + 1:02d}-{slug(c)}.js'] = f'// Temporada {TP} · EP {EP:02d} · Capítulo {i + 1}: {c}\n{s}'
tag = lambda f: f'<script src="{f}"></script>\n'
ix = muda(ix, '<script src="motor/usos.js">', tag(P + '/dados.js') + '<script src="motor/usos.js">', 'index.html'); ix = muda(ix, '<script src="motor/galeria.js">', ''.join(map(tag, novos)) + '<script src="motor/galeria.js">', 'index.html')
novos[f'{P}/GUIA.md'] = f'# Temporada {TP} · EP {EP:02d} — {T}\n\n[Resumo do episódio.]\n\n| Arquivo | O que acontece |\n|---|---|\n' + ''.join(f'| {os.path.basename(f)} | [Conte aqui.] |\n' for f in novos)
novos[f'atelie/ep{N}.py'] = troca(ler('ferramentas/modelo/arte.py')); novos.update({'motor/tela.js': ts, 'motor/episodios.js': ep, 'motor/usos.js': us, 'index.html': ix})
os.makedirs(P + '/img'); [open(f, 'w', encoding='utf-8').write(s) for f, s in novos.items()]
pastas = lambda q: subprocess.run([sys.executable, 'ferramentas/pastas.py', q], check=True)
pastas('junta'); subprocess.run([sys.executable, f'ep{N}.py'], cwd='atelie', check=True); pastas('separa')
print(f'Criado em {P}. Edite os capítulos, o GUIA.md e atelie/ep{N}.py.\nTeste: node ferramentas/robo.js {N} 0')
