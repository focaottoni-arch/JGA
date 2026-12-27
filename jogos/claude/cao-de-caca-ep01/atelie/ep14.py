"""Temporada 2, EP 1. Gera a sala, o painel, os sprites e os rostos da abertura."""
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw
import bustos6
from bustos13 import BU13
from lutadores13 import AND, COR, G, SP13, W, H, figura, folha, interp

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / 'img'
ANTIGO = {**SP13['l13'], 'tipo': 'solto', 'vol': 1.55, 'h': '#211e25'}
FANTASMA = {
    **ANTIGO, 'terno': False, 'c': '#212121', 'manga': '#1c1c1c',
    'ante': '#252525', 'pn': '#1e1e1e', 'sap': '#101010', 'luva': '#191919',
    'mask': '#1b1b1b', 'balaclava': '#1b1b1b', 'cargo': '#292929',
    'punho': '#303030', 'gola_alta': '#181818', 'mao': .68, 'bota': True, 'aba': True, 'amas': True, 'boca': 4.8,
}
SP14 = {'l14casa': ANTIGO, 'l14fantasma': FANTASMA}
PARADO = G(pd=(2, 8, 7), pe=(6, 9, 10), bd=(5, 11, 17), be=(7, 11, 17))
POSES_ALVO = {
    'troca': G(ln=11, hd=17, bd=(37, 22, 80, 30), be=(37, 22, 80, 30)),
    'direita': G(ln=7, hd=-10, bd=(85, 18, 14, 4), be=(5, 12, 21)),
    'esquerda': G(ln=7, hd=-10, bd=(5, 12, 21), be=(85, 18, 14, 4)),
    'katana': G(tw=22, ln=4, hd=-12, bd=(82, 12, 26, 26), be=(51, 15, 54, 32)),
    'porta': G(ln=12, hd=9, bd=(70, 9, 18, 0), be=(3, 12, 18)),
}
POSES14 = {
    'id': PARADO, 'olha': {**PARADO, 'hd': -12}, 'pensa': {**PARADO, 'hd': 13, 'hy': -10},
    **{f'w{i}': p for i, p in enumerate(AND)},
    **{f'r{i}': p for i, p in enumerate(COR)},
    'volante': G(ln=13, bd=(43, 9, 50, 12), be=(43, 9, 50, 12),
                 pd=(65, 8, 68), pe=(68, 8, 71)),
}
for acao, alvo in POSES_ALVO.items():
    for i in range(5):
        POSES14[f'{acao}{i}'] = interp(PARADO, alvo, (0, .43, .86, 1, .48)[i])
POS14 = {nome: POSES14 for nome in SP14}

# Os pontos interativos e as paredes saem das mesmas medidas usadas no desenho.
PAREDES = [[0, 0, 700, 133], [0, 0, 16, 420], [683, 0, 700, 420],
           [0, 403, 700, 420], [462, 310, 579, 372], [35, 289, 171, 381]]
PAINEL = [211, 29, 269, 96]


