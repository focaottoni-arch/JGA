import sys; from chibi import *
G = {}
def heroi(f): G[f.__name__] = f; return f
OURO = '#ffc83c'; PRETO = '#2c2440'; BR = '#f4f0ff'
def estrela(s, x, y, r, c, a0=-90, **k): s.pol([(x + math.cos(math.radians(a0 + i * 36)) * (r if i % 2 == 0 else r * .45), y + math.sin(math.radians(a0 + i * 36)) * (r if i % 2 == 0 else r * .45)) for i in range(10)], c, **k)
def shur(s, x, y, r, c, a0=20, n=4): s.pol([(x + math.cos(math.radians(a0 + i * 180 / n)) * (r if i % 2 == 0 else r * .36), y + math.sin(math.radians(a0 + i * 180 / n)) * (r if i % 2 == 0 else r * .36)) for i in range(n * 2)], c); s.px(x, y, PRETO)

@heroi
def luma(s, e):  # garota mágica do portal
    r = '#fff0fa' if e else '#7c4ce0'; h = '#ff78b8' if not e else '#ffa0d4'; o = OURO
    if e: s.brilho(s.bx, 26, 21, '#ffb0f0', .34); [s.pol([(s.bx + k * 4, 30), (s.bx + k * 19, 17 + s.t * 2), (s.bx + k * 17, 25 + s.t), (s.bx + k * 19, 30 + s.t), (s.bx + k * 14, 32), (s.bx + k * 13, 37), (s.bx + k * 6, 36)], '#fff4c8') for k in (-1, 1)]
    s.capa('#ff5c9c' if not e else '#8c5cff', 10, 16); s.rabo(h, o, -1, L=17 if e else 14, e=8); s.braco(r, 0, manga=1.2); s.pernas('#ffdcc0', '#ff5c9c' if not e else o, cano=3); s.vestido(r, 8.5, 11, c2=o); s.pol([(s.bx - 3, s.ty + .6), (s.bx, s.ty + 3), (s.bx + 3, s.ty + .6), (s.bx + 2.6, s.ty + 4), (s.bx, s.ty + 3), (s.bx - 2.6, s.ty + 4)], '#ff5c9c')
    s.cabeca(); s.rosto('#f0a028', sobr='#a83878'); s.topo(h); s.franja(h); s.brilhocab('#ffe0f4'); s.cab([(1, -11), (3, -14.6), (4.4, -10.6)], h)
    if e: s.coroa(o, y=-10.4)
    X, Y = s.braco(r, 1, manga=1.4); a = s.P['br'] + 62; x, y = s.arma(X, Y, a, 9, 1.8, '#ffffff' if e else '#c8a0ff'); estrela(s, x, y, 5.6 if e else 4.4, '#ffe45c'); s.brilho(x, y, 9, '#fff08c', .5)

@heroi
def taro(s, e):  # ninja da floresta, com capuz de coruja
    c = '#3c7c5c' if not e else '#2c2450'; k = '#ffb83c' if not e else '#5cf0c0'; d = '#8cc88c' if not e else '#6c54b0'; h = '#f4ecd8' if not e else '#ffffff'
    if e: shur(s, s.bx - 2, 24, 18, '#5cd0a8', 20 + s.i * 9, 6)
    s.capa(c, 10, 14); [s.pol([(s.bx - 9 + q * 3 - s.P['x'], s.ty + 13), (s.bx - 7.6 + q * 3 - s.P['x'], s.ty + 16.6), (s.bx - 6 + q * 3 - s.P['x'], s.ty + 13)], d) for q in range(5)]; s.braco(c, 0, luva=d); s.pernas(PRETO, '#8c5c34', cano=2); s.tronco(c); s.lin([(s.bx - 4, s.ty + 1), (s.bx + 4, s.ty + 7)], 2, k, sobre=1); s.ret(s.bx - 5, s.ty + 6.8, 10, 1.8, k)
    s.cabeca(); s.rosto('#e88c2c' if not e else '#5cf0c0', 'bravo' if e else 'normal', 'gato' if not e else 'nada', sobr='#a89878', blush=not e); s.franja(h, 'lado')
    s.cab([(-11, 5), (-11.6, -5), (-11, -14.6), (-5, -11.6), (0, -12.6), (5, -11.6), (11, -14.6), (11.6, -5), (10.8, 5), (9, 2), (9, -3.6), (5, -7), (-5, -7), (-9.2, -3.6), (-9.2, 3)], c, luz=1.1); [s.eli(s.hx + q * 4.6, s.hy - 9.2, 2.7, 2.5, '#fff8e0') for q in (-1, 1)]; [s.eli(s.hx + q * 4.6 + .4, s.hy - 9, 1, 1.2, PRETO, linha=0) for q in (-1, 1)]; s.cab([(-1, -9), (1.4, -9), (.2, -6)], k)
    if e: s.cab([(-9.4, 5), (9.4, 5), (3, 9.8), (-3, 9.6)], d)
    X, Y = s.braco(c, 1, luva=d)
    if s.i != 3: shur(s, X + 2, Y + 1, 5 if not e else 6, '#e0e6f8' if not e else '#8cffd8', 20 + s.i * 30, 4 if not e else 6)

@heroi
def bia(s, e):  # capitã pirata com bumerangue
    j = '#e85c4c' if not e else '#3c2c7c'; h = '#2c9c94'; o = OURO
    s.longo(h, 15 if not e else 20, 10)
    if e: s.capa('#0c7c94', 13, 18)
    s.braco(j, 0, manga=1); s.pernas('#f4ecd8' if not e else '#e8e0ff', '#5c3424', cano=4.5); s.tronco(j, saia=1.4 if not e else 3, h=10); s.pol([(s.bx - 1.8, s.ty), (s.bx + 2.6, s.ty), (s.bx + 1.6, s.ty + 8), (s.bx - 1, s.ty + 8)], '#fff4e0', linha=0); s.ret(s.bx - 5, s.ty + 6.2, 10.2, 2, '#6c4028'); s.ret(s.bx - .6, s.ty + 6, 2.2, 2.4, o)
    s.cabeca(); s.rosto('#e87c2c', sobr='#1c6464'); s.franja(h, 'lado'); s.brilhocab('#a0f0e0'); t = '#6c3c2c' if not e else '#3c2c7c'
    s.cab([(-13, -4.6), (-12, -8.4), (-6, -9), (-4, -15), (2, -13.6), (8, -15.6), (9, -9), (13, -8), (13.4, -4.4), (7, -6.4), (-6, -6.4)], t, 1); s.cab([(-13, -4.4), (-6, -6.8), (7, -6.8), (13.4, -4.2), (7, -5), (-6, -5)], o, linha=0, luz=.4)
    s.mapa(s.hx - 2, s.hy - 13, ['..w..', '.www.', 'wwwww', '..w..', '.w.w.'], dict(w='#ffe08c'))
    if e: s.cab([(6, -13), (11, -20), (16, -18 + s.t), (13, -13), (9, -10)], '#5ce0ff')
    X, Y = s.braco(j, 1, manga=1.2, luva=PELE)
    if s.i != 3: a = s.P['br'] - 20; q = 1.35 if e else 1; P = [(-7, 5), (-2, -4), (2, -5), (7, 4), (4.6, 5.4), (0, -.8), (-4.6, 6)]; s.pol(gira([(X + 3 + x * q, Y + y * q) for x, y in P], a, (X + 3, Y)), '#40c8d8' if not e else OURO)

@heroi
def pipo(s, e):  # fogueteiro das festas
    c = '#e8485c' if not e else '#2c2c6c'; h = '#ff8c3c' if not e else '#ff5ca8'; b = '#fff4e0'; o = OURO
    if e: s.brilho(s.bx, 24, 23, '#ffb06c', .3); [(shur(s, s.bx + x, y + s.t, r, q, s.i * 14, 8), s.eli(s.bx + x, y + s.t, 1.4, 1.4, '#fff8d0', linha=0)) for x, y, r, q in ((-15, 12, 7, '#5cc0ff'), (16, 8, 8, '#ffc83c'), (17, 24, 5, '#ff5ca8'), (-17, 27, 5, '#5ce08c'), (1, 1, 6, '#c87cff'))]
    [s.lin([(s.bx - 4 - k * 3, s.ty + 7), (s.bx - 9 - k * 2.4, s.ty - 7 - k * 2)], 3.4, q) for k, q in ((0, '#5cc0ff'), (1, '#5ce08c'))]; [s.pol([(s.bx - 9 - k * 2.4 - 2.6, s.ty - 7 - k * 2), (s.bx - 10 - k * 2.4, s.ty - 12 - k * 2), (s.bx - 9 - k * 2.4 + 2.4, s.ty - 8 - k * 2)], '#ffe45c') for k in (0, 1)]
    s.braco(b, 0); s.pernas(b, '#8c5c34', larg=3.6); s.tronco(b, 5); [s.pol([(s.bx + k * 5.4, s.ty - .4), (s.bx + k * 1.8, s.ty - .4), (s.bx + k * 1.4, s.ty + 10), (s.bx + k * 6.6, s.ty + 10)], c) for k in (-1, 1)]; [s.px(s.bx + k * 4, s.ty + 7, o) for k in (-1, 1)]; [s.px(s.bx + k * 5, s.ty + 7, o) for k in (-1, 1)]; s.ret(s.bx - 1.6, s.ty + 5, 3.6, 1.6, o)
    s.cabeca(); s.rosto('#38a870' if not e else '#ffc83c', 'normal', 'sorriso' if not e else 'grito', sobr='#a84c1c'); s.topo(h, 1.6); s.franja(h, 'pontas'); s.brilhocab('#ffe0a8'); s.cab([(-3, -10), (-5, -15.4 + s.t), (0, -13), (3, -17 + s.t), (5, -10)], h); s.cab([(-10.2, -6.4), (10.2, -6.4), (10, -3.8), (-10, -3.8)], '#ffffff'); [s.px(s.hx + x, s.hy - 5, c if not e else '#ff5ca8') for x in (-6, -5, -1, 0, 1, 5, 6)]; s.cab([(-10, -6), (-14, -9 + s.t), (-13, -5), (-15, -2 + s.t), (-10, -4)], '#ffffff')
    X, Y = s.braco(b, 1); q = 1.25 if e else 1
    if s.i != 3: a = math.radians(s.P['br'] + 40); dx, dy = math.sin(a), math.cos(a); s.lin([(X - dx * 6, Y - dy * 6), (X, Y)], 1, '#c89c5c'); s.lin([(X, Y), (X + dx * 8 * q, Y + dy * 8 * q)], 4.8 * q, '#ff5c6c' if not e else o); s.lin([(X + dx * 3, Y + dy * 3), (X + dx * 5, Y + dy * 5)], 5 * q, '#ffffff', linha=0); s.pol([(X + dx * 8 * q - dy * 3.6 * q, Y + dy * 8 * q + dx * 3.6 * q), (X + dx * 13 * q, Y + dy * 13 * q), (X + dx * 8 * q + dy * 3.6 * q, Y + dy * 8 * q - dx * 3.6 * q)], '#5cc0ff' if not e else '#ff5ca8'); s.brilho(X - dx * 7, Y - dy * 7, 6, '#ffe06c', .7)

