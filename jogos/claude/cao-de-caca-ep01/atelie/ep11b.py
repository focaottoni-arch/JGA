# EP 11 — mapas da continuação (alto do prédio, rua do bar de manhã, corte do prédio vazio) e o arquivo temporada-1/ep-11-samurai/dados.js.
import json, random
from ep07 import *
import lutadores11 as L11, bustos11 as B11
def topo11():  # laje com vista para a praça do EP 09
    w, h = 760, 440; H = 176; im, g = tela(w, h, '#8c8078'); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(5)
    pr = Image.open(IMGS + 'praca9.png').convert('RGBA'); O = Image.open(IMGS + 'objetos9.png').convert('RGBA'); D = json.loads(open('../temporada-1/ep-09-o-projeto-de-eliminacao/dados.js').read().split('OB9 = ')[1].split('; Object')[0]) if 'OB9 = ' in open('../temporada-1/ep-09-o-projeto-de-eliminacao/dados.js').read() else None
    def ob(n, x, y, d=1): i = D['n'].index(n); c = O.crop((i % 8 * OW, i // 8 * OH, i % 8 * OW + OW, i // 8 * OH + OH)); c = c if d > 0 else c.transpose(0); pr.alpha_composite(c, (max(0, x - 64), max(0, y - 92))) if 0 <= x - 64 <= 832 and y - 92 >= 0 else None
    L = [('fonte9', 480, 236), ('arvd9', 110, 196), ('arvd9', 236, 182), ('arvd9', 724, 182), ('arvd9', 860, 196), ('banco9', 480, 338), ('banco9', 250, 268), ('banco9', 712, 268), ('arvd9', 902, 344), ('arvd9', 80, 340), ('arvd9', 190, 470), ('arvd9', 774, 472), ('lum9', 330, 214), ('lum9', 630, 214), ('lum9', 330, 446), ('lum9', 630, 446)]
    def gente_(f, K, e, L, k, x, y): i = K['e'].index(e) * 3 + 'bcl'.index(L); j = K['p'].index(k); a = Image.open(IMGS + f + '.png').convert('RGBA').crop((j * W, i * H_, j * W + W, i * H_ + H_)); pr.alpha_composite(a, (x - 42, y - 70))
    H_ = 80; F7 = json.loads(open('../temporada-1/ep-07-o-outro-lado-da-moeda/dados.js').read().split('F7 = ')[1].split(', BU7')[0]); K = {n: f for f, n in F7}
    for n, x, y in sorted(L, key=lambda q: q[2]):
        ob(n, x, y)
        if n == 'banco9' and x == 480: gente_('lut_l8', K['lut_l8'], 'l8o', 'b', 'sen', 460, 339); gente_('lut_bra', K['lut_bra'], 'bra', 'b', 'se1', 500, 339)
    v = pr.resize((int(960 * .72), int(500 * .72)), Image.LANCZOS).convert('RGB'); X0 = (w - v.width) // 2; im.paste(v.crop((0, 108, v.width, 108 + H + 12)), (X0, -12)); [im.paste(v.crop((0 if s else v.width - 40, 108, 40 if s else v.width, 108 + H + 12)), (0 if s else X0 + v.width, -12)) for s in (1, 0)]
    A = np.asarray(im).astype(float); yy = np.arange(h)[:, None, None]; f = np.clip(1 - yy / H, 0, 1) * .3 + .1; m = (yy < H); A = np.where(m, A * (1 - f) + np.array((240, 216, 180)) * f, A); im = Image.fromarray(A.astype('uint8')); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c)
    R(0, H - 14, w, 5, '#e0cdb0'); R(0, H - 9, w, 9, '#b8a08c'); R(0, H, w, 22, '#7c6c68'); R(0, H + 20, w, 3, '#54484c'); [R(x, H, 1, 20, '#6c5c5c') for x in range(20, w, 46)]
    R(0, H + 23, w, h, '#8c847e'); [R(0, y, w, 1, '#7c746f') for y in range(H + 58, h, 46)]; [R(x, H + 23, 1, h, '#7c746f') for x in range(34, w, 92)]
    for _ in range(60): x, y = r.randrange(w), r.randrange(H + 30, h - 30); a = r.randrange(6, 40); g.ellipse([x, y, x + a, y + a // 4], fill=hexc(r.choice(['#857d78', '#948c85', '#7e7671'])))
    for _ in range(90): R(r.randrange(w), r.randrange(H + 26, h - 24), 2, 1, r.choice(['#a89c90', '#6c6460', '#c08c50']))
    R(0, h - 26, w, 26, '#5c4c4c'); R(0, h - 26, w, 5, '#c0ab94'); [R(x, h - 21, 1, 21, '#4c3e40') for x in range(0, w, 20)]
    # casinha da escada
    R(566, H - 62, 124, 138, '#3c3034'); R(570, H - 58, 116, 132, '#a4705c'); [R(570, y, 116, 1, '#8c5c4c') for y in range(H - 54, H + 74, 7)]; R(560, H - 70, 136, 12, '#d8c4a8'); R(560, H - 60, 136, 3, '#5c4a48'); R(604, H + 4, 46, 72, '#2c2428'); R(608, H + 8, 38, 68, '#4c6460'); R(612, H + 14, 30, 22, '#2c3a40'); R(638, H + 44, 4, 8, '#e0c888'); R(600, H + 74, 54, 5, '#c8b8a0'); R(660, H + 14, 18, 12, '#e8dcc0'); R(662, H + 18, 14, 2, '#8c3a3c'); R(624, H - 8, 6, 6, '#f0d080')
    # caixa d'água, ar-condicionado, claraboia
    for x in (74, 146): R(x, H + 44, 6, 40, '#3c3438')
    R(62, H - 26, 104, 74, '#2c2428'); R(66, H - 22, 96, 66, '#5c7c84'); [R(x, H - 22, 2, 66, '#4c6870') for x in range(78, 162, 14)]; R(66, H - 22, 96, 8, '#8cacb0'); R(58, H - 34, 112, 10, '#b8c4c0'); R(66, H + 30, 96, 14, '#4c6870')
    for x, y in ((250, 300), (310, 300)): R(x - 3, y - 3, 56, 48, '#2c2428'); R(x, y, 50, 40, '#b4b0a8'); g.ellipse([x + 9, y + 4, x + 41, y + 34], fill=hexc('#5c5858')); g.ellipse([x + 14, y + 9, x + 36, y + 29], fill=hexc('#44403f')); R(x + 23, y + 17, 5, 5, '#c8c0b0'); R(x, y + 36, 50, 5, '#8c8880')
    R(438, 316, 96, 58, '#4c4444'); R(442, 320, 88, 48, '#8cacb4'); [R(442 + k * 29, 320, 2, 48, '#4c4444') for k in (1, 2)]; g.polygon([(450, 368), (478, 320), (490, 320), (462, 368)], fill=hexc('#b8d0d0'))
    A = np.asarray(im).astype(float); yy, xx = np.mgrid[0:h, 0:w]; K = np.ones(A.shape) * np.array((1.08, 1.02, .94)); sh = (yy > H + 22) & (((xx > 566 - (yy - H - 22) * .55) & (xx < 690 - (yy - H - 22) * .55) & (yy < H + 170)) | ((xx > 62 - (yy - H - 22) * .5) & (xx < 166 - (yy - H - 22) * .5) & (yy < H + 150)) | (yy < H + 34)); 
    pr_ = np.zeros((h, w), bool); pr_[H - 70:H + 79, 560:696] = 1; pr_[H - 34:H + 84, 58:170] = 1; K[sh & ~pr_] *= (.72, .72, .86); im = Image.fromarray(np.clip(A * K, 0, 255).astype('uint8'))
    return im, dict(w=w, h=h, s=[[0, 0, w, H + 24], [560, 0, 606, H + 80], [648, 0, 696, H + 80], [606, 0, 648, H + 64], [56, 0, 172, H + 86], [246, 296, 362, 344], [438, 330, 534, 372], [0, h - 30, w, h], [0, 0, 8, h], [w - 8, 0, w, h]])
def rua11():  # a rua do EP 06, de manhã: o bar de portas fechadas
    im, m = rua6([(0, 120, '#2c2834', None, 0, 0), (120, 250, '#64566c', None, 0, 0), (370, 270, '#5c6874', 'HOTEL', '#f0a0a8', 0), (640, 410, '#5c464c', 'BAR MEIA-LUZ', '#c8a468', 2)], 1050, [330, 620, 960], (788, 858), 31, 1); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c)
    for y in range(0, 152): R(0, y, 120, 1, '#%02x%02x%02x' % mist((40, 38, 52), (84, 80, 92), y / 152))
    R(0, 0, 10, 150, '#3c3440'); R(106, 0, 14, 150, '#3c3440'); R(118, 0, 6, 152, '#5c5058'); R(30, 96, 26, 34, '#34443c'); R(30, 94, 26, 4, '#4c6054')
    for k in (0, 1):  # persianas abaixadas
        X = 666 + k * 214; R(X, 73, 110, 60, '#4c3c3c'); [R(X, y, 110, 1, '#3c2e30') for y in range(75, 133, 4)]; [R(X + q * 27, 73, 2, 60, '#1c1418') for q in range(1, 4)]
    X = 788; [R(X + a, 72, 22, 34, '#3c3a48') for a in (6, 42)]; [g.polygon([(X + a, 106), (X + a + 12, 72), (X + a + 18, 72), (X + a + 6, 106)], fill=hexc('#54586c')) for a in (6, 42)]; R(X + 13, 88, 44, 17, '#241a1c'); R(X + 15, 90, 40, 13, '#d8ccb0'); letras(g, X + 35, 88, 'FECHADO', 11, '#8c2c38', 'c')
    A = np.asarray(im).astype(float); yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]]; K = np.ones(A.shape) * np.array((1.6, 1.52, 1.4)); s = (yy > 150) & (yy < 150 + 26 + (xx // 90 % 3) * 7); K[s] *= (.72, .74, .86); K[(yy <= 150)] *= (.96, .94, .98); im = Image.fromarray(np.clip(A * K, 0, 255).astype('uint8')); m['s'] = [[0, 0, 12, 152], [104, 0, 788, 152], [858, 0, 1050, 152], [0, 372, 1050, 430]]; return im, m
def corte11():  # o mesmo corte do EP 06, de manhã e sem ninguém
    im = Image.open(IMGS + 'corte6.png').convert('RGB'); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); A = np.asarray(im).astype(int); y = np.arange(260)[:, None] / 260; ceu = np.array((150, 178, 196)) * (1 - y[..., None]) + np.array((236, 212, 176)) * y[..., None]; N = A.copy().astype(float); N[:260, :150] = ceu[:, :1].repeat(150, 1); N[:260, 570:] = ceu[:, :1].repeat(150, 1); N[:88] = ceu[:88, :1].repeat(720, 1); N[88:100, :142] = ceu[88:100, :1].repeat(142, 1); N[88:100, 578:] = ceu[88:100, :1].repeat(142, 1); im = Image.fromarray(N.astype('uint8')); g = ImageDraw.Draw(im); R = lambda x, y, a, b, c: R_(g, x, y, a, b, c); r = random.Random(8)
    R(142, 88, 8, 12, '#5c4448'); R(570, 88, 8, 12, '#5c4448')
    for k in list(range(0, 4)) + list(range(13, 17)): x = k * 46 - (12 if k > 9 else 0); v = r.randrange(70, 150); x1 = min(x + 44, 150) if k < 9 else x + 44; x = x if k < 9 else max(570, x); (R(x, 254 - v, x1 - x, v, '#a08c90') if x1 > x else None); [R(x + 6 + a * 11, 262 - v + b * 14, 5, 7, '#c8b4a4') for a in range(3) for b in range(v // 15) if x + 6 + a * 11 < x1 - 5]
    [R(170 + k * 66, 108, 34, 26, '#6c7c8c') for k in range(6)]; R(162, 154, 300, 96, '#5c4640'); R(528, 154, 30, 96, '#5c4640'); [R(180 + k * 52, 162, 30, 26, '#3c2820') for k in range(4)]; [R(184 + k * 13 % 200, 170, 4, 14, ['#4c6c4c', '#8c5c34', '#6c2c30'][k % 3]) for k in range(14)]; R(180, 214, 150, 36, '#4c2c20'); R(176, 210, 158, 6, '#745040'); g.polygon([(360, 154), (400, 154), (350, 250), (300, 250)], fill=hexc('#84685a'))
    for i in range(4): R(0, 1054 + i * 26, 130 - i * 24, 27, '#16141e'); R(480 + i * 24, 1054 + i * 26, 720, 27, '#16141e')
    for i in range(4): R(0, 1080 + i * 26, 130 - i * 24, 26, '#2c2836'); R(480 + i * 24, 1080 + i * 26, 720, 26, '#2c2836'); [R(x, 1070 + i * 26, 9, 11, '#3c2430') for x in list(range(4, 122 - i * 24, 13)) + list(range(486 + i * 24, 716, 13))]
    return im
if __name__ == '__main__':
    q = lambda im, n, c=200: im.quantize(c, dither=0).save(f'{IMGS}{n}.png', optimize=True); M = {}
    for n, f in (('topo11', topo11), ('rua11', rua11)): im, m = f(); q(im, n); M[n] = m
    q(corte11(), 'corte11'); F = L11.monta(); v = Image.open(IMGS + 'topo11.png').convert('RGB').crop((180, 0, 540, 176)).resize((160, 80), Image.LANCZOS); v = v.filter(ImageFilter.GaussianBlur(2.4)); v.save(IMGS + 'fundotopo.png', optimize=True); Image.open(IMGS + 'rua11.png').convert('RGB').crop((500, 0, 1040, 300)).filter(ImageFilter.GaussianBlur(7)).resize((160, 80)).save(IMGS + 'fundorua11.png', optimize=True)
    open('../temporada-1/ep-11-samurai/dados.js', 'w').write('// Gerado por atelie/ep11b.py: folhas, rostos e mapas do EP 11.\nconst F11 = ' + json.dumps(F) + ', BU11 = ' + json.dumps(list(B11.BU11)) + '; Object.assign(MP, ' + json.dumps(M) + ');\n')
    Z = Image.new('RGB', (1830, 900), (40, 40, 40)); Z.paste(Image.open(IMGS + 'topo11.png').convert('RGB'), (0, 0)); Z.paste(Image.open(IMGS + 'rua11.png').convert('RGB'), (0, 450)); a = Image.open(IMGS + 'corte11.png').convert('RGB'); Z.paste(a.resize((520, 895)), (1070, 0)); a = Image.open(IMGS + 'lut_impx.png').convert('RGBA'); Z.paste((110, 100, 108), (780, 0, 1060, 440)); [Z.paste(a.crop((i * 84, 0, i * 84 + 84, 240)), (770 + i % 3 * 90, i // 3 * 110 - 0), a.crop((i * 84, 0, i * 84 + 84, 240)).crop((0, 0, 84, 80)).copy() if 0 else a.crop((i * 84, 0, i * 84 + 84, 240))) for i in range(0)]; [Z.paste(a.crop((i * 84, j * 80, i * 84 + 84, j * 80 + 80)), (776 + (i % 5) * 56, i // 5 * 222 + j * 72), a.crop((i * 84, j * 80, i * 84 + 84, j * 80 + 80))) for i in range(10) for j in range(3)]
    Z.save('/tmp/claude-0/s/517855248896/scratchpad/t16/m3.png')
