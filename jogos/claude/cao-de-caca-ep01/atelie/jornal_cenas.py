# EP 03, cena "Ao vivo": estúdio, câmeras, fábrica, viatura, entrada interditada e a sala da televisão
import random, sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
from pixel import *
from bonecos import boneco, PO3, W as BW, H as BH
O = '/tmp/claude-0/s/517855248896/scratchpad/'; TTF = ['../fonte/jersey-10-latin-400-normal.woff2']
def grad(w, h, a, b, p=1.): im = Image.new('RGB', (w, h)); g = ImageDraw.Draw(im); [g.line([(0, y), (w, y)], fill=mist(hexc(a), hexc(b), (y / max(1, h - 1)) ** p)) for y in range(h)]; return im
def luz(im, pol, c, f, bl=8):  # facho ou mancha de luz somada
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(pol, fill=int(255 * f)); m = m.filter(ImageFilter.GaussianBlur(bl)); return ImageChops.add(im, Image.composite(Image.new('RGB', im.size, hexc(c)), Image.new('RGB', im.size), m))
def mancha(im, x, y, rx, ry, c, f): m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse([x - rx, y - ry, x + rx, y + ry], fill=int(255 * f)); m = m.filter(ImageFilter.GaussianBlur(min(rx, ry) * .5)); return ImageChops.add(im, Image.composite(Image.new('RGB', im.size, hexc(c)), Image.new('RGB', im.size), m))
R_ = lambda g, x, y, w, h, c: g.rectangle([x, y, x + w - 1, y + h - 1], fill=hexc(c))
def painel(g, x, y, w, h, c): R_(g, x, y, w, h, c); a = hexc(c); g.line([(x, y), (x + w - 1, y)], fill=mist(a, (255, 255, 255), .22)); g.line([(x, y), (x, y + h - 1)], fill=mist(a, (255, 255, 255), .12)); g.line([(x, y + h - 1), (x + w - 1, y + h - 1)], fill=mist(a, (0, 0, 0), .5)); g.line([(x + w - 1, y), (x + w - 1, y + h - 1)], fill=mist(a, (0, 0, 0), .4))
def cidade(g, x0, y0, w, h, r, base='#141c34'):
    x = x0
    while x < x0 + w:
        q = min(r.randrange(14, 34), x0 + w - x); a = r.randrange(int(h * .25), int(h * .8)); R_(g, x, y0 + h - a, q, a, r.choice([base, '#182240', '#101830']))
        [R_(g, X, Y, 2, 3, r.choice(['#e8b868', '#c89858', '#7c94c8'])) for X in range(x + 3, x + q - 3, 5) for Y in range(y0 + h - a + 4, y0 + h - 3, 6) if r.random() < .34]; x += q
