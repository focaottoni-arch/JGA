"""Arte do EP 03, parte 01. Rode com python3 atelie/ep16.py."""
import json
import math
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageOps

from ep14 import FANTASMA
from rig6 import H, W, figura, interp

EP = Path(__file__).resolve().parents[1] / 'temporada-2/ep-03-a-chegada-a-prisao'
IMG = EP / 'img'
FONTES = Path(__file__).with_name('ep16-sprites')
VIGIA = dict(pele='#aa826d', h='#342c30', tipo='curto', bone='#415259',
             c='#3b4b55', col9='#515956', manga='#3c4b51', ante='#51606a',
             braca='#76786e', pn='#303b45', sap='#19222b', bota=True,
             cinto='#24242b', z=1.12, alt=.65, sob='#271e24', olho='#2c3836')
BASE = dict(pd=(5, 8, 6), pe=(-3, 7, 5), bd=(5, 13, 18, 0), be=(6, 9, 25, 0))
GRIP = dict(ln=12, hd=-14, pd=(45, 18, 57), pe=(8, 13, 19),
            bd=(125, 25, 26, 4), be=(114, 20, 25, 4))


def ciclo(pose, alvo, n):
    quadros = []
    for i in range(n):
        a = i * math.tau / n
        p = interp(pose, alvo, (1 - math.cos(a)) / 2)
        quadros.append({**p, 'rl': p.get('rl', 0) + math.sin(a) * 4})
    return quadros


def junto_de(fases):
    """Insere uma pose de ligação antes de cada novo quadro-chave."""
    return [p for a, b in zip(fases, fases[1:]) for p in (a, interp(a, b, .5))] + fases[-1:]


def passos(corre, guarda=False):
    quadros = []
    for i in range(8):
        f = math.sin(math.tau * i / 8)
        a = 54 if corre else 29
        quadros.append(dict(ln=16 if corre else 5 if guarda else 2, tw=f * (12 if corre else 8),
                            hd=round(f * 3), ar=round(abs(f) * 2) if corre else 0,
                            pd=(a*f, 6, 8 + max(0, -f) * (55 if corre else 31)),
                            pe=(-a*f, 6, 8 + max(0, f) * (55 if corre else 31)),
                            bd=(-a*f*.7, 13, 62 if corre else 24, 1),
                            be=(a*f*.7, 12, 66 if corre else 28, 5)))
    return quadros


def natacao():
    quadros = []
    for i in range(8):
        a = math.tau * i / 8
        f, r = math.sin(a), math.cos(a)
        quadros.append(dict(ln=3, pi=-76, rl=r*12, tw=f*14, hd=-20+r*10,
                            pd=(f*21, 4, 20+r*13), pe=(-f*21, 5, 20-r*13),
                            bd=(75+f*74, 35+r*15, 35+r*17, 8),
                            be=(75-f*74, 35-r*15, 35-r*17, 8)))
    return quadros


APOIO = dict(ln=37, hd=-20, pd=(61, 19, 86), pe=(18, 12, 39),
             bd=(98, 17, 42, 6), be=(83, 11, 40, 5))
JOELHO = dict(ln=41, hd=-19, pd=(91, 21, 97), pe=(39, 15, 59),
              bd=(62, 21, 34, 6), be=(67, 17, 43, 10))
PRONTO = dict(ln=19, tw=38, pd=(-5, 12, 19), pe=(21, 17, 26),
              bd=(-25, 18, 75, 18), be=(42, 18, 51, 21))
SOCO = dict(ln=24, tw=-27, pd=(13, 12, 20), pe=(-13, 11, 22),
            bd=(92, 9, 8, 3), be=(30, 14, 93, 17))
CHUTE = dict(ln=-15, tw=-27, pd=(86, 14, 8), pe=(-4, 12, 13),
             bd=(-35, 24, 31, 4), be=(39, 23, 54, 12))
SURPRESA = dict(ln=-12, hd=-13, exp='G', rl=-7, pd=(13, 7, 12), pe=(-16, 12, 13),
                bd=(40, 32, 76, 8), be=(27, 28, 67, 9))
