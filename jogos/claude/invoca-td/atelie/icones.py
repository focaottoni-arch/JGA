# Ícones 16x16 dos menus. Os inimigos ficam em monstros.py.
from pixel import *
K = '#24123c'; W = '#ffffff'
# ---- ícones 16x16 ----
I = {}
def ic(n):
    def d(f): I[n] = f; return f
    return d
@ic('gema')
def _(s): s.pol([(3, 5), (6, 2), (11, 2), (14, 5), (8.5, 14)], '#5cc8ff'); s.pol([(6, 5), (8.5, 2.4), (11, 5), (8.5, 12)], '#b8f0ff', linha=0)
@ic('ouro')
def _(s): s.eli(8, 8, 6.4, 6.4, '#ffc83c'); s.eli(8, 8, 4, 4, '#ffe07c'); s.lin([(8, 5.4), (8, 10)], 1.6, '#c8841c', linha=0)
@ic('nucleo')
def _(s): s.pol([(8, 1), (11, 6), (15, 8), (11, 10), (8, 15), (5, 10), (1, 8), (5, 6)], '#c86cff'); s.eli(8, 8, 2.4, 2.4, '#ffe8ff', linha=0)
@ic('dado')
def _(s): s.pol([(3, 4), (12, 3), (13.4, 12), (4, 13.4)], '#ffffff'); [s.px(x, y, '#e83c5c') for x, y in ((5, 5), (10, 5), (8, 8), (5, 11), (11, 10))]
@ic('vida')
def _(s): s.pol([(8, 14), (2, 8), (2, 4.4), (5, 2.4), (8, 5), (11, 2.4), (14, 4.4), (14, 8)], '#ff4c6c'); s.px(4, 5, W); s.px(5, 4, W)
@ic('grana')
def _(s): s.ret(1.6, 4, 13, 9, '#5cc06c'); s.eli(8, 8.4, 2.6, 2.6, '#d8ffd0', linha=0); s.px(3, 6, '#d8ffd0'); s.px(12, 11, '#d8ffd0')
@ic('estrela')
def _(s): s.pol([(8 + math.cos(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2), 8.4 + math.sin(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2)) for i in range(10)], '#ffd83c')
@ic('estrela0')
def _(s): s.pol([(8 + math.cos(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2), 8.4 + math.sin(math.radians(-90 + i * 36)) * (7 if i % 2 == 0 else 3.2)) for i in range(10)], '#5c5478')
@ic('cadeado')
def _(s): s.lin([(5, 8), (5, 4.6), (8, 2.6), (11, 4.6), (11, 8)], 1.8, '#b8b8d0'); s.ret(3, 7, 10, 7.4, '#e8b03c'); s.px(8, 10, K); s.px(8, 11, K); s.px(7, 10, K)
@ic('engrenagem')
def _(s): [s.lin([(8, 8), (8 + math.cos(a) * 6.4, 8 + math.sin(a) * 6.4)], 2.8, '#b8b8d0', linha=0) for a in np.arange(0, 6.2, math.pi / 4)]; s.eli(8, 8, 4.6, 4.6, '#b8b8d0', linha=0); s.eli(8, 8, 2, 2, '#3c3454', linha=0)
@ic('espada')
def _(s): s.lin([(5, 11), (13, 3)], [3, 2], '#d8e4f8'); s.lin([(3.4, 8.4), (7.6, 12.6)], 2, '#ffc83c'); s.lin([(5, 11), (2.6, 13.4)], 2.4, '#a85c34')
@ic('portal')
def _(s): s.eli(8, 8, 5.6, 7, '#8c4cf0'); s.eli(8, 8, 3.4, 5, '#4cd8ff', linha=0); s.eli(8, 8, 1.4, 2.6, W, linha=0)
@ic('livro')
def _(s): s.pol([(2, 3.4), (8, 4.6), (14, 3.4), (14, 12), (8, 13.6), (2, 12)], '#fff4dc'); s.lin([(8, 5), (8, 13)], 1, '#a87c5c', linha=0); [s.lin([(a, y), (a + 3, y + .4)], 1, '#b89c8c', linha=0) for a in (3.6, 9.6) for y in (6.4, 8.8)]
@ic('presente')
def _(s): s.ret(2.4, 6, 11.4, 8, '#ff5c8c'); s.ret(1.6, 4.4, 13, 3, '#ff8cb0'); s.ret(7, 4.4, 2.2, 9.6, '#ffe45c', linha=0); [s.eli(8 + q * 2.6, 3, 2, 1.5, '#ffe45c') for q in (-1, 1)]
@ic('raio')
def _(s): s.pol([(9, 1), (3, 9), (7, 9), (5, 15), (13, 6), (9, 6), (12, 1)], '#ffe45c')
@ic('olho')
def _(s): s.pol([(1, 8), (5, 4), (11, 4), (15, 8), (11, 12), (5, 12)], W); s.eli(8, 8, 2.8, 2.8, '#3c8cf0', linha=0); s.px(8, 8, K)
@ic('escudo')
def _(s): s.pol([(8, 1.4), (14, 3.6), (13, 10), (8, 14.6), (3, 10), (2, 3.6)], '#6c9cf0'); s.pol([(8, 4), (11, 5), (10.4, 9), (8, 11.6)], '#c8e0ff', linha=0)
@ic('seta')
def _(s): s.pol([(8, 2), (14, 8), (10.4, 8), (10.4, 14), (5.6, 14), (5.6, 8), (2, 8)], '#7ce05c')
if __name__ == '__main__':
    D = '/tmp/claude-0/s/517855248896/scratchpad/t9/'; L = []
    for f in B.values():
        for i in range(4): s = Bicho(i); f(s); L.append(s.fim())
    F1 = folha(L, 16, D + 'b.png', 36, 36); L = []
    for f in C.values():
        for i in range(4): s = Chefe(i); f(s); L.append(s.fim())
    F2 = folha(L, 8, D + 'c.png', 96, 96); L = []
    for f in I.values(): s = Des(16, 16); s.lim = 100; f(s); L.append(s.fim())
    F3 = folha(L, 20, D + 'i.png', 16, 16); z = 2; im = Image.new('RGBA', (800, F1.shape[0] + F2.shape[0] + F3.shape[0] + 20), '#6cae5c'); y = 0
    for F in (F1, F2, F3): im.alpha_composite(Image.fromarray(F), (0, y)); y += F.shape[0] + 8
    im.resize((im.width * z, im.height * z), 0).save(D + 'bz.png')