def estudio():
    w, h, F = 1100, 600, 436; r = random.Random(8); im = grad(w, h, '#0c1220', '#1c2740'); g = ImageDraw.Draw(im)
    for x in range(0, w, 110): painel(g, x + 2, 84, 106, F - 86, '#1b2740'); [painel(g, x + 8, y, 94, 50, '#1e2c48') for y in range(96, F - 60, 58)]
    for X in (40, 790): R_(g, X - 8, 118, 286, 246, '#0a101c'); im.paste(grad(270, 230, '#101a38', '#3c3c60', 1.4), (X, 126)); g = ImageDraw.Draw(im); cidade(g, X, 126, 270, 230, r); [R_(g, X + k * 90 - 2, 126, 4, 230, '#0a101c') for k in (1, 2)]; [g.line([(X + k * 90 + 30, 126), (X + k * 90 + 4, 356)], fill=hexc('#2a3658')) for k in range(3)]
    R_(g, 360, 92, 380, 230, '#06090f'); painel(g, 366, 98, 368, 218, '#0d1524')  # telão (a imagem ao vivo entra por cima)
    for X in (338, 752): R_(g, X, 84, 10, F - 84, '#e8ecf4'); R_(g, X + 2, 84, 6, F - 84, '#ffffff')
    for X in (18, 324, 766, 1076): R_(g, X, 100, 4, F - 104, '#c02c44')
    im = mancha(im, 343, 260, 46, 190, '#50628c', .55); im = mancha(im, 757, 260, 46, 190, '#50628c', .55); g = ImageDraw.Draw(im)
    R_(g, 0, F - 10, w, 10, '#0c1220'); R_(g, 0, F - 11, w, 1, '#4c6088'); piso = im.crop((0, F - (h - F), w, F)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3)); im.paste(Image.blend(piso, grad(w, h - F, '#1a2438', '#0a0e18'), .66), (0, F)); g = ImageDraw.Draw(im); [g.line([(550 + (x - 550) * .62, F), (550 + (x - 550) * 1.5, h)], fill=hexc('#1c263c')) for x in range(-500, 1700, 90)]
    R_(g, 0, 40, w, 4, '#3c4660'); R_(g, 0, 66, w, 4, '#2c3448'); [g.line([(x, 42), (x + 14, 67), (x + 28, 42)], fill=hexc('#303a50'), width=2) for x in range(0, w, 28)]
    L = [(170, .5), (330, .8), (470, 1), (630, 1), (770, .8), (930, .5)]
    for x, f in L: R_(g, x - 3, 66, 6, 10, '#20283a'); g.polygon([(x - 12, 76), (x + 12, 76), (x + 17, 98), (x - 17, 98)], fill=hexc('#10141e')); R_(g, x - 15, 96, 30, 4, '#fff4d8')
    for x, f in L: im = luz(im, [(x - 12, 100), (x + 12, 100), (550 + (x - 550) * .7 + 90, 470), (550 + (x - 550) * .7 - 90, 470)], '#40445c', .42 * f, 12); im = mancha(im, x, 98, 26, 14, '#ffe8b8', .6)
    im = mancha(im, 550, 470, 330, 46, '#3a4462', .5); return im
def mesa():
    w, h = 520, 150; im = Image.new('RGBA', (w, h)); g = ImageDraw.Draw(im); g.polygon([(26, 0), (w - 26, 0), (w, 16), (0, 16)], fill=(*hexc('#5c6c90'), 255)); g.polygon([(30, 2), (w - 30, 2), (w - 8, 12), (8, 12)], fill=(*hexc('#7c8cb0'), 255)); g.polygon([(0, 16), (w, 16), (w - 34, h - 8), (34, h - 8)], fill=(*hexc('#141c30'), 255))
    for i in range(16, h - 8): k = (i - 16) / (h - 24); g.line([(34 * k, i), (w - 1 - 34 * k, i)], fill=(*mist(hexc('#26345a'), hexc('#0c1220'), k), 255))
    g.polygon([(2, 20), (w - 3, 20), (w - 5, 26), (4, 26)], fill=(*hexc('#e8ecf4'), 255)); g.polygon([(12, 58), (w - 13, 58), (w - 15, 64), (14, 64)], fill=(*hexc('#c02c44'), 255)); g.polygon([(34, h - 8), (w - 34, h - 8), (w - 50, h), (50, h)], fill=(*hexc('#05080f'), 255))
    f = ImageFont.truetype(TTF[0], 44); s = 'VÉRTICE'; q = f.getlength(s); g.fontmode = '1'; g.text((w / 2 - q / 2 + 2, 72), s, font=f, fill=(*hexc('#0a0e18'), 255)); g.text((w / 2 - q / 2, 70), s, font=f, fill=(*hexc('#dfe6f4'), 255)); g.polygon([(w / 2 - q / 2 - 40, 78), (w / 2 - q / 2 - 12, 78), (w / 2 - q / 2 - 26, 108)], fill=(*hexc('#c02c44'), 255))
    for X in (206, 306): g.rectangle([X, -2, X + 9, 9], fill=(*hexc('#9cb4cc'), 255)); g.rectangle([X + 1, 2, X + 8, 8], fill=(*hexc('#5c80a8'), 255))
    return im