REACAO = dict(ln=-23, rl=12, hd=16, tw=12, exp='d', pd=(30, 16, 42), pe=(-18, 11, 29),
              bd=(12, 21, 67, 9), be=(-27, 27, 24, 7))
CAIDO = dict(pi=87, ln=3, hd=9, tw=10, yw=26, exp='z',
             pd=(19, 13, 30), pe=(8, 15, 19), bd=(-8, 17, 22, 3), be=(8, 18, 35, 12))
RELOGIO = dict(ln=8, tw=-12, hd=21, hy=-12, pd=(5, 8, 6), pe=(-3, 7, 5),
               bd=(53, 19, 96, 39), be=(49, 23, 96, 27))

PERSONAGENS = {
    'l16': ('17', FANTASMA, {
        'parado': ciclo(BASE, {**BASE, 'ln': 2, 'hd': -9, 'bd': (8, 12, 23, 1)}, 6),
        'andando': passos(False),
        'correndo': passos(True),
        'pulando': junto_de([APOIO, dict(ln=21, pd=(33, 7, 41), pe=(-21, 8, 24),
                                         bd=(86, 15, 14, 5), be=(73, 12, 15, 4)),
                              dict(ln=68, pd=(26, 11, 56), pe=(-26, 12, 38),
                                   bd=(102, 14, 9, 4), be=(108, 16, 15, 6)),
                              dict(ln=64, pi=-13, pd=(-6, 8, 29), pe=(-12, 7, 16),
                                   bd=(117, 17, 12, 8), be=(110, 15, 14, 6))]),
        'nadando': natacao(),
        'saindo_da_agua': junto_de([dict(ln=49, hd=-17, pd=(72, 14, 88), pe=(35, 11, 52),
                                        bd=(121, 20, 36, 7), be=(95, 21, 45, 9)),
                                    APOIO, JOELHO, {**BASE, 'ln': 18}, BASE]),
        'escalando': junto_de([GRIP, {**GRIP, 'rl': 9, 'bd': (149, 26, 19, 3)},
                                {**GRIP, 'rl': 4, 'pd': (72, 23, 81), 'bd': (145, 26, 27, 4)},
                                {**GRIP, 'pd': (12, 16, 26), 'pe': (53, 18, 62),
                                 'bd': (109, 22, 39, 4), 'be': (134, 18, 24, 4)}]),
        'bracos': junto_de([GRIP, {**GRIP, 'rl': 8, 'bd': (138, 22, 35, 10)},
                            {**GRIP, 'rl': 11, 'bd': (158, 28, 13, 6)}]),
        'pernas': junto_de([GRIP, {**GRIP, 'pd': (77, 24, 97), 'rl': 8},
                            {**GRIP, 'pd': (56, 22, 68), 'pe': (21, 17, 33)}]),
        'borda': junto_de([{**GRIP, 'bd': (145, 18, 31, 4), 'be': (143, 18, 28, 4)},
                            {**JOELHO, 'bd': (124, 23, 32, 7), 'be': (118, 19, 31, 8)},
                            {**JOELHO, 'ln': 53, 'bd': (64, 27, 20, 7), 'be': (60, 19, 30, 3)},
                            {**BASE, 'ln': 15, 'pd': (11, 9, 28)}, BASE]),
        'pausa': ciclo(GRIP, {**GRIP, 'ln': 8, 'hd': 7, 'bd': (129, 24, 29, 1)}, 6),
        'vigia': junto_de([PRONTO, SOCO, {**PRONTO, 'tw': 15}]),
        'chute': junto_de([PRONTO, {**PRONTO, 'pd': (57, 17, 89)}, CHUTE, BASE]),
        'defesa': junto_de([BASE, {**PRONTO, 'bd': (58, 15, 96, 16), 'be': (57, 17, 100, 19)}]),
        'esquiva': junto_de([BASE, JOELHO, {**JOELHO, 'rl': 27, 'hd': 21}, BASE]),
        'reacao': junto_de([BASE, REACAO, {**APOIO, 'hd': 23}, BASE]),
        'observando_relogio': junto_de([BASE, {**RELOGIO, 'bd': (27, 15, 45, 15)}, RELOGIO]),
        'no_barco': junto_de([{**BASE, 'ln': 9, 'bd': (61, 17, 55, 16), 'be': (61, 16, 65, 21)},
                              {**BASE, 'hy': 27, 'hd': -11, 'bd': (54, 17, 67, 18)}, BASE]),
    }),
    'n16': ('guarda', VIGIA, {
        'parado': ciclo(BASE, {**BASE, 'ln': 4, 'hy': -11, 'pe': (0, 10, 9)}, 6),
        'andando': passos(False, True),
        'correndo': passos(True, True),
        'surpresa': junto_de([BASE, SURPRESA, PRONTO]),
        'combate': junto_de([{**PRONTO, 'exp': 'g'}, {**SOCO, 'exp': 'G', 'tw': -34},
                              {**PRONTO, 'ln': 13, 'exp': 'g'}]),
        'reacao': junto_de([SURPRESA, REACAO, {**JOELHO, 'exp': 'd'}, PRONTO]),
        'nocaute': junto_de([REACAO, {**JOELHO, 'rl': 9, 'exp': 'z'},
                             {**CAIDO, 'pi': 49, 'exp': 'z'}, CAIDO]),
        'inconsciente': ciclo(CAIDO, {**CAIDO, 'ln': 7, 'be': (9, 19, 40, 12)}, 6),
    }),
}


