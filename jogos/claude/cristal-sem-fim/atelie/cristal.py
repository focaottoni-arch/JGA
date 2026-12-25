# Cristal (7 cores x 6 estados de rachadura), cenários, ícones e ícone do aplicativo.
from herois import *
import random
CORES = ['#3c9cc8', '#8060d0', '#c03850', '#d09838', '#3ca880', '#c4ccdc', '#40384c']
W0, H0 = 112, 150
def facetas(s, c, cx, base, h, w, inc=0):  # um cristal em pé: 5 faces com luz da esquerda
    q = lambda u, v: (cx + u * w + inc * v * h, base - v * h); m = lambda k: '#%02x%02x%02x' % (mist(hexc(c), (255, 255, 255), k) if k > 0 else mist(hexc(c), (14, 8, 34), -k))
    F = [([(-.5, .1), (-.5, .66), (-.2, .56), (-.22, 0)], .22), ([(-.22, 0), (-.2, .56), (.2, .52), (.2, -.02)], .02), ([(.2, -.02), (.2, .52), (.5, .64), (.5, .1)], -.42), ([(-.5, .66), (-.06, 1), (-.2, .56)], .62), ([(-.06, 1), (-.2, .56), (.2, .52)], .36), ([(-.06, 1), (.2, .52), (.5, .64)], -.2)]
    for P, k in F: s.pol([q(*p) for p in P], m(k), linha=0, chapado=1)
    for A, B, k in [((-.5, .66), (-.2, .56), .8), ((-.2, .56), (.2, .52), .6), ((.2, .52), (.5, .64), .1), ((-.06, 1), (-.2, .56), .9), ((-.06, 1), (.2, .52), .5), ((-.2, .56), (-.22, 0), .5), ((.2, .52), (.2, -.02), -.1)]: s.lin([q(*A), q(*B)], .9, m(k), linha=0, chapado=1)
    s.pol([q(-.42, .2), q(-.42, .56), q(-.36, .54), q(-.36, .16)], m(.72), linha=0, chapado=1); s.pol([q(-.1, .1), q(-.1, .46), q(-.04, .46), q(-.04, .08)], m(.3), linha=0, chapado=1)
