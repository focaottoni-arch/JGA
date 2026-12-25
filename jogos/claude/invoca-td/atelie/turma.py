# Turma da versão 1.4: Brígida (ferreira), Corvino (corvos), Isolda (duelista), Mirra (médica) e Valete (cartas).
from pixel import *
ACO = '#a8b0c0'; FERRO = '#3c3c4c'; OURO = '#c8984c'
def corvo(s, x, y, k=1, a=0, z=1.):  # corvo pequeno; a = asa (-1 baixa, 1 alta)
    N = '#1c1c2c'; s.pol([(x - 5 * k * z, y - 1), (x - 1 * k * z, y - 2.4 * z), (x + 3 * k * z, y - 1.6 * z), (x + 2 * k * z, y + 1.6 * z), (x - 2 * k * z, y + 1.6 * z)], N); s.pol([(x - 1.6 * z, y - 1), (x + 1.6 * z, y - 1), (x - 2 * k * z, y - 1 - a * 5.4 * z)], '#34344c'); s.pol([(x + 3 * k * z, y - 1.4), (x + 5.4 * k * z, y - .2), (x + 3 * k * z, y + .4)], '#c8a45c', linha=0); s.px(x + 2 * k * z, y - 1, '#ff4c5c')
def brigida(s, e):  # ferreira amaldiçoada: braço de brasa verde e martelo
    c = '#5c3c34'; h = '#8c3428' if not e else '#a83828'; V = '#6cf0a0'; pl = s.pele
    if e:
        s.brilho(s.bx, 28, 22, V, .3)
        for x, y, a in ((-17, 24, -24), (16, 20, 22), (-13, 10, -40), (14, 7, 38)):  # espadas fantasmas em volta
            Y = y + (s.i % 2) * 1.2; r = math.radians(a); s.lin([(s.bx + x, Y), (s.bx + x + math.sin(r) * 11, Y - math.cos(r) * 11)], [2.4, 1], '#a4f8c8'); s.lin([(s.bx + x - 2.6 * math.cos(r), Y - 2.6 * math.sin(r)), (s.bx + x + 2.6 * math.cos(r), Y + 2.6 * math.sin(r))], 1.3, '#2c7c5c')
    s.rabo(h, OURO, -1, 7.4, -4, 15, 6); s.braco(pl, 0, 3.6, luva='#4c342c', manga=.6); s.pernas('#34303c', '#2c2024', cano=3.4); s.tronco('#c8b494', 5.4, h=10); s.pol([(s.bx - 4.4, s.ty + 2), (s.bx + 4.4, s.ty + 2), (s.bx + 5.6, s.ty + 13), (s.bx - 5.6, s.ty + 13)], c); s.lin([(s.bx - 5, s.ty + 7), (s.bx + 5, s.ty + 7)], 1.6, FERRO, linha=0); s.px(s.bx, s.ty + 7, V if e else OURO)
    [s.lin([(s.bx + k * 3.6, s.ty), (s.bx + k * 3.4, s.ty + 3)], 1.5, c, linha=0) for k in (-1, 1)]
    s.cabeca(); s.rosto('#58c888', 'serio' if s.i != 3 else 'bravo', 'sorriso' if s.i != 3 else 'grito', sobr='#5c2018', blush=0); s.topo(h, 1.4); s.franja(h, 'lado'); s.brilhocab('#d87058')
    s.cab([(-9.8, -7), (9.6, -7), (9.4, -4.8), (-9.8, -4.8)], '#3c3444'); s.px(s.hx + 6, s.hy + 3, '#3c2c34'); s.px(s.hx + 5, s.hy + 4, '#3c2c34')
    x0, y0, _, _ = s.mao(1); X, Y = s.braco('#2c4c40', 1, 4, luva='#50d890', manga=1); s.lin([(x0 + (X - x0) * .3, y0 + (Y - y0) * .3), (X, Y)], 1, V, linha=0)
    a = s.P['br'] + 78; x, y = s.arma(X, Y, a, 12, 2.2, '#6c4830', tras=3); r = math.radians(a); d = np.array([math.sin(r), math.cos(r)]); n = np.array([d[1], -d[0]]); p = lambda u, v: tuple(np.array([x, y]) + d * u + n * v); s.pol([p(-3.4, -5.6), p(3, -5.6), p(3.4, 4.6), p(-3.4, 4.6)], '#5c6074' if not e else '#3c4c50', luz=1.3); s.lin([p(0, -4), p(0, 3)], 1.2, V, linha=0)
