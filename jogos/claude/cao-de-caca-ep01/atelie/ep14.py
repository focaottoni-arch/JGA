"""Temporada 2, EP 1. Gera a sala, o painel, os sprites e os rostos da abertura."""
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw
import arte14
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
           [0, 403, 700, 420], [462, 310, 579, 372], [35, 289, 171, 381],
           [198, 350, 246, 374], [636, 290, 684, 334]]
PAINEL = [211, 29, 269, 96]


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
    os.chdir(ROOT / 'atelie')
    arte14.tudo14()
    figuras()
    dados = [
        'const F14 = ' + json.dumps([[{'p': list(POSES14), 'e': list(SP14)}, 'gente14']]) + ';',
        'const PAREDE14 = ' + json.dumps(PAINEL) + ';',
        'MP.escrit14 = ' + json.dumps({'w': 560, 'h': 330, 's': [[0, 0, 560, 124]]}) + ';',
        'MP.sala14 = ' + json.dumps({'w': 700, 'h': 420, 's': PAREDES}) + ';',
    ]
    (ROOT / 'js' / 'dados_ep14.js').write_text('// Gerado por atelie/ep14.py.\n' +
                                                  '\n'.join(dados) + '\n', encoding='utf-8')