@heroi
def nina(s, e):  # maga do gelo
    v = '#8cc8ff' if not e else '#e8f6ff'; h = '#c8ecff' if not e else '#ffffff'; a = '#3c7ce0'
    if e: s.brilho(s.bx, 26, 21, '#9ce8ff', .34); [s.pol([(s.bx + k * 3, 30), (s.bx + k * x, y + s.t), (s.bx + k * (x - 2.5), y + 8)], '#a8ecff') for k in (-1, 1) for x, y in ((18, 12), (20, 22), (16, 31))]
    s.longo(h, 19 if e else 10, 9.6); s.braco(v, 0, manga=1.6); s.pernas('#e8f0ff', a, cano=3); s.vestido(v, 9 if not e else 10.5, 12 if not e else 15, c2=a if not e else '#5cb8ff')
    if not e: s.cachecol('#ff7ca8', 5, 1)
    else: s.pol([(s.bx - 6, s.ty + 3), (s.bx, s.ty - 1), (s.bx + 6, s.ty + 3), (s.bx, s.ty + 4.6)], '#5cb8ff')
    s.cabeca(); s.rosto('#3c8cf0', 'normal', sobr='#7cb0e0'); s.topo(h); s.franja(h, 'reta'); s.brilhocab('#ffffff')
    if not e: [s.eli(s.hx + k * 9.4, s.hy + 1, 3, 3.8, '#ff7ca8') for k in (-1, 1)]; s.lin([(s.hx - 9.4, s.hy - 2), (s.hx - 6, s.hy - 9.6), (s.hx, s.hy - 12), (s.hx + 6, s.hy - 9.6), (s.hx + 9.4, s.hy - 2)], 1.8, '#ff7ca8')
    else: [s.cab([(x - 1.8, -9), (x, -9 - L), (x + 1.8, -9)], '#8ce4ff') for x, L in ((-6, 5), (6, 5), (-3, 7.4), (3, 7.4), (0, 10))]
    X, Y = s.braco(v, 1, manga=1.8); an = s.P['br'] + 60; x, y = s.arma(X, Y, an, 9 if e else 7, 1.8, '#f0f8ff'); q = 1.4 if e else 1; s.pol([(x, y - 6 * q), (x + 3 * q, y - 1), (x, y + 4 * q), (x - 3 * q, y - 1)], '#5cd0ff'); s.brilho(x, y - 1, 8, '#b8f4ff', .5)

@heroi
def ze(s, e):  # fazendeiro de outro mundo (isekai)
    c = '#3c70c0' if not e else '#fff4e0'; b = '#e84c3c' if not e else '#fff4e0'; h = '#7c4824'
    if e: s.capa('#3ca050', 11, 16)
    s.braco(b, 0); s.pernas(c, '#6c4028' if not e else '#8c5c2c', cano=2); s.tronco(b, 5.4); s.pol([(s.bx - 4.2, s.ty + 3.4), (s.bx + 4.2, s.ty + 3.4), (s.bx + 5, s.ty + 9.6), (s.bx - 5, s.ty + 9.6)], c, linha=1); [s.ret(s.bx + k * 3.2 - .8, s.ty, 1.6, 4, c if not e else OURO, linha=0) for k in (-1, 1)]
    if e: s.pol([(s.bx - 1.4, s.ty + 1), (s.bx + 1.8, s.ty + 1), (s.bx + 1.4, s.ty + 7), (s.bx + .2, s.ty + 8), (s.bx - 1, s.ty + 7)], '#e84c3c')
    s.cabeca(); s.rosto('#4c9c3c', 'feliz' if s.i < 2 and e else 'normal', sobr=h); s.franja(h, 'pontas'); p = '#f0c860' if not e else '#ffd84c'
    s.cab([(-15, -4), (-9, -7.6), (9, -7.6), (15, -4), (8, -2.8), (-8, -2.8)], p, 1); s.cab([(-7.4, -6), (-6, -13), (0, -14.4), (6, -13), (7.4, -6)], p); s.cab([(-7.4, -8.4), (7.4, -8.4), (7.6, -5.8), (-7.6, -5.8)], '#4c7cc8' if not e else '#3ca050')
    if e: s.cab([(5, -9), (8, -17), (10.4, -9)], '#ffe45c'); s.cab([(4, -7), (6, -13), (7.4, -7)], '#5cc060')
    else: s.lin([(s.hx + 2, s.hy + 7), (s.hx + 6, s.hy + 8)], 1, '#d8b848', linha=0)
    X, Y = s.braco(b, 1); a = 178 if s.i < 2 else s.P['br'] + 70
    x, y = s.arma(X + (3.4 if s.i < 2 else 1), Y, a, 13, 1.8, '#a86c38', tras=8 if s.i < 2 else 5); dx, dy = math.sin(math.radians(a)), math.cos(math.radians(a))
    if not e: [s.lin([(x - dy * k * 2.4, y + dx * k * 2.4), (x - dy * k * 2.4 + dx * 5, y + dx * k * 2.4 + dy * 5)], 1.3, '#c8d0e0') for k in (-1, 0, 1)]; s.lin([(x - dy * 2.8, y + dx * 2.8), (x + dy * 2.8, y - dx * 2.8)], 1.4, '#c8d0e0')
    else: s.eli(x + dx * 3, y + dy * 3, 3.4, 5, '#ffd83c'); s.pol([(x - 4, y + 4), (x - 5, y - 3), (x - 1, y + 3)], '#5cc060'); s.pol([(x + 4, y + 4), (x + 5, y - 3), (x + 1, y + 3)], '#5cc060'); s.brilho(x, y, 9, '#fff08c', .4)

@heroi
def goro(s, e):  # samurai exorcista que vira oni
    c = '#2c6ca8' if not e else '#a81c30'; k = '#24243c'; h = '#30243c' if not e else '#f0ecff'
    if e: s.brilho(s.bx, 27, 21, '#ff4c2c', .32); s.longo(h, 18, 10)
    s.braco(c, 0, e=3.8, manga=1.6); s.pernas(k, '#e8dcc0'); s.tronco(c, 5.4); s.saia(k, 7.4, 6.4, 6, '#48486c'); s.pol([(s.bx - 1.6, s.ty), (s.bx + 3, s.ty), (s.bx, s.ty + 6)], '#fff4e8' if not e else '#ffb03c'); s.ret(s.bx - 5, s.ty + 5.6, 10, 1.8, '#e8dcc0' if not e else OURO)
    if e: [s.pol([(s.bx + q * 3.6, s.ty - .6), (s.bx + q * 9.6, s.ty + .6), (s.bx + q * 9, s.ty + 4.6), (s.bx + q * 4, s.ty + 3)], '#5c1424') for q in (-1, 1)]
    s.cabeca(); s.rosto('#3c70c8' if not e else '#ffb82c', 'serio' if not e else 'bravo', 'reta' if not e else 'grito', sobr=k); s.topo(h)
    if not e: s.cab([(-3, -10), (-7, -16 + s.t), (-1, -15), (3, -17.4 + s.t), (3.4, -10)], h); s.cab([(-2.4, -11.6), (2.8, -11.6), (2.8, -9.6), (-2.4, -9.6)], '#e84c4c')
    s.franja(h, 'pontas' if not e else 'selv')
    if e: s.chifres('#ff5c3c', 8, 5, 4); s.mapa(s.hx - 7, s.hy + 2, ['r', 'r'], dict(r='#e82c3c')); s.mapa(s.hx + 8, s.hy + 2, ['r', 'r'], dict(r='#e82c3c'))
    X, Y = s.braco(c, 1, e=3.8, manga=1.8); a = s.P['br'] + (74 if s.i != 3 else 10); x, y = s.arma(X, Y, a, 17 if e else 14, [2.6, 1.4], '#e8f0ff' if not e else '#ff8c4c', tras=3.6); s.arma(X, Y, a, .8, 2.4, OURO, tras=.4)
    if e: s.brilho(x, y, 7, '#ff7c2c', .5)