def guarda_png(im, nome):
    im.save(IMG / (nome + '.png'), optimize=True)


def personagens():
    dados = {}
    for codigo, (nome, visual, acoes) in PERSONAGENS.items():
        dados[codigo] = {}
        for acao, poses in acoes.items():
            arquivo = f'{nome}-{acao}16'
            folha = Image.new('RGBA', (W*len(poses), H*4))
            pasta = FONTES / nome / acao
            pasta.mkdir(parents=True, exist_ok=True)
            for linha, (lado, direcao) in enumerate(zip('bcll', ('frente', 'costas', 'direita', 'esquerda'))):
                tira = Image.new('RGBA', (W*len(poses), H))
                for coluna, p in enumerate(poses):
                    quadro = Image.fromarray(figura(visual, lado, p))
                    if linha == 3:
                        quadro = ImageOps.mirror(quadro)
                    tira.paste(quadro, (coluna*W, 0))
                tira.save(pasta / (direcao + '.png'), optimize=True)
                folha.paste(tira, (0, linha*H))
            guarda_png(folha, arquivo)
            dados[codigo][acao] = [arquivo, len(poses)]
    return dados


def caixa(d, xy, cor, borda=None):
    d.rectangle(xy, fill=cor, outline=borda)


def barco():
    im = Image.new('RGBA', (164, 66))
    d = ImageDraw.Draw(im)
    d.polygon([(4, 36), (16, 29), (118, 26), (155, 37), (159, 45), (144, 55),
               (57, 63), (13, 57), (3, 47)], fill='#121b26', outline='#08111a')
    d.polygon([(8, 36), (65, 30), (118, 29), (150, 38), (140, 43), (18, 49)],
              fill='#646a67', outline='#27333d')
    d.polygon([(20, 38), (111, 31), (128, 35), (126, 41), (29, 45)], fill='#373f44')
    d.polygon([(6, 45), (53, 55), (151, 43), (151, 49), (141, 53), (55, 62), (14, 55)],
              fill='#343d46')
    d.line([(9, 47), (53, 57), (145, 49)], '#85928a', 1)
    caixa(d, (44, 33, 56, 39), '#8a8173', '#303536')
    d.polygon([(70, 34), (75, 21), (87, 21), (91, 33)], fill='#262f3a', outline='#121822')
    d.polygon([(74, 22), (75, 16), (87, 15), (87, 21)], fill='#5b7478', outline='#182936')
    caixa(d, (109, 34, 127, 38), '#697471')
    caixa(d, (7, 36, 15, 41), '#24292d')
    caixa(d, (145, 40, 148, 41), '#c19663')
    caixa(d, (21, 46, 24, 47), '#885246')
    guarda_png(im, 'barco16')


