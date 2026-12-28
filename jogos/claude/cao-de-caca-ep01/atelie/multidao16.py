"""A lotação da Unidade 7: presos, guardas e funcionários que enchem as salas do EP 03.
Mesmo rig de pessoas_interno16.py, com menos ações por pessoa para a folha ficar leve.
Rode com python3 atelie/multidao16.py e depois python3 ferramentas/recorta.py."""
import json
import math
from multiprocessing import Pool

from PIL import Image, ImageDraw, ImageOps

import rig6
from ep16 import BASE, EP, IMG, ciclo, junto_de, passos
from pessoas_interno16 import (AJUSTA, ANOTA, COMENDO, DETENTO, ESTAGIOS, FALA, LENDO, SENTADO, TREINA, UNIFORME,
                               adereco, rosto_interno, varre)
from rig6 import H, W, CX, PE, figura

GRADE = {**BASE, 'ln': 7, 'hd': 8, 'bd': (66, 11, 47, 4), 'be': (71, 11, 40, 4)}
FONE = {**BASE, 'hd': 7, 'be': (38, 34, 128, -18), 'bd': (9, 13, 24, 0)}
MEXE = {**BASE, 'ln': 9, 'hd': 17, 'bd': (47, 15, 52, 8), 'be': (24, 22, 71, 10)}
CORTA = {**BASE, 'ln': 11, 'hd': 21, 'bd': (42, 12, 58, 12), 'be': (39, 12, 60, 12)}
CRUZA = {**BASE, 'pd': (3, 12, 4), 'pe': (-3, 12, 4), 'bd': (33, 13, 98, 44), 'be': (29, 13, 101, 47)}
RODO = {**BASE, 'ln': 10, 'hd': 13, 'bd': (49, 14, 44, 18), 'be': (24, 12, 56, 26)}
SOCO = {**BASE, 'ln': 8, 'pd': (18, 12, 17), 'pe': (-15, 14, 19), 'bd': (42, 16, 112, 10), 'be': (46, 14, 108, 10), 'exp': 'g'}
CARTAS = {**SENTADO, 'ln': 10, 'hd': 15, 'bd': (43, 12, 62, 14), 'be': (39, 14, 73, 18)}
ENCOSTA = {**BASE, 'ln': -4, 'hd': 9, 'pd': (17, 9, 4), 'pe': (3, 9, 5), 'bd': (14, 19, 60, 34), 'be': (12, 20, 64, 34)}
FALA_S = {**SENTADO, 'bd': (34, 24, 78, 15), 'exp': 'f'}

