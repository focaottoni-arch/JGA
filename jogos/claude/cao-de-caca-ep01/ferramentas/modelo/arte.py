# EP __N__ — arte. Rode dentro de atelie/: python3 ep__N__.py
# Gera img/gente__N__.png (bonecos), img/sala__N__.png (mapa) e __PASTA__/dados.js (nomes das poses e paredes).
import json
from lutadores12 import *  # traz G, mix, figura, folha, W, H, AND, COR, SP12 e PO (poses prontas de capanga)
from PIL import ImageDraw

# 1. APARÊNCIA: poucas cores sóbrias. Tudo que dá para usar está em rig6.py (função figura).
SPN = {'n__N__': dict(pele='#d2a07c', c='#3a3d46', manga='#3a3d46', pn='#26282f', sap='#17151a', bota=1, h='#2a1e1a', tipo='curto', vol=.7, braca='#8c4a3c')}

# 2. POSES: parte das prontas e troca só o que é novo. Aqui, um chute giratório: 'wi' é o preparo e 'sw' é o golpe.
POSN = {'n__N__': {**PO,
  'wi': G(tw=38, ln=6, pd=(58, 8, 104), pe=(-4, 8, 16), bd=(-24, 22, 70, 10), be=(56, 10, 84, 20), exp='g'),
  'sw': G(tw=-34, ln=-22, pd=(94, 16, 6), pe=(-6, 8, 12), bd=(50, 34, 50, 0), be=(-34, 24, 50, 0), exp='G')}}

def bonecos():
    nomes = list(PO)  # a ordem das colunas; todos os bonecos da mesma folha usam a mesma lista
    folha([figura(SPN[e], lado, POSN[e][k]) for e in SPN for lado in 'bcl' for k in nomes], len(nomes), '../img/gente__N__.png', W, H)
    return [[dict(p=nomes, e=list(SPN)), 'gente__N__']]

# 3. MAPA: uma imagem só, visto de cima em 3/4. A parede de cima mostra a frente; as outras são só a borda.
def sala():
    w, h, parede = 1000, 440, 120; im = Image.new('RGB', (w, h), '#4a4c50'); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: g.rectangle([x, y, x + a - 1, y + b - 1], fill=c)
    [R(x, y, 39, 39, '#4e5054' if (x // 40 + y // 40) % 2 else '#484a4e') for x in range(0, w, 40) for y in range(parede, h, 40)]
    R(0, 0, w, parede, '#343844'); R(0, 0, w, 8, '#20232c'); R(0, parede - 8, w, 8, '#20232c'); [R(x, 8, 2, parede - 16, '#2c303a') for x in range(0, w, 50)]
    R(900, 44, 48, 76, '#1c1f26'); R(903, 47, 42, 73, '#0a0b10')  # porta
    R(0, 0, 12, h, '#20232c'); R(w - 12, 0, 12, h, '#20232c'); R(0, h - 12, w, 12, '#20232c')
    im.save('../img/sala__N__.png', optimize=True)
    return dict(w=w, h=h, s=[[0, 0, w, parede], [0, 0, 12, h], [w - 12, 0, w, h], [0, h - 12, w, h]])  # s = retângulos que ninguém atravessa: [x0, y0, x1, y1]

if __name__ == '__main__':
    open('../__PASTA__/dados.js', 'w').write('// Gerado por atelie/ep__N__.py\nconst F__N__ = ' + json.dumps(bonecos()) + '; Object.assign(MP, ' + json.dumps({'sala__N__': sala()}) + ');\n'); print('EP __N__: arte pronta')