def camera(op=1):  # câmera de estúdio com operador, vista de trás
    s = Des(230, 300); s.lim = 120; k = '#232a3a'
    if op: s.lin([(66, 190), (60, 300)], 44, '#151a26'); s.pol([(36, 126), (56, 112), (86, 112), (106, 128), (112, 210), (32, 210)], '#1a2030', suave=1); s.lin([(100, 136), (120, 158), (134, 142)], [16, 11], '#1a2030'); s.eli(71, 90, 18, 21, '#5c4438'); s.pol([(50, 92), (52, 70), (70, 62), (90, 70), (92, 90), (84, 80), (60, 80)], '#14141c', suave=1); s.lin([(53, 86), (56, 66), (71, 60), (86, 66), (90, 86)], 4, '#30384c'); s.eli(54, 92, 6, 9, '#3c465e'); s.eli(89, 92, 5, 9, '#3c465e')
    s.lin([(158, 196), (158, 300)], [18, 26], '#2c3448'); s.lin([(120, 190), (196, 190)], 7, '#39435a'); s.ret(118, 108, 78, 62, k); s.ret(124, 172, 66, 14, '#39435a'); s.ret(190, 118, 30, 42, '#1a202c'); s.ret(110, 96, 52, 40, '#10141c'); s.ret(114, 100, 44, 30, '#6c88b0', chapado=1, linha=0); s.ret(128, 88, 60, 12, '#39435a'); s.lin([(134, 88), (140, 74), (176, 74), (182, 88)], 5, '#39435a'); s.eli(184, 112, 3.4, 3.4, '#ff3c40', linha=0); s.brilho(184, 112, 16, '#ff4040', .4); [s.ret(172, 128 + q * 9, 14, 4, '#4c5874', linha=0) for q in range(4)]; return Image.fromarray(s.fim(cor='#05070c'))