def corvino(s, e):  # domador de corvos: capa de penas e cartola gasta
    c = '#24243a'; h = '#dcd8d0'; R = '#a82c44'
    s.brilho(s.bx, 28, 18 + 4 * e, '#5c5ca0', .16 + .12 * e); o = -s.P['x'] - s.t
    if e: [s.pol([(s.bx + k * 3, s.ty + 1), (s.bx + k * 11, s.ty - 11 + s.t), (s.bx + k * 20, s.ty - 8 + s.t * 2), (s.bx + k * 17, s.ty - 2), (s.bx + k * 21, s.ty + 2 + s.t), (s.bx + k * 15, s.ty + 4), (s.bx + k * 17, s.ty + 10), (s.bx + k * 6, s.ty + 9)], '#1c1c30') for k in (-1, 1)]
    s.pol([(s.bx - 6, s.ty - .4), (s.bx + 6, s.ty - .4), (s.bx + 9 + o, 40), (s.bx + 6 + o, 38), (s.bx + 3 + o, 43), (s.bx + o, 39), (s.bx - 4 + o, 44), (s.bx - 7 + o, 39), (s.bx - 11 + o, 42)], c); s.braco(c, 0, 3.6, luva='#14141c', manga=1); s.pernas('#2c2c38', '#14141c', cano=4); s.tronco('#34344c', 5, h=11, saia=1.4); s.lin([(s.bx, s.ty + 1), (s.bx, s.ty + 10)], 1.2, R, linha=0)
    for k in range(-3, 4): s.pol([(s.bx + k * 2.3 - 1.7, s.ty - .6), (s.bx + k * 2.3 + 1.7, s.ty - .6), (s.bx + k * 2.7, s.ty + 4.4 - abs(k) * .3)], '#1c1c2c' if k % 2 else '#34344c')
    s.cabeca(); s.rosto('#c83c54', 'normal' if s.i != 3 else 'bravo', 'sorriso', sobr='#8c8898', blush=0); s.topo(h, .6); s.franja(h, 'meio'); s.cab([(-8.8, 0), (-10.4, 8), (-7.4, 11), (-7.4, 2)], h); s.cab([(8.6, 0), (9.8, 7), (7.4, 9.4), (7.2, 2)], h)
    s.cab([(-12, -7), (12, -8.4), (12.4, -6.4), (-11.8, -5)], '#1c1c2c'); s.cab([(-6.6, -7), (-7.4, -16.6), (-1, -17.4), (6.4, -18), (7, -8)], '#24243a'); s.cab([(-6.8, -8.8), (7, -9.8), (7, -7.8), (-6.6, -6.8)], R, linha=0)
    X, Y = s.braco(c, 1, 3.6, luva='#14141c', manga=1); A = [1, -.6, .4, 1.2, -.8][s.i]
    corvo(s, X + 3 + (5 if s.i == 3 else 0), Y - 4, 1, A); corvo(s, s.bx - 14, 12 + (s.i % 2) * 2, 1, -A) if e or s.i == 1 else None
    if e: corvo(s, s.bx + 17, 7 + (s.i % 2) * 1.6, -1, A); [s.px(s.hx + k * 1, s.hy - 12, '#ff4c5c') for k in (-3, 2)]
