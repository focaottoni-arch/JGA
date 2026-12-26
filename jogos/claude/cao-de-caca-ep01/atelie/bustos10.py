# EP 10 — rostos grandes dos oito homens machucados. Só acrescenta por cima dos rostos do EP 08.
from bustos7 import *
import bustos6
GZ, GS, CU = '#ece6da', '#b4a898', '#ecd2a4'
_cab, _cor = bustos6.cabeca6, bustos6.corpo6
def tira(s, x, y, a, l, h=5.2):  # curativo: tira com almofada no meio
    c, n = math.cos(a), math.sin(a); P = lambda u, v: (x + u * c - v * n, y + u * n + v * c); s.pol([P(-l, -h / 2), P(l, -h / 2), P(l + 1.4, 0), P(l, h / 2), P(-l, h / 2), P(-l - 1.4, 0)], CU); s.pol([P(-l * .34, -h / 2 + .6), P(l * .34, -h / 2 + .6), P(l * .34, h / 2 - .6), P(-l * .34, h / 2 - .6)], '#f8ead0', linha=0); [s.px(*P(u * l, 0), '#c8a878') for u in (-.7, .7)]
def cabeca10(sp, v):
    s = _cab(sp, v); g = sp.get; f_ = g('mac')
    if not f_: return s
    D = g('D'); x, y = CX, CY; dx = D * v; f = dx * 5.6; w = g('w'); e = x + f * .4; pl = g('pele'); mi = lambda a, k: '#%02x%02x%02x' % tuple(int(q) for q in mist(hexc(pl), hexc(a), k)); n = x + dx * 7.6; L = D if g('ol') else -D  # L = lado do rosto mais perto de quem olha
    if 'o' in f_:
        X = x + f + L * (8.6 if w < 19.5 else 9.2); s.eli(X, y + 1.4, 8, 7, mi('#8c4c74', .38), linha=0, chapado=1); s.eli(X, y + 2.4, 6.8, 5.4, mi('#6c3468', .62), linha=0, chapado=1); s.eli(X + L * 1.6, y + 6.4, 4, 1.8, mi('#54306c', .6), linha=0, chapado=1)
    if 'f' in f_:
        s.pol([(e - w - 1.4, y - 14), (e - w * .5, y - 18.6), (e, y - 19.6), (e + w * .5, y - 18.8), (e + w + 1.4, y - 14.4), (e + w + 2, y - 23), (e + w * .5, y - 28), (e, y - 29), (e - w * .5, y - 27.6), (e - w - 2, y - 22.6)], GZ); [s.lin([(e - w - 1, y - 18 + q), (e, y - 24.4 + q), (e + w + 1, y - 18.6 + q)], 1, GS, linha=0) for q in (0, 3)]; s.lin([(e - 8 * D, y - 28), (e - 2 * D, y - 20)], 1, GS, linha=0); s.eli(e + L * (w - 5), y - 21, 3.2, 2.4, '#d88c84', linha=0, chapado=1) if 0 else None
    if 'c' in f_: tira(s, x + f + L * 10.6, y + 11.4, L * -.5, 6.4)
    if 'n' in f_: tira(s, n - D * .6, y + 4.4, .05 * D, 6.4, 5)
    if 'x' in f_: tira(s, e + L * 8, y - 20, .8, 7.4); tira(s, e + L * 8, y - 20, -.8, 7.4)
    return s
def corpo10(sp):
    s = _cor(sp); g = sp.get; k = g('forte', 1); x, y = CX, CY; F = lambda P: [(x + a * k, y + b) for a, b in P]; D = g('D'); c = g('c', '#808080')
    if g('amas'):
        for q, u in (([(-34, 62), (-20, 70), (-32, 80), (-18, 90)], .34), ([(28, 60), (40, 70), (26, 80), (38, 92)], .34), ([(-6, 74), (6, 82), (-4, 92)], .3), ([(-48, 70), (-38, 78), (-46, 92)], .36)): s.lin(F(q), 1.6, esc(c, u), linha=0); s.lin([(a + 1.4, b - 1.6) for a, b in F(q)], 1, cla(c, .2), linha=0)
        s.eli(x + 30 * k, y + 96, 7, 4, esc(c, .2), linha=0, chapado=1)  # poeira
    if g('faxb'):
        d = g('faxb'); s.pol(F([(d * 43, 60), (d * 57, 56), (d * 63, 74), (d * 64, H), (d * 45, H), (d * 45, 76)]), GZ); [s.lin(F([(d * 44, 66 + q), (d * 63, 60 + q)]), 1.2, GS, linha=0) for q in (4, 13, 22, 31, 40, 49)]; s.lin(F([(d * 45, 88), (d * 63, 96)]), 1.2, GS, linha=0)
    if g('tip'):
        s.pol(F([(-20, 33), (-11, 38), (44, H), (26, H)]), '#c4ccd4'); s.lin(F([(-15, 38), (32, H)]), 1.2, '#949ca8', linha=0); s.pol(F([(-52, 96), (30, 88), (46, H), (-54, H)]), '#d4dae0'); s.lin(F([(-46, 101), (28, 94)]), 1.3, '#949ca8', linha=0)
    return s
bustos6.cabeca6, bustos6.corpo6 = cabeca10, corpo10
MB = {'h1': dict(mac='oc'), 'h2': dict(mac='f', amas=1), 'h3': dict(mac='n', faxb=1), 'h4': dict(mac='c', tip=1), 'h5': dict(mac='of', ol=1), 'h6': dict(mac='on', amas=1), 'h7': dict(mac='x', faxb=-1, amas=1), 'h8': dict(mac='fc', faxb=1, amas=1)}
BU10 = {e + 'x': {**BU7[e], **q} for e, q in MB.items()}
if __name__ == '__main__':
    G_, F = bustos6.grava(BU10, 'bustos10'); L = list(BU10); n = 4; Z = Image.new('RGBA', (190 * n, 170 * 2), (110, 100, 108, 255))
    for i, e in enumerate(L):
        v = 1; X, Y = (i % n) * 190, i // n * 170; b = i * 8; fb = i * 39; [Z.alpha_composite(Image.fromarray(q), (X, Y)) for q in (G_[b + 5 + v], G_[b], G_[b + 1 + v])]; [Z.alpha_composite(Image.fromarray(F[k]), (X + FX, Y + FY)) for k in (fb + v * 5 + 1, fb + 15 + v * 3 + i % 3, fb + 24 + v * 5)]
    Z.resize((Z.width * 2, Z.height * 2), 0).convert('RGB').save('/tmp/claude-0/s/517855248896/scratchpad/t14/bu10.png')
