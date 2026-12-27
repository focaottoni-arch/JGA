# EP 03, saída refeita: 17 andando de frente (corpo inteiro), o homem sentado de cabeça baixa e a rua do galpão. Grava img/frente17.png, sentado.png, ruafab.png e temporada-1/ep-03-primeiro-o-trafico/dados-rua.js
import math, json
from jornal_cenas import *
W7, H7, X, NQ = 160, 280, 80, 16
P7 = '#ecd2c0'; J7 = '#24262f'; J8 = '#2e313d'; C7 = '#1f2029'; LV = '#15151c'; BT = '#17161d'
def corpo17(i):
    s = Des(W7, H7); s.lim = 120; p = i / NQ * math.tau; sn, cs = math.sin(p), math.cos(p); b = 3.4 * abs(sn); g = -cs * 0 + sn * 1.6; x = X + g
    def perna(d):
        f = d * sn; up = max(0, d * cs) * 12; k = 1 + .13 * f; t = -.22 if f < -.15 else 0; hx, hy = x + d * 11, 160 + b; kx, ky = X + d * (13 + up * .12), 206 + f * 5 - up * .45 + b * .4; fx, fy = X + d * (11.5 - f * 1.5), 256 + f * 11 - up
        s.lin([(hx, hy), (kx, ky)], [24 * k, 18.6 * k], C7, base=t); s.lin([(kx, ky), (fx, fy - 5)], [18.2 * k, 14 * k], C7, base=t, linha=0); s.lin([(kx - 5 * k, ky + 2), (kx + 4 * k, ky + 3.4)], 1, '#3c3e4c', linha=0)
        s.lin([(fx, fy - 13), (fx, fy - 4)], 15.4 * k, BT, base=t); s.pol([(fx - 8.4 * k, fy - 5), (fx + 8.4 * k, fy - 5), (fx + 9.4 * k + d, fy + 5 * k), (fx + 6 * k + d, fy + 9 * k), (fx - 6 * k + d, fy + 9 * k), (fx - 9.4 * k + d, fy + 5 * k)], BT, suave=1, base=t + .05); s.lin([(fx - 7 * k + d, fy + 7.6 * k), (fx + 7 * k + d, fy + 7.6 * k)], 2, '#3a3844', linha=0)
    def braco(d):
        f = -d * sn; a = max(0, f); k = 1 + .2 * f; t = -.24 if f < -.1 else .02; ox, oy = x + d * (32.4 - abs(sn)), 96 + b + f * 1.6; ex, ey = x + d * (41.6 + 1.4 * a), 128 + b - 2.4 * a; mx, my = x + d * (39.6 - 9 * a - 2 * min(0, f) * -1), 158 + b - (17 * a if f > 0 else 5 * f)
        s.lin([(ox, oy), (ex, ey)], [20, 17 * k], J7, base=t, linha=0); s.lin([(ex, ey), (mx, my)], [16.8 * k, 12.6 * k], J7, base=t, linha=0); s.lin([(ox - d * 9.6, oy + 12), (ex - d * 8 * k, ey + 1)], 1.3, '#0e0d13', linha=0); s.lin([(ex - d * 8 * k, ey + 1), (mx - d * 6.4 * k, my - 3)], 1.2, '#0e0d13', linha=0); [s.lin([(ex - d * 5 * k, ey + q), (ex + d * 3 * k, ey + q + 1.6)], .9, '#3a3d4a', linha=0) for q in (-2, 3)]
        dx, dy = mx - ex, my - ey; n = max(1, math.hypot(dx, dy)); dx /= n; dy /= n; s.lin([(mx - dy * 5.4 * k, my + dx * 5.4 * k), (mx + dy * 5.4 * k, my - dx * 5.4 * k)], 4, '#3c4050'); hx, hy = mx + dx * 8, my + dy * 8; s.eli(hx, hy, 7.2 * k, 8 * k, LV, base=t + .1); [s.lin([(hx - 4 * k + q * 2.8 * k, hy + .4), (hx - 3.6 * k + q * 2.6 * k, hy + 6 * k)], .9, '#3a3a46', linha=0) for q in range(4)]; s.lin([(hx - d * 6 * k, hy - 3), (hx - d * 5 * k, hy + 4.4)], 3.6 * k, LV)
    tr = 1 if sn < 0 else -1; perna(tr); braco(-tr if -(-tr) * sn < 0 else tr); perna(-tr)
    h = -sn * 1.6; s.pol([(x - 18, 80 + b), (x - 35, 88 + b), (x - 37, 104 + b), (x - 30, 134 + b), (x - 28 + h, 166 + b), (x + 28 + h, 166 + b), (x + 30, 134 + b), (x + 37, 104 + b), (x + 35, 88 + b), (x + 18, 80 + b)], J7)
    s.pol([(x - 27, 150 + b), (x + 27, 150 + b), (x + 28.4 + h, 167 + b), (x - 28.4 + h, 167 + b)], J8, linha=0); s.lin([(x - 27, 151 + b), (x + 27, 151 + b)], 1, '#14141a', linha=0)
    [s.lin([(x + d * 11, 134 + b), (x + d * 22, 146 + b)], 1.4, '#4c5064', linha=0) for d in (-1, 1)]; [s.lin([(x + d * 30, 98 + b), (x + d * 13, 108 + b)], 1, '#393c49', linha=0) for d in (-1, 1)]; s.lin([(x, 92 + b), (x + h * .6, 166 + b)], 2, '#5a5f78', linha=0); s.lin([(x + 1.4, 92 + b), (x + 1.4 + h * .6, 166 + b)], .8, '#14141a', linha=0); s.eli(x, 106 + b, 1.5, 2.6, '#a8acc0', linha=0)
    s.pol([(x - 25, 76 + b), (x - 12, 86 + b), (x, 95 + b), (x + 12, 86 + b), (x + 25, 76 + b), (x + 21, 90 + b), (x + 6, 104 + b), (x, 107 + b), (x - 6, 104 + b), (x - 21, 90 + b)], J8)
    braco(tr if -(-tr) * sn < 0 else -tr); return s.fim(cor='#0c0a12')