def quadro():
    im = Image.new('RGB', (538, 192), '#29272c')
    d = ImageDraw.Draw(im)
    d.rectangle((1, 1, 536, 190), outline='#665749', width=5)
    d.rectangle((7, 7, 530, 184), outline='#3e3836', width=2)
    for y in range(14, 181, 10):
        d.line((12, y, 525, y), '#302b2e')
    for x, y, w, h, cr in (
        (258, 23, 83, 89, '#b6a593'), (350, 41, 72, 109, '#948984'),
        (434, 23, 72, 78, '#b9ae9d'), (458, 108, 56, 63, '#8f8580'),
        (276, 117, 71, 45, '#a89985'),
    ):
        d.rectangle((x + 3, y + 3, x + w + 3, y + h + 3), fill='#1c1a20')
        d.rectangle((x, y, x + w, y + h), fill=cr)
        for fila in range(13, h - 5, 8):
            d.line((x + 8, y + fila, x + w - 8 - (fila * 11) % 19, y + fila), '#6d6261', width=2)
        d.rectangle((x + w // 2 - 2, y - 2, x + w // 2 + 2, y + 3), fill='#c5b9a4')
    d.rectangle((361, 54, 411, 110), fill='#48484b')
    d.polygon([(363, 104), (369, 81), (383, 73), (386, 58), (397, 60),
               (404, 82), (408, 104)], fill='#68676a')
    for x, y, r in ((387, 92, 20), (469, 59, 20), (312, 140, 13)):
        d.line((x - r, y - r + 3, x + r, y + r), '#a73140', width=5)
        d.line((x + r, y - r, x - r + 1, y + r), '#c7454c', width=4)
    return im


def sala():
    im = Image.new('RGB', (700, 420), '#282831')
    d = ImageDraw.Draw(im)
    d.rectangle((13, 14, 687, 135), fill='#38323a')
    for y in range(18, 129, 13):
        d.line((15, y, 686, y), '#3c353d')
    d.rectangle((13, 130, 687, 139), fill='#1c1b22')
    for y in range(140, 406, 17):
        for x in range(14 - ((y // 17) % 2) * 26, 688, 52):
            gr = 41 + (x * 7 + y * 11) % 7
            d.rectangle((max(14, x), y, min(686, x + 50), min(406, y + 15)),
                        fill=(gr, gr - 2, gr + 3))
    d.rectangle((202, 157, 491, 292), fill='#25242b', outline='#3e3941', width=3)
    d.rectangle((214, 166, 479, 282), outline='#333039', width=2)
    # Guarda-roupa, portal, cama e mesa. O espaço de circulação fica livre.
    d.rectangle((62, 36, 151, 134), fill='#262029', outline='#100f16', width=4)
    d.rectangle((68, 44, 145, 128), fill='#1c1b22')
    d.rectangle((570, 36, 635, 136), fill='#302b32', outline='#15151e', width=4)
    d.rectangle((577, 45, 628, 128), fill='#10131b')
    d.rectangle((465, 313, 575, 369), fill='#382c31', outline='#1b1820', width=3)
    d.rectangle((471, 316, 571, 363), fill='#4b3737')
    d.rectangle((499, 322, 546, 350), fill='#2e272d')
    d.line((478, 333, 508, 330), '#765653', width=2)
    d.rectangle((38, 291, 171, 378), fill='#24222c', outline='#16151b', width=3)
    d.rectangle((46, 295, 163, 373), fill='#373441')
    d.rectangle((48, 296, 72, 371), fill='#554c56')
    d.rectangle((75, 298, 162, 370), fill='#30303b')
    d.rectangle((510, 28, 558, 88), fill='#131b2a', outline='#24222b', width=3)
    for x in range(516, 555, 6):
        d.line((x, 35 + x % 17, x - 4, 69 + x % 13), '#334254')
    d.line((534, 30, 534, 86), '#2b2b39', width=2)
    im.save(IMG / 'sala14.png', optimize=True)


def figuras():
    folha([figura(sp, lado, pose) for sp in SP14.values() for lado in 'bcl'
           for pose in POSES14.values()], len(POSES14), str(IMG / 'gente14.png'), W, H)
    rosto = {**BU13['l13'], 'cab': 'solto', 'h': ANTIGO['h']}
    os.chdir(ROOT / 'atelie')
    corpo = bustos6.corpo6

    def com_gola(sp):
        desenho = corpo(sp)
        if sp.get('gola_alta'):
            x, y = bustos6.CX, bustos6.CY
            desenho.pol([(x-14,y+24),(x+14,y+24),(x+18,y+43),(x+8,y+51),
                         (x-8,y+51),(x-18,y+43)], '#202020', linha=0)
            desenho.lin([(x-13,y+25),(x,y+28),(x+13,y+25)], 1.4, '#353535', linha=0)
            desenho.lin([(x,y+30),(x,y+84)], 1.3, '#404040', linha=0)
        return desenho

    bustos6.corpo6 = com_gola
    try:
        bustos6.grava({
            'l14casa': rosto,
            'l14fantasma': {**rosto, 'b': 'jaqueta', 'c': '#232323', 'cam': '#191919',
                            'mask': '#1b1b1b', 'gola_alta': True, 'ziper': '#3a3a3a',
                            'lap': '#282828'},
        }, 'bustos14')
    finally:
        bustos6.corpo6 = corpo


if __name__ == '__main__':
    sala()
    quadro().save(IMG / 'painel14.png', optimize=True)
    figuras()
    dados = [
        'const F14 = ' + json.dumps([[{'p': list(POSES14), 'e': list(SP14)}, 'gente14']]) + ';',
        'const PAREDE14 = ' + json.dumps(PAINEL) + ';',
        'MP.sala14 = ' + json.dumps({'w': 700, 'h': 420, 's': PAREDES}) + ';',
    ]
    (ROOT / 'js' / 'dados_ep14.js').write_text('// Gerado por atelie/ep14.py.\n' +
                                                  '\n'.join(dados) + '\n', encoding='utf-8')