ACOES = {
    'parado': lambda g: ciclo(BASE, {**BASE, 'ln': 3, 'hd': -9, 'be': (9, 15, 25, 0)}, 4),
    'andando': lambda g: passos(False, g),
    'conversando': lambda g: varre(BASE, FALA, {**FALA, 'tw': -10, 'bd': (38, 21, 76, 31), 'exp': 's'}, BASE),
    'sentado': lambda g: ciclo(SENTADO, {**SENTADO, 'hd': 13, 'hy': -12, 'ln': 10}, 4),
    'conversa-sentado': lambda g: varre(SENTADO, FALA_S, {**FALA_S, 'tw': 10, 'bd': (45, 28, 64, 16)}, SENTADO),
    'torcendo': lambda g: ciclo({**SENTADO, 'bd': (60, 17, 88, 10), 'be': (58, 17, 90, 10), 'exp': 's'},
                                {**SENTADO, 'ln': 1, 'hd': -10, 'bd': (142, 17, 32, 6), 'be': (138, 17, 36, 6), 'exp': 's'}, 6),
    'vibra': lambda g: ciclo({**BASE, 'bd': (58, 17, 90, 10), 'be': (56, 17, 92, 10), 'exp': 's'},
                             {**BASE, 'ln': -4, 'hd': -10, 'ar': 2, 'bd': (150, 19, 26, 6), 'be': (146, 19, 30, 6), 'exp': 'G'}, 6),
    'comendo': lambda g: varre(COMENDO, {**COMENDO, 'bd': (50, 14, 103, 21)}, {**COMENDO, 'hd': 20, 'bd': (52, 15, 92, 26)}, COMENDO),
    'lendo': lambda g: varre(LENDO, {**LENDO, 'bd': (44, 19, 82, 26), 'hd': 11}, {**LENDO, 'hy': -14, 'bd': (56, 22, 98, 34)}, LENDO),
    'folheando': lambda g: varre({**BASE, **{k: LENDO[k] for k in ('hd', 'bd', 'be')}, 'ln': 6}, {**BASE, 'ln': 6, 'hd': 10, 'bd': (56, 22, 98, 34), 'be': LENDO['be']}, {**BASE, 'ln': 6, 'hd': 20, 'bd': LENDO['bd'], 'be': LENDO['be']}, {**BASE, **{k: LENDO[k] for k in ('hd', 'bd', 'be')}, 'ln': 6}),
    'anotando': lambda g: varre(ANOTA, {**ANOTA, 'bd': (48, 18, 82, 21), 'hd': 25}, {**ANOTA, 'bd': (53, 17, 75, 30), 'hy': 10}, ANOTA),
    'cartas': lambda g: varre(CARTAS, {**CARTAS, 'bd': (66, 12, 33, 8), 'hd': 19}, {**CARTAS, 'hy': 10, 'hd': 6}, CARTAS),
    'digitando': lambda g: ciclo({**CARTAS, 'bd': (47, 12, 50, 8), 'be': (43, 12, 55, 8)}, {**CARTAS, 'bd': (43, 12, 56, 8), 'be': (48, 12, 48, 8), 'hd': 10}, 4),
    'grade': lambda g: ciclo(GRADE, {**GRADE, 'ln': 10, 'hd': 17, 'hy': 9}, 4),
    'fone': lambda g: varre(FONE, {**FONE, 'bd': (31, 24, 71, 14), 'exp': 'f'}, {**FONE, 'hd': 13, 'hy': -8}, FONE),
    'mexendo': lambda g: ciclo(MEXE, {**MEXE, 'bd': (57, 24, 43, -6), 'hd': 12}, 6),
    'cortando': lambda g: ciclo(CORTA, {**CORTA, 'bd': (52, 12, 66, 12)}, 4),
    'vigiando': lambda g: ciclo(CRUZA, {**CRUZA, 'hy': 24, 'hd': -4}, 6),
    'encostado': lambda g: ciclo(ENCOSTA, {**ENCOSTA, 'hd': 1, 'hy': -16}, 4),
    'rodo': lambda g: ciclo(RODO, {**RODO, 'ln': 15, 'tw': 9, 'bd': (66, 14, 28, 18), 'be': (39, 12, 40, 26)}, 6),
    'soco': lambda g: varre(SOCO, {**SOCO, 'tw': 16, 'bd': (86, 9, 12, 0)}, {**SOCO, 'tw': -12, 'be': (84, 9, 14, 0)}, SOCO),
    'agacha': lambda g: ciclo({**TREINA, 'bd': (60, 9, 58, 4), 'be': (60, 9, 58, 4)},
                              {**TREINA, 'ln': 26, 'pd': (76, 14, 92), 'pe': (74, 14, 90), 'bd': (82, 9, 20, 2), 'be': (82, 9, 20, 2), 'exp': 'g'}, 6),
}

PELES = ['#7a5140', '#c3926f', '#9b6b52', '#d0a283', '#66443a', '#b07d60', '#8a5d4a', '#c99a7c']
P_ = lambda i, h, tipo, acoes, **k: ({**DETENTO, 'pele': PELES[i], 'h': h, 'tipo': tipo, **k}, acoes.split())
G_ = lambda i, h, tipo, acoes, **k: ({**UNIFORME, 'pele': PELES[i], 'h': h, 'tipo': tipo, **k}, acoes.split())
def camiseta(i, cor='#77766e'):   # tirou a parte de cima do uniforme
    return dict(c=cor, manga=PELES[i], ante=PELES[i])
COZ = dict(c='#8f8f86', manga='#85857d', ante='#85857d', bone='#a3a299')
JALECO = dict(c='#5c7376', manga='#a7aca6', ante='#a7aca6', capa='#a7aca6', capa2='#7d8580', bone=None, col9=None, braca=None)
PE_, SE_ = 'parado andando conversando', 'sentado conversa-sentado'