def cabeca17(m):  # capuz, franja de lado e máscara; olhos neutros
    s = Des(W7, 110); s.lim = 120; x, y = X, 48
    s.pol([(x - 23, y + 30), (x - 28, y + 8), (x - 27, y - 14), (x - 17, y - 32), (x, y - 38), (x + 17, y - 32), (x + 27, y - 14), (x + 28, y + 8), (x + 23, y + 30), (x + 10, y + 37), (x - 10, y + 37)], J7, suave=1)
    s.pol([(x - 20.6, y + 14), (x - 22, y - 8), (x - 14, y - 24), (x, y - 28), (x + 14, y - 24), (x + 22, y - 8), (x + 20.6, y + 14), (x + 11, y + 26), (x - 11, y + 26)], '#100e15', suave=1, chapado=1, linha=0)
    s.pol([(x - 17, y - 10), (x + 17, y - 10), (x + 17.6, y + 6), (x + 14, y + 16), (x + 7, y + 23), (x - 7, y + 23), (x - 14, y + 16), (x - 17.6, y + 6)], P7, suave=1)
    for d in (-1, 1):
        ex = x + d * 8.4; e = int(round(ex))
        if m: s.lin([(ex - 5, y + 3), (ex, y + 4.4), (ex + 5, y + 3)], 1.6, '#1a141c', linha=0)
        else:
            [s.px(e + a, y + b_, '#dcdce4' if b_ > 1 else '#c8c8d2') for a in range(-4, 5) for b_ in range(1, 5) if not (abs(a) == 4 and b_ in (1, 4))]; [s.px(e + a, y + b_, '#788498' if b_ > 1 else '#3c4456') for a in range(-2, 2) for b_ in range(0, 5)]; [s.px(e + a, y + b_, '#14141c') for a in (-1, 0) for b_ in (1, 2)]; [s.px(e + a, y + (abs(a) > 4), '#16121a') for a in range(-5, 6)]; [s.px(e + a, y - 1, '#16121a') for a in range(-4, 5)]; [s.px(e + a, y - 3, '#c8a694') for a in range(-3, 4)]
        s.lin([(x + d * 4.4, y - 5.6), (x + d * 13.6, y - 6.6)], 2, '#1b1a24', linha=0)
    s.pol([(x - 18, y + 7.4), (x - 7, y + 8), (x, y + 6), (x + 7, y + 8), (x + 18, y + 7.4), (x + 16, y + 18), (x + 8, y + 26), (x - 8, y + 26), (x - 16, y + 18)], '#1c1d26'); s.lin([(x - 16.6, y + 9), (x - 6, y + 9.6), (x, y + 8), (x + 6, y + 9.6), (x + 16.6, y + 9)], 1, '#4c5064', linha=0); s.lin([(x, y + 11), (x, y + 22)], .9, '#343643', linha=0)
    h = '#20212c'; s.pol([(x + 8, y - 26), (x + 16, y - 15), (x + 20, y - 2), (x + 18, y + 8), (x + 15, y - 4), (x + 9, y - 13), (x + 3, y - 9), (x - 5, y - 2), (x - 9, y + 1), (x - 8, y - 5), (x - 14, y + 1), (x - 17, y + 9), (x - 20, y + 2), (x - 19, y - 14), (x - 10, y - 26)], h); s.lin([(x - 11, y - 18), (x - 2, y - 20.6), (x + 6, y - 19)], 1.4, '#565c78', linha=0); s.lin([(x - 14, y - 12), (x - 9, y - 14.6)], 1, '#565c78', linha=0)
    for d in (-1, 1): s.lin([(x + d * 21.4, y + 24), (x + d * 23.6, y + 6), (x + d * 22.4, y - 12), (x + d * 13, y - 28), (x, y - 32.6)], 2.4, '#3c3f4e', linha=0)
    return s.fim(cor='#0c0a12')
