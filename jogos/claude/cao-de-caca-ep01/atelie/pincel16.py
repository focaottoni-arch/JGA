"""Pincéis, paletas e letras do interior da prisão (EP 03).

Regras de arte, valem para tudo que entra no prédio:
- 1 pixel da arte = 1 pixel do mundo. Nada é esticado nem girado depois de pronto.
- Vista de cima em 3/4, sempre de frente: aparece o tampo e a face virada para a câmera. Nunca de lado torto.
- Cada material tem 5 tons. A sombra puxa para o roxo e a luz para o amarelo, igual aos personagens.
- Contorno escuro de 1 pixel, o mesmo roxo dos personagens.
"""
from random import Random
from PIL import Image, ImageDraw

CONTORNO = (30, 22, 38, 255)
def hx(s): return tuple(int(s[i:i+2], 16) for i in (1, 3, 5))
def rampa(s): return ['#' + c for c in s.split()]
MAD = rampa('2e1c26 54312f 80503a ad7247 d8a468')      # madeira clara
MDE = rampa('231723 3d252b 5c3833 82533f ad7a52')      # madeira escura
FER = rampa('1b1e2e 2d384b 47596b 6f8592 a9bdbc')      # aço
FES = rampa('15161f 232936 343f4e 4c5c6a 74868b')      # ferro escuro
PED = rampa('26253a 3f4157 60647a 8b8e96 bdbbae')      # pedra
CRE = rampa('4a3a44 83695f b39a7d dac6a0 f4e8c6')      # creme
VER = rampa('1b2834 28443f 3d6655 64906b a0bf8c')      # verde de repartição
VRM = rampa('34152a 672336 a03b3e d06849 f0a56d')      # vermelho
AZU = rampa('1b1d3b 2a3a66 3e6292 6096b7 a6d1d2')      # azul
AMA = rampa('4a2a2e 8b5331 c88d3d ecc660 fdeda6')      # amarelo
LAR = rampa('3f1d2b 7a3a30 b8602f e2924a f7c983')      # laranja
ROX = rampa('231a3a 40305f 664c86 9477ab cbb3cf')      # roxo
TEA = rampa('152732 1f4650 2f6d70 559c91 9ccdb2')      # azul-verde
FOL = rampa('16252f 21423c 36663f 628f45 a9c05e')      # folha quente
FO2 = rampa('162a3a 1e4a4f 2f7462 5da878 abd691')      # folha fria
TRR = rampa('3a1f2a 6b3a34 9c5a41 c98658 ebb781')      # barro
PAP = rampa('6b5a5e a79480 d9caa5 f2e9ca fffce8')      # papel
LIVROS = [VRM, AZU, VER, AMA, ROX, TEA, LAR, CRE, TRR]

LETRAS = {}
for bloco in '''A 0110 1001 1111 1001 1001|B 1110 1001 1110 1001 1110|C 0111 1000 1000 1000 0111|D 1110 1001 1001 1001 1110|E 1111 1000 1110 1000 1111|F 1111 1000 1110 1000 1000|G 0111 1000 1011 1001 0111|H 1001 1001 1111 1001 1001|I 1 1 1 1 1|J 0011 0001 0001 1001 0110|L 1000 1000 1000 1000 1111|M 10001 11011 10101 10001 10001|N 1001 1101 1011 1001 1001|O 0110 1001 1001 1001 0110|P 1110 1001 1110 1000 1000|Q 0110 1001 1001 1011 0111|R 1110 1001 1110 1010 1001|S 0111 1000 0110 0001 1110|T 111 010 010 010 010|U 1001 1001 1001 1001 0110|V 1001 1001 1001 1010 0100|X 1001 0110 0110 0110 1001|Z 1111 0001 0110 1000 1111|0 0110 1001 1001 1001 0110|1 01 11 01 01 01|2 1110 0001 0110 1000 1111|3 1110 0001 0110 0001 1110|- 000 000 111 000 000|  00 00 00 00 00'''.split('|'):
    LETRAS[bloco[0]] = bloco[2:].split()
ACENTO = {'Â': ('A', '~'), 'Á': ('A', "'"), 'É': ('E', "'"), 'Ó': ('O', "'"), 'Í': ('I', "'"), 'Ã': ('A', '~'), 'Ç': ('C', ',')}


def largura(t): return sum(len(LETRAS[ACENTO.get(c, (c,))[0]][0]) + 1 for c in t) - 1