GENTE = {
    # docas e controle
    'teixeira': G_(1, '#4d3b33', 'curto', PE_ + ' vigiando', barba='#4d3b33', z=1.18, alt=.5),
    'marta': G_(6, '#241d1f', 'preso', SE_ + ' digitando', bone=None, coque=True, z=.95),
    'soares': G_(0, '#1f1a1c', 'curto', PE_ + ' vigiando', z=1.14, alt=.8),
    # bloco A
    'cassio': P_(3, '#5b4030', 'solto', 'parado conversando grade', z=.98, sob='#3b2b25'),
    'moacir': P_(4, '#8c8a86', 'crespo', 'parado conversando grade', barba='#8c8a86', z=1.05),
    'anselmo': P_(5, '#a7a49c', 'curto', SE_ + ' cartas', barba='#8f8c84', z=.97),
    'fausto': P_(1, None, 'curto', SE_ + ' cartas', barba='#4a3228', z=1.1),
    # bloco B
    'jurandir': P_(2, '#2b2223', 'preso', 'parado conversando grade', z=1.02, marca=True),
    'heitor': P_(7, '#6e5a42', 'franja', 'parado conversando encostado', z=.94, sarda=True),
    'nestor': P_(0, None, 'curto', PE_ + ' rodo', z=1.0, **camiseta(0, '#6c6a63')),
    'gaspar': P_(3, '#7c7a76', 'solto', SE_ + ' lendo', barba='#7c7a76', z=1.0),
    # bloco C
    'dirceu': P_(6, '#2a2324', 'curto', 'parado conversando grade', barba='#2a2324', z=1.16),
    'laercio': P_(1, '#3d2d26', 'crespo', 'parado conversando encostado', z=.99, **camiseta(1, '#5f655f')),
    'tiao': P_(4, '#231d1e', 'crespo', SE_ + ' cartas', z=1.12, vol=1.7),
    'waldir': P_(3, '#96723f', 'curto', SE_ + ' cartas', z=.96, marca=True),
    # bloco D
    'severo': P_(5, None, 'curto', 'parado conversando grade', z=1.24, barba='#2f2624', alt=.6),
    'brito': P_(2, '#43342d', 'franja', 'parado conversando encostado', z=.95),
    'evaristo': P_(7, '#c2bfb6', 'curto', SE_ + ' lendo', z=.93, barba='#b3b0a7'),
    'queiroz': G_(4, '#201b1c', 'crespo', PE_ + ' vigiando', z=1.2, alt=.7),
    # corredor
    'batista': G_(5, '#3a2c28', 'curto', PE_ + ' vigiando', barba='#3a2c28', z=1.15),
    'dalva': G_(2, '#2b2021', 'preso', PE_ + ' vigiando', rabo=8, z=.95),
    'jonas': P_(1, '#2f2523', 'franja', 'parado conversando fone', z=.97),
    'clovis': P_(6, '#54504d', 'curto', PE_ + ' encostado', z=1.08, barba='#54504d'),
    'nivaldo': P_(0, '#272021', 'curto', SE_ + ' torcendo', z=1.05),
    'geraldo': P_(7, '#8f8b84', 'solto', SE_ + ' torcendo', z=.98, barba='#8f8b84'),
    # patio
    'otavio': P_(3, '#33272a', 'solto', SE_ + ' torcendo', z=1.0, **camiseta(3, '#74736b')),
    'bras': P_(4, None, 'curto', SE_ + ' torcendo', z=1.18, **camiseta(4, '#5b6260')),
    'zeca': P_(2, '#221c1e', 'crespo', SE_ + ' torcendo', z=.96, vol=1.8),
    'ademar': P_(1, '#6a4a33', 'curto', SE_ + ' torcendo', z=1.04, barba='#6a4a33'),
    'lauro': P_(5, '#2c2324', 'preso', SE_ + ' cartas', z=1.0),
    'inacio': P_(7, '#a19d96', 'crespo', SE_ + ' cartas', z=.96, barba='#a19d96'),
    'cirilo': P_(6, '#2a2122', 'curto', PE_, z=1.09, **camiseta(6)),
    'abel': P_(3, '#7a5a3c', 'solto', PE_, z=.96, sarda=True),
    # cozinha e refeitorio
    'zulmiro': P_(2, '#2d2424', 'curto', 'parado conversando mexendo', z=1.14, barba='#2d2424', **COZ),
    'osmar': P_(7, '#4c3a30', 'curto', 'parado conversando cortando', z=.98, **COZ),
    'celio': P_(0, '#241e1f', 'curto', PE_, z=.95, **COZ),
    'mauro': P_(1, '#35292a', 'curto', SE_ + ' comendo', z=1.1),
    'adelino': P_(4, '#8a8782', 'curto', SE_ + ' comendo', z=1.0, barba='#8a8782'),
    'ruben': P_(3, '#5a3d2c', 'franja', SE_ + ' comendo', z=.95),
    'tarcisio': P_(6, None, 'curto', SE_ + ' comendo', z=1.2, barba='#322726'),
    'elias': P_(5, '#2a2223', 'crespo', SE_ + ' comendo', z=1.0, vol=1.5),
    'norberto': P_(7, '#75624c', 'solto', SE_ + ' comendo', z=1.03, marca=True),
    'valdo': P_(2, '#29211f', 'preso', PE_, z=1.02),
    'simao': P_(0, '#6e6a66', 'curto', PE_, z=1.07, barba='#6e6a66'),
    # mais gente nas celas, no patio, no corredor e nas mesas
    'leandro': P_(1, '#2a2122', 'crespo', 'parado conversando grade', z=1.05, **camiseta(1, '#6a6860')),
    'josias': P_(4, '#6f6c69', 'solto', 'parado conversando grade', z=1.0, barba='#6f6c69'),
    'ramiro': P_(7, None, 'curto', 'parado conversando grade', z=1.12, barba='#5a4232', marca=True),
    'delfim': P_(0, '#2a2223', 'franja', 'parado conversando grade', z=.97, **camiseta(0, '#55605f')),
    'edson': P_(2, None, 'curto', 'parado conversando encostado', z=1.2),
    'milton': P_(3, '#3f3029', 'curto', 'parado conversando', z=1.02, barba='#3f3029'),
    'wagner': P_(6, '#241d1e', 'crespo', 'parado conversando', z=1.08, vol=1.3, **camiseta(6, '#7a7469')),
    'otoniel': P_(5, '#9a968f', 'curto', SE_ + ' comendo', z=1.0),
    'saulo': P_(1, '#2d2322', 'solto', SE_ + ' comendo', z=1.06, **camiseta(1, '#5d645f')),
    'davi': P_(4, '#1f191a', 'curto', SE_ + ' comendo', z=.96),
    'romeu': P_(7, '#4a382c', 'crespo', SE_ + ' lendo', z=1.04, barba='#4a382c'),
    'ciro': P_(0, '#1f1a1b', 'preso', SE_, z=1.1),
    'gilson': P_(2, '#5b5551', 'curto', PE_, z=1.0, barba='#5b5551', **camiseta(2, '#6f6d64')),
    'ulisses': P_(3, '#b0ada5', 'solto', SE_ + ' lendo', z=.98),
    'edmar': P_(6, None, 'curto', SE_ + ' torcendo', z=1.22, **camiseta(6, '#4f5859')),
    'rogerio': P_(1, '#5e4532', 'franja', SE_, z=1.0, marca=True),
    'hilario': P_(5, '#2e2524', 'curto', SE_, z=.95, sarda=True),
    # torcida em pe, em volta da quadra
    'aldo': P_(1, '#2f2422', 'curto', 'parado conversando vibra', z=1.05, barba='#2f2422'),
    'benicio': P_(4, '#211b1c', 'crespo', 'parado conversando vibra', z=.98, vol=1.5, **camiseta(4, '#6c6b64')),
    'cosme': P_(7, None, 'curto', 'parado conversando vibra', z=1.14),
    'damiao': P_(0, '#77736f', 'curto', 'parado conversando vibra', z=1.0, barba='#77736f'),
    'emerson': P_(3, '#5c4433', 'franja', 'parado conversando vibra', z=.96, **camiseta(3, '#56605c')),
    'fabiano': P_(6, '#272021', 'preso', 'parado conversando vibra', z=1.1, marca=True),
    'jacinto': P_(5, '#a5a199', 'solto', 'parado conversando vibra', z=.97),
    # biblioteca
    'tobias': P_(4, '#2a2324', 'franja', SE_ + ' lendo', z=.97),
    'amaro': P_(5, '#5b534d', 'curto', 'parado conversando folheando', z=1.05, barba='#5b534d'),
    # academia
    'breno': P_(4, None, 'curto', 'parado conversando soco', z=1.24, alt=.4, **camiseta(4, '#4d5557')),
    'caue': P_(3, '#33292a', 'curto', 'parado conversando agacha', z=1.1, **camiseta(3, '#77766e')),
    # enfermaria, laboratorio e vigilancia
    'elisa': G_(1, '#5a3a2c', 'preso', PE_ + ' anotando', coque=True, z=.95, **JALECO),
    'hugo': P_(6, '#332a29', 'franja', SE_, z=.98, faixa='#b7b6ad'),
    'sonia': G_(4, '#1f1a1c', 'crespo', PE_ + ' anotando', z=.97, vol=1.4, **JALECO),
    'walter': G_(3, '#a5a29b', 'curto', PE_ + ' anotando', z=1.02, barba='#a5a29b', **JALECO),
    'pires': G_(7, '#4a3a33', 'curto', SE_ + ' digitando', z=1.08),
    'janete': G_(0, '#241d1f', 'preso', SE_ + ' digitando', bone=None, rabo=7, z=.95),
    'macedo': G_(5, None, 'curto', SE_, z=1.16, bone=None, barba='#3d302c'),
}