def isolda(s, e):  # duelista da meia-noite: casaca marinho, tapa-olho e florete
    c = '#2c3c64' if not e else '#242c4c'; h = '#34283c'; P = '#d0d4e4'; G = '#d8b46c'
    s.brilho(s.bx, 28, 18 + 4 * e, '#8ca4ff', .12 + .16 * e); o = -s.P['x'] * 1.2 - s.t
    if e: cx, cy = s.bx - 1, 21; A = [math.radians(a) for a in range(100, 321, 20)]; s.pol([(cx + math.cos(a) * 20, cy + math.sin(a) * 20) for a in A] + [(cx + 5 + math.cos(a) * 17.4, cy + math.sin(a) * 17.4) for a in A[::-1]], '#ccd4f0', luz=.5); [s.px(s.bx + x, y + s.i % 2, '#ffffff') for x, y in ((17, 8), (20, 18), (14, 2))]
    s.pol([(s.bx - 5, s.ty), (s.bx + 1, s.ty), (s.bx - 1 + o, 40), (s.bx - 6 + o, 42), (s.bx - 13 + o, 39)], '#702c40' if not e else '#8c2c48'); s.rabo(h, '#a83c54', -1, 6, -6, 19, 5.4)
    s.braco(c, 0, 3.2, luva='#e4e0e8', manga=.6); s.pernas('#e0dce4', '#241c2c', cano=5); s.tronco(c, 5, h=8); [s.pol([(s.bx + k * 1, s.ty + 6), (s.bx + k * 5, s.ty + 6), (s.bx + k * 6.6 + o * .5, s.ty + 13), (s.bx + k * 3, s.ty + 11)], c) for k in (-1, 1)]; s.lin([(s.bx - .4, s.ty + 1), (s.bx - .4, s.ty + 7)], 2, '#e4e0e8', linha=0); [s.px(s.bx + 2, s.ty + y, G) for y in (2, 4, 6)]; [s.lin([(s.bx + k * 5.4 - 1.4, s.ty + .6), (s.bx + k * 5.4 + 1.4, s.ty + .6)], 1.8, G) for k in (-1, 1)]
    s.cabeca(); s.rosto('#6c94f0', 'serio' if s.i != 3 else 'bravo', 'sorriso' if e else 'reta', sobr=h, blush=0); s.topo(h, 1.1); s.franja(h, 'lado'); s.brilhocab('#6c5c80')
    s.cab([(-6, -.6), (-2, -.6), (-2.2, 3.6), (-4, 4.6), (-6, 3.2)], '#1c1828'); s.lin([(s.hx - 6, s.hy), (s.hx - 9, s.hy - 3)], 1, '#1c1828', linha=0)
    if e: s.cab([(-11, -6.4), (0, -9), (11, -6.4), (8, -11), (0, -14.4), (-8, -11)], '#242c4c'); s.lin([(s.hx - 10, s.hy - 6.8), (s.hx, s.hy - 9), (s.hx + 10, s.hy - 6.8)], 1, G, linha=0); s.lin([(s.hx - 6, s.hy - 10), (s.hx - 12, s.hy - 14), (s.hx - 15, s.hy - 10)], [3, 1], '#e4e0e8')
    X, Y = s.braco(c, 1, 3.2, luva='#e4e0e8', manga=.6); a = [112, 116, 150, 92, 98][s.i]; s.arma(X, Y, a, 17, [2, 1], P if not e else '#c4d4ff', tras=2, luz=1.2); r = math.radians(a); s.eli(X + math.sin(r) * 1.6, Y + math.cos(r) * 1.6, 2.4, 2.4, G)
    if s.i == 3: s.brilho(X + 15, Y, 7, '#c4d4ff', .6)
def mirra(s, e):  # médica da peste: máscara de bico erguida, seringa e frasco
    c = '#3c4844'; h = '#b4a48c'; V = '#b4c83c'; L = '#ddd8c4'
    s.brilho(s.bx, 28, 18 + 4 * e, V, .1 + .16 * e); o = -s.P['x'] - s.t
    if e: [s.brilho(s.bx + x + s.t, y - (s.i % 2), r * 1.7, V, .5) for x, y, r in ((-16, 38, 6), (15, 37, 6), (-19, 28, 4), (19, 26, 3.6), (0, 43, 8))]; [s.px(s.bx + x, y - s.i, '#e4f070') for x, y in ((-18, 30), (17, 24), (-15, 41), (19, 38), (-20, 20))]
    s.longo(h, 13, 8.6); s.capa(c, 10, 18); s.braco(c, 0, 3.4, luva='#5c3c2c', manga=1.2); s.pernas('#2c2c30', '#3c2c24', cano=4); s.tronco(L, 5.2, h=13, saia=2.6); s.pol([(s.bx - 5.4, s.ty), (s.bx - 1.8, s.ty), (s.bx - 3, s.ty + 12.6), (s.bx - 8, s.ty + 12.6)], c); s.pol([(s.bx + 5.4, s.ty), (s.bx + 2.4, s.ty), (s.bx + 3.8, s.ty + 12.6), (s.bx + 8, s.ty + 12.6)], c)
    s.lin([(s.bx - 6, s.ty + 7), (s.bx + 6, s.ty + 7)], 1.8, '#5c3c2c', linha=0); [s.ret(s.bx + x, s.ty + 6.6, 2, 3.4, V, linha=0) for x in (-4, 2.4)]
    s.cabeca(); s.rosto('#8ca438', 'normal' if s.i != 3 else 'serio', 'sorriso', sobr='#7c6c58', blush=0); s.topo(h, .8); s.franja(h, 'pontas')
    s.cab([(-12, -8), (12, -8), (9, -13), (0, -15.4), (-9, -13)], '#2c3430'); s.cab([(-5, -10), (-4, -14), (3, -14), (5, -11), (12, -7.4), (17.4, -2.4), (9, -5), (2, -7.4), (-3, -7.6)], L if not e else '#ece4c8'); s.eli(s.hx + .6, s.hy - 10.8, 2.1, 2.1, '#5c3c2c'); s.eli(s.hx + .6, s.hy - 10.8, 1.1, 1.1, V, linha=0)
    X, Y = s.braco(c, 1, 3.4, luva='#5c3c2c', manga=1.2); a = s.P['br'] + 62; r = math.radians(a); d = (math.sin(r), math.cos(r)); s.lin([(X - d[0] * 3, Y - d[1] * 3), (X + d[0] * 8, Y + d[1] * 8)], 4.4, '#c4d0cc'); s.lin([(X, Y), (X + d[0] * 6, Y + d[1] * 6)], 2.2, V, linha=0); s.lin([(X + d[0] * 9, Y + d[1] * 9), (X + d[0] * 14, Y + d[1] * 14)], 1, ACO); s.lin([(X - d[0] * 6, Y - d[1] * 6), (X - d[0] * 3, Y - d[1] * 3)], 1.4, FERRO)
