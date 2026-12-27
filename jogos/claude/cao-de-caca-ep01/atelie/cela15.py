"""Desenha a cela A3 e grava as colisões do mesmo desenho."""
from pathlib import Path
import json
import random

from PIL import Image, ImageDraw

EP = Path(__file__).resolve().parents[1] / 'temporada-2' / 'ep-02-quem-e-daniel'
W, H = 520, 318
im = Image.new('RGB', (W, H), '#181822')
d = ImageDraw.Draw(im)

def caixa(x, y, w, h, cor):
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=cor)

def linha(pontos, cor, largura=1):
    d.line(pontos, fill=cor, width=largura)

def pol(pontos, cor):
    d.polygon(pontos, fill=cor)

def el(box, cor):
    d.ellipse(box, fill=cor)

# Parede ao norte, piso de cimento e azulejo do banheiro.
caixa(15, 12, 490, 286, '#343039')
caixa(15, 18, 490, 85, '#424148')
for y in range(23, 96, 12):
    linha(((16, y), (502, y)), '#37363d')
    for x in range(20 + y % 15, 495, 31):
        linha(((x, y), (x, y + 11)), '#3a3940')
caixa(15, 96, 490, 11, '#22212a')
caixa(15, 102, 490, 3, '#55505a')
for y in range(108, 309, 23):
    for x in range(15, 505, 29):
        b = 49 + (x * 3 + y * 7) % 9
        caixa(x, y, min(28, 505 - x), 22,
              (b + 1, b - 2, b + 3) if x < 340 else (b - 4, b + 6, b + 10))
rng = random.Random(153)
for _ in range(325):
    x, y = rng.randrange(16, 504), rng.randrange(109, 300)
    caixa(x, y, rng.randrange(1, 5), 1, rng.choice(('#414047', '#303039', '#4c4850')))

# Cama, guarda-volumes e banco. As sombras deixam livre a leitura do chão.
pol([(40,111),(118,111),(138,181),(133,204),(41,204)], '#26252d')
caixa(42, 105, 82, 91, '#20232b')
caixa(46, 109, 74, 82, '#58616b')
caixa(51, 111, 60, 70, '#777779')
caixa(54, 114, 52, 23, '#9b9590')
caixa(56, 116, 48, 3, '#aaa49d')
caixa(50, 142, 63, 35, '#49434e')
for x in range(55, 112, 5):
    linha(((x, 144), (x - 2, 174)), '#574e58')
linha(((48, 182), (116, 182)), '#aaa09c', 2)
caixa(170, 83, 48, 43, '#282530')
caixa(174, 85, 40, 35, '#535058')
caixa(177, 87, 33, 2, '#756e73')
caixa(181, 107, 21, 3, '#292932')
caixa(252, 117, 56, 21, '#292932')
caixa(256, 116, 49, 9, '#6f6265')

# A janela alta ilumina a borda do colchão. Marcação A3 na entrada.
caixa(83, 37, 88, 44, '#242532')
caixa(89, 43, 76, 32, '#38465a')
caixa(90, 44, 74, 2, '#68788c')
for x in range(93, 165, 10):
    caixa(x, 42, 3, 35, '#202630')
caixa(15, 219, 8, 65, '#4f515d')
caixa(18, 221, 2, 61, '#777581')
caixa(20, 294, 99, 4, '#63594c')
caixa(20, 295, 99, 1, '#8a7e68')

# Divisória. A abertura na parede, no meio, leva à área do banheiro.
for y, ht in ((12, 172), (258, 47)):
    caixa(326, y, 15, ht, '#24252e')
    caixa(329, y + 2, 7, ht - 4, '#55545c')
    caixa(336, y + 2, 2, ht - 4, '#686870')
caixa(329, 186, 10, 71, '#3b3a43')
linha(((333, 187), (333, 254)), '#787477', 2)
for y in range(48, 102, 13):
    caixa(343, y, 155, 12, '#495259')
    for x in range(349 + y % 12, 492, 17):
        linha(((x, y), (x, y + 10)), '#303940')
caixa(377, 111, 47, 31, '#242b34')
caixa(379, 108, 43, 23, '#9ba6a7')
el((383,111,418,127), '#68777c')
el((389,114,413,123), '#42525a')
linha(((402, 110), (402, 104), (396, 104), (396, 108)), '#929396', 2)
caixa(451, 110, 31, 25, '#c5beb2')
caixa(455, 115, 23, 3, '#e1d7c9')
el((449,125,488,161), '#202832')
el((451,126,486,154), '#a7a79e')
el((457,130,480,151), '#c8c3b7')
el((461,133,476,147), '#53656b')
caixa(472, 177, 16, 22, '#30394b')
caixa(476, 176, 8, 2, '#646c77')
for y in range(12, H):
    if y > 296:
        caixa(0, y, W, 1, '#26252e' if y < 305 else '#171720')
caixa(0, 0, W, 14, '#1b1b25')
caixa(0, 14, W, 4, '#51505a')
caixa(0, 14, 15, H - 14, '#21212b')
caixa(505, 14, 15, H - 14, '#21212b')

paredes = [
    [0, 0, 520, 106], [0, 0, 15, 318], [505, 0, 520, 318],
    [0, 301, 520, 318], [42, 105, 124, 194], [170, 105, 218, 126],
    [252, 115, 308, 138], [326, 0, 341, 184], [326, 258, 341, 318],
    [377, 108, 424, 142], [449, 109, 488, 161],
]
im.save(EP / 'img' / 'cela15.png', optimize=True)
(EP / 'dados-cela.js').write_text(
    '// Gerado por atelie/cela15.py.\nMP.cela15 = ' +
    json.dumps({'w': W, 'h': H, 's': paredes}) + ';\n', encoding='utf-8',
)
