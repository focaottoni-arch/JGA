# Lutador de anime com corpo alto: esqueleto de quadril, joelho, pé, ombro, cotovelo e mão. A cabeça vem de chibi.py.
from chibi import *
PO = [dict(x=0, l=5, F=(26, 2), T=(-20, -32), A=(38, 128), B=(24, 142)), dict(x=0, l=6, F=(30, -2), T=(-24, -36), A=(34, 122), B=(20, 136)), dict(x=-4, l=-9, F=(28, 6), T=(-14, -34), A=(-58, 48), B=(56, 128)), dict(x=7, l=16, F=(44, 4), T=(-38, -46), A=(94, 90), B=(4, 128)), dict(x=2, l=-16, F=(98, 90), T=(-5, -6), A=(46, 132), B=(-40, 40)), dict(x=-7, l=-22, F=(20, -4), T=(-14, -26), A=(-14, 30), B=(-62, -24))]
S_ = lambda a: math.sin(math.radians(a)); C_ = lambda a: math.cos(math.radians(a))
class Lutador(Chibi):
    def __init__(s, i, pele=PELE, w=124, h=112, z=1., coxa=16, canela=17, tr=22):
        Des.__init__(s, w, h); s.z = z; s.i = i; s.pele = pele; p = s.p = PO[i]; s.P = dict(dy=0, x=p['x'] * .4, br=0, bt=0, q=0); s.t = [0, .6, 1.2, -1.6, .8, 1.6][i]
        s.y0 = (h - 6) / z; cxx = (w * .42) / z; v = lambda q: max(coxa * C_(q[0]) + canela * C_(q[1]), 0); s.qy = s.y0 - 2 - max(v(p['F']), v(p['T'])) + (1 if i == 1 else 0); s.qx = cxx + p['x']; s.co, s.ca = coxa, canela
        s.sx = s.qx + S_(p['l']) * tr; s.sy = s.qy - C_(p['l']) * tr; s.bx = (s.qx + s.sx) / 2; s.ty = s.sy; s.hx = s.sx + S_(p['l']) * 5 + 1.4; s.hy = s.sy - 10.4; s.L = p['l']
    def _p(s, P): return [((x + s.ox) * SS * s.z, (y + s.oy) * SS * s.z) for x, y in P]
    def lin(s, P, e, c, **k): return super().lin(P, [q * s.z for q in e] if isinstance(e, (list, tuple)) else e * s.z, c, **k)
    def eli(s, x, y, rx, ry, c, **k): return s.parte(s._m(lambda d: d.ellipse([(x - rx + s.ox) * SS * s.z, (y - ry + s.oy) * SS * s.z, (x + rx + s.ox) * SS * s.z, (y + ry + s.oy) * SS * s.z], fill=255)), c, **k)
    def px(s, x, y, c, a=255): super().px(x * s.z, y * s.z, c, a)
    def brilho(s, x, y, r, c, f=.5): super().brilho(x * s.z, y * s.z, r * s.z, c, f)
    def em(s, u, v): l = s.L; return s.qx + S_(l) * v + C_(l) * u, s.qy - C_(l) * v + S_(l) * u  # ponto do tronco: u para o lado, v para cima
    def tp(s, P, c, **k): return s.pol([s.em(*q) for q in P], c, **k)
    def perna(s, fr, c, bota='#2c2430', e=(7.4, 5), cano=0, pe=1):
        a, b = s.p['F' if fr else 'T']; x = s.qx + (2 if fr else -2.4); y = s.qy; jx, jy = x + S_(a) * s.co, y + C_(a) * s.co; X, Y = jx + S_(b) * s.ca, jy + C_(b) * s.ca
        s.lin([(x, y), (jx, jy)], [e[0], e[0] * .86], c, base=0 if fr else -.2); s.lin([(jx, jy), (X, Y)], [e[0] * .82, e[1]], c, base=0 if fr else -.2)
        if cano: k = cano; s.lin([(jx + (X - jx) * (1 - k), jy + (Y - jy) * (1 - k)), (X, Y)], [e[1] + 1.4, e[1] + .8], bota, base=0 if fr else -.2)
        if pe:
            d, n = ((S_(b), C_(b)), (C_(b), -S_(b))) if s.i == 4 and fr else ((0, 1), (1, 0)); q = lambda u, v: (X + n[0] * u + d[0] * v, Y + n[1] * u + d[1] * v); s.pol([q(-3, -1.6), q(2.4, -1.8), q(6.6, 1), q(6.8, 2.8), q(-3.2, 2.8)] if not (s.i == 4 and fr) else [q(-3, -2), q(2.6, -2), q(3, 3.4), q(-6.4, 3.4), q(-6.8, 1.4)], bota, base=0 if fr else -.2)
        return jx, jy, X, Y
    def pernas2(s, c, bota='#2c2430', e=(7.4, 5), cano=0): s.perna(0, c, bota, e, cano); return s.perna(1, c, bota, e, cano)
    def torso(s, c, w=7.4, q=5.6, **k): return s.tp([(-w + 1, 22.4), (w - 1, 22.4), (w + .4, 19), (w - .6, 12), (q, 5), (q + .8, -2), (-q - .8, -2), (-q, 5), (-w + .6, 12), (-w - .4, 19)], c, **k)
    def bra(s, fr, c, e=(5, 4), luva=None, sol=None, mao=2.6, ante=None):
        a, b = s.p['A' if fr else 'B']; x, y = s.em(5.4 if fr else -5.2, 19.4); jx, jy = x + S_(a) * 10, y + C_(a) * 10; X, Y = jx + S_(b) * 10.6, jy + C_(b) * 10.6; g = 0 if fr else -.2
        s.lin([(x, y), (jx, jy)], [e[0], e[0] * .88], sol or c, base=g); s.lin([(jx, jy), (X, Y)], [e[0] * .86, e[1]], ante or c, base=g); s.eli(X + S_(b) * 1.6, Y + C_(b) * 1.6, mao, mao, luva or s.pele, base=g); s.fa = b; return X + S_(b) * 1.6, Y + C_(b) * 1.6
    def faixa(s, c, v=0, e=2.4, pt=0):
        s.tp([(-6.8, v - 1.2), (6.8, v - 1.2), (6.6, v + 1.4), (-6.6, v + 1.4)], c)
        if pt: x, y = s.em(-3, v); o = s.t * 1.6 - s.p['x'] * .5; [s.lin([(x, y), (x - 4 + o * .6, y + 5 + k * 2), (x - 6 - k * 3 + o, y + 11 + k)], [2.6, 1.6], c) for k in (0, 1)]
    def capao(s, c, w=15, h=46, rasg=1):
        x, y = s.em(0, 21.6); o = -s.p['x'] * 1.1 - s.t * 1.6; Y = min(y + h, s.y0 - 1); P = [(x - 7.6, y), (x + 7, y), (x + 5 + o * .4, Y - 6), (x + 1 + o, Y - 2), (x - 3 + o, Y - 6), (x - 7 + o, Y), (x - 11 + o, Y - 5), (x - w - 1 + o * 1.3, Y - 1)] if rasg else [(x - 7.6, y), (x + 7, y), (x + 4 + o * .4, Y - 2), (x - 6 + o, Y), (x - w - 2 + o * 1.3, Y - 1.6)]; s.pol(P, c)
    def cachecol2(s, c, L=22):
        x, y = s.em(-2, 23); o = s.t * 2 - s.p['x'] * .8; [s.lin([(x, y), (x - 9 + o * .5, y - 1 + k * 4), (x - L * .75 + o, y + 4 + k * 5), (x - L - k * 2 + o * 1.4, y + 1 + k * 7)], [5, 2], c) for k in (1, 0)]; s.gola = c
    def gola2(s, c): x, y = s.em(0, 23.4); s.lin([(x - 6, y - .6), (x, y + 1.6), (x + 6, y - .4)], 4.6, c)
    def lam(s, X, Y, a, L, e, c, tras=3, **k): return s.arma(X, Y, a, L, e, c, tras, **k)