def sentado():  # encostado na parede, pernas esticadas, cabeça caída no peito. Sem sangue nem ferimento.
    s = Des(190, 170); s.lim = 120; x = 95; pe = '#deb79c'; so = '#a87c64'; c = '#3a3a3c'; F = lambda P, e=1.1: s.lin(P, e, so, linha=0)
    s.pol([(x - 17, 50), (x - 38, 55), (x - 45, 70), (x - 38, 100), (x - 29, 128), (x + 29, 128), (x + 38, 100), (x + 45, 70), (x + 38, 55), (x + 17, 50)], pe, suave=1); F([(x - 30, 84), (x - 14, 90), (x - 2, 86)]); F([(x + 2, 86), (x + 14, 90), (x + 30, 84)]); F([(x, 86), (x, 116)], 1); [F([(x - 11, v), (x + 11, v)], 1) for v in (99, 108)]; [F([(x + d * 14, 95), (x + d * 13, 114)], 1) for d in (-1, 1)]
    s.pol([(x - 30, 118), (x + 30, 118), (x + 34, 134), (x - 34, 134)], c); s.lin([(x - 29, 119), (x + 29, 119)], 4, '#16151a', linha=0); s.lin([(x - 4, 119), (x + 4, 119)], 4, '#8c8478', linha=0)
    for d in (-1, 1):
        s.lin([(x + d * 17, 127), (x + d * 33, 134)], [25, 22], c, linha=0); s.lin([(x + d * 33, 134), (x + d * 40, 150)], [22, 18], c, linha=0); F([(x + d * 24, 137), (x + d * 34, 143)]) if 0 else s.lin([(x + d * 27, 128), (x + d * 38, 133)], 1.2, '#5a5a5c', linha=0); s.lin([(x + d * 3, 134), (x + d * 24, 146)], 1.3, '#17161a', linha=0)
        s.pol([(x + d * 31, 146), (x + d * 51, 146), (x + d * 53, 158), (x + d * 48, 165), (x + d * 35, 165), (x + d * 30, 158)], '#1e1c22', suave=1); s.pol([(x + d * 34, 151), (x + d * 49, 151), (x + d * 49.6, 159), (x + d * 46, 162), (x + d * 37, 162), (x + d * 33.6, 159)], '#48444a', suave=1, linha=0, chapado=1); [s.lin([(x + d * 35, v), (x + d * 48, v)], 1, '#26242a', linha=0) for v in (154, 157.4)]
        s.lin([(x + d * 39, 67), (x + d * 54, 98)], [23, 19], pe, linha=0); s.lin([(x + d * 54, 98), (x + d * 61, 128)], [18.6, 13], pe, linha=0); s.lin([(x + d * 32, 77), (x + d * 45, 101)], 1.2, so, linha=0); s.lin([(x + d * 45, 101), (x + d * 54, 126)], 1.1, so, linha=0); s.lin([(x + d * 59.6, 121), (x + d * 61.4, 129)], 14.6, '#a03040'); s.eli(x + d * 63, 137, 8.4, 7.4, '#202128'); [s.lin([(x + d * (58.4 + q * 3.6), 141), (x + d * (58 + q * 4.2), 146)], 3.2, pe, linha=0) for q in range(4)]
    s.pol([(x - 13, 44), (x + 13, 44), (x + 21, 57), (x - 21, 57)], '#b88c74', linha=0)
    for d in (-1, 1): s.pol([(x + d * 18, 41), (x + d * 24, 38), (x + d * 25, 47), (x + d * 19, 53)], pe, suave=1)
    s.pol([(x - 20, 44), (x - 19, 28), (x - 10, 17), (x + 3, 15), (x + 15, 21), (x + 21, 34), (x + 20, 50), (x + 15, 62), (x + 8, 69), (x - 7, 69), (x - 15, 61)], pe, suave=1); s.pol([(x - 12, 27), (x - 4, 20), (x + 3, 21), (x - 5, 28)], '#fae6d6', suave=1, linha=0)
    for d in (-1, 1): s.lin([(x + 1 + d * 4.4, 54.6), (x + 1 + d * 13.4, 51.6)], 2.4, '#7c5440', linha=0); s.lin([(x + 1 + d * 5, 58.6), (x + 1 + d * 9, 59.8), (x + 1 + d * 13, 58)], 1.4, '#4c3430', linha=0)
    s.pol([(x - 2.4, 62), (x + 1, 55), (x + 4.4, 62), (x + 1, 64.4)], '#ecc4a8', linha=0, suave=1); s.lin([(x - 2.6, 63.4), (x + 1, 65), (x + 4.6, 63.4)], 1, so, linha=0); s.lin([(x - 4, 67.4), (x + 6, 67.4)], 1.2, '#7c4c40', linha=0); s.pol([(x - 13, 70), (x + 14, 70), (x + 9, 75), (x - 8, 75)], '#b08670', linha=0, chapado=1); return Image.fromarray(s.fim(cor='#120c12'))
