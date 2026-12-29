"""EP. 04 · consultório da CCA. Rode: python3 atelie/consultorio18.py
Sai daqui: img/consultorio18.png (sala já iluminada), img/consulta-obj18.png (mesa, cadeiras, porta, instrumentos e aparelhos, um recorte por quadro),
img/edgar-jovem18.png, img/crianca-01-18.png, img/crianca-17-18.png (todos os quadros das animações) e dados-consulta.js.
A mesa, os instrumentos e as mãos usam os mesmos pontos (LUGAR, em consulta18.py)."""
import json, math
from pathlib import Path
from random import Random
import numpy as np
from PIL import Image, ImageDraw
from pincel16 import *
from objetos16 import O
import unidade7, pixel
from consulta18 import tudo, ELENCO, LUGAR, PEGA, EDGAR_J, DESENHO, V_, nrm
from elenco18 import q as fig

EP = Path(__file__).resolve().parents[1] / 'temporada-2/ep-04-a-fuga'
W, H, FH = 460, 240, 84
SALA = (24, 108, 436, 228)                      # chão
EDGAR, CRIANCA, CHAO = 190, 266, 178            # âncora de cada um e altura dos pés
MESA = (201, 254); PORTA = 384
rng = Random(1804); t = Tela(W, H, '#0d0b14'); luz = np.zeros((H, W, 3), np.float32) + np.array([.6, .66, .74], np.float32)
BRA = rampa('4d5a68 7f909c a9b9c0 cbd7d8 eaf0ea'); CHA = rampa('43505c 66757f 83939a 97a6aa b3c0c0'); CIN = rampa('26303c 3c4a58 566776 758995 9bb0b8')


def lampada(x, y, r, c, f, ey=.66):
    Y, X = np.mgrid[0:H, 0:W]; k = np.clip(1 - np.hypot((X - x) / r, (Y - y) / (r * ey)), 0, 1) ** 1.35; luz[:] += k[..., None] * np.array([v / 255 * f for v in hx(c)], np.float32)
def escurece(x0, y0, x1, y1, k): luz[max(0, y0):y1, max(0, x0):x1] *= k


BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) + .5) / 16 - .5
def ilumina(rgb, L, x0=0, y0=0):   # a mesma luz em degraus do prédio do EP. 03
    h, w = rgb.shape[:2]; bx = np.tile(BAYER, (h // 4 + 2, w // 4 + 2))[y0 % 4:, x0 % 4:][:h, :w]; v = L.max(2); k = np.where(v > 0, (np.floor(v * 9 + bx * .8 + .5) / 9) / np.maximum(v, 1e-3), 0)[..., None]
    r = rgb.astype(np.float32) * L * k; m = r.max(2, keepdims=True); return np.clip(np.where(m > 255, r * 255 / np.maximum(m, 1) + (m - 255) * .25, r), 0, 255).astype(np.uint8)


def sala():
    x0, y0, x1, y1 = SALA; w = x1 - x0; y = y0 - FH
    for j, yy in enumerate(range(y0, y1, 12)):      # piso vinílico claro, em placas grandes
        for i, x in enumerate(range(x0 - (j % 2) * 12, x1, 24)):
            a, b = max(x0, x), min(x1, x + 24); c = CHA[2] if rng.random() < .7 else CHA[3]; t.r(a, yy, b - a, 12, c); t.r(a, yy, b - a, 1, CHA[3]); t.r(b - 1, yy, 1, 12, CHA[1]); t.r(a, yy + 11, b - a, 1, CHA[1])
            for _ in range(2): t.r(a + rng.randrange(max(1, b - a - 3)), yy + 2 + rng.randrange(8), rng.randint(1, 3), 1, rng.choice([CHA[1], CHA[4]]))
    t.r(x0, y, w, FH, BRA[2]); t.r(x0, y, w, 4, CIN[1]); t.r(x0, y + 4, w, 1, CIN[3])
    for i, x in enumerate(range(x0, x1, 52)): t.r(x, y + 5, 51, 43, BRA[3]); t.r(x, y + 5, 51, 1, BRA[4]); t.r(x + 51, y + 5, 1, 43, BRA[1]); [t.p(x + a, y + b, BRA[1]) for a in (3, 47) for b in (8, 44)]
    t.r(x0, y + 48, w, 5, TEA[2]); t.r(x0, y + 48, w, 1, TEA[3]); t.r(x0, y + 52, w, 1, TEA[1])
    for yy in range(y + 53, y0 - 6, 7):
        for x in range(x0, x1, 9): a = min(8, x1 - x); t.r(x, yy, a, 6, BRA[3]); t.r(x, yy, a, 1, BRA[4]); t.r(x + a - 1, yy, 1, 6, BRA[2])
    t.r(x0, y0 - 6, w, 6, CIN[2]); t.r(x0, y0 - 6, w, 1, CIN[4]); t.r(x0, y0 - 1, w, 1, CIN[0])
    for a, b in ((x0 - 8, x0), (x1, x1 + 8)): t.r(a, y - 6, b - a, y1 - y + 14, '#1d2430'); t.r(b - 1 if a < x0 else a, y, 1, y1 - y, CIN[2])
    t.r(x0 - 8, y - 6, w + 16, 6, '#1d2430'); t.r(x0 - 8, y1, w + 16, 8, '#1d2430'); t.r(x0, y1, w, 1, CIN[2])
    # faixa no chão até a cadeira
    t.r(PORTA - 3, y0 + 2, 6, 74, TEA[2]); t.r(PORTA - 3, y0 + 2, 1, 74, TEA[3]); t.r(300, y0 + 70, PORTA - 297, 6, TEA[2]); t.r(300, y0 + 70, PORTA - 300, 1, TEA[3])


def parede():
    y = SALA[1]
    # painel de imagens iluminado, gráfico do ritmo, tabela de letras, régua de altura e avisos
    X = 150; t.r(X, y - 75, 74, 34, CIN[0]); t.r(X + 2, y - 73, 70, 30, '#dff0f0'); [t.r(X + 1 + i * 24, y - 73, 1, 30, CIN[1]) for i in (1, 2)]; t.r(X + 6, y - 69, 14, 22, '#33516a'); t.el(X + 8, y - 66, 10, 9, '#9fc4d0'); t.r(X + 12, y - 58, 2, 9, '#9fc4d0'); [t.r(X + 9, y - 56 + i * 2, 8, 1, '#7fa8ba') for i in range(4)]
    t.r(X + 30, y - 69, 14, 22, '#33516a'); [t.l([(X + 33 + i * 3, y - 50), (X + 32 + i * 3, y - 60), (X + 33 + i * 3, y - 65)], '#9fc4d0') for i in range(4)]; t.r(X + 33, y - 52, 9, 4, '#9fc4d0'); [t.l([(X + 52, y - 64 + i * 6), (X + 57, y - 64 + i * 6), (X + 59, y - 67 + i * 6), (X + 61, y - 62 + i * 6), (X + 68, y - 64 + i * 6)], '#3c6f86') for i in range(3)]
    X = 238; t.r(X, y - 76, 24, 34, CONTORNO); t.r(X + 1, y - 75, 22, 32, PAP[3]); t.r(X + 1, y - 75, 22, 1, PAP[4]); t.texto(X + 10, y - 72, 'E', FES[0]); [t.r(X + 6 + i * 5, y - 64, 3, 3, FES[1]) for i in range(3)]; [t.r(X + 5 + i * 4, y - 58, 2, 2, FES[1]) for i in range(4)]; [t.r(X + 5 + i * 3, y - 53, 1, 1, FES[1]) for i in range(5)]; t.r(X + 4, y - 48, 16, 1, VRM[3])
    X = 346; t.r(X, y - 66, 7, 60, MAD[3]); t.r(X, y - 66, 1, 60, MAD[4]); [t.r(X + 2, y - 64 + i * 4, 5 if i % 5 == 0 else 3, 1, MDE[0]) for i in range(15)]; t.r(X - 3, y - 44, 13, 3, FER[3]); t.r(X - 3, y - 44, 13, 1, FER[4])
    X = 278; t.r(X, y - 76, 54, 34, MDE[1]); t.r(X + 2, y - 74, 50, 30, '#8a9c96'); t.r(X, y - 76, 54, 1, MDE[4])
    for a, b, w, h, R in ((5, 4, 12, 14, PAP), (20, 5, 14, 9, BRA), (20, 17, 12, 10, PAP), (37, 4, 12, 17, AZU), (5, 21, 11, 7, AMA)): t.r(X + a, y - 76 + b, w, h, R[3]); [t.r(X + a + 2, y - 73 + b + i * 3, w - 4 - i % 2 * 2, 1, R[1]) for i in range((h - 3) // 3)]; t.p(X + a + w // 2, y - 76 + b, VRM[3])
    t.placa(PORTA, y - 82, 'EXAMES', TEA); X = PORTA - 18; t.r(X - 4, y - 66, 44, 66, CIN[0]); t.r(X - 3, y - 65, 42, 65, CIN[3]); t.r(X - 3, y - 65, 42, 1, CIN[4]); t.r(X, y - 62, 36, 62, '#10131d')   # vão da porta
    t.r(X, y - 62, 36, 40, '#1b2433'); t.r(X, y - 22, 36, 22, '#232f3f'); [t.r(X + 8 * i, y - 22, 1, 22, '#1a2331') for i in range(5)]; t.r(PORTA + 24, y - 40, 6, 9, CIN[1]); t.r(PORTA + 26, y - 38, 2, 2, '#7fd8a0')


def movel(n, x, y, k=0): o = O[n]; q = o['q'][k]; t.im.alpha_composite(q, (x - o['pe'][0], y - o['pe'][1])); (o['base'] and k == 0) and escurece(x - o['base'][0] // 2 + 2, y - 2, x + o['base'][0] // 2 + 6, y + 5, .7)


def porta(k):   # corre para o lado, em 7 quadros; k = 0 fechada
    f = Tela(44, 70); d = round((k / 6) ** 1.0 * 33); g = Tela(36, 62); g.r(0, 0, 36, 62, BRA[2]); g.r(0, 0, 36, 1, BRA[4]); g.r(0, 0, 1, 62, BRA[4]); g.r(35, 0, 1, 62, BRA[0]); g.r(7, 7, 22, 20, CIN[1]); g.r(8, 8, 20, 18, AZU[3]); g.l([(11, 23), (22, 9)], '#dfeef0'); g.l([(14, 23), (25, 9)], AZU[4]); g.r(0, 34, 36, 4, TEA[2]); g.r(0, 34, 36, 1, TEA[3]); g.r(3, 42, 2, 12, FER[1]); g.r(3, 42, 1, 12, FER[4]); g.r(0, 56, 36, 6, FER[2]); g.r(0, 56, 36, 1, FER[4]); f.im.alpha_composite(g.im.crop((0, 0, 36 - d, 62)), (4 + d, 4)); return f.im


def cadeira(lado, crianca):
    s = pixel.Des(44, 56); b = 50; al = 9; m = (lambda x: x) if lado > 0 else (lambda x: 43 - x); c, f = ('#3f7480', '#5d6873') if crianca else ('#39424f', '#596370')
    if crianca:
        for x in (11, 24): s.lin([(m(x), b - al + 1), (m(x + (1 if x > 20 else -1)), b)], 2, f)
        s.lin([(m(9), b - al - 16), (m(10), b - al)], 2.4, f); s.pol([(m(7), b - al - 17), (m(11), b - al - 17), (m(12), b - al - 4), (m(8), b - al - 4)], c); s.pol([(m(8), b - al), (m(26), b - al), (m(27), b - al + 3.6), (m(9), b - al + 3.6)], c)
    else:
        s.lin([(m(17), b - al + 3), (m(17), b - 3)], 2.6, f); s.lin([(m(10), b - 1), (m(24), b - 1)], 2.2, f); s.lin([(m(12), b - 3), (m(17), b - 4)], 1.6, f); s.lin([(m(9), b - al - 8), (m(10), b - al + 2)], 2, f); s.pol([(m(6), b - al - 21), (m(10), b - al - 22), (m(12), b - al - 6), (m(8), b - al - 5)], c); s.pol([(m(8), b - al - .5), (m(25), b - al - .5), (m(26), b - al + 4), (m(9), b - al + 4)], c); s.lin([(m(12), b - al - 7), (m(20), b - al - 7)], 1.8, '#2b323c')
    return Image.fromarray(s.fim(cor='#1e1626'))


def mesa():
    w = MESA[1] - MESA[0]; f = Tela(w + 6, 62); y = 24; f.caixa(3, y, w, 15, 16, MDE, Random(5), MDE); f.r(3, y + 14, w, 1, MAD[4]); f.r(3, y + 15, w, 2, MDE[0])
    f.painel(6, y + 19, 17, 5, MDE); f.painel(6, y + 25, 17, 5, MDE); [f.r(12, a, 5, 1, AMA[3]) for a in (y + 21, y + 27)]; f.r(26, y + 18, w - 26, 12, MDE[1]); f.r(27, y + 19, w - 28, 10, MDE[2]); f.r(27, y + 19, w - 28, 1, MDE[3])
    f.r(6, y + 2, 25, 11, TEA[1]); f.r(6, y + 2, 25, 1, TEA[2])                                   # forro onde ficam os instrumentos
    f.r(41, y + 2, 9, 7, PAP[1]); f.r(42, y + 1, 9, 7, PAP[3]); [f.r(43, y + 3 + i * 2, 6 - i % 2, 1, PAP[1]) for i in range(3)]; f.r(36, y + 9, 9, 4, PAP[2]); f.r(36, y + 9, 9, 1, PAP[4]); f.r(38, y + 11, 5, 1, AZU[2])
    f.r(50, y - 8, 1, 11, FER[3]); f.r(47, y + 2, 7, 2, FER[1]); f.r(47, y + 2, 7, 1, FER[3]); f.pol([(43, y - 6), (52, y - 10), (54, y - 7), (45, y - 2)], VER[2]); f.l([(43, y - 6), (52, y - 10)], VER[4]); f.l([(45, y - 3), (53, y - 7)], AMA[4])   # luminária
    return f.contorna().im


def na_mesa(n):   # o objeto parado, exatamente onde a mão fecha (e com o mesmo desenho)
    from consulta18 import edgar; E, A = edgar(); p = dict(A['pega_' + n][1][PEGA]); o = {}
    def olho(s, J, pr, add, prof): m = J['md']; dr = dict(lupa=(1, 0, .25), estetoscopio=(1, 0, -.15), termometro=(.35, 0, 1), lanterna=(1, 0, .1), prancheta=(1, 0, 0))[n]; v = V_(*dr); v = v / np.linalg.norm(v); a, b = pr(m), pr(m + v * 6); o['a'] = a[:2]; o['e'] = pr(J['me'])[:2]; o['d'] = nrm((b[0] - a[0], b[1] - a[1]))
    p['obj'] = olho; fig(E, 'l', p, True); s = pixel.Des(84, 80); a, d = o['a'], o['d']
    if n == 'estetoscopio':  # enrolado
        s.eli(a[0] - 1, a[1] - .5, 4.4, 2.6, '#3d6d72'); s.eli(a[0] - 1, a[1] - .5, 2.6, 1.1, TEA[1], linha=0, chapado=1); s.eli(a[0] + 3.4, a[1] + 1, 2, 1.8, '#aeb9c0'); s.px(a[0] + 3, a[1], '#ffffff')
    elif n == 'termometro': s.lin([(a[0] - 4, a[1]), (a[0] + 3, a[1])], 2, '#e9eeea'); s.lin([(a[0] + 3, a[1]), (a[0] + 5, a[1])], 1.3, '#c8494a')
    elif n == 'prancheta': x, y = o['e']; s.pol([(x - 5, y - 4), (x + 6, y - 4), (x + 5, y + 5), (x - 6, y + 5)], '#7b5a40'); s.pol([(x - 3.6, y - 2.6), (x + 4.6, y - 2.6), (x + 3.8, y + 4), (x - 4.6, y + 4)], '#e6e2d0', linha=0, chapado=1); s.lin([(x - 1.6, y - 4), (x + 2, y - 4)], 1.5, '#9aa4a8', linha=0); [s.lin([(x - 2.6, y - 1 + i * 2), (x + 3, y - 1 + i * 2)], .8, '#8f9aa0', linha=0) for i in range(3)]
    else: DESENHO[n](s, a, nrm((1, .1)), {}, None, **({'acesa': 0} if n == 'lanterna' else {}))
    return Image.fromarray(s.fim(cor='#1e1626')), [float(v) for v in a]


def gera():
    sala(); parede(); Y = SALA[1]
    lampada(228, 150, 170, '#f4f6ea', .62, .6); lampada(228, 172, 84, '#fff0cc', .34, .5); lampada(86, 128, 96, '#dcf0f2', .34, .7); lampada(PORTA, 124, 70, '#e6f0f0', .34, .8); lampada(188, 48, 56, '#e8ffff', .36, .6); lampada(300, 44, 60, '#e8f4f4', .22, .6); lampada(248, 158, 40, '#ffe3a4', .34, .55)
    for x in (110, 228, 330): lampada(x, 26, 54, '#f2fbff', .5, .5); t.r(x - 20, 24, 40, 5, CIN[1]); t.r(x - 19, 25, 38, 3, '#f4fbf4'); t.r(x - 19, 28, 38, 1, '#c4d8d8')
    escurece(SALA[0], Y, SALA[2], Y + 5, .78); escurece(SALA[0], Y, SALA[0] + 5, SALA[3], .84); escurece(SALA[2] - 5, Y, SALA[2], SALA[3], .84)
    movel('armario-med', 56, Y + 13); movel('arquivo', 100, Y + 12); movel('arquivo2', 316, Y + 12) if 0 else None; movel('soro', 128, Y + 16); movel('pia', 304, Y + 14); movel('costela', 418, Y + 20); movel('biombo', 60, 214); movel('lixeira', 344, Y + 14) if 0 else None
    for x0, x1, y in ((MESA[0] - 1, MESA[1] + 6, CHAO + 1), (EDGAR - 20, EDGAR + 10, CHAO), (CRIANCA - 8, CRIANCA + 20, CHAO)): escurece(x0, y - 3, x1, y + 4, .68)
    fundo = np.asarray(t.im.convert('RGB')); fundo = ilumina(fundo, luz); im = Image.fromarray(fundo).convert('RGB').quantize(200, dither=0); (EP / 'img').mkdir(exist_ok=True); im.save(EP / 'img/consultorio18.png', optimize=True)
    P = {}   # nome: (lista de quadros, x do canto, y do canto)
    def poe(n, q, x, y): P[n] = (q, x, y)
    poe('porta', [porta(k) for k in range(7)], PORTA - 22, Y - 66)
    for n, x, y in (('bancada-lab', 196, Y + 13), ('centrifuga', 266, Y + 12)): o = O[n]; poe(n, o['q'], x - o['pe'][0], y - o['pe'][1])
    m = mesa(); poe('mesa', [m], MESA[0] - 3, CHAO + 2 - 55); poe('cadeira-e', [cadeira(1, 0)], EDGAR - 18, CHAO - 50); poe('cadeira-c', [cadeira(-1, 1)], CRIANCA - 26, CHAO - 50); pontos = {}
    for n in LUGAR: im, a = na_mesa(n); b = im.getbbox(); poe(n, [im.crop(b)], EDGAR - 42 + b[0], CHAO - 70 + b[1]); pontos[n] = [round(EDGAR - 42 + a[0], 1), round(CHAO - 70 + a[1], 1)]
    alt = max(max(k.height for k in q) for q, _, _ in P.values()); linhas, x, y, hh, R = [], 0, 0, 0, {}; F = Image.new('RGBA', (512, 512))
    for n, (q, X, Y2) in P.items():
        R[n] = dict(x=X, y=Y2, w=q[0].width, h=q[0].height, q=[])
        for k in q:
            if x + k.width > 512: x = 0; y += hh; hh = 0
            a = np.asarray(k.convert('RGBA')).copy(); L = luz[max(0, Y2):Y2 + k.height, X:X + k.width]; L = np.pad(L, ((k.height - L.shape[0], 0), (0, k.width - L.shape[1]), (0, 0)), mode='edge')
            if n in LUGAR or n.startswith('cad') or n == 'mesa': L = np.broadcast_to(np.maximum(.9, L.reshape(-1, 3).mean(0)), L.shape)
            a[..., :3] = ilumina(a[..., :3], L, X, max(0, Y2)); F.paste(Image.fromarray(a), (x, y)); R[n]['q'].append([x, y]); x += k.width; hh = max(hh, k.height)
    F.crop((0, 0, 512, y + hh)).save(EP / 'img/consulta-obj18.png', optimize=True)
    # folhas dos personagens
    from multiprocessing import Pool
    with Pool(3) as p: prontos = dict(zip(ELENCO, p.map(tudo, ELENCO)))
    D, C = {}, {}
    for nome, arq, dirL in (('edgar_jovem', 'edgar-jovem18', 'l'), ('c01', 'crianca-01-18', 'e'), ('c17', 'crianca-17-18', 'e')):
        T = prontos[nome]; l = []; S = {}
        if nome == 'edgar_jovem': T = {k2: v2 for k, v in T.items() for k2, v2 in ([(k, v), (k[:-1] + 'e', [x[:, ::-1] for x in v])] if k in ('parado_l', 'andando_l') else [(k, v)])}
        for a, qs in T.items():
            base, _, v = a.rpartition('_')
            if base in ('parado', 'andando'): S.setdefault(base, [arq, len(qs), len(l)]); l.append(qs)
            else: S[a] = [arq, len(qs), len(l) - (0 if a in ('despede', 'luz') else 2 if dirL == 'l' else 3)]; l.append(qs)
        A = np.stack([x for qs in l for x in qs]); m = A[..., 3].any(0); ys, xs = np.where(m); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; w, h = int(x1 - x0), int(y1 - y0); n = max(map(len, l)); f = np.zeros((len(l) * h, n * w, 4), np.uint8)
        for j, qs in enumerate(l):
            for i, im in enumerate(qs): f[j * h:j * h + h, i * w:i * w + w] = im[y0:y1, x0:x1]
        Image.fromarray(f).quantize(128, method=2, dither=0).save(EP / f'img/{arq}.png', optimize=True); D[dict(edgar_jovem='edgar18', c01='c0118', c17='c1718')[nome]] = S; C[arq] = [int(x0), int(y0), w, h]; print(arq, f.shape, len(A))
    js = '// Gerado por atelie/consultorio18.py: folhas, recortes e lugares do consultório do EP. 04.\nObject.assign(SPRITES16, ' + json.dumps(D, separators=(',', ':')) + ');\nObject.assign(RECORTE16, ' + json.dumps(C, separators=(',', ':')) + ');\nconst CONSULTA18 = ' + json.dumps(dict(edgar=EDGAR, crianca=CRIANCA, chao=CHAO, porta=PORTA, parede=Y, mesa=MESA, obj=R, mao=pontos, pega=PEGA), separators=(',', ':')) + ';\n'
    (EP / 'dados-consulta.js').write_text(js); print(pontos, F.size, y + hh)


if __name__ == '__main__': gera()
