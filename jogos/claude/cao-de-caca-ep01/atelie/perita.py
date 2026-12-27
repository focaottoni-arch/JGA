# Põe na Perita (boneco) o coque e os óculos que ela já tem no retrato. Rode depois de ep04.py, uma vez só: ele redesenha img/bonecos5.png.
from PIL import Image
import numpy as np
P = '../img/bonecos5.png'; im = Image.open(P).convert('RGBA'); a = np.array(im); W, H = 84, 80
def px(x, y, c): a[y, x] = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
for l in range(3):  # 0 frente, 1 costas, 2 lado
    for c in range(a.shape[1] // W):
        X, Y = c * W, (9 + l) * H; q = a[Y:Y + H, X:X + W]; m = q[..., 3] > 0
        if not m.any(): continue
        r, g, b = (q[..., i].astype(int) for i in range(3)); cab = m & (r > 90) & (r > g * 1.5) & (r > b * 1.6)  # só o cabelo
        cab[int(np.argmax(m.any(1))) + 22:] = 0; ys, xs = np.nonzero(cab)
        if len(ys) < 40: continue
        t = int(ys.min()); cx = int(round(np.median(xs[ys <= t + 2]))) - (5 if l == 2 else 0)
        for y, w in ((-7, 2), (-6, 4), (-5, 5), (-4, 5), (-3, 5), (-2, 5), (-1, 4), (0, 3)):  # o coque
            for x in range(-w, w + 1):
                yy = Y + t + y + (2 if l == 2 else 1)
                px(X + cx + x, yy, '#24182a' if abs(x) == w or y == -7 else '#c87850' if y == -5 and x < 1 else '#a4543c' if y < -2 and x < 3 else '#7c3a30')
        if l == 1: continue
        olho = m & (g > r + 12) & (g > b - 6) & (g > 70); olho[:t + 6] = 0; olho[t + 22:] = 0; oy, ox = np.nonzero(olho)
        if len(oy) == 0: continue
        y0 = int(round(oy.mean())); lados = [ox] if l == 2 else [v for v in (ox[ox < ox.mean()], ox[ox >= ox.mean()]) if len(v)]
        cs = [int(round(v.mean())) for v in lados]
        for x0 in cs:
            for x in range(-3, 4): px(X + x0 + x, Y + y0 - 3, '#1c2030'); px(X + x0 + x, Y + y0 + 3, '#1c2030')
            for y in range(-3, 4): px(X + x0 - 3, Y + y0 + y, '#1c2030'); px(X + x0 + 3, Y + y0 + y, '#1c2030')
        if len(cs) == 2:
            for x in range(cs[0] + 3, cs[1] - 2): px(X + x, Y + y0 - 1, '#1c2030')
        elif l == 2:
            for x in range(cs[0] - 8, cs[0] - 2): px(X + x, Y + y0 - 1, '#1c2030')
Image.fromarray(a).save(P, optimize=True)
