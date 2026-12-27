# A coberta do Brayan (EP 13), desenhada em cima do quadro 'en2' (sentado, encostado na caixa) da folha lut_bcc.
# Gera temporada-1/ep-13-o-terceiro-cao/coberta.js: uma letra por ponto, no mesmo quadro de 84x80 do boneco, para ela ser pintada DENTRO dele.
from PIL import Image, ImageDraw
import numpy as np, math, sys
W, H, K = 84, 80, 8
f = Image.open('../img/lut_bcc.png').convert('RGBA'); COL = {'en2': 59}; LIN = 1 * 3 + 2
COR = {'o': '#1c1822', 'a': '#34343e', 'b': '#484a52', 'c': '#5f6165', 'd': '#787a78', 'e': '#96978f', 'l': '#6e3a40', 'm': '#4c2830'}
def curva(p, n=14):  # contorno macio (Catmull-Rom fechado)
    o = []
    for i in range(len(p)):
        a, b, c, d = (np.array(p[(i + j) % len(p)], float) for j in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n, endpoint=False): o.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return o
def pinta(contorno, dobras, volumes, faixa, gola):
    im = Image.new('L', (W * K, H * K)); ImageDraw.Draw(im).polygon([((42 + x) * K, (70 + y) * K) for x, y in curva(contorno)], fill=255)
    m = np.array(im.resize((W, H), Image.BOX)) > 127; yy, xx = np.mgrid[0:H, 0:W]; X, Y = xx - 42 + .5, yy - 70 + .5; v = np.full((H, W), .40)
    for cx, cy, rx, ry, f0 in volumes:  # ombro, braço e joelho empurrando o pano: claro em cima, escuro embaixo
        d = ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2; g = np.exp(-d * 1.3); v += f0 * g * (.55 - (Y - cy) / ry * .75 + (X - cx) / rx * .12)
    for pts, larg, f0 in dobras:  # cada dobra é uma crista clara com o vinco escuro do lado de baixo
        c = np.array([q for q in curva(pts + pts[::-1], 10)][:10 * (len(pts) - 1)] + [pts[-1]]); d = np.full((H, W), 99.); s = np.zeros((H, W)); t = np.zeros((H, W))
        for i in range(len(c) - 1):
            a, b = c[i], c[i + 1]; u = b - a; L = float(u @ u) or 1; q = np.clip(((X - a[0]) * u[0] + (Y - a[1]) * u[1]) / L, 0, 1); dx, dy = X - a[0] - q * u[0], Y - a[1] - q * u[1]; e = np.hypot(dx, dy); n = e < d; d = np.where(n, e, d); s = np.where(n, np.sign(u[0] * dy - u[1] * dx), s); t = np.where(n, (i + q) / len(c), t)
        peso = np.clip(.45 + t, 0, 1) * np.clip((1.02 - t) * 6, 0, 1); v += f0 * peso * (np.exp(-(d / larg) ** 2) - 1.15 * np.exp(-((d - larg * 1.5) / larg) ** 2) * (s > 0))
    o = np.full((H, W), '.', dtype='<U1'); o[m] = np.array(list('abcde'))[np.digitize(v, [.20, .36, .55, .74])][m]
    for _ in range(2):  # tira ponto solto
        for y in range(1, H - 1):
            for x in range(1, W - 1):
                if m[y, x]:
                    z = [o[y - 1, x], o[y + 1, x], o[y, x - 1], o[y, x + 1]]; z = [q for q in z if q != '.']
                    if z and o[y, x] not in z: o[y, x] = max(set(z), key=z.count)
    dist = np.full((H, W), 99)
    for y in range(H):
        for x in range(W):
            if m[y, x]:
                n = 0
                while y + n < H and m[y + n, x]: n += 1
                dist[y, x] = n
    if faixa:
        for a, b in faixa: q = m & (dist >= a) & (dist < b); o[q] = np.where(v[q] > .40, 'l', 'm')
    for y in range(H):
        for x in range(W):
            if m[y, x] and gola and not m[y - 1, x] and gola[0] <= x - 42 <= gola[1]:
                for j, c in enumerate('edb'):
                    if m[y + 1 + j, x]: o[y + 1 + j, x] = c
    b = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); o[b] = 'o'; return o
M = {
 'en2': pinta([(-10, -15), (-8, -18), (-3, -17), (2, -15.5), (6, -15), (10, -14.5), (14, -11), (19, -9.5), (23, -10), (26, -6), (27, 0), (29, 3), (24, 4.2), (18, 3), (12, 4.6), (6, 3.2), (0, 4.6), (-6, 3.4), (-13, 4), (-13, 0), (-11, -8)],
   [([(5, -14), (2, -7), (3, 3)], 1.6, .30), ([(8, -13), (11, -5), (10, 3)], 1.6, .30), ([(-6, -15), (-5, -7), (-8, 3)], 1.6, .28), ([(20, -8), (18, -3), (20, 3)], 1.5, .28), ([(-1, -14), (4, -10), (8, -11)], 1.4, .20)],
   [(-5, -15, 6, 6, .26), (7, -13, 6, 5, .32), (22, -8, 4, 5, .32), (14, -4, 14, 5, .06)], [(3, 4), (5, 6)], (-9, 5))}
def linhas(o): return ['%d,%d,%s' % (y, min(np.nonzero(o[y] != '.')[0]), ''.join(o[y]).strip('.')) for y in range(H) if (o[y] != '.').any()]
open('../temporada-1/ep-13-o-terceiro-cao/coberta.js', 'w').write('// Gerado por atelie/manta13.py. Não edite à mão.\nconst COR13M = ' + repr(COR).replace("'", '"') + ', MANTA13 = {' + ',\n'.join('%s: "%s"' % (k, ' '.join(linhas(o))) for k, o in M.items()) + '};\n')
if len(sys.argv) > 1:
    p = Image.new('RGBA', (W, H * 2), '#4a4a52')
    for i, (k, o) in enumerate(M.items()):
        q = f.crop((COL[k] * W, LIN * H, COL[k] * W + W, LIN * H + H)); p.alpha_composite(q, (i * W, 0)); q = q.copy()
        for y in range(H):
            for x in range(W):
                if o[y, x] != '.': c = COR[o[y, x]]; q.putpixel((x, y), tuple(int(c[j:j + 2], 16) for j in (1, 3, 5)) + (255,))
        p.alpha_composite(q, (i * W, H))
    p.resize((W * 12, H * 24), 0).save(sys.argv[1])