def frentefab():  # a parede do galpão vista de frente, em tamanho de cinema
    w, h, B = 1100, 520, 330; im = Image.new('RGB', (w, h)); im.paste(grad(w, B, '#3c4458', '#525c74'), (0, 0)); g = ImageDraw.Draw(im); r = random.Random(7)
    for x in range(0, w, 12): R_(g, x, 0, 1, B, '#333a4c'); R_(g, x + 1, 0, 2, B, '#626c86'); R_(g, x + 7, 0, 3, B, '#465068')
    R_(g, 0, B - 116, w, 116, '#2c4468'); R_(g, 0, B - 120, w, 5, '#c0c6d4'); R_(g, 0, B - 115, w, 3, '#1c2c48'); [R_(g, x, B - 112, 1, 112, '#243a5a') for x in range(0, w, 60)]
    R_(g, 0, B - 12, w, 12, '#1c2434')
    X, L = 640, 250; R_(g, X - 12, B - 246, L + 24, 246, '#1a1d28'); R_(g, X - 8, B - 242, L + 16, 242, '#6c7488'); R_(g, X, B - 234, L, 234, '#23262f'); [(R_(g, X, y, L, 10, '#3a3f4c'), R_(g, X, y, L, 2, '#565c6c'), R_(g, X, y + 10, L, 3, '#181a22')) for y in range(B - 232, B - 4, 13)]; [R_(g, X - 8 + k * 24, B - 246, 12, 7, '#e0b040') for k in range(11)]; R_(g, X + L // 2 - 14, B - 20, 28, 6, '#8c90a0')
    R_(g, 215, 112, 230, 54, '#c8ccd8'); R_(g, 218, 115, 224, 48, '#182c54'); f = ImageFont.truetype(TTF[0], 40)
    g.fontmode = '1'; g.text((240, 119), 'LEITE LUARES', font=f, fill=hexc('#f0f2f8'))
    R_(g, 596, B - 170, 18, 26, '#4c5468'); R_(g, 600, B - 166, 10, 4, '#e04040'); R_(g, 600, B - 158, 10, 4, '#48b070')
    for x, a in ((330, 1), (X + L // 2, 1), (1010, 1)): R_(g, x - 14, 176 if x == 330 else B - 272, 28, 8, '#1a1d28'); R_(g, x - 11, 184 if x == 330 else B - 264, 22, 4, '#fff0c8')
    im.paste(grad(w, 70, '#5c6274', '#4a4f60'), (0, B)); g = ImageDraw.Draw(im); [g.line([(w / 2 + (x - w / 2) * .94, B), (w / 2 + (x - w / 2) * 1.12, B + 66)], fill=hexc('#3e4252'), width=2) for x in range(-100, w + 101, 74)]; g.line([(0, B + 26), (w, B + 26)], fill=hexc('#434858')); R_(g, 0, B, w, 3, '#7c8296'); R_(g, 0, B + 62, w, 5, '#9498a8'); R_(g, 0, B + 67, w, 14, '#2a2d38'); im.paste(grad(w, h - B - 81, '#262935', '#1c1e28'), (0, B + 81)); g = ImageDraw.Draw(im)
    for _ in range(1500): g.point((r.randrange(w), r.randrange(B + 82, h)), fill=hexc(r.choice(['#30333f', '#191b23', '#383b48'])))
    for x, y, a, b in ((180, B + 120, 130, 12), (740, B + 128, 170, 14)): g.ellipse([x - a, y - b, x + a, y + b], fill=hexc('#343c54')); g.ellipse([x - a * .7, y - b * .6, x + a * .8, y + b * .4], fill=hexc('#44506c'))
    # luz das lâmpadas na parede e no chão
    A = np.asarray(im).astype(float); yy, xx = np.mgrid[0:h, 0:w]; L2 = np.zeros((h, w))
    for x, y0, fo in ((330, 186, 1), (X + L // 2, B - 262, .7), (1010, B - 262, .8)): dy = np.clip(yy - y0, 0, None); la = 22 + dy * .62; L2 += fo * np.exp(-((xx - x) / la) ** 2) * (yy > y0) * np.clip(1.15 - dy / 380, 0, 1); L2 += .6 * fo * np.exp(-(((xx - x) / 190) ** 2 + ((yy - B - 26) / 34) ** 2))
    L2 = np.floor(np.clip(L2, 0, 1) * 12) / 12; A = A * (.5 + L2[..., None] * .75) + L2[..., None] * np.array([46, 34, 12]); return Image.fromarray(np.clip(A, 0, 255).astype('uint8'))
def ruafab():
    w, h, F = 1000, 560, 296; f = fabrica(); im = Image.new('RGB', (w, h)); im.paste(f.crop((0, 0, w, F)), (0, 0)); g = ImageDraw.Draw(im); im.paste(grad(w, 46, '#565b6c', '#484c5c'), (0, F)); g = ImageDraw.Draw(im); [g.line([(500 + (x - 500) * .96, F), (500 + (x - 500) * 1.06, F + 40)], fill=hexc('#3e4250')) for x in range(-40, 1080, 44)]; R_(g, 0, F, w, 2, '#7c8094'); R_(g, 0, F + 40, w, 3, '#8c90a0'); R_(g, 0, F + 43, w, 8, '#2c2f3a')
    im.paste(grad(w, 168, '#292c38', '#23252f'), (0, F + 51)); g = ImageDraw.Draw(im); r = random.Random(4)
    for _ in range(2600): a = r.choice(['#30333f', '#20222b', '#353845']); g.point((r.randrange(w), r.randrange(F + 52, F + 218)), fill=hexc(a))
    [R_(g, x, F + 132, 54, 4, '#a89a68') for x in range(16, w, 108)]
    for x, y, a, b in ((180, 392, 74, 12), (520, 454, 96, 14), (820, 402, 60, 9)): g.ellipse([x - a, y - b, x + a, y + b], fill=hexc('#34394c')); g.ellipse([x - a * .8, y - b * .7, x + a * .7, y + b * .5], fill=hexc('#3e4560'))
    R_(g, 0, F + 218, w, 3, '#8c90a0'); R_(g, 0, F + 221, w, 5, '#2c2f3a'); R_(g, 0, F + 226, w, h, '#454958'); [g.line([(x, F + 226), (x, h)], fill=hexc('#3a3d4a')) for x in range(0, w, 44)]; return im
if __name__ == '__main__':
    folha([corpo17(i) for i in range(NQ)], 8, '../img/frente17.png', W7, H7); folha([cabeca17(0), cabeca17(1)], 2, '../img/cabeca17.png', W7, 110); se = sentado(); se.save('../img/sentado.png', optimize=True); fr = frentefab(); fr.quantize(200, dither=0).save('../img/frentefab.png', optimize=True); ru = ruafab(); ru.quantize(200, dither=0).save('../img/ruafab.png', optimize=True)
    open('../temporada-1/ep-03-primeiro-o-trafico/dados-rua.js', 'w').write('// Gerado por atelie/rua3.py: rua em frente ao galpão (EP 03).\nObject.assign(MP, ' + json.dumps(dict(ruafab=dict(w=1000, h=560, s=[[0, 0, 1000, 300], [0, 540, 1000, 560]]))) + ');\n')
    A = Image.open('../img/frente17.png').convert('RGBA'); C = Image.open('../img/cabeca17.png').convert('RGBA'); R = Image.new('RGBA', (1600, 1500), (70, 76, 96, 255)); 
    for i in range(16):
        b = int(round(3.4 * abs(math.sin(i / NQ * math.tau)))); I = A.crop((i % 8 * W7, i // 8 * H7, i % 8 * W7 + W7, i // 8 * H7 + H7)); q = Image.new('RGBA', (W7, H7)); q.alpha_composite(I); q.alpha_composite(C.crop((0, 0, W7, 110)), (int(round(math.sin(i / NQ * math.tau) * 1)), b + 0)); R.alpha_composite(q, (i % 8 * 150, i // 8 * 280)) if i % 1 == 0 else None
        if i == 2: R.alpha_composite(q.crop((20, 0, 140, 180)).resize((480, 720), 0), (0, 570))
    R.alpha_composite(se.resize((570, 510), 0), (480, 570)); fr = fr.convert('RGBA'); fr.alpha_composite(se, (330 - 95, 330 - 126)); R.alpha_composite(fr.resize((1056, 500), 0), (500, 1000)); R.save(O + 'rua3.png')