def carta(s, x, y, a, z=1., cor='#a82c3c', v='#ece4d4'):
    r = math.radians(a); p = lambda u, w: (x + u * math.cos(r) - w * math.sin(r), y + u * math.sin(r) + w * math.cos(r)); s.pol([p(-2.6 * z, -3.8 * z), p(2.6 * z, -3.8 * z), p(2.6 * z, 3.8 * z), p(-2.6 * z, 3.8 * z)], v, luz=.4); s.pol([p(0, -1.7 * z), p(1.3 * z, 0), p(0, 1.7 * z), p(-1.3 * z, 0)], cor, linha=0, chapado=1)
def valete(s, e):  # apostador: colete vinho, cartas em leque e moeda
    c = '#5c2438'; h = '#4c3428'; G = '#d0a048'
    s.brilho(s.bx, 28, 17 + 5 * e, G, .1 + .16 * e); o = -s.P['x'] - s.t
    if e:
        for k in range(8): a = k * math.pi / 4 + s.i * .16; carta(s, s.bx + math.cos(a) * 20, 24 + math.sin(a) * 17, math.degrees(a) + 90, .95, ['#a82c3c', '#24202c'][k % 2])
        s.capa('#24202c', 10, 18)
    s.braco('#e4dccc', 0, 3.4, luva='#24202c', manga=.8); s.pernas('#28242c', '#4c3428'); s.tronco('#e4dccc', 5, h=10); s.pol([(s.bx - 4.8, s.ty), (s.bx + 4.8, s.ty), (s.bx + 5, s.ty + 10), (s.bx + 1, s.ty + 11.4), (s.bx - 5, s.ty + 10)], c); s.pol([(s.bx - 1.8, s.ty), (s.bx + 2.2, s.ty), (s.bx + .2, s.ty + 4.6)], '#e4dccc', linha=0); s.pol([(s.bx - .6, s.ty + .6), (s.bx + 1.4, s.ty + .6), (s.bx + .4, s.ty + 6)], '#24202c', linha=0); s.lin([(s.bx + 1.4, s.ty + 7), (s.bx + 4.4, s.ty + 8)], 1, G, linha=0)
    s.cabeca(); s.rosto('#d8a040', 'normal' if s.i != 3 else 'bravo', 'gato', sobr=h, blush=0); s.topo(h, 1.6); s.franja(h, 'selv'); s.brilhocab('#8c6850')
    if e: s.cab([(-13, -6.4), (13, -8), (12, -10.4), (6.6, -10.6), (5.4, -16), (-5.6, -15.4), (-7, -9.8), (-12.6, -8.8)], '#24202c'); s.cab([(-6.8, -10), (6.6, -11), (6.8, -9.2), (-7, -8.2)], c, linha=0); carta(s, s.hx + 7, s.hy - 13, 18, .8)
    X, Y = s.braco('#e4dccc', 1, 3.4, luva='#24202c', manga=.8)
    if s.i == 3: carta(s, X + 6, Y - 1, 80, 1.1); s.brilho(X + 6, Y - 1, 6, G, .5)
    else: [carta(s, X + 1.6 + (k - 1) * 3.2, Y - 4.4 + abs(k - 1) * .9, (k - 1) * 24, .95, ['#24202c', '#a82c3c', '#24202c'][k]) for k in range(3)]
G5 = dict(brigida=brigida, corvino=corvino, isolda=isolda, mirra=mirra, valete=valete)
def exporta():  # corvo voando, cartas e espada emprestada, 24x24 cada
    L = []
    for a in (1.1, .2, -.9, .2): s = Des(24, 24); corvo(s, 11.5, 13, 1, a, 1.45); L.append(s.fim())
    for cor in ('#a82c3c', '#24202c', '#c8902c'): s = Des(24, 24); carta(s, 11.5, 11.5, 0, 2.1, cor); L.append(s.fim())
    s = Des(24, 24); s.lin([(12, 15), (12, 3)], [3.4, 1.4], '#a4f8c8'); s.lin([(8, 15.4), (16, 15.4)], 1.8, '#2c7c5c'); s.lin([(12, 16), (12, 20)], 1.8, '#4c342c'); L.append(s.fim())
    folha(L, 8, '../img/turma.png', 24, 24)
