# EP 11 — montanhas nevadas: um relevo de verdade (mapa de altura) visto em perspectiva, reduzido a poucas cores com pontilhado.
import numpy as np
from PIL import Image
from pixel import hexc
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .47
def ruido(n, f, r):  # ruído suave que emenda nas bordas
    g = r.random((f, f)); x = np.arange(n) * f / n; i = x.astype(int); t = x - i; t = t * t * t * (t * (t * 6 - 15) + 10); j = (i + 1) % f; a = g[np.ix_(i, i)]; b = g[np.ix_(i, j)]; c = g[np.ix_(j, i)]; d = g[np.ix_(j, j)]; u = t[None, :]; v = t[:, None]; return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v
def relevo(n=1024, s=5):
    r = np.random.default_rng(s); H = np.zeros((n, n)); w = np.ones((n, n)); A = 1.; f = 4; W = [ruido(n, 6, r) - .5, ruido(n, 6, r) - .5]; Y, X = np.mgrid[0:n, 0:n]; X = (X + W[0] * 90).astype(int) % n; Y = (Y + W[1] * 90).astype(int) % n
    for o in range(7): q = (1 - np.abs(ruido(n, f, r) * 2 - 1)) ** 2; H += q * A * w; w = np.clip(q * 1.7, 0, 1); A *= .5; f *= 2
    H = H[Y, X]; H = (H - H.min()) / (H.max() - H.min()); return H ** 1.35
def cena(H, w, h, cam, dir0, fov, hor, d0, d1, alt, esc, luz=(-.7, -.25, .62), neb=(178, 192, 214), nd=1400, neve='#eef2f8', som='#7486b0', roc='#434c62', roc2='#2c3448', lin=.30, passo=1.):
    # devolve cor e alfa: colunas em leque, da frente para o fundo (desenha de trás para a frente)
    n = H.shape[0]; Hz = H * alt; gx = np.roll(Hz, -1, 1) - np.roll(Hz, 1, 1); gy = np.roll(Hz, -1, 0) - np.roll(Hz, 1, 0); N = np.stack([-gx / 2, -gy / 2, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); L = np.array(luz); L = L / np.linalg.norm(L); I = np.clip(N @ L, 0, 1); inc = 1 - N[..., 2]
    bl = lambda M: sum(np.roll(np.roll(M, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1)) / 9; I, inc = bl(bl(I)), bl(bl(inc))
    C = np.zeros((h, w, 3)); A = np.zeros((h, w), bool); ang = dir0 + (np.arange(w) / w - .5) * fov; dx, dy = np.cos(ang), np.sin(ang); topo = np.full(w, h); z = d0; neve, som, roc, roc2 = (np.array(hexc(c), float) for c in (neve, som, roc, roc2)); neb = np.array(neb, float); ys = np.arange(h)[:, None]
    while z < d1:
        X = (cam[0] + dx * z); Y = (cam[1] + dy * z); i0 = np.floor(Y).astype(int); j0 = np.floor(X).astype(int); fy = Y - i0; fx = X - j0; am = lambda M: ((M[i0 % n, j0 % n].T * (1 - fx) + M[i0 % n, (j0 + 1) % n].T * fx) * (1 - fy) + (M[(i0 + 1) % n, j0 % n].T * (1 - fx) + M[(i0 + 1) % n, (j0 + 1) % n].T * fx) * fy).T
        hh = am(Hz); y = (hor - (hh - cam[2]) / z * esc).astype(int); it = am(I); ic = am(inc); m = (ys >= np.maximum(y, 0)) & (ys < topo)
        if m.any():
            rk = np.clip((ic - lin) * 7, 0, 1)[:, None]; k = np.clip((it - .28) * 1.7, 0, 1)[:, None]; c = (som + (neve - som) * k) * (1 - rk) + (roc2 + (roc - roc2) * k) * rk; q = min(1, (z / nd) ** 1.2); c = c * (1 - q) + neb * q; C = np.where(m[..., None], c[None], C); A |= m
        topo = np.minimum(topo, np.maximum(y, 0)); z += max(.6, z * .0032) * passo
    return C, A
def pinta(C, A=None, n=26, forca=16, ref=None):  # paleta curta com pontilhado
    h, w = C.shape[:2]; D = np.tile(B4, (h // 4 + 1, w // 4 + 1))[:h, :w, None] * forca; base = Image.fromarray(np.clip(C if ref is None else ref, 0, 255).astype(np.uint8)); P = base.quantize(n, method=Image.Quantize.MEDIANCUT, dither=0); im = Image.fromarray(np.clip(C + D, 0, 255).astype(np.uint8)).quantize(palette=P, dither=0).convert('RGB'); o = np.zeros((h, w, 4), np.uint8); o[..., :3] = np.asarray(im); o[..., 3] = 255 if A is None else A * 255; return o
def ceu(w, h, cores, forca=9):  # cores = [(posição, cor), ...]
    y = np.linspace(0, 1, h); C = np.stack([np.interp(y, [p for p, _ in cores], [hexc(c)[k] for _, c in cores]) for k in range(3)], -1)[:, None].repeat(w, 1); return pinta(C, None, 18, forca)
def pinheiro(s, x, y, h, r, neve=.6, c='#22333a', c2='#e4eaf4'):  # galhos em camadas com neve em cima (s = Des)
    s.lin([(x, y), (x, y - h * .3)], max(1.2, h * .05), '#2c2428'); n = max(3, int(h / 9))
    for i in range(n):
        t = i / n; Y = y - h * .10 - t * h * .84; W = h * .27 * (1 - t) ** .85 + 1; H = h * .26; d = r.uniform(-.5, .5); s.pol([(x + d, Y - H), (x + W * .5, Y - H * .3), (x + W, Y + r.uniform(-1, 1)), (x + W * .4, Y - H * .08), (x, Y + H * .06), (x - W * .4, Y - H * .08), (x - W, Y + r.uniform(-1, 1)), (x - W * .5, Y - H * .3)], c)
        if r.random() < neve + .25: s.pol([(x + d, Y - H), (x + W * .34, Y - H * .42), (x + W * .7, Y - H * .12), (x + W * .2, Y - H * .3), (x - W * .15, Y - H * .22), (x - W * .72, Y - H * .1), (x - W * .4, Y - H * .42)], c2, linha=0)
if __name__ == '__main__':
    import time; t = time.time(); H = relevo(); D_ = '/tmp/claude-0/s/517855248896/scratchpad/t16/'
    C, A = cena(H, 900, 360, (300, 300, 150), .8, 1.5, 150, 60, 700, 210, 520); S = ceu(900, 360, [(0, '#5c74a4'), (.35, '#a8b4cc'), (.5, '#e8d4c4'), (1, '#e8d4c4')]); o = pinta(C, A); S = Image.fromarray(S); S.alpha_composite(Image.fromarray(o)); S.convert('RGB').save(D_ + 'mt.png'); print(time.time() - t)
