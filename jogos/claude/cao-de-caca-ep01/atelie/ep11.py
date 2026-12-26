# EP 11 — cenários da abertura: a montanha, a cachoeira, o avião, a cabine e o Samurai de costas.
import json, sys, random, math
from montes11 import *
from pixel import *
from bustos11 import espada, HAO, HA2, QUI, GOL, OURO, CAB, PEL
from rig6 import esc, cla
IM = '../img/'; D_ = '/tmp/claude-0/s/517855248896/scratchpad/t16/'
salva = lambda a, n, q=0: (Image.fromarray(a) if isinstance(a, np.ndarray) else a).save(f'{IM}{n}.png', optimize=True)
CEU = [(0, '#3f5580'), (.3, '#7c90b4'), (.46, '#c0bfc8'), (.56, '#ecd6c4'), (1, '#dfd6d4')]
def montanhas(H):  # três profundidades que andam em velocidades diferentes, e o céu
    salva(Image.fromarray(ceu(128, 360, CEU)).convert('RGB'), 'ceu11'); O = {}
    for n, w, a, b, cm, di, hor, al, es, nd in (('monte11a', 1100, 330, 760, (300, 300, 176), .8, 168, 230, 640, 900), ('monte11b', 1300, 130, 330, (300, 300, 176), .8, 168, 230, 560, 1100)):
        C, A = cena(H, w, 360, cm, di, 1.7, hor, a, b, al, es, lin=.66, nd=nd, luz=(-.2, -.75, .62), neb=(196, 200, 216)); O[n] = pinta(C, A, 30, 14); salva(O[n], n)
    return O
def frente(H):  # a encosta mais perto, com pinheiros cobertos de neve
    w, h = 1500, 360; r = random.Random(8); C, A = cena(H, w, h, (560, 420, 150), 2.2, 1.6, 190, 34, 90, 190, 380, lin=.6, nd=2600, luz=(-.2, -.75, .62), som='#5c6c98'); o = pinta(C, A, 24, 12); s = Des(w, h); s.lim = 120
    topo = [int(np.argmax(A[:, min(w - 1, max(0, x))])) if A[:, min(w - 1, max(0, x))].any() else h for x in range(w)]; P = sorted([(r.randrange(10, w - 10), r.uniform(0, 1)) for _ in range(120)], key=lambda q: q[1])
    for x, k in P: y = min(h + 14, topo[x] + 6 + k * 130); pinheiro(s, x, y, 26 + k * 44, r, .7, r.choice(['#22333a', '#1c2b36', '#2a3c40']))
    F = Image.fromarray(o); F.alpha_composite(Image.fromarray(s.fim(cor='#101a26'))); salva(F, 'monte11c'); return F
def rocha(w, h, r, borda):  # paredão feito de torres de pedra; cada torre tem degraus com neve em cima
    R = np.random.default_rng(3); n = 1024; a, b, c = ruido(n, 64, R), ruido(n, 24, R), ruido(n, 160, R); Y, X = np.mgrid[0:h, 0:w]; V = lambda m, sx, sy: m[(Y * sy).astype(int) % n, (X * sx).astype(int) % n]
    L = np.zeros((h, w)); N = np.zeros((h, w)); Z = np.full((h, w), -9.); x = -40
    while x < w + 60:  # torres que se cobrem; a mais saliente fica na frente
        la = r.uniform(26, 58); m = x + la / 2; y = float(borda[int(min(w - 1, max(0, m)))]) - r.uniform(4, 16); z = r.random()
        while y < h:
            al = r.uniform(46, 130); l2 = la * r.uniform(.8, 1.25); m2 = m + r.uniform(-9, 9); z += r.uniform(.12, .3); u = (X - m2 + (V(b, 1, .5) - .5) * 16) / l2; topo = y + np.abs(u) ** 2 * 9 + (V(b, .1, 1.3) - .5) * 9; M = (np.abs(u) < 1) & (Y > topo) & (z > Z); f = (V(a, 1.6, .8) - .5) * .34 + (V(c, 2, .5) - .5) * .30
            fi = np.where((V(b, 2.4, .3) > .64) & (V(b, 2.4, .3) < .69), -.22, 0); luz = .56 - u * .42 - np.clip((np.abs(u) - .8) * 2, 0, 1) * .3 + f + fi - np.clip((Y - topo) / 420, 0, .25); q = Y - topo; ne = 5 + 8 * V(c, .02, 1.6) + 10 * np.clip(V(a, .02, 2.2) - .55, 0, 1) - np.abs(u) * 4; L = np.where(M, luz, L); N = np.where(M, np.where(q < ne, 1 + (q > ne - 2.4), np.where(q < ne + 4, -1, 0)), N); Z = np.where(M, z, Z); y += al
        x += la * r.uniform(.7, 1.1)
    return np.clip(L, 0, 1), N