def objeto(im, lado, p, spec, acao, i):
    if acao in ('lendo', 'comendo', 'anotando', 'folheando'):
        return adereco(im, lado, p, spec, 'lendo' if acao == 'folheando' else acao, i)
    if acao not in ('fone', 'rodo', 'mexendo', 'cortando', 'cartas'):
        return im
    j = rig6.pontos(p, spec.get('z', 1), spec.get('alt', 0))
    a = math.radians(rig6.VIS[lado] + p.get('yw', 0) + 0)
    c, s = math.cos(a), math.sin(a)
    def proj(h):
        u, v, w = j[h]
        return round(CX + u * c - v * s), round(PE - w + (u * s + v * c) * .42)
    (xd, yd), (xe, ye) = proj('md'), proj('me')
    cam = Image.new('RGBA', im.size); d = ImageDraw.Draw(cam)
    if acao == 'fone':
        d.line((xe, ye - 4, xe, ye + 3), '#171c22', width=3); d.point((xe, ye - 4), '#4a545c'); d.line((xe, ye + 4, xe + 2, ye + 12), '#2a3138')
    elif acao == 'rodo':
        px, py = (xd + (5 if lado == 'l' else 0), PE + (1 if lado != 'c' else -5))
        d.line((xe, ye - 8, px, py - 2), '#7d6748', width=2); d.line((px - 6, py - 1, px + 6, py - 1), '#262d33', width=2); d.line((px - 6, py - 2, px + 6, py - 2), '#5a666b')
    elif acao == 'mexendo':
        d.line((xd, yd - 5, xd + 1, yd + 7), '#8f7a58', width=2)
    elif acao == 'cortando':
        d.line((xd, yd + 1, xd + 6, yd + 2), '#b3bab6', width=2); d.point((xd, yd), '#2c2a2a')
    elif acao == 'cartas':
        for q in (-3, 0, 3): d.line((xe + q, ye - 5, xe + q * .6, ye + 1), '#cfc8b0' if q else '#a5432f', width=2)
    return Image.alpha_composite(cam, im) if lado == 'c' else Image.alpha_composite(im, cam)


