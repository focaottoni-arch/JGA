"""Base dos geradores: pincéis, paletas, luz e molde oficiais do ateliê. Nada aqui grava no jogo."""
import sys, json, math, re, hashlib, unicodedata, colorsys
from pathlib import Path
from random import Random

JOGO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(JOGO / 'atelie')) if str(JOGO / 'atelie') not in sys.path else None
import numpy as np
from PIL import Image, ImageDraw
from pincel16 import *          # Tela, paletas de 5 tons, letras de placa, contorno
import pixel, rig6

PALETAS = dict(madeira=MAD, madeira_escura=MDE, aco=FER, ferro=FES, pedra=PED, creme=CRE, verde=VER, vermelho=VRM, azul=AZU, amarelo=AMA, laranja=LAR, roxo=ROX, turquesa=TEA, folha=FOL, folha_fria=FO2, barro=TRR, papel=PAP)
NOME_PALETA = dict(madeira='Madeira clara', madeira_escura='Madeira escura', aco='Aço', ferro='Ferro escuro', pedra='Pedra', creme='Creme', verde='Verde de repartição', vermelho='Vermelho', azul='Azul', amarelo='Amarelo', laranja='Laranja', roxo='Roxo', turquesa='Azul-verde', folha='Folha quente', folha_fria='Folha fria', barro='Barro', papel='Papel')
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')


def slug(s): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', str(s)).encode('ascii', 'ignore').decode().lower()).strip('-')[:48] or 'sem-nome'
def cor(v, padrao): return v if isinstance(v, str) and HEX.match(v) else padrao
def num(v, a, b, padrao):
    try: v = float(v)
    except (TypeError, ValueError): return padrao
    return min(b, max(a, v)) if v == v else padrao
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def hexa(c): return '#%02x%02x%02x' % tuple(int(min(255, max(0, round(v)))) for v in c)
def mistura(a, b, k): return hexa([x + (y - x) * k for x, y in zip(rgb(a), rgb(b))])
def sobria(h, teto=.62):
    """segura a saturação: o jogo usa cores sóbrias, com um destaque"""
    r, g, b = [v / 255 for v in rgb(h)]; a, l, s = colorsys.rgb_to_hls(r, g, b); return hexa([v * 255 for v in colorsys.hls_to_rgb(a, min(.9, max(.07, l)), min(s, teto))])
def rampa5(p):
    """paleta de 5 tons: nome de uma oficial ou uma cor #rrggbb. A sombra puxa para o roxo e a luz para o amarelo."""
    if p in PALETAS: return PALETAS[p]
    c = cor(p, '#6f8592'); return [mistura(c, '#1a1024', .70), mistura(c, '#2a1840', .38), c, mistura(c, '#fff6d8', .24), mistura(c, '#fff8e2', .54)]
def chave(*a): return hashlib.sha1(json.dumps(a, sort_keys=True, default=str).encode()).hexdigest()[:20]


BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) + .5) / 16 - .5
def ilumina(rgb_, L, x0=0, y0=0):
    """a mesma luz em degraus, com pontilhado na borda, da prisão do EP. 03"""
    h, w = rgb_.shape[:2]; bx = np.tile(BAYER, (h // 4 + 2, w // 4 + 2))[y0 % 4:, x0 % 4:][:h, :w]; v = L.max(2); k = np.where(v > 0, (np.floor(v * 9 + bx * .8 + .5) / 9) / np.maximum(v, 1e-3), 0)[..., None]
    r = rgb_.astype(np.float32) * L * k; m = r.max(2, keepdims=True); return np.clip(np.where(m > 255, r * 255 / np.maximum(m, 1) + (m - 255) * .25, r), 0, 255).astype(np.uint8)


def salva_png(im, arq, cores=200):
    """PNG com paleta curta, como as folhas do jogo"""
    arq.parent.mkdir(parents=True, exist_ok=True); im = im.convert('RGBA'); a = np.asarray(im)
    if len(np.unique(a.reshape(-1, 4), axis=0)) <= 256: im.quantize(256, method=2, dither=0).save(arq, optimize=True)
    else: im.save(arq, optimize=True)