def cachoeira(H):  # cenário alto: a câmera desce do pico até a pedra onde ele está
    w, h = 940, 900; r = random.Random(11); im = Image.fromarray(ceu(w, 420, CEU)); C, A = cena(H, w, 420, (300, 300, 170), .95, 1.15, 210, 170, 700, 240, 760, lin=.66, nd=1000, luz=(-.2, -.75, .62), neb=(196, 200, 216)); im.alpha_composite(Image.fromarray(pinta(C, A, 30, 14)))
    F = Image.new('RGBA', (w, h), hexc('#8fa0bc') + (255,)); F.paste(im, (0, 0)); X = np.arange(w); cx = 500
    borda = 250 + 26 * np.sin(X * .011 + 1) + 14 * np.sin(X * .037) + 7 * np.sin(X * .11 + 2) + np.abs(X - cx) ** 1.15 * -.09 + np.where(np.abs(X - cx) < 44, 22, 0) + 60 * np.exp(-((X - 60) / 120.) ** 2) - 30; pe = 690 + 8 * np.sin(X * .02)  # topo e pé do paredão
    Y = np.arange(h)[:, None]; M = (Y >= borda) & (Y < pe); L, NE = rocha(w, h, random.Random(21), borda); d = np.abs(X - cx)[None]; L = L * (.55 + .45 * np.clip((d - 20) / 120, 0, 1)); L = np.where(NE == -1, L * .5, L); esc_, mei, cla_ = (np.array(hexc(c), float) for c in ('#1e2636', '#4a5670', '#8c98b4')); k = L[..., None]; C = np.where(k < .5, esc_ + (mei - esc_) * k * 2, mei + (cla_ - mei) * (k * 2 - 1))
    C = np.where((NE == 1)[..., None], np.array(hexc('#eef2f8'), float), C); C = np.where((NE == 2)[..., None], np.array(hexc('#9cb0d4'), float), C); C = np.where(((np.abs(X - cx) < 47)[None] & (NE > 0))[..., None], np.array(hexc('#5c7494'), float), C)
    N = Y > pe - 1; t = ruido(1024, 12, np.random.default_rng(4)); tt = t[:h, :w]; ggx = np.roll(tt, -2, 1) - np.roll(tt, 2, 1); ggy = np.roll(tt, -2, 0) - np.roll(tt, 2, 0); k = np.clip(.66 - ggx * 16 - ggy * 9, 0, 1)[..., None]; S = np.array(hexc('#90a4cc')) * (1 - k) + np.array(hexc('#eff3f9')) * k; C = np.where(N[..., None], S, C)
    # lago e o rio que sai para baixo
    lx = (X - cx) / 250.; e = np.sqrt(np.clip(1 - lx ** 2, 0, 1)); y0 = 706 - 14 * e; y1 = 712 + 62 * e + 5 * np.sin(X * .05); A_ = (Y > y0) & (Y < y1) & (np.abs(lx) < 1); rx = cx + 60 + (Y - 740) * .42 + 14 * np.sin(Y * .03); A_ |= (Y > 748) & (np.abs(X - rx) < 42 + (Y - 748) * .16 + 4 * np.sin(Y * .11)); k = np.clip((Y - 700) / 180, 0, 1)[..., None]; AG = np.array(hexc('#3c5c7c')) * (1 - k) + np.array(hexc('#2c4664')) * k; C = np.where(A_[..., None], AG, C); q_ = np.pad(A_, 1); bd = ~A_ & (q_[2:, 1:-1] | q_[:-2, 1:-1] | q_[1:-1, 2:] | q_[1:-1, :-2]); up = np.zeros_like(A_); [up.__ior__(A_ & ~np.roll(A_, j, 0)) for j in (1, 2, 3, 4)]; C = np.where(up[..., None], np.array(hexc('#6c80a8'), float), C)
    T = pinta(C, M | N, 44, 11); G = np.asarray(F).copy(); m = M | N; G[m] = T[m]; F = Image.fromarray(G); s = Des(w, h); s.lim = 120
    for x, y, a in ((60, 246, 50), (126, 232, 60), (178, 226, 42), (244, 214, 54), (318, 214, 40), (650, 218, 52), (706, 212, 44), (770, 206, 62), (840, 196, 50), (904, 190, 66), (30, 262, 66), (380, 232, 30), (612, 230, 34)): yb = borda[x] + 8; pinheiro(s, x, yb, a, r, .8, r.choice(['#22333a', '#1c2b36']))
    P = [(r.choice([r.randrange(0, 210), r.randrange(770, w)]), r.uniform(700, 900)) for _ in range(30)] + [(250, 704), (226, 712), (758, 702), (786, 712)]
    for x, y in sorted(P, key=lambda q: q[1]): pinheiro(s, x, y, 58 + (y - 690) * .34, r, .75, r.choice(['#22333a', '#1c2b36', '#2a3c40']))
    for x, y, a in ((420, 716, 16), (586, 712, 20), (560, 726, 11), (452, 706, 12), (690, 738, 22), (316, 744, 15), (640, 776, 13), (660, 842, 18), (560, 838, 14)):  # pedras com neve
        s.pol([(x - a, y + a * .3), (x - a * .8, y - a * .4), (x - a * .1, y - a * .8), (x + a * .8, y - a * .4), (x + a, y + a * .3), (x, y + a * .5)], '#4a5670'); s.pol([(x - a * .84, y - a * .36), (x - a * .1, y - a * .84), (x + a * .8, y - a * .4), (x + a * .3, y - a * .3), (x - a * .2, y - a * .44)], '#eef2f8', linha=0)
    # a pedra plana dele
    X0, Y0 = 392, 792; s.pol([(X0 - 62, Y0 - 6), (X0 - 48, Y0 - 24), (X0 + 40, Y0 - 26), (X0 + 60, Y0 - 8), (X0 + 52, Y0 + 14), (X0 - 40, Y0 + 18)], '#4e5a74'); s.pol([(X0 - 58, Y0 - 9), (X0 - 47, Y0 - 25), (X0 + 40, Y0 - 27), (X0 + 57, Y0 - 11), (X0 + 20, Y0 - 5), (X0 - 24, Y0 - 3)], '#dfe6f2', linha=0); s.pol([(X0 - 30, Y0 - 21), (X0 + 26, Y0 - 22), (X0 + 34, Y0 - 13), (X0 - 34, Y0 - 11)], '#6c7a96', linha=0)
    F.alpha_composite(Image.fromarray(s.fim(cor='#141c2a'))); salva(F.convert('RGB').quantize(230, dither=0), 'cach11'); return F