class Tela:
    def __init__(self, w, h, cor=None):
        self.im = Image.new('RGBA', (w, h), cor or (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im); self.w, self.h = w, h
    def r(self, x, y, w, h, c):
        if w > 0 and h > 0: self.d.rectangle((x, y, x + w - 1, y + h - 1), c)
    def l(self, pts, c, w=1): self.d.line(pts, c, w)
    def p(self, x, y, c): self.d.point((x, y), c)
    def pol(self, pts, c): self.d.polygon(pts, c)
    def el(self, x, y, w, h, c): self.d.ellipse((x, y, x + w - 1, y + h - 1), c)
    def grao(self, x, y, w, h, c, n, rng, tam=(2, 7), pe=False):
        for _ in range(n):
            t = rng.randint(*tam)
            if pe and h > t: a, b = x + rng.randrange(max(1, w)), y + rng.randrange(max(1, h - t)); self.l([(a, b), (a, b + t)], c)
            elif w > t: a, b = x + rng.randrange(max(1, w - t)), y + rng.randrange(max(1, h)); self.l([(a, b), (a + t, b)], c)
    def frente(self, x, y, w, h, R, rng=None, veio=True):
        self.r(x, y, w, h, R[2]); self.r(x, y + h - max(1, h // 4), w, max(1, h // 4), R[1]); self.r(x + w - 1, y, 1, h, R[1]); self.r(x, y, 1, h, R[3])
        if rng and veio: self.grao(x + 1, y + 1, w - 2, h - 2, R[1], w * h // 60 + 1, rng)
    def topo(self, x, y, w, t, R, rng=None):
        self.r(x, y, w, t, R[3]); self.r(x, y, w, 1, R[2]); self.r(x, y + t - 1, w, 1, R[4]); self.r(x, y, 1, t, R[4])
        if rng: self.grao(x + 2, y + 1, w - 4, t - 2, R[2], w * t // 45 + 1, rng, (3, 9))
    def caixa(self, x, y, w, t, h, R, rng=None, F=None):
        self.topo(x, y, w, t, R, rng); self.frente(x, y + t, w, h, F or R, rng); self.r(x, y + t, w, 1, (F or R)[1])
    def painel(self, x, y, w, h, R, fundo=2):
        self.r(x, y, w, h, R[1]); self.r(x + 1, y + 1, w - 1, h - 1, R[3]); self.r(x + 1, y + 1, w - 2, h - 2, R[fundo])
    def texto(self, x, y, t, c):
        for ch in t:
            b, ac = ACENTO.get(ch, (ch, '')); g = LETRAS[b]
            for j, linha in enumerate(g):
                for i, v in enumerate(linha):
                    if v == '1': self.p(x + i, y + j, c)
            m = len(g[0]) // 2
            if ac == "'": self.p(x + m, y - 2, c); self.p(x + m + (len(g[0]) > 1), y - 3, c)
            if ac == '~': self.p(x + m - 1, y - 2, c); self.p(x + m, y - 3, c); self.p(x + m + 1, y - 2, c)
            if ac == ',': self.p(x + m, y + 5, c); self.p(x + m - 1, y + 6, c)
            x += len(g[0]) + 1
    def placa(self, x, y, t, R=VER, base=None):
        """Placa de metal parafusada na parede. x é o centro."""
        l = largura(t); w = max(l + 12, base or 0); x -= w // 2; self.r(x, y, w, 13, R[0]); self.r(x + 1, y + 1, w - 2, 11, R[2]); self.r(x + 1, y + 1, w - 2, 1, R[3]); self.r(x + 1, y + 11, w - 2, 1, R[1])
        self.p(x + 2, y + 6, R[4]); self.p(x + w - 3, y + 6, R[4]); self.texto(x + (w - l) // 2, y + 5, t, PAP[3])
    def cola(self, o, x, y): self.im.alpha_composite(o.im if isinstance(o, Tela) else o, (x, y))
    def contorna(self, c=CONTORNO):
        """Contorno de 1 pixel em volta da silhueta."""
        a = self.im.getchannel('A').point(lambda v: 255 if v > 90 else 0); b = Image.new('L', a.size)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            t = Image.new('L', a.size); t.paste(a, (dx, dy)); b.paste(255, (0, 0), t)
        f = Image.new('RGBA', a.size); f.paste(c, (0, 0), b); f.alpha_composite(self.im); self.im = f; self.d = ImageDraw.Draw(f); return self


def folhagem(t, x, y, rx, ry, R, rng, n=None, desv=0):
    """Copa feita folha por folha: escura embaixo, clara em cima e à esquerda."""
    pts = []
    for _ in range(n or int(rx * ry / 2.1)):
        a, b = rng.uniform(-1, 1), rng.uniform(-1, 1)
        if a * a + b * b < 1: pts.append((a, b, rng.random()))
    t.el(int(x - rx * .86), int(y - ry * .84), int(rx * 1.72), int(ry * 1.72), R[1])
    for a, b, k in sorted(pts, key=lambda p: -p[1] + p[2] * .5):
        luz = -b * .75 - a * .35 + k * .55 - .12; c = R[4] if luz > .74 else R[3] if luz > .24 else R[2] if luz > -.3 else R[1]
        X, Y = int(x + a * rx + desv * (1 - b)), int(y + b * ry); w = 2 + (k > .5); t.r(X, Y, w, 1, c); t.r(X + (1 if k > .3 else -1), Y + 1, w - 1, 1, R[1] if k < .2 else c)