def cristal(c, e):
    s = Des(W0, H0); r = random.Random(5); facetas(s, c, 26, 142, 58, 26, -.16); facetas(s, c, 88, 143, 66, 28, .14); facetas(s, c, 56, 146, 136, 62); facetas(s, c, 38, 147, 34, 18, -.2); facetas(s, c, 76, 147, 28, 16, .2)
    for k in range(e * 3):  # rachaduras a partir do centro
        a = r.random() * 6.28; x, y = 56 + r.uniform(-12, 12), 84 + r.uniform(-34, 34); P = [(x, y)]
        for _ in range(3 + e // 2): a += r.uniform(-.8, .8); x += math.cos(a) * 9; y += math.sin(a) * 12; P.append((x, y))
        M = s.c[:, :, 3] > 0; s.lin(P, [1.8, .8], '#140c28', linha=0, chapado=1, dentro=M); s.lin([(x + 1, y) for x, y in P], .7, '#f4fcff', linha=0, chapado=1, dentro=M)
    return s.fim(cor='#0c0818')
def fundo(k):  # caverna em 300x330; o chão começa em y=250
    T = [('#0c1424', '#1c3448', '#2c4c5c', '#10141f'), ('#120e24', '#2c2248', '#44345c', '#15111f'), ('#1c0c14', '#401c24', '#5c2c2c', '#1a0f14'), ('#060810', '#101a30', '#243048', '#0a0c14')][k]; A = np.zeros((330, 300, 4), np.uint8); A[..., 3] = 255; r = random.Random(k + 3); Y, X = np.mgrid[0:330, 0:300]; d = np.hypot((X - 150) / 1.1, Y - 165) / 190; B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16; v = np.clip(1 - d, 0, 1) * 5; n = np.floor(v + B[Y % 4, X % 4]) / 5
    a, b = np.array(hexc(T[0])), np.array(hexc(T[1])); A[..., :3] = (a + (b - a) * n[..., None]).astype(np.uint8); im = Image.fromarray(A); g = ImageDraw.Draw(im); m = lambda c, q: mist(hexc(c), (0, 0, 0), q)
    if k in (1, 3):
        for _ in range(90): x, y = r.randrange(300), r.randrange(210); g.point((x, y), m('#c8d0f0', r.random() * .7))
    if k == 1: g.ellipse([96, 40, 204, 148], fill=hexc('#4c3c70')); g.ellipse([100, 44, 200, 144], fill=hexc('#5c4c80'))
    if k == 3: [g.arc([150 - q, 120 - q // 3, 150 + q, 120 + q // 3], 0, 360, m('#6070a0', .35 + q / 400)) for q in range(60, 150, 9)]
    for j, (cor, f) in enumerate([(T[1], .25), (T[2], .55)]):  # pilares e pontas de pedra
        for q in range(9):
            x = r.randrange(-10, 310); w = r.randrange(14, 34) + j * 8
            if abs(x - 150) < 60 + j * 26: continue
            h = r.randrange(40, 120) + j * 10; g.polygon([(x - w // 2, 0), (x + w // 2, 0), (x + r.randrange(-3, 4), h)], m(cor, f)); g.line([(x - w // 2, 0), (x, h)], m(cor, f - .2)); h = r.randrange(40, 110); g.polygon([(x - w // 2, 262), (x + w // 2, 262), (x + r.randrange(-3, 4), 256 - h)], m(cor, f)); g.line([(x - w // 2, 262), (x, 256 - h)], m(cor, f - .2))
    if k == 2: [g.line([(x, 0), (x + r.randrange(-6, 6), 250)], hexc('#a84428') if q % 2 else hexc('#e08038')) for q, x in enumerate((22, 24, 25, 268, 270))]
    g.rectangle([0, 250, 300, 330], fill=hexc(T[3])); g.ellipse([-20, 214, 320, 300], fill=m(T[2], .35)); g.ellipse([-12, 217, 312, 292], fill=m(T[2], .15)); g.ellipse([70, 236, 230, 274], fill=m(T[2], -.0)); [g.arc([150 - q, 255 - q // 4, 150 + q, 255 + q // 4], 0, 360, m(T[2], .45)) for q in (88, 116, 144)]
    for a in range(0, 360, 20): x, y = math.cos(a * .01745), math.sin(a * .01745); g.line([(150 + x * 88, 255 + y * 22), (150 + x * 144, 255 + y * 36)], m(T[2], .45))
    for _ in range(60): x, y = r.randrange(300), r.randrange(258, 330); g.line([(x, y), (x + r.randrange(2, 7), y)], m(T[2], .6))
    return im
def icones():
    L = []; f = []
    def I(d): s = Des(16, 16); s.lim = 100; d(s); L.append(s.fim())
    I(lambda s: (s.pol([(8, 1), (12, 6), (11, 14), (5, 14), (4, 6)], '#58b8e0'), s.lin([(6.4, 6), (6.6, 12)], 1, '#e8fcff', linha=0)))      # energia
    I(lambda s: (s.eli(8, 8, 5.6, 5.6, '#b8a0f0'), s.eli(8, 8, 2.4, 2.4, '#f4ecff', linha=0)))                                           # alma
    I(lambda s: (s.eli(5.6, 5, 2.6, 2.6, '#dcb090'), s.eli(11, 5.6, 2.2, 2.2, '#a87858'), s.pol([(1.6, 14), (3, 8.6), (8, 8.6), (9.6, 14)], '#b03840'), s.pol([(9, 14), (9.6, 9), (13, 9), (14.6, 14)], '#48607c')))  # time
    I(lambda s: (s.pol([(8, 1.6), (14, 8), (10.4, 8), (10.4, 14), (5.6, 14), (5.6, 8), (2, 8)], '#d8a040')))                              # melhorias
    I(lambda s: (s.pol([(8, 1), (9.8, 6.2), (15, 8), (9.8, 9.8), (8, 15), (6.2, 9.8), (1, 8), (6.2, 6.2)], '#e0607c')))                   # auras
    I(lambda s: (s.lin([(12.4, 5), (8, 2.6), (3.6, 5), (2.8, 9.4), (6, 13), (11, 12.6)], 2.2, '#9080d8'), s.pol([(10, 5.6), (15, 6.6), (14, 1.6)], '#9080d8')))  # renascer
    I(lambda s: ([s.lin([(8 + math.cos(a * .785) * 3, 8 + math.sin(a * .785) * 3), (8 + math.cos(a * .785) * 6.4, 8 + math.sin(a * .785) * 6.4)], 2.6, '#a4a8b8') for a in range(8)], s.eli(8, 8, 4.4, 4.4, '#a4a8b8'), s.eli(8, 8, 1.8, 1.8, '#28242f')))  # ajustes
    I(lambda s: (s.pol([(3, 7), (13, 7), (13, 14), (3, 14)], '#8c8898'), s.lin([(5, 7), (5, 4), (8, 2), (11, 4), (11, 7)], 1.8, '#8c8898')))   # cadeado
    folha(L, 8, '../img/icones.png', 16, 16)
def exporta2():
    exporta(); folha([cristal(c, e) for c in CORES for e in range(6)], 6, '../img/cristal.png', W0, H0); L = []
    for c in CORES + ['#ffd860']:  # cacos e o cristal dourado
        for a in (10, 80, 150): s = Des(20, 20); s.lim = 100; q = [(10 + S_(a + b) * r, 10 + C_(a + b) * r) for b, r in ((0, 8), (100, 4), (190, 6), (260, 4))]; s.pol(q, c, luz=1.4); L.append(s.fim())
    folha(L, 3, '../img/cacos.png', 20, 20); s = Des(48, 64); facetas(s, '#f0b830', 24, 60, 56, 30); s.brilho(24, 32, 31, '#ffd860', .35); folha([s.fim(cor='#4c2808')], 1, '../img/dourado.png', 48, 64)
    for k in range(4): fundo(k).convert('P', palette=Image.ADAPTIVE, colors=64).save(f'../img/fundo{k}.png', optimize=True)
    icones(); s = Lutador(0, PELE); ravi(s); h = Image.fromarray(s.fim()).crop((28, 0, 90, 62)); I = fundo(1).crop((90, 60, 186, 156)).convert('RGBA'); c = Image.fromarray(cristal(CORES[2], 2)); I.alpha_composite(c.crop((8, 0, 104, 96)), (0, 6)); I.alpha_composite(h.resize((93, 93), 0).crop((0, 0, 93, 84)), (4, 12)); I.resize((384, 384), 0).save('../android/res/drawable-nodpi/icone.png')
if __name__ == '__main__':
    exporta2(); R = Image.new('RGBA', (1240, 760), (60, 60, 70, 255))
    for k in range(4): R.paste(Image.open(f'../img/fundo{k}.png').convert('RGBA').resize((300, 330)), (k * 308, 0))
    C = Image.open('../img/cristal.png'); [R.alpha_composite(C.crop((e * 112, c * 150, e * 112 + 112, c * 150 + 150)), (c * 112, 335 + 0)) for c, e in zip(range(7), (0, 1, 2, 3, 4, 5, 2))]; R.alpha_composite(Image.open('../img/cacos.png'), (800, 340)); R.alpha_composite(Image.open('../img/dourado.png').resize((96, 128), 0), (880, 340)); R.alpha_composite(Image.open('../img/icones.png').resize((512, 64), 0), (0, 500)); R.alpha_composite(Image.open('../android/res/drawable-nodpi/icone.png').resize((192, 192)), (1000, 340)); H_ = Image.open('../img/herois.png'); [R.alpha_composite(H_.crop((372, r * 112, 496, r * 112 + 112)), (r * 100, 600)) for r in range(12)]; R.save('/tmp/claude-0/s/517855248896/scratchpad/c10.png')