def agua():  # água caindo: emenda em cima e embaixo, para rolar sem costura
    R = np.random.default_rng(2); n = 256; a = ruido(n, 64, R); b = ruido(n, 32, R); Y, X = np.mgrid[0:256, 0:128]; T = lambda m, sx, d: m[((Y * d).astype(int)) % n, (X * sx).astype(int) % n]; # períodos inteiros na vertical
    q = T(a, 2, 1) * .0 + a[(Y // 8) % n, (X * 2) % n] * .55 + b[(Y // 4) % n, (X * 3 + 40) % n] * .3 + a[Y % n, X % n] * .3; q = (q - q.min()) / (q.max() - q.min()); C = np.array(hexc('#6c94bc')) * (1 - q[..., None]) + np.array(hexc('#ffffff')) * q[..., None]; f = pinta(np.clip((C - 128) * 1.25 + 128, 0, 255), None, 8, 18); f[..., 3] = np.where(q > .3, 255, 170); salva(f, 'agua11'); return f
def janela(H):  # o que se vê do avião: cordilheira lá embaixo, com nuvens passando
    w, h = 1500, 240; C, A = cena(H, w, h, (700, 120, 330), 2.4, 2., 66, 120, 900, 210, 360, lin=.62, nd=1000, luz=(.2, -.8, .55), neb=(200, 202, 216), passo=.8); S = Image.fromarray(ceu(w, h, [(0, '#5a72a0'), (.2, '#b4bccc'), (.3, '#eedac8'), (1, '#e0d8d6')])); S.alpha_composite(Image.fromarray(pinta(C, A, 34, 14))); salva(S.convert('RGB').quantize(60, dither=0), 'janela11'); return S
def nuvem():
    R = np.random.default_rng(9); n = 512; q = ruido(n, 8, R) * .5 + ruido(n, 16, R) * .3 + ruido(n, 32, R) * .2 + ruido(n, 64, R) * .1; q = np.roll(q, 0)[:160]; Y = np.linspace(0, 1, 160)[:, None]; v = np.clip((q - .52) * 5 * np.sin(np.pi * Y) ** .7, 0, 1); g = np.clip(.9 - (np.roll(q, -3, 0) - np.roll(q, 3, 0)) * 3, 0, 1)[..., None]; C = np.array(hexc('#a8b4d0')) * (1 - g) + np.array(hexc('#fbf6f4')) * g; o = pinta(C, None, 8, 14); a = np.floor(np.clip(v + np.tile(B4, (40, 128)) * .22, 0, 1) * 5) / 5; o[..., 3] = (a * 235).astype(np.uint8); salva(o, 'nuvem11'); return o
def jato():  # jato pequeno, de lado, indo para a direita
    s = Des(190, 84); s.lim = 120; s.pol([(20, 40), (8, 10), (24, 9), (46, 37)], '#c8ccd6'); s.pol([(8, 10), (24, 9), (30, 17), (11, 18)], '#3a4456', linha=0); s.pol([(4, 14), (28, 12), (30, 16), (6, 18)], '#d8dce4')
    s.pol([(12, 42), (40, 34), (140, 32), (164, 36), (182, 45), (176, 51), (150, 56), (54, 57), (28, 51)], '#dfe2ea', suave=0); s.pol([(18, 45), (180, 45), (175, 51), (150, 56), (54, 57), (28, 51)], '#a4acbe', linha=0); s.lin([(22, 45.4), (178, 45.4)], 1.6, '#3a4456', linha=0)
    s.pol([(158, 36.6), (166, 38), (172, 42), (160, 42)], '#1c2430', linha=0); s.lin([(161, 38), (167, 40)], 1, '#9cb4d0', linha=0); [s.eli(74 + q * 13, 40, 2.7, 3.2, '#2a3444', linha=0) or s.px(73 + q * 13, 39, '#ffe0a8') for q in range(6)] if 0 else None
    for q in range(6): s.eli(74 + q * 13, 40, 2.7, 3.2, '#2a3444', linha=0); s.px(73 + q * 13, 39, '#ffe0a8'); s.px(74 + q * 13, 40, '#ffe0a8')
    s.eli(44, 36, 15, 6.4, '#b8bfce'); s.eli(58, 36, 3, 5.4, '#2a3040', linha=0); s.pol([(82, 50), (112, 50), (74, 78), (58, 79)], '#ccd2de'); s.lin([(84, 53), (62, 77)], 1.2, '#8c96aa', linha=0); s.px(59, 78, '#ff5060'); s.px(60, 78, '#ff5060'); salva(s.fim(cor='#141c2a'), 'jato11')
CW, CH = 400, 190; JAN = [(248, 22, 74, 96), (352, 22, 74, 96), (144, 22, 74, 96), (40, 22, 74, 96)]
def cabine():  # parede de dentro, com os vidros vazados; a poltrona é uma peça separada, atrás dele
    s = Des(CW, CH); s.lim = 120; o = np.zeros((CH, CW, 4), np.uint8); Y, X = np.mgrid[0:CH, 0:CW]; C = np.zeros((CH, CW, 3)); a, b = np.array(hexc('#6c7488'), float), np.array(hexc('#3a4052'), float); C[:] = (a + (b - a) * np.clip(Y / CH, 0, 1)[..., None]); C[Y > 138] = hexc('#2c3140'); C[(Y > 134) & (Y < 140)] = hexc('#8c7450'); C[Y < 9] = hexc('#4a5064'); C[(Y >= 9) & (Y < 11)] = hexc('#ffe4b4')
    for x in range(26, CW, 104): C[:, x:x + 1] = np.array(hexc('#4c5468'))
    def sup(x, y, w, h, n=3.4): return (np.abs((X - x - w / 2) / (w / 2)) ** n + np.abs((Y - y - h / 2) / (h / 2)) ** n) < 1
    V = np.zeros((CH, CW), bool)
    for x, y, w, h in JAN: C[sup(x - 9, y - 9, w + 18, h + 18)] = hexc('#8c94a8'); C[sup(x - 7, y - 6, w + 14, h + 14)] = hexc('#aeb6c8'); C[sup(x - 3, y - 3, w + 6, h + 6)] = hexc('#2a3040'); V |= sup(x, y, w, h)
    f = pinta(C, None, 40, 7); f[V, 3] = 0
    for x, y, w, h in JAN: q = sup(x, y, w, h) & (Y < y + 13); f[q] = hexc('#c4cad6') + (255,); f[sup(x, y, w, h) & (Y >= y + 13) & (Y < y + 15)] = hexc('#7c8498') + (255,)
    salva(f, 'cabine11'); p = Des(190, 170); p.lim = 120; p.pol([(6, 170), (0, 60), (8, 18), (30, 6), (74, 6), (92, 20), (98, 80), (100, 170)], '#5c4a40', suave=0); p.pol([(16, 170), (12, 62), (18, 28), (34, 16), (70, 16), (82, 28), (86, 80), (88, 170)], '#745e50', linha=0); [p.lin([(16 + q, 74 + q % 3), (84, 74 + q % 3)], 1.2, '#4c3c34', linha=0) for q in (0,)]; p.lin([(14, 116), (87, 116)], 1.2, '#4c3c34', linha=0); p.pol([(20, 22), (34, 12), (70, 12), (82, 22), (84, 52), (18, 52)], '#d8d2c6'); salva(p.fim(cor='#120e18'), 'poltrona11')
def costas():  # ele de costas, olhando a cachoeira. O rabo de cavalo é desenhado no jogo
    s = Des(200, 200); s.lim = 120; x, y = 100, 62
    s.pol([(x - 9, y + 14), (x + 9, y + 14), (x + 12, y + 36), (x - 12, y + 36)], PEL, base=-.2)
    s.pol([(x - 15, y + 27), (x - 30, y + 36), (x - 50, y + 44), (x - 66, y + 60), (x - 76, y + 92), (x - 84, 200), (x + 84, 200), (x + 76, y + 92), (x + 66, y + 60), (x + 50, y + 44), (x + 30, y + 36), (x + 15, y + 27)], HAO, suave=1); s.pol([(x - 15, y + 27), (x, y + 22), (x + 15, y + 27), (x + 20, y + 36), (x, y + 31), (x - 20, y + 36)], HA2); s.lin([(x, y + 36), (x + 1, 200)], 1.3, esc(HAO, .3), linha=0)
    for d in (-1, 1): [s.lin([(x + d * a, y + b) for a, b in q], 1.4, esc(HAO, .28), linha=0) for q in ([(22, 50), (18, 80), (22, 130)], [(40, 56), (38, 90), (46, 136)], [(58, 66), (56, 100), (64, 138)])]; s.lin([(x + d * 44, y + 46), (x + d * 60, y + 62)], 1.4, cla(HAO, .26), linha=0)
    s.pol([(x + 48, y + 46), (x + 40, y + 42), (x - 58, 200), (x - 40, 200)], '#1f1d24')  # tira
    espada(s, x + 74, y - 30, x + 40, y + 52); s.pol([(x + 44.6, y + 53), (x + 35, y + 49), (x - 24, 200), (x - 12, 200)], '#1c1a22'); s.lin([(x + 38, y + 56), (x - 19, 199)], 1.2, '#4c4854', linha=0); s.lin([(x + 24, y + 76), (x + 34, y + 82)], 3, OURO); 
    for d in (-1, 1): s.eli(x + d * 18.6, y + 1, 3.6, 6, PEL)
    s.pol([(x - 17, y + 10), (x - 19.6, y - 8), (x - 16, y - 24), (x - 6, y - 33), (x + 6, y - 33), (x + 16, y - 24), (x + 19.6, y - 8), (x + 17, y + 10), (x + 9, y + 19), (x - 9, y + 19)], CAB, suave=1); [s.lin([(x + a * 1.5, y + 14 - abs(a) * .4), (x + a * 1.3, y - 4), (x + a * .3, y - 19)], 1.2, cla(CAB, .28) if i % 2 else esc(CAB, .3), linha=0) for i, a in enumerate((-11, -8, -5, -2, 2, 5, 8, 11))]; s.eli(x, y - 22, 6.6, 5.4, CAB); s.pol([(x - 6.4, y - 23), (x + 6.4, y - 23), (x + 5.6, y - 17), (x - 5.6, y - 17)], '#a83a3c'); salva(s.fim(cor='#120e18'), 'costas11')
if __name__ == '__main__':
    q = set(sys.argv[1:]); H = relevo(); on = lambda n: not q or n in q
    if on('m'): O = montanhas(H); F = frente(H); Z = Image.new('RGBA', (1100, 360)); [Z.paste(Image.open(IM + 'ceu11.png').convert('RGBA'), (x, 0)) for x in range(0, 1100, 128)]; [Z.alpha_composite(Image.fromarray(O[n]).crop((0, 0, 1100, 360))) for n in O]; Z.alpha_composite(F.crop((0, 0, 1100, 360)), (0, 0)); Z.convert('RGB').save(D_ + 'pano.png')
    if on('c'): cachoeira(H).convert('RGB').save(D_ + 'cach.png')
    if on('a'): agua()
    if on('j'): janela(H).convert('RGB').save(D_ + 'jan.png'); nuvem(); jato(); cabine(); costas()
