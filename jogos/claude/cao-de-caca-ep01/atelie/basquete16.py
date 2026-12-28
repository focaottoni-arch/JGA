"""Sprites próprios do basquete do EP 03. Nenhuma pose vem do combate.

Cada jogador ganha dois atlas (ataque e defesa), com quatro direções por ação. O arquivo de dados leva também
o lugar da bola em cada quadro: [x, altura, na frente do corpo], medido do pé do jogador.
"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

import pessoas_interno16 as pi
import rig6
from ep16 import BASE, EP, FANTASMA, IMG, ciclo, passos
from rig6 import CX, H, PE, W, figura, interp

LADOS = 'bcll'
D = dict(ln=15, hd=-9, pd=(27, 14, 42), pe=(-7, 15, 34), bd=(24, 15, 58, 0), be=(40, 27, 58, 4))
SEG = dict(ln=9, hd=-4, pd=(17, 13, 30), pe=(-8, 13, 27), bd=(34, 12, 74, 22), be=(34, 12, 74, 22))      # bola nas duas mãos
GUARDA = dict(ln=17, hd=-14, pd=(28, 24, 50), pe=(18, 24, 48), bd=(56, 48, 34, 0), be=(56, 48, 34, 0))


def espelha(p):
    """Troca o lado direito pelo esquerdo."""
    q = dict(p)
    for a, b in (('pd', 'pe'), ('bd', 'be')):
        q[a], q[b] = p.get(b, rig6.PAD[b]), p.get(a, rig6.PAD[a])
    for k in ('rl', 'tw', 'hy', 'yw'):
        if k in q:
            q[k] = -q[k]
    return q


def linha(chaves, n):
    """n quadros ao longo das poses-chave, com aceleração suave entre elas."""
    o = []
    for i in range(n):
        t = i / (n - 1) * (len(chaves) - 1)
        k = min(int(t), len(chaves) - 2)
        f = t - k
        o.append(interp(chaves[k], chaves[k + 1], f * f * (3 - 2 * f)))
    return o


def mao_quica(f):
    """0 = mão em cima da bola; .5 = bola no chão. A mão acompanha a descida e espera a volta."""
    return .5 - .5 * math.cos(math.tau * min(f, 1 - f) * 1.6) if min(f, 1 - f) < .3125 else 1


def drible():
    q = []
    for i in range(8):
        f = i / 8
        m = mao_quica(f)
        q.append({**interp(D, {**D, 'ln': 18, 'bd': (15, 14, 26, 0)}, m), 'tw': 4 - 5 * m, 'hy': 8})
    return q


def corrida():
    q = []
    for i, p in enumerate(passos(True)):
        m = mao_quica(i / 8)
        q.append({**p, 'ln': 20, 'hd': -10, 'ar': 0, 'bd': tuple(a + (b - a) * m for a, b in zip((42, 17, 60, 0), (30, 16, 22, 0)))})
    return q


def crossover():
    a = {**D, 'rl': 8, 'tw': -8}
    m = dict(ln=22, hd=-14, pd=(20, 27, 44), pe=(16, 27, 44), bd=(28, 4, 26, 26), be=(28, 4, 26, 26))
    return linha([a, {**a, 'rl': 12, 'bd': (24, 4, 24, 22)}, m, {**espelha(a), 'rl': -12, 'be': (24, 4, 24, 22)}, espelha(a)], 7)


def entre_pernas():
    a = {**D, 'tw': -6}
    m = dict(ln=25, hd=-16, tw=14, pd=(-30, 13, 28), pe=(47, 13, 46), bd=(4, 2, 16, 26), be=(6, 6, 24, 30))
    return linha([a, {**m, 'bd': (14, 3, 20, 20)}, m, {**m, 'be': (-4, 8, 26, 26)}, espelha(a)], 8)


def giro():
    q = []
    for i in range(8):
        k = i / 7
        p = interp({**D, 'ln': 13}, {**D, 'ln': 12, 'pd': (12, 9, 22), 'pe': (-20, 10, 46), 'bd': (30, 12, 70, 18), 'be': (30, 34, 40, 0)}, math.sin(k * math.pi))
        q.append({**p, 'yw': -360 * k})
    return q


def arremesso():
    baixo = dict(ln=14, hd=-12, pd=(34, 10, 58), pe=(30, 10, 56), bd=(38, 11, 82, 22), be=(38, 12, 82, 22))
    peito = dict(ln=8, hd=-14, pd=(24, 9, 42), pe=(20, 9, 40), bd=(74, 11, 92, 18), be=(70, 12, 92, 18))
    testa = dict(ln=2, hd=-14, pd=(10, 8, 16), pe=(6, 8, 14), bd=(122, 8, 74, 8), be=(114, 13, 78, 20))
    solta = dict(ln=-1, hd=-16, pd=(3, 7, 6), pe=(-3, 7, 8), bd=(157, 6, 10, 2), be=(136, 16, 38, 12))
    segue = dict(ln=1, hd=-16, pd=(4, 8, 10), pe=(-4, 8, 16), bd=(150, 5, -8, 0), be=(108, 18, 34, 4))
    return [SEG, baixo, peito, testa, interp(testa, solta, .55), solta, segue, {**BASE, 'ln': 6, 'pd': (16, 10, 28), 'pe': (12, 10, 26), 'bd': (96, 8, 16, 0)}]


def bandeja():
    p1 = dict(ln=16, hd=-8, pd=(48, 7, 36), pe=(-34, 7, 26), bd=(44, 10, 78, 20), be=(44, 12, 78, 22))
    p2 = dict(ln=13, hd=-10, pd=(-30, 7, 22), pe=(46, 7, 34), bd=(58, 9, 86, 18), be=(56, 12, 82, 22))
    sobe = dict(ln=4, hd=-16, pd=(72, 8, 88), pe=(-12, 7, 10), bd=(112, 8, 58, 8), be=(84, 16, 70, 16))
    alto = dict(ln=0, hd=-20, pd=(66, 8, 84), pe=(-16, 7, 16), bd=(166, 5, 6, 0), be=(62, 24, 60, 6))
    solta = {**alto, 'pd': (46, 8, 60), 'bd': (158, 5, -14, 0)}
    cai = dict(ln=14, hd=-8, pd=(30, 12, 56), pe=(18, 12, 48), bd=(60, 20, 40, 0), be=(30, 24, 40, 0))
    return [p1, interp(p1, p2, .5), p2, sobe, alto, solta, interp(solta, cai, .5), cai]


def enterrada():
    junta = dict(ln=24, hd=-14, pd=(46, 11, 74), pe=(38, 11, 70), bd=(30, 12, 78, 22), be=(30, 12, 78, 22))
    sai = dict(ln=8, hd=-18, pd=(60, 8, 70), pe=(-22, 8, 16), bd=(96, 12, 66, 12), be=(80, 14, 66, 14))
    arma = dict(ln=-9, hd=-10, tw=16, pd=(76, 14, 98), pe=(-26, 12, 60), bd=(188, 20, 44, 0), be=(84, 32, 26, 0))
    estica = dict(ln=-3, hd=-14, tw=6, pd=(58, 12, 84), pe=(-20, 10, 48), bd=(172, 9, 8, 0), be=(70, 30, 30, 0))
    crava = dict(ln=14, hd=-2, tw=-8, pd=(40, 14, 66), pe=(26, 14, 70), bd=(138, 6, 12, 0), be=(50, 34, 40, 0), exp='G')
    pendura = dict(ln=3, hd=-6, pd=(24, 11, 44), pe=(14, 11, 52), bd=(170, 6, 6, 2), be=(166, 12, 14, 4), exp='G')
    balanca = {**pendura, 'ln': -8, 'pd': (46, 12, 60), 'pe': (38, 12, 64)}
    pousa = dict(ln=30, hd=-14, pd=(52, 20, 84), pe=(44, 20, 80), bd=(26, 32, 30, 0), be=(26, 32, 30, 0))
    return [junta, sai, arma, interp(arma, estica, .6), estica, crava, pendura, balanca, pousa]


def desloca():
    q = []
    for i in range(6):
        f = math.sin(math.tau * i / 6)
        q.append({**GUARDA, 'rl': f * 4, 'pd': (26, 20 + 9 * f, 48 - 8 * f), 'pe': (18, 20 - 9 * f, 48 + 8 * f), 'bd': (56 + 8 * f, 46, 34, 0), 'be': (56 - 8 * f, 46, 34, 0)})
    return q


def bloqueio():
    ag = {**GUARDA, 'pd': (40, 16, 72), 'pe': (34, 16, 70), 'bd': (20, 26, 40, 0), 'be': (20, 26, 40, 0)}
    ar = dict(ln=2, hd=-22, pd=(18, 9, 40), pe=(-10, 9, 36), bd=(172, 10, 4, 0), be=(150, 20, 16, 0), exp='G')
    bate = {**ar, 'ln': 12, 'bd': (128, 6, 6, 0), 'be': (110, 26, 20, 0)}
    return linha([GUARDA, ag, ar, ar, bate, GUARDA], 8)


def roubo():
    a = dict(ln=30, hd=-20, tw=-26, pd=(44, 13, 50), pe=(-26, 14, 26), bd=(66, 6, 6, 8), be=(-6, 26, 44, 0))
    b = {**a, 'tw': -46, 'bd': (48, -10, 8, 22)}
    return linha([GUARDA, a, a, b, GUARDA], 7)


def comemora():
    a = {**BASE, 'pd': (20, 13, 36), 'pe': (16, 13, 34), 'bd': (40, 12, 100, 10), 'be': (40, 12, 100, 10), 'exp': 's'}
    b = {**BASE, 'ln': -8, 'hd': -12, 'pd': (4, 11, 8), 'pe': (-2, 11, 8), 'bd': (166, 14, 22, 0), 'be': (40, 20, 96, 10), 'exp': 'G'}
    return [interp(a, b, (1 - math.cos(math.tau * i / 8)) / 2) | {'exp': 's' if i in (0, 1, 7) else 'G'} for i in range(8)]


def derrota():
    a = {**BASE, 'ln': 34, 'hd': 26, 'pd': (24, 13, 36), 'pe': (20, 13, 34), 'bd': (30, 10, 12, 0), 'be': (30, 10, 12, 0), 'exp': 'd'}
    return linha([BASE | {'exp': 'd'}, {**a, 'ln': 20}, a, {**a, 'ln': 30, 'hd': 30}, a], 7)


def cabeca():
    """Mão na cabeça, sem acreditar no que viu."""
    a = {**BASE, 'ln': -6, 'hd': -8, 'bd': (118, 40, 118, 26), 'be': (118, 40, 118, 26), 'exp': 'G'}
    return linha([BASE, a, {**a, 'hd': 6, 'rl': 5}, {**a, 'hd': -4, 'rl': -5}, a], 7)


def passe():
    a = {**SEG, 'bd': (58, 10, 96, 20), 'be': (58, 10, 96, 20)}
    b = {**SEG, 'ln': 16, 'pd': (34, 9, 30), 'pe': (-20, 9, 16), 'bd': (88, 5, 4, 4), 'be': (88, 5, 4, 4)}
    return linha([SEG, a, a, b, b, BASE], 7)


def corre_def():
    return [{**p, 'ar': 0} for p in passos(True)]


# ação: (quadros, bola). bola: 'quicaD'/'quicaE' quica na mão, 'mao' vai na mão direita, 'duas' nas duas, até o quadro indicado
ATAQUE = {
    'segura': (ciclo(SEG, {**SEG, 'ln': 13, 'hy': 14}, 6), 'duas', 99),
    'drible': (drible(), 'quicaD', 99),
    'dribleE': ([espelha(p) for p in drible()], 'quicaE', 99),
    'corrida': (corrida(), 'quicaD', 99),
    'corridaE': ([espelha(p) for p in corrida()], 'quicaE', 99),
    'crossover': (crossover(), 'troca', 99),
    'pernas': (entre_pernas(), 'troca', 99),
    'giro': (giro(), 'mao', 99),
    'arremesso': (arremesso(), 'duas', 5),
    'bandeja': (bandeja(), 'mao', 5),
    'enterrada': (enterrada(), 'mao', 5),
}
DEFESA = {
    'guarda': (ciclo(GUARDA, {**GUARDA, 'ln': 21, 'bd': (60, 44, 44, 0)}, 6), None, 0),
    'desloca': (desloca(), None, 0),
    'corre': (corre_def(), None, 0),
    'bloqueio': (bloqueio(), None, 0),
    'roubo': (roubo(), None, 0),
    'comemora': (comemora(), None, 0),
    'derrota': (derrota(), None, 0),
    'cabeca': (cabeca(), None, 0),
    'passe': (passe(), 'duas', 3),
}
# No treino da CCA só entram os gestos que a lembrança mostra.
TREINO = {k: ATAQUE[k] for k in ('drible', 'corrida', 'arremesso', 'enterrada')}

U16 = pi.PERSONAGENS['u16'][1]
PRESO = pi.detento('#6f4c3c', '#231c20', 'crespo', z=1.13, alt=1.05, zc=1.0, c='#b07a50', manga='#6f4c3c', ante='#6f4c3c', pn='#474f60',
                   sap='#b9b4a6', punho='#c4beb0', barba='#2b2022', sob='#1d1719', olho='#2f211c', aba=True, cinto='#5a4638', vol=.7)
T17 = {**FANTASMA, 'c': '#5a6068', 'manga': FANTASMA['pele'], 'ante': FANTASMA['pele'], 'pn': '#2e333d', 'sap': '#c8c8c0', 'mask': None, 'balaclava': None,
       'gola_alta': None, 'amas': None, 'luva': None, 'punho': '#a33a3e', 'cargo': None, 'bota': False, 'z': 1.0, 'alt': .2, 'mao': 1}
AGENTE = dict(pele='#b98a6c', h='#3a2c2a', tipo='curto', c='#5a6068', manga='#5a6068', ante='#b98a6c', pn='#2e333d', sap='#c8c8c0', bota=False, aba=True, cinto='#23262e', z=1.02, alt=.3, olho='#33302c')
# O rosto do instrutor não volta à memória: fica na sombra do boné.
INSTRUTOR = dict(pele='#4a3a38', h='#17151b', tipo='curto', bone='#1f2229', c='#23262e', manga='#2b2f39', ante='#2b2f39', pn='#1c1e26', sap='#d0cfc4', bota=False,
                 aba=True, cinto='#8b2f38', risca='#8f959c', z=1.14, alt=.9, olho='#2a2224', sob='#2a2224')


def bola_do_quadro(spec, pose, lado, modo, i, n):
    j = rig6.pontos(pose, spec.get('z', 1), spec.get('alt', 0))
    d, e = j['md'], j['me']
    if modo in ('quicaD', 'quicaE'):
        m = d if modo[-1] == 'D' else e
        s = 1 if modo[-1] == 'D' else -1
        f = i / n
        u, v, w = m[0] + 2.5, m[1] + s * 1.5, max(4.5, 4.5 + (m[2] - 7.5) * abs(math.cos(math.pi * f)) ** 1.25)
    elif modo == 'troca':
        f = i / (n - 1)
        u, v = d[0] + (e[0] - d[0]) * f + 1, d[1] + (e[1] - d[1]) * f
        w = 4.5 + (d[2] * (1 - f) + e[2] * f - 6) * abs(1 - 2 * f) ** .8
    elif modo == 'mao':
        c = j['cd']
        k = (d - c) / max(.1, float(((d - c) ** 2).sum()) ** .5)
        u, v, w = d + k * 4
        if w < 24:   # ainda embaixo: as duas mãos seguram
            u, v, w = (d + e) / 2 + (3, 0, 1)
    else:
        u, v, w = (d + e) / 2 + ((3.4, 0, 1.5) if (d[2] + e[2]) / 2 < 34 else (1.5, 0, 5))
    a = math.radians(rig6.VIS[lado] + pose.get('yw', 0))
    c, s = math.cos(a), math.sin(a)
    x, y, frente = u * c - v * s, w - (u * s + v * c) * .42, u * s + v * c
    return [round(x), round(max(4, y)), 1 if frente > -.6 else 0]


def atlas(arquivo, spec, acoes):
    folha = Image.new('RGBA', (max(len(a[0]) for a in acoes.values()) * W, len(acoes) * H * 4))
    dados, bola = {}, {}
    for linha_, (nome, (quadros, modo, ate)) in enumerate(acoes.items()):
        dados[nome] = [arquivo, len(quadros), linha_ * 4]
        if modo:
            bola[nome] = []
        for k, lado in enumerate(LADOS):
            marcas = []
            for i, p in enumerate(quadros):
                q = Image.fromarray(figura(spec, lado, p))
                b = bola_do_quadro(spec, p, lado, modo, i, len(quadros)) if modo and i <= ate else None
                if k == 3:
                    q = ImageOps.mirror(q)
                    if b:
                        b[0] = -b[0]
                folha.paste(q, (i * W, (linha_ * 4 + k) * H))
                marcas.append(b)
            if modo:
                bola[nome].append([m for m in marcas if m])
    folha.save(IMG / (arquivo + '.png'), optimize=True)
    return dados, bola


def bola():
    """Bola gasta, quatro quadros de rotação. Em cima, 11 x 11 para o jogo; embaixo, 25 x 25 para os planos fechados."""
    im = Image.new('RGBA', (100, 36))
    for tam, y0 in ((11, 0), (25, 11)):
        for q in range(4):
            c = (tam - 1) / 2
            r = tam / 2 - .6
            for y in range(tam):
                for x in range(tam):
                    u, v = (x - c) / r, (y - c) / r
                    n = u * u + v * v
                    if n > 1.12:
                        continue
                    if n > (.72 if tam == 11 else .86):
                        im.putpixel((q * tam + x, y0 + y), (38, 22, 26, 255))
                        continue
                    z = math.sqrt(max(0, 1 - n))
                    a = q * math.pi / 4
                    p, s = u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)
                    luz = -.45 * u - .62 * v + .55 * z
                    cor = (196, 108, 62) if luz > .62 else (164, 82, 48) if luz > .2 else (118, 56, 42)
                    f = .17 if tam == 11 else .075
                    if abs(p) < f or abs(s) < f or (tam > 11 and abs(abs(p) - .62 - .2 * s * s) < .06):
                        cor = tuple(int(k * .45) for k in cor)
                    im.putpixel((q * tam + x, y0 + y), cor + (255,))
    im.save(IMG / 'bola16.png', optimize=True)


def main():
    rig6.cabeca = pi.rosto_interno
    pi.CABECA = CAB
    bola()
    elenco, bolas = {}, {}
    for nome, arq, spec, partes in (('q16', '17-basquete', U16, (ATAQUE, DEFESA)), ('preso16', 'presidiario-basquete', PRESO, (ATAQUE, DEFESA)),
                                    ('t16', '17-treino', T17, (TREINO,)), ('inst16', 'instrutor-treino', INSTRUTOR, (TREINO,))):
        elenco[nome], bolas[nome] = {}, {}
        for sufixo, acoes in zip(('-ataque16', '-defesa16') if len(partes) > 1 else ('16',), partes):
            d, b = atlas(arq + sufixo, spec, acoes)
            elenco[nome].update(d)
            bolas[nome].update(b)
    # fora da quadra: o presidiário com a bola parada na mão; os agentes do treino
    d, _ = atlas('presidiario16', PRESO, {'parado': (ciclo(BASE, {**BASE, 'ln': 3, 'hd': -9}, 6), None, 0), 'andando': (passos(False), None, 0),
                                          'conversando': (pi.varre(BASE, pi.FALA, {**pi.FALA, 'tw': -10, 'bd': (38, 21, 76, 31), 'exp': 's'}, BASE), None, 0)})
    elenco['preso16'].update(d)
    # Na espera, ele quica a bola sozinho. Aqui a bola já vai desenhada na folha.
    ped, marcas = atlas('_tmp16', PRESO, {'quicando': ATAQUE['drible']})
    folha, base = Image.open(IMG / '_tmp16.png').convert('RGBA'), Image.open(IMG / 'presidiario16.png').convert('RGBA')
    bl = Image.open(IMG / 'bola16.png').convert('RGBA')
    nova = Image.new('RGBA', (max(folha.width, base.width), base.height + 320))
    nova.paste(base, (0, 0))
    for k in range(4):
        for i, (x, y, f) in enumerate(marcas['quicando'][k]):
            q = Image.new('RGBA', (W, H))
            corpo = folha.crop((i * W, k * H, i * W + W, k * H + H))
            b = bl.crop((i // 2 * 11, 0, i // 2 * 11 + 11, 11))
            pos = (CX + x - 5, PE - y - 5)
            for im in (corpo, b) if f else (b, corpo):
                q.alpha_composite(im, pos if im is b else (0, 0))
            nova.paste(q, (i * W, base.height + k * H))
    nova.save(IMG / 'presidiario16.png', optimize=True)
    (IMG / '_tmp16.png').unlink()
    elenco['preso16']['quicando'] = ['presidiario16', 8, 12]
    chuta = dict(ln=-12, hd=6, tw=-20, pd=(74, 9, 12), pe=(-6, 9, 14), bd=(-30, 30, 30, 0), be=(50, 30, 40, 0))
    raq = dict(ln=6, tw=34, pd=(16, 18, 26), pe=(-14, 18, 22), bd=(20, 60, 30, 0), be=(50, 20, 40, 0))
    d, _ = atlas('agentes-treino16', AGENTE, {
        'parado': (ciclo(BASE, {**BASE, 'ln': 3}, 6), None, 0), 'correndo': (passos(True), None, 0),
        'futebol': (linha([BASE, {**BASE, 'pd': (-44, 9, 60), 'ln': 8}, chuta, {**chuta, 'pd': (52, 9, 10)}, BASE], 8), None, 0),
        'tenis': (linha([raq, raq, {**raq, 'tw': -36, 'bd': (88, 20, 6, 14)}, {**raq, 'tw': -44, 'bd': (120, 4, 40, 30)}, raq], 8), None, 0),
        'nadando': (__import__('ep16').natacao(), None, 0)})
    elenco['ag16'] = d
    j = lambda v: json.dumps(v, separators=(',', ':'), ensure_ascii=False)
    s = '// Gerado por atelie/basquete16.py. Não edite à mão.\nObject.assign(SPRITES16, {\n' + ''.join(f'  {n}: {j(v)},\n' for n, v in elenco.items()) + '});\n'
    s += '// Lugar da bola em cada quadro, por direção: [x, altura, na frente do corpo]. Depois do último, a bola já saiu da mão.\nconst BOLA_NA_MAO16 = {\n' + ''.join(f'  {n}: {j(v)},\n' for n, v in bolas.items()) + '};\n'
    (EP / 'dados-basquete.js').write_text(s, encoding='utf-8')


CAB = rig6.cabeca
if __name__ == '__main__':
    main()