def muralha():
    # A arte da muralha, do cais e das janelas fica em terraco16.py.
    from terraco16 import muralha as nova
    nova()


def cais():
    pass  # gerado junto com a muralha


def arena():
    # A arte do terraço fica em terraco16.py, com os pincéis do prédio.
    from terraco16 import gera
    gera()
    w, h = 860, 416
    return dict(w=w, h=h, s=[[0, 0, w, 121], [0, 310, w, h],
                              [0, 0, 13, h], [w-13, 0, w, h]])


def ondas():
    im = Image.new('RGBA', (48, 24))
    d = ImageDraw.Draw(im)
    for i in range(4):
        y = i * 6
        for x, z, w in ((1, 3, 34), (6, 4, 36), (29, 5, 15)):
            caixa(d, (x+i, y+z, x+w-i, y+z), '#182839')
        for x, z, w in ((2, 2, 14), (18, 2, 13), (29, 3, 10)):
            caixa(d, (x+i, y+z, x+w+i, y+z), '#5a7586' if i % 2 else '#466477')
        if i % 2:
            caixa(d, (11+i, y+1, 18+i, y+1), '#839ca3')
    guarda_png(im, 'ondas16')


def sinal():
    im = Image.new('RGBA', (56, 12))
    d = ImageDraw.Draw(im)
    for i in range(4):
        for x, y, w in [(2, 7, 9), (15, 4, 12), (31, 5, 9), (49, 8, 4)]:
            a, b = x+(i+(x//12))%4, (y+i)%8
            caixa(d, (a, b, a+w-(i%3), b), '#95adb0')
            d.point((a+2, b-1), '#c0d0c8')
        guarda_png(im, f'espuma-{i}16')
        d.rectangle((0, 0, 55, 11), fill=(0, 0, 0, 0))


def relogio():
    im = Image.new('RGB', (262, 126), '#10151f')
    d = ImageDraw.Draw(im)
    d.polygon([(0, 88), (49, 51), (107, 64), (108, 103), (76, 125), (0, 125)],
              fill='#242930', outline='#0b1119')
    d.polygon([(178, 2), (209, 0), (261, 22), (261, 76), (231, 81), (195, 48)],
              fill='#2f3338', outline='#131822')
    for i in range(6):
        d.line((188+i*14, 7+i*3, 219+i*10, 34+i*6), '#45484a', 2)
    d.polygon([(74, 31), (188, 26), (204, 40), (208, 89), (191, 104),
               (80, 105), (64, 89), (64, 49)], fill='#3d474b', outline='#080b10')
    d.line([(73, 38), (79, 32), (186, 29), (201, 43)], '#6b777a', 2)
    d.line([(69, 86), (82, 100), (188, 100), (203, 87)], '#252e34', 2)
    d.line([(25, 83), (53, 59), (62, 61)], '#4c5052', 1)
    d.line([(14, 96), (54, 75), (62, 77)], '#363c40', 1)
    caixa(d, (74, 38, 196, 94), '#1b242b', '#78817b')
    caixa(d, (81, 45, 189, 84), '#152921', '#080d12')
    d.line((86, 49, 184, 49), '#2b493d')
    caixa(d, (203, 54, 211, 64), '#556069', '#17212b')
    guarda_png(im, 'relogio16')


def main():
    atlas = personagens()
    barco()
    muralha()
    cais()
    mapa = arena()
    sinal()
    ondas()
    relogio()
    dados = '// Gerado por atelie/ep16.py. Cada folha tem quatro direções e uma coluna por pose.\n'
    dados += 'const SPRITES16 = ' + json.dumps(atlas, indent=2) + ';\n'
    dados += 'MP.terraco16 = ' + json.dumps(mapa) + ';\n'
    (EP / 'dados.js').write_text(dados, encoding='utf-8')


if __name__ == '__main__':
    main()
