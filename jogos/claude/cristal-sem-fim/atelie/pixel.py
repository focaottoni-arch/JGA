# Motor de pixel art: cada parte é uma forma; luz de cima à esquerda, rampa de cores e contorno são automáticos.
import numpy as np, math
from PIL import Image, ImageDraw
SS = 4
def hexc(c):
    c = c.lstrip('#'); c = ''.join(q * 2 for q in c) if len(c) == 3 else c; return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def mist(a, b, t): return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))
def rampa(c, k=1.):  # de uma cor: brilho, claro, meio, sombra, contorno (sombra puxa para o roxo, luz para o amarelo)
    if isinstance(c, (list, tuple)) and isinstance(c[0], str): return [hexc(x) for x in c]
    m = hexc(c); l = sum(m) / 765
    return [mist(m, (255, 252, 226), .50 * k), mist(m, (255, 246, 205), .22 * k), m, mist(m, (52, 20, 84), .34 * k), mist(m, (24, 10, 40), .72)]
def curva(P, n=6):  # polígono fechado suave
    P = np.array(P, float); o = []
    for i in range(len(P)):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % len(P)], P[(i + 2) % len(P)]
        for k in range(n): t = k / n; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
def gira(P, ang, c): a = math.radians(ang); P = np.array(P, float) - c; return np.stack([P[:, 0] * math.cos(a) - P[:, 1] * math.sin(a), P[:, 0] * math.sin(a) + P[:, 1] * math.cos(a)], 1) + c
class Des:
    def __init__(s, w=48, h=48): s.w, s.h = w, h; s.c = np.zeros((h, w, 4), np.uint8); s.luzes = []; s.ox = s.oy = 0.; s.lim = 110
    def _m(s, f):
        im = Image.new('L', (s.w * SS, s.h * SS), 0); f(ImageDraw.Draw(im)); a = np.asarray(im, np.float32).reshape(s.h, SS, s.w, SS).mean((1, 3)); return a > s.lim
    def _p(s, P): return [((x + s.ox) * SS, (y + s.oy) * SS) for x, y in P]
    def pol(s, P, c, suave=0, **k): Q = curva(P) if suave else P; return s.parte(s._m(lambda d: d.polygon(s._p(Q), fill=255)), c, **k)
    def eli(s, x, y, rx, ry, c, **k): return s.parte(s._m(lambda d: d.ellipse([(x - rx + s.ox) * SS, (y - ry + s.oy) * SS, (x + rx + s.ox) * SS, (y + ry + s.oy) * SS], fill=255)), c, **k)
    def ret(s, x, y, w, h, c, **k): return s.pol([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c, **k)
    def lin(s, P, e, c, **k):  # traço com espessura e pontas redondas; e pode afinar [ini, fim]
        e0, e1 = e if isinstance(e, (list, tuple)) else (e, e)
        def f(d):
            Q = s._p(P); n = max(1, len(Q) - 1)
            for i in range(len(Q) - 1):
                (x0, y0), (x1, y1) = Q[i], Q[i + 1]; L = max(1, int(math.hypot(x1 - x0, y1 - y0)))
                for q in range(L + 1): t = q / L; r = (e0 + (e1 - e0) * (i + t) / n) * SS / 2; X = x0 + (x1 - x0) * t; Y = y0 + (y1 - y0) * t; d.ellipse([X - r, Y - r, X + r, Y + r], fill=255)
        return s.parte(s._m(f), c, **k)
    def parte(s, M, c, luz=1., linha=1, sobre=0, base=0., chapado=0, a=255, dentro=None):
        if sobre: M = M & (s.c[:, :, 3] > 0)  # só pinta em cima do que já existe
        if dentro is not None: M = M & dentro
        if not M.any(): return M
        R = rampa(c); f = M.astype(np.float32); b = f.copy()
        for _ in range(3): p = np.pad(b, 1); b = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:] + 2 * p[1:-1, 1:-1]) / 6
        p = np.pad(b, 1); gx = p[1:-1, 2:] - p[1:-1, :-2]; gy = p[2:, 1:-1] - p[:-2, 1:-1]; ys = np.where(M.any(1))[0]; v = (np.arange(s.h)[:, None] - ys[0]) / max(1, ys[-1] - ys[0])
        L = (gx * .75 + gy * 1.05) * luz + (.42 - v) * .24 * luz + base; idx = np.where(L > .47, 0, np.where(L > .16, 1, np.where(L > -.20, 2, 3)))
        if chapado: idx = np.full_like(idx, 2)
        if linha:  # separa da parte de baixo com uma linha escura
            q = np.pad(M, 1); viz = (q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~M & (s.c[:, :, 3] > 0); s.c[viz, :3] = (s.c[viz, :3] * .30 + np.array(R[4]) * .70).astype(np.uint8)
        s.c[M, :3] = np.array(R, np.uint8)[idx[M]]; s.c[M, 3] = a; return M
    def px(s, x, y, c, a=255):
        x = int(math.floor(x + s.ox + .5)); y = int(math.floor(y + s.oy + .5))
        if 0 <= x < s.w and 0 <= y < s.h: s.c[y, x] = (*hexc(c), a)
    def mapa(s, x, y, L, cores):  # desenho à mão: linhas de letras
        for j, l in enumerate(L):
            for i, q in enumerate(l):
                if q in cores: s.px(x + i, y + j, cores[q])
    def brilho(s, x, y, r, c, f=.5): s.luzes.append((x + s.ox, y + s.oy, r, hexc(c), f))
    def fim(s, contorno=1, cor=None):
        A = s.c[:, :, 3] > 0; o = s.c.copy()
        if contorno:
            q = np.pad(A, 1); cc = np.pad(s.c[:, :, :3].astype(np.float32), ((1, 1), (1, 1), (0, 0))); n = np.zeros((s.h, s.w)); t = np.zeros((s.h, s.w, 3))
            for sl in [(slice(None, -2), slice(1, -1)), (slice(2, None), slice(1, -1)), (slice(1, -1), slice(None, -2)), (slice(1, -1), slice(2, None))]: k = q[sl]; n += k; t += cc[sl] * k[..., None]
            B = (n > 0) & ~A; m = t[B] / n[B][:, None]; o[B, :3] = (m * .22 + np.array(hexc(cor or '#180a28')) * .78).astype(np.uint8); o[B, 3] = 255
        for x, y, r, c, f in s.luzes:  # luz suave em volta (só no vazio), em degraus
            Y, X = np.mgrid[0:s.h, 0:s.w]; d = np.hypot(X - x, Y - y) / r; a = np.where(d < .45, f, np.where(d < .72, f * .62, np.where(d < 1, f * .3, 0))); v = (o[:, :, 3] < 255) & (a * 255 > o[:, :, 3]); o[v, :3] = c; o[v, 3] = (a[v] * 255).astype(np.uint8)
        return o
def folha(L, col, arq, w=48, h=48):
    n = (len(L) + col - 1) // col; F = np.zeros((n * h, col * w, 4), np.uint8)
    for i, im in enumerate(L): y, x = divmod(i, col); F[y * h:y * h + h, x * w:x * w + w] = im
    Image.fromarray(F).save(arq, optimize=True); return F

def encolhe(m, z, w=None, h=None, ax=0, ay=0):  # reduz mantendo cores chapadas: cada ponto usa a cor mais comum da região
    H, W = m.shape[:2]; h2, w2 = round(H * z), round(W * z); o = np.zeros((h2, w2, 4), np.uint8)
    for y in range(h2):
        for x in range(w2):
            b = m[int(y / z):max(int(y / z) + 1, int(math.ceil((y + 1) / z))), int(x / z):max(int(x / z) + 1, int(math.ceil((x + 1) / z)))].reshape(-1, 4); v = b[b[:, 3] > 150]
            if len(v) * 2 >= len(b): c, n = np.unique(v, axis=0, return_counts=True); o[y, x] = c[n.argmax()]
            elif len(b): o[y, x] = b[b[:, 3].argsort()[len(b) // 2]]
    if w is None: return o
    f = np.zeros((h, w, 4), np.uint8); f[ay:ay + h2, ax:ax + w2] = o; return f