@heroi
def cicuta(s, e):  # bruxa das poções
    r = '#5c3c8c' if not e else '#1c5c44'; h = '#7cdc5c' if not e else '#b8ff6c'; o = OURO
    if e: s.brilho(s.bx, 28, 21, '#7cff5c', .3)
    s.longo(h, 14 if not e else 19, 9.8); s.braco(r, 0, manga=2.2); s.pernas(PRETO, '#8c4c2c', cano=2); s.vestido(r, 9.4, 12.5, c2='#b87ce8' if not e else o); s.ret(s.bx - 4.6, s.ty + 4.6, 9.4, 1.8, o)
    s.cabeca(); s.rosto('#c848c8' if not e else '#8cff3c', 'normal', 'gato', sobr='#3c8c3c'); s.franja(h, 'meio'); s.brilhocab('#e8ffc8', -5.4); t = r
    s.cab([(-16, -4.4), (-8, -8), (8, -8), (16, -4.4), (8, -3), (-8, -3)], t, 1); s.cab([(-7.6, -6.4), (-4.6, -14), (-1, -19), (5, -22 + s.t), (9, -18 + s.t), (5, -17), (5, -13), (7.6, -6.4)], t); s.cab([(-7.4, -8.8), (7, -8.8), (7.6, -6), (-7.6, -6)], '#ff8c2c' if not e else o); s.cab([(-1, -9.4), (2.4, -9.4), (2.4, -5.6), (-1, -5.6)], '#ffe45c')
    X, Y = s.braco(r, 1, manga=2.2)
    if s.i != 3: q = 1.25 if e else 1; s.pol([(X + 1.4, Y - 5 * q), (X + 4, Y - 5 * q), (X + 4, Y - 2), (X + 7 * q, Y + 3 * q), (X + 5 * q, Y + 5 * q), (X + .4, Y + 5 * q), (X - 1.6 * q, Y + 3 * q), (X + 1.4, Y - 2)], '#8cff5c' if not e else '#ffdc3c'); s.ret(X + 1, Y - 7 * q, 3.4, 2, '#a86c38'); s.brilho(X + 3, Y + 1, 9, '#a8ff6c' if not e else '#ffe86c', .45)

@heroi
def raiko(s, e):  # trovão
    c = '#ffd84c' if not e else '#3c2c7c'; h = '#8c5ce0' if not e else '#f4ecff'; k = '#5c3c9c'
    if e:
        s.brilho(s.bx, 24, 22, '#8cb4ff', .34)
        for q in range(7): a = math.radians(-180 + q * 30); s.eli(s.bx + math.cos(a) * 17, 27 + math.sin(a) * 17, 3.2, 3.2, '#e8b83c'); s.px(s.bx + math.cos(a) * 17, 27 + math.sin(a) * 17, '#7c2c1c')
    s.braco(c, 0, luva=k); s.pernas(k if not e else '#fff8e0', '#e8a83c', cano=2.4); s.tronco(c, 5.2, saia=1.6, h=10); s.pol([(s.bx - 1.4, s.ty), (s.bx + 1.8, s.ty), (s.bx + .2, s.ty + 9)], k if not e else '#ffe03c', linha=0); s.mapa(s.bx - 1, s.ty + 2, ['.y', 'yy', 'y.'], dict(y='#ffe03c' if not e else '#fff'))
    s.cabeca(); s.rosto('#3c8cf0' if not e else '#fff03c', 'bravo' if e else 'normal', 'sorriso', sobr='#4c2c8c'); s.espetos(h, [(-88, 10, 3.6), (-58, 13, 4), (-30, 13, 4.4), (-2, 14, 4.4), (28, 14, 4.4), (56, 13, 4), (84, 10, 3.6)] if e else [(-70, 9, 4), (-36, 12, 4.4), (4, 10, 4.4), (34, 13, 4.4), (68, 9, 4)]); s.franja(h, 'selv'); s.cab([(-4.6, -2), (-2, -5.4), (-2.8, -2.6), (-1, -2.8), (-4, 1.6), (-3.2, -1.4)], '#ffffff' if not e else '#6cc8ff', linha=0, chapado=1)
    X, Y = s.braco(c, 1, luva=k); q = 1.3 if e else 1; s.pol([(X + 1, Y - 5 * q), (X + 6 * q, Y - 6 * q), (X + 4 * q, Y - 1.6), (X + 7 * q, Y - 1.6), (X + 1, Y + 7 * q), (X + 2.4, Y + .8), (X - 1, Y + .8)], '#fff06c' if not e else '#8ce0ff'); s.brilho(X + 3, Y, 10, '#fff8a0' if not e else '#a0e8ff', .5)

@heroi
def cacau(s, e):  # atiradora
    c = '#4c7c4c' if not e else '#f0f0fa'; h = '#4c2c24' if not e else '#38243c'; o = '#c8a03c' if not e else OURO
    s.capa(c, 9, 14); s.mecha(-6, 2, 19, h, (5, 2.4), 1.6, -3); s.eli(s.hx - 9 + s.t * 1.6 - s.P['x'], s.hy + 20, 1.6, 1.4, '#ff5c6c'); s.braco(c, 0); s.pernas('#5c4c3c' if not e else '#3c4470', '#2c2430', cano=4); s.tronco('#8c7c5c' if not e else '#3c4470', 5); s.ret(s.bx - 5, s.ty + 6.4, 10, 1.8, '#3c2c24'); s.pol([(s.bx - 5.4, s.ty - .4), (s.bx + 5.4, s.ty - .4), (s.bx + 6, s.ty + 3), (s.bx, s.ty + 4.6), (s.bx - 6, s.ty + 3)], c); s.eli(s.bx, s.ty + 1.6, 1.2, 1.2, o)
    s.cabeca(); s.rosto('#e8b02c' if not e else '#5ce8ff', 'serio' if e else 'normal', 'reta', sobr='#2c1814', blush=1); s.topo(h); s.franja(h, 'lado')
    s.cab([(-11, -6), (-9.6, -11.6), (-2, -14), (6, -12.4), (11, -8), (9.6, -5.2), (0, -6.8)], '#a83c3c' if not e else '#ffffff', 1); s.cab([(-4, -10.6), (0, -11.4), (0, -8.4), (-4, -8)], o)
    if e: s.cab([(1.6, -2.4), (9.4, -2.4), (9.4, 3), (1.6, 3)], '#3cf0ff', a=255); s.lin([(s.hx + 9, s.hy), (s.hx + 11, s.hy - 6)], 1.4, '#9098b0'); s.px(s.hx + 5, s.hy, '#ffffff'); s.px(s.hx + 4, s.hy - 1, '#ffffff')
    X, Y = s.mao(1)[2:]; a = {0: 128, 1: 128, 2: 112, 3: 92, 4: 104}[s.i]; s.lin([(X - 6 * math.sin(math.radians(a)), Y - 6 * math.cos(math.radians(a))), (X, Y)], [4.6, 3], '#8c5430' if not e else '#ffffff'); x, y = s.arma(X, Y, a, 15 if not e else 18, 2, '#5c6480' if not e else o, tras=1); r = math.radians(a); s.lin([(X + 2 * math.sin(r) - 2, Y + 2 * math.cos(r) - 2.8), (X + 7 * math.sin(r) - 2, Y + 7 * math.cos(r) - 2.8)], 2, '#2c3048' if not e else '#3cf0ff'); s.braco(c if not e else '#3c4470', 1)
    if s.i == 3: s.brilho(x, y, 7, '#fff0a0', .7)