def folha(item):
    nome, (spec, acoes) = item
    rig6.cabeca = rosto_interno
    g = 'bota' in spec and bool(spec.get('bota'))
    tiras = [(a, ACOES[a](g)) for a in acoes]
    arquivo = 'gente-' + nome + '16'
    atlas = Image.new('RGBA', (max(len(q) for _, q in tiras) * W, len(tiras) * H * 4)); dados = {}
    for linha, (acao, quadros) in enumerate(tiras):
        for k, lado in enumerate('bcll'):
            for i, p in enumerate(quadros):
                q = objeto(Image.fromarray(figura(spec, lado, p)), lado, p, spec, acao, i)
                atlas.paste(ImageOps.mirror(q) if k == 3 else q, (i * W, (linha * 4 + k) * H))
        dados[acao] = [arquivo, len(quadros), linha * 4]
    if 'parado' not in dados: dados['parado'] = dados['sentado']
    if 'conversando' not in dados: dados['conversando'] = dados['conversa-sentado']
    atlas.save(IMG / (arquivo + '.png'), optimize=True)
    return nome + '16', dados


if __name__ == '__main__':
    with Pool() as p:
        dados = dict(p.map(folha, GENTE.items(), 1))
    s = '// Gerado por atelie/multidao16.py. Cada ação: [folha, quadros, primeira linha].\nconst MULTIDAO16 = {\n'
    s += ''.join('  ' + k + ': ' + json.dumps(v, ensure_ascii=False) + ',\n' for k, v in dados.items())
    s += '};\nObject.assign(ELENCO_INTERNO16, MULTIDAO16);\nObject.assign(SPRITES16, MULTIDAO16);\n'
    (EP / 'dados-multidao.js').write_text(s, encoding='utf-8')
    print(len(dados), 'pessoas')