def fabrica():
    w, h, F = 1000, 380, 296; r = random.Random(5); im = grad(w, h, '#0e1630', '#5c4a68', 1.5); g = ImageDraw.Draw(im); [g.point((r.randrange(w), r.randrange(130)), fill=hexc('#a8b4d8')) for _ in range(90)]
    for i in range(16): x = r.randrange(w); y = r.randrange(40, 170); g.ellipse([x - 90, y - 5, x + 90, y + 5], fill=mist(hexc('#1c2444'), hexc('#5c4a68'), y / 190))
    X = 0
    while X < w: a = r.randrange(20, 70); q = r.randrange(24, 60); R_(g, X, F - 60 - a, q, a + 60, '#1a1e38'); X += q
    # galpão com telhado em dente de serra
    for k in range(5): x = 250 + k * 96; g.polygon([(x, 142), (x + 96, 142), (x + 96, 100)], fill=hexc('#4c5670')); g.polygon([(x + 62, 138), (x + 92, 138), (x + 92, 110)], fill=hexc('#e8c078' if k in (1, 3) else '#2c3450'))
    painel(g, 250, 140, 480, F - 140, '#7c8496'); [g.line([(x, 142), (x, F)], fill=hexc('#6c7488')) for x in range(256, 730, 9)]; R_(g, 250, 232, 480, F - 232, '#4c6488'); R_(g, 250, 228, 480, 4, '#dfe4ec'); R_(g, 250, 140, 480, 5, '#a8b0c0')
    for x in (280, 640): R_(g, x - 4, 224, 72, 72, '#30384c'); R_(g, x, 228, 64, 68, '#8c94a4'); [g.line([(x, y), (x + 63, y)], fill=hexc('#6c7486')) for y in range(234, 296, 8)]
    R_(g, 440, 212, 112, 84, '#30384c'); R_(g, 446, 218, 100, 78, '#0a0c14'); [g.line([(446, y), (545, y)], fill=hexc('#1c2030')) for y in range(224, 296, 8)]; [R_(g, 392 + k * 14, 240, 10, 22, '#e8c078' if k == 0 else '#26304a') for k in range(2)]
    R_(g, 356, 154, 268, 48, '#1c2c50'); g.rectangle([358, 156, 621, 199], outline=hexc('#dfe8f4'), width=2); f = ImageFont.truetype(TTF[0], 34); g.fontmode = '1'; g.text((412, 160), 'LEITE LUARES', font=f, fill=hexc('#f4f6fa')); s = [(384, 164), (392, 164), (392, 172), (397, 179), (397, 195), (379, 195), (379, 179), (384, 172)]; g.polygon(s, fill=hexc('#f4f6fa')); R_(g, 380, 183, 17, 7, '#4c80b8')
    for k in range(3):  # tanques de leite
        x = 60 + k * 62; [g.line([(x + i, 74 + abs(i - 26) // 4), (x + i, F)], fill=mist(hexc('#eef2f6'), hexc('#4c5470'), min(1, abs(i - 15) / 36))) for i in range(52)]; [g.arc([x, y, x + 51, y + 10], 0, 180, fill=hexc('#7c869c')) for y in range(100, 280, 36)]; R_(g, x + 22, 60, 8, 14, '#6c7690'); R_(g, x + 4, 150, 44, 26, '#4c80b8'); g.text((x + 11, 148), 'LEITE'[:0] + '0' + str(k + 1), font=ImageFont.truetype(TTF[0], 24), fill=hexc('#ffffff'))
    g.line([(60, 92), (240, 92)], fill=hexc('#5c6680'), width=4); g.line([(240, 92), (240, 180), (252, 180)], fill=hexc('#5c6680'), width=5)
    R_(g, 780, 100, 26, F - 100, '#5c5468'); R_(g, 780, 100, 6, F - 100, '#7c7488'); [R_(g, 780, y, 26, 8, '#a84848') for y in (104, 124)]; painel(g, 830, 214, 130, F - 214, '#5c6478'); [R_(g, 846 + k * 38, 236, 24, 22, '#e8c078' if k == 1 else '#26304a') for k in range(3)]
    im.paste(grad(w, h - F, '#2c3044', '#14161f'), (0, F)); g = ImageDraw.Draw(im); R_(g, 0, F, w, 3, '#6c7084'); ref = im.crop((0, F - 60, w, F)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3)); im.paste(Image.blend(im.crop((0, F + 3, w, F + 63)), ref, .3), (0, F + 3)); g = ImageDraw.Draw(im); [R_(g, x, F + 44, 46, 3, '#8c8c90') for x in range(10, w, 90)]
    for x in (316, 676): im = luz(im, [(x - 4, 204), (x + 4, 204), (x + 46, F + 26), (x - 46, F + 26)], '#a08850', .5, 7)
    return im
def entrada():  # porta do bunker por dentro da fábrica, isolada
    w, h, F = 820, 380, 270; im = grad(w, h, '#1c222e', '#4c5664'); g = ImageDraw.Draw(im); [painel(g, x, 0, 80, F, '#48525f') for x in range(0, w, 82)]; R_(g, 0, F - 70, w, 70, '#5c7894'); R_(g, 0, F - 74, w, 4, '#dfe4ec')
    for k, x in enumerate((40, 118, 640, 720)): [g.line([(x + i, 60), (x + i, F + 6)], fill=mist(hexc('#e4eaf0'), hexc('#4c5668'), min(1, abs(i - 18) / 44))) for i in range(64)]; [R_(g, x, y, 64, 4, '#6c7890') for y in (84, 150, 220)]; g.ellipse([x + 20, 104, x + 44, 128], fill=hexc('#f0f0ea'), outline=hexc('#3c4454')); g.line([(x + 32, 116), (x + 38, 109)], fill=hexc('#c02c44'), width=2)
    [R_(g, 0, y, w, 7, c) or R_(g, 0, y, w, 1, '#d0d8e0') for y, c in ((26, '#7c8896'), (42, '#5c6878'))]; R_(g, 290, 84, 240, F - 84, '#2c343f'); [R_(g, 290 + k * 24, 84, 12, 9, '#d8a838') for k in range(10)]; R_(g, 304, 98, 212, F - 98, '#0a0c12')
    for k in range(7): y = 150 + k * 18; a = 60 - k * 0; R_(g, 330 + k * 5, 250 - (6 - k) * 0 - 0, 1, 1, '#000000'); R_(g, 336 - k * 5, 176 + k * 14, 148 + k * 10, 5, '#%02x%02x%02x' % (34 + k * 12, 40 + k * 12, 48 + k * 13)); R_(g, 336 - k * 5, 181 + k * 14, 148 + k * 10, 9, '#%02x%02x%02x' % (16 + k * 5, 18 + k * 5, 24 + k * 5))
    im = mancha(im, 410, 150, 90, 60, '#50282c', .6); g = ImageDraw.Draw(im); g.polygon([(228, 96), (290, 84), (290, F), (228, F + 12)], fill=hexc('#98a4b0')); [g.line([(236 + k * 13, 100 - k * 2), (236 + k * 13, F + 6 - k * 2)], fill=hexc('#6c7888')) for k in range(4)]; R_(g, 278, 170, 6, 22, '#2c343f')
    im.paste(grad(w, h - F, '#687078', '#2c3038'), (0, F)); g = ImageDraw.Draw(im); [g.line([(410 + (x - 410) * .8, F), (410 + (x - 410) * 1.7, h)], fill=hexc('#50565e')) for x in range(-400, 1300, 76)]; g.line([(0, F + 34), (w, F + 34)], fill=hexc('#50565e')); im = luz(im, [(300, 0), (520, 0), (640, h), (180, h)], '#404858', .4, 16); return im
def viatura():
    s = Des(150, 64); s.lim = 120; b = '#e8ecf0'; s.pol([(6, 44), (8, 30), (22, 26), (42, 24), (56, 10), (96, 10), (114, 24), (140, 28), (146, 36), (146, 47), (6, 47)], b); s.pol([(47, 24), (58, 13), (74, 13), (74, 24)], '#28384c', linha=0); s.pol([(78, 13), (94, 13), (107, 24), (78, 24)], '#28384c', linha=0); s.pol([(6, 34), (146, 34), (146, 42), (6, 42)], '#28406c', linha=0, chapado=1); s.lin([(76, 25), (76, 44)], 1, '#8c94a0', linha=0); [(s.eli(x, 47, 11, 11, '#181a22'), s.eli(x, 47, 5.6, 5.6, '#9ca4b0')) for x in (34, 118)]; s.ret(140, 29, 6, 5, '#fff0b0', linha=0); s.ret(5, 30, 4, 6, '#e04848', linha=0); s.ret(66, 5, 24, 5, '#30384c'); im = Image.fromarray(s.fim(cor='#0a0c14')); return im
def sala():
    w, h, F = 1000, 440, 330; r = random.Random(2); im = grad(w, h, '#0e1220', '#1c2030'); g = ImageDraw.Draw(im); [g.line([(x, 0), (x, F)], fill=hexc('#12172a')) for x in range(0, w, 34)]; R_(g, 0, F - 12, w, 12, '#0a0d18'); R_(g, 0, F - 13, w, 1, '#2c3450')
    R_(g, 60, 40, 170, 200, '#080a12'); im.paste(grad(156, 186, '#16244c', '#3a4470'), (67, 47)); g = ImageDraw.Draw(im); cidade(g, 67, 47, 156, 186, r, '#0e1630'); [R_(g, 67, y, 156, 5, '#1c2440') for y in range(47, 200, 11)]; im = luz(im, [(67, 60), (223, 60), (330, F + 90), (150, F + 90)], '#1c2850', .34, 12); g = ImageDraw.Draw(im)
    im.paste(grad(w, h - F, '#1e1a22', '#0c0a10'), (0, F)); g = ImageDraw.Draw(im); [g.line([(500 + (x - 500) * .8, F), (500 + (x - 500) * 1.6, h)], fill=hexc('#141018')) for x in range(-400, 1500, 60)]
    painel(g, 290, 292, 420, 60, '#3c2c30'); [painel(g, 298 + k * 137, 302, 130, 42, '#33262a') for k in range(3)]; [R_(g, 358 + k * 137, 320, 12, 3, '#a08850') for k in range(3)]; R_(g, 300, 352, 10, 12, '#1c1418'); R_(g, 690, 352, 10, 12, '#1c1418')
    R_(g, 470, 278, 60, 6, '#14161e'); R_(g, 440, 284, 120, 8, '#1c1f2a'); R_(g, 322, 76, 356, 206, '#05060a'); g.rectangle([322, 76, 677, 281], outline=hexc('#3c4254')); R_(g, 330, 84, 340, 191, '#0a0c12'); R_(g, 664, 277, 3, 2, '#e04040')
    R_(g, 762, 120, 150, F - 132, '#2a2028'); [R_(g, 768, y, 138, 38, '#140f16') for y in (126, 172, 218, 264)]
    for y in (126, 172, 218, 264):
        x = 772
        while x < 880: q = r.randrange(5, 11); a = r.randrange(24, 35); R_(g, x, y + 38 - a, q, a, r.choice(['#5c3440', '#34405c', '#4c4a38', '#6c6058', '#2c4a4c'])); x += q + (0 if r.random() < .85 else 14)
    for a in (-34, -16, 0, 18, 36): g.line([(272, 250), (272 + a, 176 - abs(a) * -.7)], fill=hexc('#1c3830'), width=7)
    g.polygon([(256, 250), (288, 250), (284, 330), (260, 330)], fill=hexc('#3c3440')); g.rectangle([610, 278, 622, 291], fill=hexc('#7c7c88')); g.arc([619, 280, 628, 289], 270, 90, fill=hexc('#7c7c88'), width=2); return im
INV = dict(inv1=dict(c='#8c7454', pn='#2c3038', pele='#eec8a8', h='#4c3830', olho='#5c6c7c', z=1.08), inv2=dict(c='#30405c', pn='#24283a', pele='#8c5c40', h='#1c181c', chapeu='#24304c', fr='curto', vol=.3, z=1.08), inv3=dict(c='#e8ecf0', pn='#dfe4ea', pele='#f0ccb0', h='#6c3c30', olho='#5c6c7c', masc=0, z=1.02)); PI = ['id', 'w0', 'w1', 'w2', 'w3', 'jo', 'av', 'ou', 'fa']
if __name__ == '__main__':
    q = lambda im, n, c=160: im.quantize(c, dither=0).save(f'../img/{n}.png', optimize=True)
    es, me, ca, fa, en, vi, sa = estudio(), mesa(), camera(), fabrica(), entrada(), viatura(), sala(); q(es, 'estudio', 200); q(fa, 'fabrica', 200); q(en, 'entrada'); q(sa, 'sala'); me.save('../img/mesa.png', optimize=True); ca.save('../img/camera.png', optimize=True); vi.save('../img/viatura.png', optimize=True)
    print([p for p in PI if p not in PO3], BW, BH); PI = [p for p in PI if p in PO3]; folha([boneco(sp, L, p) for sp in INV.values() for L in 'bcl' for p in PI], len(PI), '../img/bonecos4.png', BW, BH); open('../temporada-1/ep-03-primeiro-o-trafico/dados-investigadores.js', 'w').write('// Gerado por atelie/jornal_cenas.py: investigadores da reportagem do EP 03.\nconst BN4 = ' + str(dict(p=PI, e=list(INV))) + ';\n')
    R = Image.new('RGB', (1640, 1500), (60, 60, 70)); R.paste(es, (0, 0)); R.paste(me, (290, 392), me); R.paste(ca, (0, 330), ca); R.paste(fa.resize((800, 304)), (0, 610)); R.paste(en.resize((656, 304)), (820, 610)); R.paste(sa.resize((800, 352)), (0, 930)); R.paste(vi.resize((450, 192), 0), (1120, 20), vi.resize((450, 192), 0)); b = Image.open('../img/bonecos4.png'); R.paste(b, (820, 930), b); R.save(O + 'jcen.png')