@heroi
def neko(s, e):  # gato da sorte: não é gente, é o mascote da farm
    b = '#fff8f0' if not e else '#ffc83c'; d = '#ff9c5c' if not e else '#e88c1c'; x = s.bx; y = s.y0; m = s.P['dy']; v = '#e8303c' if not e else '#8c2cd0'
    if e: s.brilho(x, 26, 22, '#fff08c', .4)
    s.lin([(x - 8, y - 4), (x - 14, y - 7), (x - 14 + s.t * 2, y - 14)], [4, 3], b); s.eli(x, y - 7.5 + m * .5, 9.4, 8.4, b); s.eli(x + .6, y - 5.6 + m * .5, 6, 6, '#ffffff' if not e else '#ffe88c', linha=0, luz=.3); [s.eli(x + k * 5, y - .4, 3.6, 2, b) for k in (-1, 1)]
    s.eli(x + 2, y - 7, 5, 5.6, OURO if not e else '#fff4c0'); s.mapa(x + 1, y - 10, ['.k.', 'kkk', '.k.', 'kkk', '.k.', '.k.'], dict(k='#8c4c10')); a = [26, 40, 60, -30, 10][s.i]
    H = y - 24 + m; s.hx = x; s.hy = H; s.cab([(-12, -4), (-11, -12), (-12.4, -17), (-4.6, -11.4), (4.6, -11.4), (12.4, -17), (11, -12), (12, -4), (12, 2), (8.6, 7.4), (0, 9), (-8.6, 7.4), (-12, 2)], b, 1, luz=.9); [s.cab([(k * 6.4, -11.6), (k * 11, -14.6), (k * 10.6, -9.6)], '#ff9cb0', linha=0) for k in (-1, 1)]; s.cab([(1, -11.4), (8, -11), (10, -6), (4, -4)], d, sobre=1, linha=0); s.cab([(-11.6, -5), (-6, -11), (-4, -6), (-9, -2)], d if not e else '#fff0b0', sobre=1, linha=0)
    f = s.i in (0, 1); s.mapa(x - 7, H - 2, ['.kkk.', 'k...k'] if f else ['kkkk', 'kWkk', 'kkkk', '.gg.'], dict(k='#3c2030', W='#fff', g='#58b84c')); s.mapa(x + 3, H - 2, ['.kkk.', 'k...k'] if f else ['kkkk', 'kWkk', 'kkkk', '.gg.'], dict(k='#3c2030', W='#fff', g='#58b84c')); s.mapa(x - 2, H + 2, ['.pp.', 'k..k', '.kk.'], dict(p='#ff6c8c', k='#3c2030')); [s.px(x + q, H + 3, '#ffb0b0') for q in (-9, -8, 8, 9)]; [s.px(x + k * q, H + 1 + (q - 9) // 3 * 2 - 2, '#a87c6c') for k in (-1, 1) for q in ()]
    s.lin([(x - 7, H + 8.6), (x, H + 10), (x + 7, H + 8.6)], 2.6, v); s.eli(x, H + 10.6, 1.8, 1.8, OURO)
    ar = math.radians(180 - a) if s.i != 3 else math.radians(80); s.lin([(x + 8.6, y - 12 + m), (x + 11 + math.sin(ar) * 4, y - 14 + m + math.cos(ar) * 8)], [5, 5.4], b); X, Y = x + 11 + math.sin(ar) * 4, y - 14 + m + math.cos(ar) * 8; s.px(X, Y, '#ff9cb0'); s.px(X + 1, Y, '#ff9cb0')
    if e: s.coroa('#ff5c8c', '#fff', y=-13.4, w=6)
@heroi
def tuca(s, e):  # piloto de mecha: evolui para o próprio robô
    c = '#f8f0ff'; k = '#ff7c3c'; h = '#a85cd8'
    if e:
        x, y = s.bx, s.y0; m = s.P['dy']; a, b, d = '#5c84e8', '#dce4f8', '#ffc83c'
        [s.pol([(x + q * 6, y - 26 + m), (x + q * 17, y - 36 + m), (x + q * 15, y - 22 + m)], a) for q in (-1, 1)]; s.lin([(x - 11, y - 20 + m), (x - 15 - s.P['x'], y - 12 + m)], 6, b); s.eli(x - 15 - s.P['x'], y - 10 + m, 3.6, 3.6, a)
        [s.pol([(x + q * 2, y - 11), (x + q * 7, y - 11), (x + q * 9.4, y + .5), (x + q * 1.6, y + .5)], b) for q in (-1, 1)]; [s.pol([(x + q * 1.4, y - 3), (x + q * 9, y - 3), (x + q * 10.4, y + .6), (x + q * 1, y + .6)], a) for q in (-1, 1)]
        s.pol([(x - 9, y - 25 + m), (x + 9, y - 25 + m), (x + 11, y - 18 + m), (x + 6, y - 9), (x - 6, y - 9), (x - 11, y - 18 + m)], a); s.pol([(x - 5, y - 24 + m), (x + 5, y - 24 + m), (x + 3, y - 15 + m), (x - 3, y - 15 + m)], '#5cf0e0', luz=1.4); s.ret(x - 5, y - 13, 10, 2, d); [s.pol([(x + q * 8, y - 27 + m), (x + q * 14, y - 26 + m), (x + q * 14, y - 19 + m), (x + q * 9, y - 19 + m)], b) for q in (-1, 1)]
        H = y - 32 + m; s.pol([(x - 6, H - 5), (x + 6, H - 5), (x + 7.4, H + 2), (x + 3, H + 6), (x - 3, H + 6), (x - 7.4, H + 2)], b); s.ret(x - 5, H - 1, 11, 3.4, '#241c3c'); s.ret(x - 3, H, 3, 1.6, '#5cffb0', linha=0, chapado=1); s.ret(x + 2, H, 3, 1.6, '#5cffb0', linha=0, chapado=1); s.pol([(x, H - 3), (x - 7, H - 10), (x - 2, H - 5), (x, H - 7), (x + 2, H - 5), (x + 7, H - 10)], d)
        an = [40, 46, -10, 92, 66][s.i]; r = math.radians(an); X, Y = x + 11 + math.sin(r) * 6, y - 21 + m + math.cos(r) * 7; s.lin([(x + 11, y - 21 + m), (X, Y)], 6, b); s.lin([(X, Y), (X + math.sin(r) * 7, Y + math.cos(r) * 7)], 7, a); s.lin([(X + math.sin(r) * 6, Y + math.cos(r) * 6), (X + math.sin(r) * 8, Y + math.cos(r) * 8)], 4, '#ff8c3c')
        if s.i == 3: s.brilho(X + 8, Y, 8, '#ffe08c', .8)
        return
    s.mecha(-7, 0, 13, h, (5, 2), 1.4, -4); s.braco(c, 0, luva=k); s.pernas(c, k, cano=3); s.tronco(c, 5); s.pol([(s.bx - 4.6, s.ty), (s.bx - 2, s.ty), (s.bx - 1, s.ty + 9), (s.bx - 4.6, s.ty + 9)], k, sobre=1, linha=0); s.pol([(s.bx + 4.6, s.ty), (s.bx + 2, s.ty), (s.bx + 1, s.ty + 9), (s.bx + 4.6, s.ty + 9)], k, sobre=1, linha=0); s.eli(s.bx, s.ty + 3, 1.6, 1.6, '#5cf0e0')
    s.cabeca(); s.rosto('#38b8a8', sobr='#5c2c84'); s.topo(h); s.franja(h, 'lado'); s.brilhocab('#e0b8ff', -5.8); s.cab([(-10, -5), (-8, -11.4), (0, -13.4), (8, -11.4), (10, -5), (7, -7.4), (-7, -7.4)], '#ffb02c', 1); s.cab([(-3, -13), (3, -13), (3.4, -8), (-3.4, -8)], '#ffffff'); s.eli(s.hx, s.hy - 9.6, 1.8, 1.8, '#5cf0ff')
    X, Y = s.braco(c, 1, luva=k); an = s.P['br'] + 40; x, y = s.arma(X, Y, an, 9, 2.4, '#b8c0d8'); s.eli(x, y, 3, 3, '#b8c0d8'); s.px(x + 1, y, '#3c3450'); s.px(x + 1, y + 1, '#3c3450')

@heroi
def ignis(s, e):  # dragão
    c = '#c83428' if not e else '#5c1838'; h = '#ff7c2c' if not e else '#ffdc5c'; k = '#ff9c3c'
    s.lin([(s.bx - 2, s.y0 - 6), (s.bx - 11, s.y0 - 3), (s.bx - 17 + s.t, s.y0 - 9)], [5.4, 1.6], '#e84c30' if not e else '#8c2448'); s.pol([(s.bx - 17 + s.t, s.y0 - 14), (s.bx - 14 + s.t, s.y0 - 9), (s.bx - 19 + s.t, s.y0 - 8)], OURO)
    if e: s.brilho(s.bx, 25, 22, '#ff7c2c', .3)
    q = 1.5 if e else .85; [s.pol([(s.bx + k2 * 3, s.ty + 2), (s.bx + k2 * 9 * q, s.ty - 9 * q + s.t * 1.6), (s.bx + k2 * 14 * q, s.ty - 4 * q + s.t), (s.bx + k2 * 13 * q, s.ty + 5 * q), (s.bx + k2 * 9 * q, s.ty + 2 * q), (s.bx + k2 * 6 * q, s.ty + 6 * q)], '#e84c30' if not e else '#a82c50') for k2 in (-1, 1)]
    s.braco(c, 0, luva='#ff9c5c'); s.pernas('#4c2434', '#e84c30' if not e else OURO, cano=3); s.tronco(c, 5.2); s.pol([(s.bx - 2, s.ty + 1), (s.bx + 2.6, s.ty + 1), (s.bx + 3, s.ty + 9), (s.bx - 2.4, s.ty + 9)], '#ffd89c', linha=0); [s.ret(s.bx - 2, s.ty + 3 + i * 2.4, 5, .8, '#e8a868', linha=0, chapado=1) for i in range(3)]
    s.cabeca(); s.rosto('#ffc02c', 'bravo' if e else 'normal', 'gato' if not e else 'grito', sobr='#8c2c1c'); s.espetos(h, [(-74, 10, 4), (-46, 12, 4.4), (-16, 12, 4.4), (14, 12, 4.4), (46, 12, 4.4), (74, 10, 4)]); s.franja(h, 'selv'); s.chifres('#fff0d0' if not e else '#2c1c2c', 9 if not e else 13, 6, 5)
    X, Y = s.braco(c, 1, luva='#ff9c5c'); r = 3.4 if not e else 4.6; s.eli(X + 3, Y - 2, r, r, '#ff9c2c'); s.pol([(X + 3 - r, Y - 2), (X + 2, Y - 8 - r * .6), (X + 4, Y - 6), (X + 6, Y - 8), (X + 3 + r, Y - 2)], '#ffb83c'); s.eli(X + 3, Y - 1.6, r * .55, r * .55, '#fff0a0', linha=0, luz=0, base=.5); s.brilho(X + 3, Y - 3, 10, '#ffb04c', .5)

@heroi
def hana(s, e):  # sacerdotisa raposa
    b = '#ffffff'; r = '#e8344c'; h = '#38284c' if not e else '#ffe0a8'; f = '#ff9c4c' if not e else '#fff0c8'
    n = 9 if e else 1
    if e: s.brilho(s.bx, 26, 22, '#ffb86c', .32)
    for q in range(n): a = math.radians(-90 + (q - (n - 1) / 2) * 22) if e else math.radians(-150); L = 20 if e else 14; X, Y = s.bx + math.cos(a) * L, s.y0 - 8 + math.sin(a) * L * .96 + s.t; s.lin([(s.bx - (0 if e else 3), s.y0 - 7), ((s.bx + X) / 2, (s.y0 - 7 + Y) / 2), (X, Y)], [2.6, 6.4], f); s.lin([(X, Y), (X + math.cos(a) * 2.4, Y + math.sin(a) * 2.4)], [5, 1.6], '#ffffff' if not e else '#ff7c4c')
    s.longo(h, 17, 9.6); s.braco(b, 0, manga=3); s.pernas('#fff', '#8c4c2c'); s.tronco(b, 5); s.saia(r, 8, 8.4, 4.6, '#a81c3c'); s.pol([(s.bx - 1.4, s.ty), (s.bx + 2.4, s.ty), (s.bx + .4, s.ty + 4.6)], r)
    s.cabeca(); s.rosto('#e84c5c' if not e else '#ff8c1c', 'normal', 'gato', sobr=h if not e else '#c8803c'); s.topo(h); s.franja(h, 'reta'); s.brilhocab('#a890d0' if not e else '#ffffff'); s.orelhas(f if e else h, '#ffb0a0', 6)
    if not e: s.cab([(4, -12), (6.4, -9.6), (10, -10.4), (11.4, -5), (8, -1.6), (4, -5)], '#ffffff'); s.mapa(s.hx + 6, s.hy - 7, ['k.k', '...', '.r.'], dict(k='#2c1c38', r=r))
    else: s.cab([(-1.2, -4.6), (.4, -7.4), (2, -4.6), (.4, -2.4)], r, linha=0)
    X, Y = s.braco(b, 1, manga=3.2); an = s.P['br'] + 80; x, y = s.arma(X, Y, an, 8, 1.6, '#a8683c' if not e else OURO); [s.lin([(x, y), (x + 1.6 + k * 1.6, y + 3), (x - .4 + k * 1.8, y + 6.4)], 1.8, '#ffffff' if not e else '#ffe05c') for k in (-1, 1)]; s.eli(x, y, 1.6, 1.6, r)

@heroi
def kage(s, e):  # assassino das sombras
    c = '#38304c' if not e else '#1c1430'; k = '#8c3ce0'; h = '#e8e0f8' if not e else '#c890ff'
    if e: s.brilho(s.bx, 27, 22, '#9c3cff', .36)
    s.capa(c, 12 if e else 9, 17, None); s.braco(c, 0, luva=PRETO)
    X, Y = s.mao(0)[2:]; s.arma(X, Y, s.P['bt'] - 60, 8, [2.4, 1], '#d0d4e8' if not e else '#c86cff'); s.pernas(c, '#1c1428', cano=3, meia=k); s.tronco(c, 5); s.lin([(s.bx - 4, s.ty + 1), (s.bx + 4, s.ty + 7)], 1.8, k, sobre=1); s.lin([(s.bx + 4, s.ty + 1), (s.bx - 4, s.ty + 7)], 1.8, k, sobre=1)
    s.cabeca(); s.rosto('#e83c5c' if not e else '#ff3cf0', 'bravo' if e else 'serio', 'nada', sobr=PRETO, blush=0); s.cab([(-9.6, 3.6), (9.6, 3.6), (8.4, 7), (3, 9.8), (-4, 9.4), (-9, 7)], c); s.franja(h, 'pontas')
    s.cab([(-11, 4), (-11.4, -5), (-7, -11), (0, -13.4), (7, -11), (11.4, -5), (10.6, 4), (8.6, 2), (8.8, -4), (4, -8.4), (-4, -8.4), (-9, -4), (-9, 3)], c, luz=1.2)
    if e: s.chifres(k, 9, 6, 5); s.cab([(-1.4, -9), (0, -13), (1.4, -9), (0, -6.6)], '#ff5cff')
    X, Y = s.braco(c, 1, luva=PRETO); a = s.P['br'] + 66
    if not e: s.arma(X, Y, a, 9, [2.6, 1], '#d0d4e8')
    else: x, y = s.arma(X, Y, a + 20, 15, 1.8, '#5c4c7c', tras=8); r = math.radians(a + 20); d = np.array([math.sin(r), math.cos(r)]); n = np.array([-d[1], d[0]]) * -1; P = np.array([x, y]); s.pol([P, P + n * 7 + d * 3, P + n * 14 - d * 4, P + n * 8 - d * 1, P + n * 2 - d * 3], '#c86cff'); s.brilho(*(P + n * 7), 9, '#c85cff', .5)

@heroi
def cofre(s, e):  # porco-cofre: a farm que guarda dinheiro
    b = '#ff9cb4' if not e else '#ffc83c'; d = '#e8688c' if not e else '#e8942c'; x = s.bx; y = s.y0; m = s.P['dy']; o = OURO; q = 1.16 if e else 1
    if e: s.brilho(x, 26, 23, '#fff08c', .4)
    s.lin([(x - 10 * q, y - 16 + m), (x - 14 * q, y - 9 + m + s.t)], [4, 5], d); [s.pol([(x + k * 2.4, y - 5), (x + k * 8.4, y - 5), (x + k * 9.4, y + .5), (x + k * 2, y + .5)], '#8088a8' if not e else '#fff0b8') for k in (-1, 1)]
    Y = y - 15 * q + m; s.eli(x, Y, 12.4 * q, 11.4 * q, b); s.ret(x - 6, Y + 5 * q, 12, 1.6, d, linha=0, sobre=1); [s.eli(x + k * 11 * q, Y + 1, 1.4, 1.4, '#8088a8') for k in (-1, 1)]
    [s.pol([(x + k * 4.6 * q, Y - 9.6 * q), (x + k * 11 * q, Y - 15 * q), (x + k * 11 * q, Y - 6 * q)], d) for k in (-1, 1)]; s.ret(x - 4, Y - 10.4 * q, 8.4, 2, '#4c2438'); s.px(x - 3, Y - 10 * q, '#7c3c5c')
    f = s.i == 3; s.mapa(x - 7, Y - 4, ['kkkk', 'kWdk', 'kddk', '.mm.'] if not f else ['k...', '.kk.', 'k...'], dict(k='#3c1830', W='#fff', d='#3c1830', m='#5cd8ff')); s.mapa(x + 5, Y - 4, ['kkkk', 'kWdk', 'kddk', '.mm.'] if not f else ['...k', '.kk.', '...k'], dict(k='#3c1830', W='#fff', d='#3c1830', m='#5cd8ff')); s.eli(x + 1, Y + 1.6, 4.6, 3.4, d); [s.ret(x + u, Y + .8, 1.4, 2, '#8c2c4c', linha=0, chapado=1) for u in (-1.4, 2)]
    if not e: s.eli(x + 1, Y - 14 - (s.i % 2) * 1.4, 3.4, 3.4, o); s.px(x + 1, Y - 14 - (s.i % 2), '#a8701c'); s.px(x + 1, Y - 15 - (s.i % 2), '#a8701c')
    else: s.ret(x - 9, Y - 13.6, 18, 2.4, '#2c2040'); s.pol([(x - 6, Y - 13), (x - 6.6, Y - 23), (x + 6.6, Y - 23), (x + 6, Y - 13)], '#2c2040'); s.ret(x - 6, Y - 16, 12.4, 2.4, '#e8344c'); s.eli(x + 7, Y - 2, 4, 4, '#e8f8ff', a=255) if 0 else None; s.lin([(x - 5, Y + 9), (x, Y + 7.4), (x + 5, Y + 9)], 3.4, '#e8344c')
    an = [70, 76, 40, 92, 82][s.i]; r = math.radians(an); X, V = x + 10 * q, Y + 5; s.lin([(X, V), (X + math.sin(r) * 6, V + math.cos(r) * 6)], 5.6 if not e else 7, '#8088a8' if not e else '#e8f0ff'); s.lin([(X + math.sin(r) * 6, V + math.cos(r) * 6), (X + math.sin(r) * 8, V + math.cos(r) * 8)], 6.6 if not e else 8.6, '#5c6484' if not e else '#c8d0e8')
    if f: s.brilho(X + 10, V, 8, '#ffe86c', .8)

@heroi
def akari(s, e):  # a heroína do jogo 3
    h = ['#ff9a8c', '#ff6878', '#e8405c', '#9c2050', '#401028'] if not e else ['#ffffff', '#fff4d0', '#ffe098', '#f0a848', '#6c3018']; o = '#ffd84a' if not e else '#ff5a8c'; az = '#2c3c84' if not e else '#e8405c'
    if e: s.brilho(s.bx, 26, 22, '#ff9ab4', .36); [s.lin([(s.bx - 3, s.y0 - 8), (s.bx - 12, s.y0 - 12 + k * 5), (s.bx - 17 + s.t, s.y0 - 20 + k * 8)], [3, 5.6], '#ffe8a8') for k in (0, 1)]
    s.rabo(h, o, -1, L=15 if not e else 19, e=7 if not e else 9); s.braco('#ffffff', 0); s.pernas('#ffdcc0', '#4c2c3c', meia='#ffffff'); s.tronco('#ffffff', 5); s.saia(az, 7.6, 5, 6.4, '#1c2454' if not e else '#a81c44'); s.pol([(s.bx - 5, s.ty - .4), (s.bx + 5, s.ty - .4), (s.bx + 5, s.ty + 2.6), (s.bx, s.ty + 4), (s.bx - 5, s.ty + 2.6)], az); s.pol([(s.bx - 2.6, s.ty + 3), (s.bx, s.ty + 4), (s.bx + 2.8, s.ty + 3), (s.bx + 2.4, s.ty + 7), (s.bx, s.ty + 5.4), (s.bx - 2.2, s.ty + 7)], '#e8405c' if not e else OURO)
    s.cabeca(); s.rosto('#f09028' if not e else '#ff5a8c', 'bravo' if e else 'normal', 'sorriso', sobr='#9c2050' if not e else '#c87c2c'); s.topo(h); s.franja(h); s.brilhocab('#ffc8bc' if not e else '#ffffff'); s.cab([(1, -11), (3, -15), (4.6, -10.6)], h)
    if e: s.orelhas(h, '#ff9ab4', 6)
    X, Y = s.braco('#ffffff', 1); a = s.P['br'] + (72 if s.i != 3 else 12); x, y = s.arma(X, Y, a, 15 if not e else 17, [2.4, 1.2], '#d8dcf0' if not e else '#ffffff', tras=3); r = math.radians(a)
    for k in (6, 9.4, 12.6): u, v = X + math.sin(r) * k, Y + math.cos(r) * k; w = (14 - k) * .36 + 1.4; s.lin([(u - math.cos(r) * w, v + math.sin(r) * w), (u + math.cos(r) * w, v - math.sin(r) * w)], 1, '#a8b0d0' if not e else '#ff8cb0')
    s.brilho(x, y, 8 if not e else 11, '#ffb04c' if not e else '#ff7cb0', .55)

@heroi
def yumi(s, e):  # a heroína do jogo 5
    h = ['#8ca4e0', '#4c68b0', '#2c3870', '#181c44', '#0c0c24'] if not e else ['#ffffff', '#a0f0ff', '#3cb8f0', '#2458b0', '#101c4c']; o = '#e8303c' if not e else OURO; c = '#ffc838' if not e else '#ff5c3c'
    if e: s.brilho(s.bx, 27, 22, '#6ce0ff', .34)
    s.rabo(h, o, -1, L=15 if not e else 18, e=7 if not e else 9); s.ret(s.bx - 11, s.ty - 1, 8, 10, '#e8303c' if not e else '#2c2c5c'); s.ret(s.bx - 11, s.ty + 3, 8, 1.6, '#fff', linha=0); s.braco(c, 0, manga=.8); s.pernas('#ffdcc0', '#e8303c' if not e else '#ffffff', cano=1.6, meia='#ffffff'); s.tronco(c, 5.2); s.pol([(s.bx - 4.8, s.ty + 6.6), (s.bx + 4.8, s.ty + 6.6), (s.bx + 5.6, s.ty + 10), (s.bx - 5.6, s.ty + 10)], '#3c4c8c'); s.pol([(s.bx - 3, s.ty), (s.bx + 3.4, s.ty), (s.bx + .4, s.ty + 3)], '#ffffff'); s.eli(s.bx + 2.6, s.ty + 4.6, 1.2, 1.2, '#e8303c' if not e else '#ffe05c')
    if e: [s.pol([(s.bx + k * 3, s.y0 - 1), (s.bx + k * 3 - 5, s.y0 - 5 + s.t), (s.bx + k * 3 - 2, s.y0 - 3)], '#ffffff') for k in (-1, 1)]
    s.cabeca(); s.rosto('#e88830', 'normal', 'sorriso' if not e else 'grito', sobr='#181c44'); s.topo(h); s.franja(h); s.brilhocab('#a8bcf0' if not e else '#ffffff'); s.cab([(1, -11), (3, -15), (4.6, -10.6)], h)
    if e: s.cab([(-9.8, -5), (9.8, -5), (9.8, -2.4), (-9.8, -2.4)], '#ffffff'); s.cab([(-1, -5.6), (3, -5.6), (3, -1.8), (-1, -1.8)], '#e8303c')
    X, Y = s.braco(c, 1, manga=.8); q = 1.2 if e else 1
    s.pol([(X - 1, Y - 3), (X + 9 * q, Y - 3), (X + 7.4 * q, Y + 2.6), (X + .6, Y + 2.6)], '#e8303c' if not e else OURO); s.eli(X + 4 * q, Y - 3.4, 4.6 * q, 1.6, '#fff0c0'); [s.lin([(X + 2.6 + k * 3, Y - 6), (X + 3 + k * 3 + s.t, Y - 10)], 1.2, '#ffffff', a=200, linha=0) for k in (0, 1)]; s.brilho(X + 4, Y - 6, 7, '#ffe8c0', .4)

@heroi
def tic(s, e):  # senhor do tempo
    c = '#3c5ca0' if not e else '#fff4dc'; h = '#dce4f4' if not e else '#8c6cff'; o = '#e8b04c'
    if e:
        s.brilho(s.bx, 25, 22, '#ffe08c', .3); s.eli(s.bx, 24, 20, 20, o); s.eli(s.bx, 24, 17.6, 17.6, '#fff4dc'); [s.lin([(s.bx + math.cos(math.radians(k * 30)) * 14.6, 24 + math.sin(math.radians(k * 30)) * 14.6), (s.bx + math.cos(math.radians(k * 30)) * 16.6, 24 + math.sin(math.radians(k * 30)) * 16.6)], 1.6, '#5c3c24', linha=0) for k in range(12)]; s.lin([(s.bx, 24), (s.bx + math.sin(s.i * 1.2) * 14, 24 - math.cos(s.i * 1.2) * 14)], 2, '#e83c4c')
    s.capa('#24305c' if not e else '#5c3cb0', 10, 16); s.braco(c, 0, manga=1); s.pernas('#24305c', '#6c4028', cano=2); s.tronco(c, 5, saia=2, h=11); s.pol([(s.bx - 2, s.ty), (s.bx + 2.8, s.ty), (s.bx + 2, s.ty + 8), (s.bx - 1.4, s.ty + 8)], '#fff4e0' if not e else '#5c3cb0', linha=0); s.pol([(s.bx - 1.6, s.ty + .6), (s.bx + 2.4, s.ty + .6), (s.bx + 1.4, s.ty + 4), (s.bx - .4, s.ty + 4)], '#e84c4c'); s.lin([(s.bx - 4, s.ty + 6), (s.bx, s.ty + 7.4), (s.bx + 4, s.ty + 6)], 1, o)
    s.cabeca(); s.rosto('#e8a02c' if not e else '#ff5cc8', 'serio' if not e else 'normal', 'reta' if not e else 'sorriso', sobr='#8c94b8'); s.topo(h); s.franja(h, 'lado'); s.brilhocab('#ffffff', -5.8)
    s.cab([(1.4, -1.6), (9, -1.6), (9, 5.4), (1.4, 5.4)], o, luz=0, base=.3) if 0 else None;  t = '#24305c' if not e else '#5c3cb0'; s.cab([(-6.6, -9), (-6, -18), (7, -18), (7.4, -9)], t); s.cab([(-11, -8), (11, -8), (11, -10.4), (-11, -10.4)], t); s.cab([(-6.4, -12.8), (7.2, -12.8), (7.4, -10.2), (-6.6, -10.2)], o); s.eli(s.hx + .4, s.hy - 13, 3, 3, '#fff4dc'); s.px(s.hx, s.hy - 13, '#3c2430'); s.px(s.hx, s.hy - 14, '#3c2430'); s.px(s.hx + 1, s.hy - 13, '#3c2430')
    X, Y = s.braco(c, 1, manga=1); an = 176 if s.i < 2 else s.P['br'] + 76; x, y = s.arma(X + (4.6 if s.i < 2 else 1), Y, an, 13, 1.8, '#8c5430' if not e else o, tras=8 if s.i < 2 else 5); s.eli(x, y, 5, 5, o); s.eli(x, y, 3.4, 3.4, '#e8fcff', linha=0); s.lin([(x, y), (x, y - 2.4)], 1, '#3c2430', linha=0); s.lin([(x, y), (x + 1.6, y)], 1, '#3c2430', linha=0); s.brilho(x, y, 9, '#ffe8a0', .45)

@heroi
def ossa(s, e):  # shinigami
    c = '#30284c' if not e else '#f4ecff'; h = '#241c38' if not e else '#e0d0ff'; r = '#e83c6c'
    if e: s.brilho(s.bx, 26, 22, '#ff5c8c', .32); [s.eli(s.bx + math.cos(a) * 18, 17 + math.sin(a) * 9 + s.t, 2.6, 2.6, '#ff8cb0') for a in (.2, 2.9, 4.0, 5.4)]
    s.longo(h, 21, 10); s.braco(c, 0, manga=2.6); s.pernas('#f0e8f4', '#241c38', cano=3); s.vestido(c, 9.4, 13.4, c2=r if e else '#5c4c84'); s.pol([(s.bx - 2, s.ty), (s.bx + 2.6, s.ty), (s.bx + .2, s.ty + 5.4)], '#fff0f4' if not e else r); s.ret(s.bx - 4.6, s.ty + 5.4, 9.4, 2, r)
    s.cabeca(); s.rosto(r, 'normal' if not e else 'bravo', 'sorriso', sobr=PRETO, blush=0); s.topo(h); s.franja(h, 'reta'); s.brilhocab('#8c7cb8' if not e else '#ffffff'); s.eli(s.hx - 6, s.hy - 8, 4.4, 4, '#ffffff'); s.mapa(s.hx - 9, s.hy - 9, ['kk.kk', 'kk.kk', '..k..', 'k.k.k'], dict(k='#241c38'))
    if e: s.chifres('#ffffff', 8, 6, 4); s.coroa(r, '#fff', y=-10.6, w=4)
    X, Y = s.braco(c, 1, manga=2.6); a = 172 if s.i < 2 else s.P['br'] + 60 if s.i != 3 else 110; x, y = s.arma(X + (5 if s.i < 2 else 1), Y, a, 17, 1.8, '#6c5470' if not e else OURO, tras=9); t = math.radians(a); d = np.array([math.sin(t), math.cos(t)]); n = np.array([-d[1], d[0]]); n = n if s.i >= 2 else n; q = 1.2 if e else 1; P = np.array([x, y]); s.pol([P + d * 1.6, P + n * 8 * q + d * 3, P + n * 15 * q - d * 4 * q, P + n * 9 * q - d * .6, P + n * 2 - d * 3], '#e0e4f4' if not e else '#ff6c9c'); s.brilho(*(P + n * 8), 8, '#ffb0d0' if not e else '#ff5c9c', .4)

@heroi
def sol(s, e):  # punho do sol: evolui para fênix
    c = '#fff4e0' if not e else '#a81c3c'; f = '#e87c1c' if not e else OURO; h = '#5c2c24' if not e else '#ffa03c'
    if e:
        s.brilho(s.bx, 24, 22.5, '#ffc05c', .42)
        for k in (-1, 1): [s.pol([(s.bx + k * 3, 31), (s.bx + k * (6 + L * .5), y0 - 2 + s.t), (s.bx + k * (5 + L), y1 + s.t * 1.6), (s.bx + k * (7 + L * .6), y0 + 5)], q) for L, y0, y1, q in ((17, 20, 6, '#ff5c2c'), (17, 25, 15, '#ff8c2c'), (14, 31, 25, '#ffc83c'))]
        [s.lin([(s.bx - 2, 38), (s.bx - 9 + k * 3, 42 + s.t), (s.bx - 15 + k * 5, 46)], [2.6, 1.4], q) for k, q in ((0, '#ff5c2c'), (1, '#ffc83c'))]
    s.mecha(-6, 3, 20, h, (5, 2.6), 1.8, -4); s.eli(s.hx - 9.4 + s.t * 1.8 - s.P['x'], s.hy + 22, 2, 1.8, f); s.braco(PELE3, 0, e=3.2, luva=f); s.pernas('#6c2c3c' if not e else c, f, larg=3.6, cano=3); s.tronco(c, 4.8); s.pol([(s.bx - 4.6, s.ty), (s.bx + 1, s.ty), (s.bx + 4.4, s.ty + 6), (s.bx + 3, s.ty + 7)], f, sobre=1, linha=0); s.pol([(s.bx - 2.4, s.ty + 7), (s.bx + 2.8, s.ty + 7), (s.bx + 3.4, s.ty + 13), (s.bx - 3, s.ty + 13)], c); s.ret(s.bx - 5, s.ty + 6, 10, 1.8, '#a83c1c' if not e else '#ffffff')
    s.cabeca(); s.rosto('#e84c3c' if not e else '#ffc83c', 'serio' if not e else 'bravo', 'sorriso' if s.i != 3 else 'grito', sobr=h if not e else '#a84c1c'); s.topo(h); s.franja(h, 'meio'); s.brilhocab('#c87c5c' if not e else '#fff0b0', -5.6); s.cab([(-1.4, -5), (.4, -8), (2.2, -5), (.4, -2.8)], '#ffc83c', linha=0)
    if not e: [s.eli(s.hx + k * 8, s.hy - 8.6, 3, 3, h) for k in (-1, 1)]; [s.eli(s.hx + k * 8, s.hy - 8.6, 1.2, 1.2, f, linha=0) for k in (-1, 1)]
    else: [s.cab([(x - 1.6, -10), (x + s.t, -10 - L), (x + 1.8, -10)], q) for x, L, q in ((-4, 7, '#ff5c2c'), (4, 7, '#ff5c2c'), (0, 11, '#ffc83c'))]
    X, Y = s.braco(PELE3, 1, e=3.2, luva=f); s.eli(X + .6, Y, 3.4, 3.2, f); s.px(X + 1, Y, '#fff4c0')
    if s.i in (2, 3, 4): r = [0, 0, 3.4, 5.4, 3][s.i] * (1.25 if e else 1); s.eli(X + 5, Y, r, r, '#ff9c2c'); s.eli(X + 5, Y, r * .55, r * .55, '#fff4c0', linha=0, luz=0, base=.6); s.brilho(X + 5, Y, r * 2.4, '#ffc85c', .7)

@heroi
def nulo(s, e):  # rei demônio
    c = '#241838' if not e else '#0c0818'; k = '#a83cf0'; h = '#f0e8ff' if not e else '#1c1030'; o = OURO
    if e: s.eli(s.bx, 23, 21, 21, '#1c0c38'); [s.lin([(s.bx + math.cos(a + s.i * .35) * r, 23 + math.sin(a + s.i * .35) * r) for a, r in [(b + q * .25, 7 + q * 1.8) for q in range(8)]], [1.2, 2.6], col, linha=0, sobre=1) for b, col in ((0, '#a83cf0'), (2.1, '#ff5cc8'), (4.2, '#5c7cff'))]; s.brilho(s.bx, 23, 24, '#8c2cff', .4)
    s.capa('#5c1c8c' if not e else '#2c0c54', 13, 18); s.longo(h, 16 if not e else 21, 9.6); s.braco(c, 0, luva=k, manga=1); s.pernas(c, '#5c1c8c', cano=4); s.tronco(c, 5.4, saia=1.4, h=10); s.pol([(s.bx - 6.4, s.ty + 3.6), (s.bx - 6.8, s.ty - 2.4), (s.bx, s.ty + 1.6), (s.bx + 6.8, s.ty - 2.4), (s.bx + 6.4, s.ty + 3.6), (s.bx, s.ty + 4.6)], k); s.eli(s.bx, s.ty + 4, 2, 2, o); s.eli(s.bx, s.ty + 4, 1, 1, '#ff3c6c', linha=0)
    s.cabeca(); s.rosto('#ff3c6c' if not e else '#ffffff', 'serio' if not e else 'vazio', 'sorriso' if not e else 'gato', sobr='#5c4c7c', blush=0, br='#ffffff'); s.topo(h); s.franja(h, 'meio'); s.brilhocab('#ffffff' if not e else '#8c5cd8', -5.4); s.chifres('#3c2454' if not e else '#c85cff', 9 if not e else 13, 6, 6)
    if e: s.coroa(o, '#ff3c6c', y=-11, w=5)
    X, Y = s.braco(c, 1, luva=k, manga=1); r = [3, 3.4, 4, 6, 4][s.i] * (1.2 if e else 1); s.eli(X + 4, Y - 3, r + 1.2, r + 1.2, k); s.eli(X + 4, Y - 3, r, r, '#0c0418', linha=0, luz=.3); s.px(X + 3, Y - 4, '#ff9cff'); s.brilho(X + 4, Y - 3, r * 2.2, '#c85cff', .55)
@heroi
def kaizen(s, e):  # imperador do abismo: o fundo do mar obedece a ele
    c = '#2c4870' if not e else '#1c2c5c'; k = '#3cd8d0'; h = '#2c2c40'; p = '#dce4f0'; lat = '#e0a84c'
    s.brilho(s.bx, 27, 20 if not e else 23, '#3ce0d8', .2 if not e else .36)
    if e:  # manto de água com barbatanas e bolhas
        o = -s.P['x'] - s.t; s.pol([(s.bx - 5, s.ty), (s.bx + 5, s.ty), (s.bx + 14 + o, 38), (s.bx + 9 + o, 45), (s.bx + 4 + o, 41), (s.bx - 1 + o, 46), (s.bx - 7 + o, 41), (s.bx - 13 + o, 45), (s.bx - 16 + o, 36)], '#2c94c8'); s.lin([(s.bx - 14 + o, 37), (s.bx - 8, s.ty + 6)], 1.2, '#a0fff0', linha=0); s.lin([(s.bx + 12 + o, 38), (s.bx + 7, s.ty + 6)], 1.2, '#a0fff0', linha=0)
        [s.pol([(s.bx + q * 4, s.ty + 1), (s.bx + q * 13, s.ty - 7 + s.t), (s.bx + q * 11, s.ty - 1), (s.bx + q * 15, s.ty + 2 + s.t), (s.bx + q * 6, s.ty + 5)], '#4ce8d8') for q in (-1, 1)]; [s.eli(s.bx + x, y - (s.i % 2) * 1.6, r, r, '#c8fff8') for x, y, r in ((-18, 20, 1.8), (17, 13, 2.2), (-15, 9, 1.4), (19, 27, 1.3))]
    else: s.capa(c, 10, 18)
    s.braco(c, 0, luva='#18243c', manga=.8); s.pernas('#1c2438', '#6c4c3c', cano=3); s.tronco(c, 5.4, saia=2.4, h=12); s.pol([(s.bx - 1.6, s.ty), (s.bx + 2.2, s.ty), (s.bx + 3.4, s.ty + 12), (s.bx - 2.4, s.ty + 12)], '#141c30', linha=0); [s.lin([(s.bx + q * 2.4, s.ty + 1), (s.bx + q * 4, s.ty + 12)], 1, k, linha=0) for q in (-1, 1)]; s.ret(s.bx - 5, s.ty + 6, 10.4, 1.8, lat); s.pol([(s.bx - 6.6, s.ty + 3), (s.bx - 7, s.ty - 2.6), (s.bx, s.ty + 1), (s.bx + 7, s.ty - 2.6), (s.bx + 6.6, s.ty + 3), (s.bx, s.ty + 3.6)], c)
    s.cabeca(); s.rosto('#3cf0e0', 'bravo' if e else 'serio', 'sorriso' if s.i != 3 else 'grito', sobr=h, blush=0); s.topo(h); s.franja(h, 'lado'); s.brilhocab('#646c88', -5.8)
    s.cab([(-8.6, -3), (-9, 3.4), (-7, 2), (-6.4, -5)], p, linha=0); s.cab([(1, -7.6), (6.6, -4.6), (8, -.4), (5, -4), (0, -5.8)], p, linha=0); s.cab([(-8, 5), (-11.4, 9), (-10, 12 + s.t), (-7.4, 8)], h)
    if not e: s.cab([(-10, -9.4), (10, -9.4), (10, -7.2), (-10, -7.2)], '#6c4c3c'); [s.eli(s.hx + x, s.hy - 8.6, 3.2, 2.9, lat) for x in (-3.4, 4)]; [s.eli(s.hx + x, s.hy - 8.6, 1.9, 1.7, '#8cfff0', linha=0) for x in (-3.4, 4)]
    else: [s.lin([(s.hx + a, s.hy - 9), (s.hx + b, s.hy - 9 - L)], [2.4, 1.4], '#ff7c8c') for a, b, L in ((-6, -9, 6), (-3, -3.6, 9), (0, .6, 7), (3.6, 4.6, 10), (6.4, 9.4, 6), (-3.4, -6.4, 7.4), (4, 7.4, 8))]; s.cab([(-8, -8), (8, -8), (8, -10.4), (-8, -10.4)], lat); s.eli(s.hx + .4, s.hy - 9.2, 1.7, 1.7, '#8cfff0')
    X, Y = s.braco(c, 1, luva='#18243c', manga=.8); r = [2.8, 3.2, 4, 5.6, 3.6][s.i] * (1.2 if e else 1); s.eli(X + 4, Y - 2, r, r, '#2cb8d0'); s.eli(X + 4, Y - 2, r * .55, r * .55, '#e0fffc', linha=0, luz=0, base=.6); s.lin([(X + 4 + math.cos(a + s.i) * (r + 1.6), Y - 2 + math.sin(a + s.i) * (r + 1.6) * .5) for a in np.arange(0, 4.4, .5)], 1, '#a0fff0', linha=0); s.brilho(X + 4, Y - 2, r * 2.4, '#3ce0d8', .55)
@heroi
def kryon(s, e, luva=0, pic=0, zero=0):  # nômade do norte: capuz de urso polar e aurora boreal
    c = '#6c4cb0' if not e else '#e4e8ff'; pelo = '#fbfaff'; ve = '#4cf0a8'; ro = '#ff7cc8'; gl = '#a4ecff'; h = '#c8b8f4'
    if zero: c = '#2c2c84'; pelo = '#5c7cf0'; gl = '#e0fcff'; h = '#ffffff'
    s.brilho(s.bx, 27, 19 + e * 3 + zero * 3, ve if not zero else '#7cc8ff', .16 + e * .12 + zero * .1); o = -s.P['x'] - s.t
    if e or zero:  # capa de aurora e chão de gelo
        s.eli(s.bx, 43.4, 17, 3.4, '#c4f4ff', luz=.6); [s.pol([(s.bx + x, 43), (s.bx + x + d, 43 - L), (s.bx + x + 3.4, 43.6)], '#d8f8ff') for x, d, L in ((-17, -1, 6), (12.6, 4, 7), (-12, 0, 3.6))]
        for k, (q, w, y) in enumerate(((ve, 15, 40), ('#5cb8ff', 11.4, 42), (ro, 7.6, 43))): s.pol([(s.bx - 5, s.ty), (s.bx + 5, s.ty), (s.bx + w + o, y - 3), (s.bx + w * .4 + o, y), (s.bx - w * .3 + o, y - 2.4), (s.bx - w + o * 1.2, y)], q, luz=.8)
    s.braco(c, 0, 3.8, luva=gl, manga=1); s.pernas('#4c3c6c' if not zero else '#1c1c5c', pelo, cano=3.4); s.tronco(c, 6, saia=2.6, h=11); s.lin([(s.bx - 7.6, s.ty + 10.6), (s.bx, s.ty + 11.8), (s.bx + 7.6, s.ty + 10.6)], 3, pelo); s.lin([(s.bx + .4, s.ty + 2), (s.bx + .4, s.ty + 10)], 1.8, pelo, linha=0)
    for y, q in ((5, ve), (7, ro)): s.lin([(s.bx - 6, s.ty + y), (s.bx - 3, s.ty + y + 1.4), (s.bx, s.ty + y), (s.bx + 3, s.ty + y + 1.4), (s.bx + 6, s.ty + y)], 1.1, q, linha=0)
    s.cabeca(0); s.rosto('#34e09c' if not zero else '#ffffff', 'normal' if not zero else 'bravo', 'gato' if not e else 'sorriso', sobr='#8c78c8', br='#ffffff')
    s.cab([(-11.4, -1), (-10.8, -8), (-6, -12.6), (0, -13.8), (6, -12.6), (10.8, -8), (11.4, -1), (11, 5), (8, 9), (8.4, 1), (7.4, -4.6), (3, -6.4), (-3, -6.4), (-7.4, -4.6), (-8.4, 1), (-8, 9), (-11, 5)], pelo, luz=1.1); s.franja(h, 'selv') if 0 else s.cab([(-7.6, -5), (-7.6, .4), (-5.4, -2.2), (-3.4, .2), (-1.6, -3), (1, -.8), (2.6, -3.2), (5, -.2), (7, -2.2), (7.8, .6), (7.6, -5), (0, -7)], h)
    [(s.eli(s.hx + k * 8, s.hy - 11.4, 3.3, 3.3, pelo), s.eli(s.hx + k * 8, s.hy - 11, 1.6, 1.6, ro if not zero else '#c8f4ff', linha=0)) for k in (-1, 1)]; s.eli(s.hx + .4, s.hy - 9.6, 3.8, 2.5, '#ffffff' if not zero else '#8ca8ff'); s.eli(s.hx + .4, s.hy - 10.8, 1.4, 1, '#3c3058', linha=0); [s.px(s.hx + k * 4.6 + .4, s.hy - 11.4, '#3c3058' if not zero else '#ffffff') for k in (-1, 1)]
    s.lin([(s.bx - 6, s.ty + .8), (s.bx, s.ty + 2.4), (s.bx + 6, s.ty + .8)], 3.6, pelo)
    if e or zero:  # coroa de cristais flutuantes
        for k in range(5): a = -math.pi / 2 + (k - 2) * .52; R = 18 + (s.i % 2) * .7; x, y = s.hx + math.cos(a) * R, s.hy + 1.5 + math.sin(a) * R; L = 5 if k == 2 else 3.8; s.pol([(x, y - L), (x + 2, y), (x, y + L * .7), (x - 2, y)], [ve, '#8ce8ff', '#ffffff', '#8ce8ff', ro][k] if not zero else '#d8f8ff')
    X, Y = s.braco(c, 1, 3.8, luva=gl, manga=1)
    if pic:  # picareta de gelo
        a = s.P['br'] + 62; x, y = s.arma(X, Y, a, 11, 2, '#8c5c3c', tras=5); r = math.radians(a); d = np.array([math.sin(r), math.cos(r)]); n = np.array([d[1], -d[0]]); p = lambda u, v: tuple(np.array([x, y]) + d * u + n * v); s.pol([p(-3, -11), p(1.4, -6), p(3.4, 0), p(1.4, 6), p(-3, 11), p(-1.6, 4.6), p(-1.6, -4.6)], '#8ce8ff', luz=1.3); s.brilho(x, y, 9, '#a8f4ff', .4)
    if luva: [(s.pol([(x - 4.2, y + 2), (x - 4.6, y - 2.6), (x - 1, y - 4.8), (x + 3.4, y - 3.6), (x + 5, y + .6), (x + 2, y + 4.4), (x - 2, y + 4.4)], gl, luz=1.3), s.pol([(x + 2, y - 3), (x + 5.6, y - 6.4), (x + 4.4, y - 1)], '#e8fcff'), s.pol([(x - 3, y - 3), (x - 4.4, y - 7.4), (x, y - 4.4)], '#e8fcff')) for x, y in ([(X, Y)] if pic else [(X, Y), s.mao(0)[2:]])]
    else: s.eli(X, Y, 2.6, 2.6, gl)
    if not pic: r = [2.4, 2.8, 3.8, 5, 3][s.i] * (1.15 if e else 1); x, y = X + 3.6, Y - 3.4; s.eli(x, y, r, r, '#c8f6ff'); s.eli(x - r * .3, y - r * .3, r * .4, r * .4, '#ffffff', linha=0); s.brilho(x, y, r * 2.4, '#a8f4ff', .5)
    [s.px(s.bx + x + (s.i % 2) * 1.4, y + (s.i % 3) * 1.6, '#ffffff') for x, y in ((-17, 18), (16, 12), (-14, 30), (18, 27), (-19, 8))]
if __name__ == '__main__':
    q = sys.argv[1].split(','); L = []
    for n in q:
        for e in (0, 1):
            for i in range(5): s = Chibi(i, dict(cacau='#b87850', ossa='#f0e8f4', nulo='#c8a8d8', sol=PELE3).get(n, PELE)); G[n](s, e); L.append(s.fim())
    F = folha(L, 10, '/tmp/claude-0/s/517855248896/scratchpad/t9/h.png', 56, 56); im = Image.fromarray(F); z = int(sys.argv[2]) if len(sys.argv) > 2 else 3; bg = Image.new('RGBA', im.size, '#6cae5c'); bg.alpha_composite(im); bg.resize((im.width * z, im.height * z), 0).save('/tmp/claude-0/s/517855248896/scratchpad/t9/hz.png')
# Os cinco com ficha própria moram cada um no seu arquivo, junto com os poderes
import cronos, vitral, parque, porcelana, fornalha
G.update(chronos=cronos.chronos, razek=vitral.razek, caos=parque.capitao, breu=porcelana.general, pavio=fornalha.pavio)
import turma
G.update(turma.G5)
