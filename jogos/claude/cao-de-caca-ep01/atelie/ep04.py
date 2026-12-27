# EP 04 — Marcas do Passado: Aurora em miniatura, policiais e perita (camadas como as do jornal), objetos da perícia, sala das gravações e cartuchos.
import json, random
import jornal as J
from jornal import *
from jornal_cenas import *
from bonecos import boneco, W as BW, H as BH
from jornal import W as NW, H as NH
OW, OH = 128, 104; PM = '#c08a64'; UN = '#26345a'; UC = '#31426e'; HM = '#1c181c'; PF = '#efc9ae'; JL = '#dfe5ec'; HF = '#7c4030'
P5 = ['id', 'w0', 'w1', 'w2', 'w3', 'jo', 'av', 'fa', 'ou', 'gl', 'r0', 'r1', 'r2', 'r3', 'hu']
B5 = dict(det=dict(c='#38445e', pele='#e2b492', h='#33292a', cam='#ece8e2', grav='#8c2638', lap='#5c6c8c', fr='curto', vol=1.2, bigode='#40302e', mecha='#d8d4dc', capa='#8c7054', sap='#1c1a20', z=1.12, alt=2, olho='#5c7484'), pol=dict(c=UN, pn='#1e2740', pele=PM, h=HM, chapeu='#1e2a4c', lap='#4c5c8c', fr='curto', vol=.3, z=1.08, olho='#4c3424'), pol2=dict(c=UN, pn='#1e2740', pele='#8c5c40', h='#1c181c', chapeu='#1e2a4c', lap='#4c5c8c', fr='curto', vol=.4, longo=5, z=1.02, olho='#3c2c24'), per=dict(c='#dfe5ec', pn='#5c6478', pele=PF, h=HF, luva='#5c88c0', fr='lado', vol=1.6, lap='#a8b4c4', z=1.02, olho='#4c7c6c'))
# ---- policial ----
def farda():
    s = novo(); x, y = CX, CY; s.pol([(x - 15, y + 35), (x - 38, y + 42), (x - 51, y + 53), (x - 56, y + 80), (x - 57, H + 4), (x + 57, H + 4), (x + 56, y + 80), (x + 51, y + 53), (x + 38, y + 42), (x + 15, y + 35)], UN, suave=1)
    s.pol([(x - 9.4, y + 20), (x + 9.4, y + 20), (x + 10, y + 36), (x, y + 42), (x - 10, y + 36)], PM, base=-.4); s.pol([(x - 5, y + 40), (x + 5, y + 40), (x + 4, y + 48), (x - 4, y + 48)], '#14182a'); s.pol([(x - 4, y + 47), (x + 4, y + 47), (x + 6, y + 96), (x, y + 104), (x - 6, y + 96)], '#14182a')
    for d in (-1, 1): s.pol([(x + d * 11, y + 32), (x + d * 19, y + 39), (x + d * 9, y + 53), (x, y + 41)], UC, base=.08 if d < 0 else -.06); s.pol([(x + d * 20, y + 64), (x + d * 40, y + 64), (x + d * 40, y + 82), (x + d * 30, y + 85), (x + d * 20, y + 82)], UC, base=-.04); s.lin([(x + d * 20, y + 69), (x + d * 40, y + 69)], 1, '#1a2444', linha=0); s.pol([(x + d * 26, y + 40), (x + d * 46, y + 48), (x + d * 44, y + 53), (x + d * 25, y + 45)], '#1c2848'); s.px(x + d * 41, y + 48, '#e8c060')
    s.pol([(x + 30, y + 50), (x + 36, y + 53), (x + 35, y + 60), (x + 30, y + 63), (x + 25, y + 60), (x + 24, y + 53)], '#e8c060'); s.eli(x + 30, y + 56, 2, 2, '#fff0b8', linha=0); s.pol([(x - 38, y + 46), (x - 28, y + 43), (x - 26, y + 58), (x - 36, y + 61)], '#1c1e26'); s.lin([(x - 35, y + 49), (x - 29, y + 47.4)], 1.2, '#5c6474', linha=0); s.lin([(x - 35, y + 53), (x - 29, y + 51.4)], 1.2, '#5c6474', linha=0); s.lin([(x - 31, y + 61), (x - 36, y + 74), (x - 46, y + 84)], 1.6, '#14161c', linha=0); return s
def cabeca_pol(v, D=1):
    s = novo(); x, y = CX, CY; dx = D * v; f = dx * 6
    for d in (-1, 1):
        if d == D and v == 1: continue
        ex = x + d * 19.8 + (dx * 5 if d != D else -dx * 2); s.pol([(ex - 3, y - 4), (ex + 3, y - 4.6), (ex + 3.6 * d, y + 2), (ex + 1.4 * d, y + 8), (ex - 2.4 * d, y + 8)], PM, suave=1); s.lin([(ex + d, y - 1), (ex + .6 * d, y + 4)], 1.1, '#8c5c40', linha=0)
    s.pol(cab([(-18.6, -12), (-14, -25), (0, -29), (14, -25), (18.6, -12), (19, 2), (17, 14), (11, 23), (5, 26.6), (-5, 26.6), (-11, 23), (-17, 14), (-19, 2)], v, D), PM, suave=1); s.pol([(x + f - 11, y + 12), (x + f + 11, y + 12), (x + f + 12, y + 19), (x + f * .7 + 7, y + 25), (x + f * .7 - 7, y + 25), (x + f - 12, y + 19)], '#b07c5a', suave=1, linha=0, chapado=1)
    for d in (-1, 1):
        if d == D and v == 1: continue
        q = x + d * 17.6 + (dx * 5 if d != D else dx); s.pol([(q - 2.6, y - 16), (q + 2.6, y - 16), (q + 2 * d, y + 1), (q - 1.6 * d, y - 2)], HM, linha=0)
    n = x + dx * 8; so = '#8c5c40'; s.lin([(n - D * 1.6, y - 1), (n - D * 3, y + 6)], 1, so, linha=0); s.pol([(n - 3.4, y + 8.6), (n, y + 5), (n + 3.4, y + 8.6), (n, y + 10)], '#cc9872', linha=0, suave=1); s.px(n - 2, y + 9.4, '#6c4030'); s.px(n + 2, y + 9.4, '#6c4030')
    s.pol([(x - 21, y - 13), (x - 23, y - 20), (x - 27, y - 30), (x - 15, y - 41), (x + dx * 2, y - 44), (x + 15, y - 41), (x + 27, y - 30), (x + 23, y - 20), (x + 21, y - 13), (x + f, y - 11.4)], '#1e2a4c', suave=1); s.pol([(x - 21.4, y - 13), (x - 22, y - 20.6), (x + f * .4, y - 19), (x + 22, y - 20.6), (x + 21.4, y - 13), (x + f, y - 11.4)], '#121a32', linha=0); s.pol([(x - 17 + f, y - 13.6), (x + f, y - 14.6), (x + 17 + f, y - 13.6), (x + 15 + f * 1.2, y - 8.6), (x + f * 1.3, y - 6.8), (x - 15 + f * 1.2, y - 8.6)], '#0e1220'); s.lin([(x - 12 + f, y - 11.4), (x + 10 + f, y - 11.6)], 1.2, '#4c5c80', linha=0)
    c = x + f * .8; s.pol([(c, y - 35), (c + 5, y - 32), (c + 4.4, y - 26), (c, y - 23), (c - 4.4, y - 26), (c - 5, y - 32)], '#e8c060'); s.eli(c, y - 29, 1.7, 1.7, '#fff0b8', linha=0); return s
def olhos_pol(v, m, D=1): s = novo(); f = D * v * 6; [olho(s, CX + f + d * (8 - (.8 if d == D else 0) * v), CY - 0, m, '#4c3424', D) for d in (-1, 1)]; return s
def sobr_pol(v, m, D=1):
    s = novo(); f = D * v * 6
    for d in (-1, 1): a = CX + f + d * 3.6; b = CX + f + d * (13 - (1.4 if d == D else 0) * v); y = CY - 6; i, e = {'calma': (0, -.6), 'ergue': (-1.2, -1.8), 'franze': (1.4, -1)}[m]; s.lin([(a, y + i), (b, y + e)], [2.6, 1.6], HM, linha=0)
    return s
def boca_pol(v, m, D=1):
    s = novo(); x = CX + D * v * 6.4; y = CY + 16; r = '#9c5c4c'
    if m == 'fecha': s.lin([(x - 5.4, y), (x + 5.4, y)], 1.2, '#6c3830', linha=0); s.lin([(x - 3, y + 2.6), (x + 3, y + 2.6)], 1.3, r, linha=0); return s
    w, a = {'pouco': (4.8, 1.4), 'abre': (5, 3.4), 'larga': (6.6, 2.6), 'redonda': (3.4, 2.8)}[m]; s.eli(x, y + a * .5, w, a + .4, '#4c1820', linha=0, chapado=1); s.lin([(x - w * .6, y - a * .2), (x + w * .6, y - a * .2)], 1.4, '#f4ece6', linha=0) if m != 'redonda' else None; s.lin([(x - w * .6, y + a * 1.5 + .8), (x + w * .6, y + a * 1.5 + .8)], 1.3, r, linha=0); return s
def braco_pol(g, k):
    s = novo(); x, y = CX, CY; O1, O2 = (x - 47, y + 66), (x + 47, y + 66); R1, R2 = ((x - 47, y + 98), (x - 13, y + 100)), ((x + 47, y + 98), (x + 15, y + 98)); c1, m1, t1 = *R1, 'descanso'; c2, m2, t2 = *R2, 'descanso'
    if g == 'abre': c2 = lerp(R2[0], (x + 55, y + 94), k); m2 = lerp(R2[1], (x + 50, y + 74), k); t2 = 'descanso' if k < .4 else 'palma'
    if g == 'aponta': c2 = lerp(R2[0], (x + 57, y + 90), k); m2 = lerp(R2[1], (x + 60, y + 66), k); t2 = 'descanso' if k < .4 else 'dedo'
    s.pol([(x - 26, y + 84), (x + 16, y + 80), (x + 20, y + 112), (x - 24, y + 114)], '#6c5038'); s.pol([(x - 23, y + 87), (x + 13, y + 83), (x + 17, y + 112), (x - 21, y + 114)], '#f0ece0'); [s.lin([(x - 18, y + 93 + q * 5), (x + 9, y + 90 + q * 5)], .9, '#8c90a0', linha=0) for q in range(3)]; s.pol([(x - 10, y + 82), (x, y + 81), (x, y + 87), (x - 9, y + 88)], '#a8acb8')
    braco(s, O1, c1, m1, 15.6, UN, t1, PM, -1, punho=UC, z=1.04); braco(s, O2, c2, m2, 15.6, UN, t2, PM, 1, punho=UC, z=1.04); return s
# ---- perita ----
def jaleco():
    s = novo(); x, y = CX, CY; s.pol([(x - 14, y + 35), (x - 31, y + 41), (x - 43, y + 51), (x - 48, y + 76), (x - 50, H + 4), (x + 50, H + 4), (x + 48, y + 76), (x + 43, y + 51), (x + 31, y + 41), (x + 14, y + 35)], JL, suave=1); s.pol([(x - 11, y + 34), (x + 11, y + 34), (x + 9, H + 4), (x - 9, H + 4)], '#3c5468'); s.pol([(x - 7.4, y + 18), (x + 7.4, y + 18), (x + 8.6, y + 35), (x, y + 44), (x - 8.6, y + 35)], PF, base=-.3)
    for d in (-1, 1): s.pol([(x + d * 11, y + 33), (x + d * 23, y + 42), (x + d * 24, y + 55), (x + d * 17, y + 57), (x + d * 19, y + 62), (x + d * 7, y + 94), (x + d * 8, y + 56)], '#eef2f6', base=.05 if d < 0 else -.1)
    s.pol([(x + 24, y + 62), (x + 39, y + 62), (x + 39, y + 80), (x + 24, y + 80)], '#d0d8e2'); s.lin([(x + 28, y + 57), (x + 28, y + 66)], 2, '#3c64b0', linha=0); s.lin([(x + 32, y + 58), (x + 32, y + 66)], 2, '#b03c48', linha=0); s.pol([(x - 36, y + 60), (x - 24, y + 60), (x - 24, y + 75), (x - 36, y + 75)], '#f4f0e8'); s.pol([(x - 34, y + 62), (x - 30, y + 62), (x - 30, y + 68), (x - 34, y + 68)], '#8c98b0', linha=0); s.lin([(x - 34, y + 71), (x - 26, y + 71)], 1, '#5c6478', linha=0); return s
def cabeca_per(v, D=1):
    s = novo(); x, y = CX, CY; dx = D * v; f = dx * 5.4; J.PA = PF; s.pol(cab([(-18, -12), (-13, -25), (0, -29), (13, -25), (18, -12), (18.2, 2), (15.6, 13), (9, 22), (3.4, 25.6), (-3.4, 25.6), (-9, 22), (-15.6, 13), (-18.2, 2)], v, D, 3), PF, suave=1); [s.pol([(x + f + d * 10 - 4, y + 7), (x + f + d * 10 + 4, y + 7), (x + f + d * 9 + 3, y + 11), (x + f + d * 9 - 3, y + 11)], '#eeb09c', suave=1, linha=0, chapado=1) for d in (-1, 1)]
    n = x + dx * 7.4; s.lin([(n - D * 1.4, y + 3), (n - D * 2.4, y + 7)], .9, '#c08c74', linha=0); s.pol([(n - 2.4, y + 8.6), (n, y + 5.8), (n + 2.4, y + 8.6)], '#f8dcc6', linha=0); s.px(n - 1.6, y + 9, '#a86c58'); s.px(n + 1.6, y + 9, '#a86c58')
    s.pol([(x - D * 6 + f, y - 23), (x + D * 8 + f, y - 18), (x + D * 16 + dx * 3, y - 8), (x + D * 18 + dx, y + 6), (x + D * 21 - dx, y + 4), (x + D * 23.4, y - 14), (x + D * 14, y - 33), (x - D * 3, y - 37), (x - D * 17, y - 31), (x - D * 23.4, y - 14), (x - D * 22 + dx, y + 6), (x - D * 17 + dx * 3, y + 9), (x - D * 16 + dx * 4, y - 6), (x - D * 12 + f * .8, y - 16)], HF, suave=1)
    for a, b in ((0, 0), (-7, 3), (7, -1)): s.lin([(x - D * (3 + a) + f * .5, y - 33 + abs(a) * .4), (x - D * (13 + a * .7) + f * .4, y - 25 + b), (x - D * (18.6 + a * .3) + dx * 2, y - 13 + b)], 1.2, '#a8604a', linha=0)
    s.lin([(x + D * 18 + dx, y + 3), (x + D * 19 + dx * .4, y + 16)], 2.4, HF, linha=0); return s
def tras_per(v, D=1): s = novo(); x, y = CX, CY; dx = D * v; s.eli(x - dx * 13, y - 38, 12, 10, HF); s.lin([(x - dx * 13 - 6, y - 42), (x - dx * 13 + 5, y - 43)], 1.2, '#a8604a', linha=0); return s
def olhos_per(v, m, D=1):
    s = novo(); f = D * v * 5.4; [olho(s, CX + f + d * (8.4 - (.8 if d == D else 0) * v), CY, m, '#4c7c6c', D, 1, d) for d in (-1, 1)]; k = '#2c3040'  # óculos finos
    for d in (-1, 1): a = CX + f + d * (8.6 - (.8 if d == D else 0) * v); P = [(a - 7.6, CY - 5), (a + 7.6, CY - 5), (a + 7, CY + 5.6), (a - 7, CY + 5.6), (a - 7.6, CY - 5)]; s.lin(P, 1.1, k, linha=0); s.px(a - 4, CY + 4, '#c8dcf0'); s.px(a - 3, CY + 3, '#c8dcf0')
    s.lin([(CX + f - 1.6, CY - 3), (CX + f + 1.6, CY - 3)], 1.1, k, linha=0); return s
def sobr_per(v, m, D=1): J.HA = HF; s = J.apr_sobr(v, m, D); return s
def boca_per(v, m, D=1): return J.apr_boca(v, m, D)
def braco_per(g, k):
    LU = '#5c88c0'; s = novo(); x, y = CX, CY; O1, O2 = (x - 39, y + 61), (x + 39, y + 61); R1, R2 = ((x - 40, y + 94), (x - 14, y + 100)), ((x + 40, y + 94), (x + 14, y + 100)); c1, m1, t1 = *R1, 'descanso'; c2, m2, t2 = *R2, 'descanso'
    if g == 'abre': c2 = lerp(R2[0], (x + 47, y + 92), k); m2 = lerp(R2[1], (x + 42, y + 74), k); t2 = 'descanso' if k < .4 else 'palma'
    if g == 'aponta':  # ergue o saquinho com a prova
        c2 = lerp(R2[0], (x + 48, y + 88), k); m2 = lerp(R2[1], (x + 34, y + 62), k); t2 = 'descanso' if k < .4 else 'pinca'
        if k >= .4: a, b = m2[0] - 6, m2[1] - 6; s.pol([(a - 9, b - 2), (a + 9, b - 2), (a + 10, b + 24), (a - 10, b + 24)], '#a8bccc'); s.pol([(a - 9, b - 2), (a + 9, b - 2), (a + 9, b + 3), (a - 9, b + 3)], '#c04050', linha=0); s.lin([(a - 5, b + 16), (a + 4, b + 12)], 5, '#d8a838'); s.lin([(a - 7, b + 7), (a - 6, b + 20)], 1.2, '#e8f4fc', linha=0)
    braco(s, O1, c1, m1, 13, JL, t1, LU, -1, punho='#4c74a8', z=.92); braco(s, O2, c2, m2, 13, JL, t2, LU, 1, punho='#4c74a8', z=.92); return s
Q4 = [('nada', 1)] + [('abre', q / 4) for q in range(1, 5)] + [('aponta', q / 4) for q in range(1, 5)]
def camadas():
    K = '#120e18'; r = lambda s: s.fim(cor=K); R = lambda s: s.fim(contorno=0)[FY:FY + FH, FX:FX + FW]
    def rb(s, corte): a = s.cima.fim(cor=K); a[:CY + corte] = 0; b = s.fim(cor=K); m = b[..., 3] > 0; a[m] = b[m]; return a
    G = [r(farda())] + [r(cabeca_pol(v)) for v in VI] + [rb(braco_pol(*q), 80) for q in Q4] + [r(novo())] * 3 + [r(jaleco())] + [r(cabeca_per(v)) for v in VI] + [rb(braco_per(*q), 77) for q in Q4] + [r(tras_per(v)) for v in VI] + [rb(det_braco(a, q / 4), 80) for a in ('queixo', 'radio') for q in range(1, 5)]; F = []
    [F.extend([R(o(v, m)) for v in VI for m in OLHOS] + [R(b(v, m)) for v in VI for m in SOBR] + [R(c(v, m)) for v in VI for m in BOCA]) for o, b, c in ((olhos_pol, sobr_pol, boca_pol), (olhos_per, sobr_per, boca_per))]; folha(G, 8, '../img/policia.png', NW, NH); folha(F, 13, '../img/policia2.png', FW, FH); return G, F
# ---- de costas, para a sala das gravações ----
def costas(q):
    s = Des(200, 230); s.lim = 120; x = 100; y = 62
    if q == 'det':
        s.pol([(x - 20, y + 32), (x - 52, y + 44), (x - 72, y + 64), (x - 80, y + 110), (x - 84, 234), (x + 84, 234), (x + 80, y + 110), (x + 72, y + 64), (x + 52, y + 44), (x + 20, y + 32)], '#7c6248', suave=1); s.pol([(x - 21, y + 26), (x + 21, y + 26), (x + 27, y + 42), (x, y + 50), (x - 27, y + 42)], '#8c7054'); s.lin([(x, y + 52), (x + 1, 232)], 1.6, '#54412f', linha=0); [s.lin([(x + d * 50, y + 60), (x + d * 58, 232)], 1.4, '#5c4836', linha=0) for d in (-1, 1)]; s.pol([(x - 12, y + 14), (x + 12, y + 14), (x + 13, y + 30), (x - 13, y + 30)], '#c89a7a'); s.pol([(x - 14, y + 25), (x + 14, y + 25), (x + 15, y + 31), (x - 15, y + 31)], '#ece8e2', linha=0)
        for d in (-1, 1): s.pol([(x + d * 21, y - 6), (x + d * 26, y - 7), (x + d * 26, y + 3), (x + d * 21, y + 8)], '#d8a888', suave=1)
        s.pol([(x - 22, y + 4), (x - 24, y - 16), (x - 18, y - 34), (x, y - 42), (x + 18, y - 34), (x + 24, y - 16), (x + 22, y + 4), (x + 14, y + 19), (x - 14, y + 19)], '#33292a', suave=1); [s.pol([(x + d * 22.4, y - 12), (x + d * 17, y - 8), (x + d * 13, y + 17), (x + d * 19, y + 9)], '#8c8890', linha=0) for d in (-1, 1)]; [s.lin([(x + k * 4.4, y - 38 + abs(k)), (x + k * 5.6, y - 14), (x + k * 4, y + 14)], 1, '#5c4a48' if k % 2 else '#1e1719', linha=0) for k in range(-3, 4)]; s.pol([(x - 7, y - 41), (x - 1, y - 41.6), (x - 2, y - 20), (x - 6, y - 14), (x - 8, y - 24)], '#c8c4cc', linha=0, suave=1)
    if q == 'pol':
        s.pol([(x - 16, y + 32), (x - 42, y + 42), (x - 58, y + 58), (x - 64, y + 100), (x - 66, 234), (x + 66, 234), (x + 64, y + 100), (x + 58, y + 58), (x + 42, y + 42), (x + 16, y + 32)], UN, suave=1); s.lin([(x - 50, y + 70), (x + 50, y + 70)], 1.4, '#1a2444', linha=0); [s.lin([(x + d * 46, y + 66), (x + d * 48, 232)], 1.4, '#1a2444', linha=0) for d in (-1, 1)]; txt = [(x - 30, y + 84), (x + 30, y + 84), (x + 30, y + 98), (x - 30, y + 98)]; s.pol(txt, '#d8dce8', linha=0); s.pol([(x - 11, y + 14), (x + 11, y + 14), (x + 14, y + 34), (x - 14, y + 34)], '#a87450'); s.pol([(x - 17, y + 30), (x + 17, y + 30), (x + 20, y + 38), (x - 20, y + 38)], UC); [s.pol([(x + d * 19, y - 5), (x + d * 24, y - 6), (x + d * 24, y + 3), (x + d * 19, y + 7)], PM, suave=1) for d in (-1, 1)]
        s.pol([(x - 20, y - 16), (x + 20, y - 16), (x + 20, y + 4), (x + 12, y + 18), (x - 12, y + 18), (x - 20, y + 4)], HM, suave=1); s.pol([(x - 23, y - 10), (x - 24, y - 20), (x - 28, y - 29), (x - 14, y - 41), (x + 14, y - 41), (x + 28, y - 29), (x + 24, y - 20), (x + 23, y - 10)], '#1e2a4c', suave=1); s.pol([(x - 23.4, y - 10), (x - 23.4, y - 18), (x + 23.4, y - 18), (x + 23.4, y - 10)], '#121a32', linha=0)
    if q == 'tec':
        s.pol([(x - 14, y + 34), (x - 34, y + 42), (x - 48, y + 56), (x - 54, y + 100), (x - 54, 234), (x + 54, 234), (x + 54, y + 100), (x + 48, y + 56), (x + 34, y + 42), (x + 14, y + 34)], '#4c5460', suave=1); s.pol([(x - 9, y + 16), (x + 9, y + 16), (x + 11, y + 36), (x - 11, y + 36)], '#d8aa8c'); s.pol([(x - 21, y + 4), (x - 23, y - 14), (x - 15, y - 32), (x, y - 38), (x + 15, y - 32), (x + 23, y - 14), (x + 21, y + 4), (x + 12, y + 21), (x - 12, y + 21)], '#54382c', suave=1); [s.lin([(x + k * 5, y - 32 + abs(k)), (x + k * 6, y - 6), (x + k * 4.4, y + 16)], 1, '#7c5844' if k % 2 else '#38241c', linha=0) for k in range(-3, 4)]
        s.lin([(x - 23, y - 6), (x - 20, y - 32), (x, y - 43), (x + 20, y - 32), (x + 23, y - 6)], 4, '#1c1e26'); [s.eli(x + d * 23, y - 1, 5.4, 9.4, '#2c303c') for d in (-1, 1)]; s.pol([(x - 46, y + 82), (x + 46, y + 82), (x + 52, 234), (x - 52, 234)], '#181a22', suave=1); s.lin([(x - 42, y + 88), (x + 42, y + 88)], 1.6, '#3c404e', linha=0)
    return Image.fromarray(s.fim(cor='#08080e'))
def salarec():  # parede de monitores; a tela grande fica em (330, 40, 340, 191)
    w, h = 1000, 440; r = random.Random(9); im = Image.new('RGB', (w, h)); im.paste(grad(w, h, '#0e1220', '#171c2e'), (0, 0)); g = ImageDraw.Draw(im); [R_(g, x, 0, 2, 300, '#0a0d18') for x in range(0, w, 100)]; R_(g, 0, 262, w, 4, '#232a40')
    def mon(x, y, a, b): R_(g, x - 7, y - 7, a + 14, b + 14, '#05060a'); R_(g, x - 6, y - 6, a + 12, b + 12, '#262b3a'); R_(g, x - 6, y - 6, a + 12, 2, '#454d66'); R_(g, x, y, a, b, '#080a10')
    mon(330, 40, 340, 191)
    for x in (60, 196, 704, 840):
        for y in (46, 142):
            mon(x, y, 100, 70); R_(g, x, y, 100, 70, '#1a2436'); R_(g, x, y + 40, 100, 30, '#243048'); k = r.randrange(4)
            if k == 0: g.polygon([(x + 30, y + 70), (x + 48, y + 26), (x + 54, y + 26), (x + 76, y + 70)], fill=hexc('#34445e'))
            if k == 1: [R_(g, x + 10 + q * 22, y + 20, 14, 50, '#34445e') for q in range(4)]
            if k == 2: R_(g, x + 20, y + 14, 60, 44, '#30405a'); R_(g, x + 42, y + 30, 18, 28, '#141c2c')
            if k == 3: [g.line([(x, y + 20 + q * 12), (x + 100, y + 30 + q * 8)], fill=hexc('#3c4e6c'), width=2) for q in range(5)]
            [g.line([(x, y + q), (x + 99, y + q)], fill=hexc('#121a28')) for q in range(0, 70, 3)]; R_(g, x + 4, y + 4, 22, 4, '#8ca0c0'); g.ellipse([x + 90, y + 4, x + 94, y + 8], fill=hexc('#c04050'))
    R_(g, 0, 300, w, 140, '#10131e'); R_(g, 0, 296, w, 10, '#343b52'); R_(g, 0, 296, w, 2, '#5a6484')
    for x in (380, 560): R_(g, x, 280, 100, 18, '#1c2030'); [R_(g, x + 4 + q * 8, 283 + p * 5, 6, 3, '#3c4460') for q in range(12) for p in range(3)]
    for x in (120, 800): R_(g, x, 262, 76, 36, '#1a1e2c'); [g.ellipse([x + 8 + q * 16, 270, x + 18 + q * 16, 280], fill=hexc('#3a425c')) for q in range(4)]; [R_(g, x + 8 + q * 7, 286, 4, 5, r.choice(['#c04050', '#48a070', '#d0a040', '#2c3448'])) for q in range(9)]
    R_(g, 280, 276, 16, 20, '#c8c4bc'); g.arc([294, 280, 302, 290], 270, 90, fill=hexc('#c8c4bc'), width=2); return im
def fundos():  # fundos fora de foco dos planos próximos
    r = random.Random(3); a = Image.new('RGB', (640, 320)); a.paste(grad(640, 320, '#2c3440', '#4c545e'), (0, 0)); g = ImageDraw.Draw(a); [R_(g, x, 40, 16, 200, '#20262e') for x in range(20, 640, 120)]; R_(g, 0, 60, 640, 18, '#606c74'); R_(g, 0, 78, 640, 6, '#a08038'); R_(g, 0, 236, 640, 84, '#5a6066')
    for x in (60, 190, 410, 540): R_(g, x, 176, 74, 64, r.choice(['#7c8894', '#6c5c48', '#8898a8'])); R_(g, x, 176, 74, 12, '#a8b4c0')
    for x in (120, 330, 560): a = mancha(a, x, 90, 70, 60, '#fff4d6', 1); g = ImageDraw.Draw(a); g.ellipse([x - 20, 76, x + 20, 112], fill=(255, 250, 232))
    a = a.filter(ImageFilter.GaussianBlur(9)).resize((160, 80)); a.save('../img/fundoarm.png', optimize=True); b = salarec().crop((180, 0, 820, 320)); g = ImageDraw.Draw(b); R_(g, 150, 40, 340, 191, '#7c9cc8'); b.filter(ImageFilter.GaussianBlur(12)).resize((160, 80)).save('../img/fundorec.png', optimize=True); return a
def objetos4():
    L = {}; ax, ay = 64, 92
    def Q(n, d, s=None): z = Des(OW, OH); z.lim = 120; d(z); L[n] = (z.fim(cor='#10101a'), s)
    Q('holofote', lambda s: ([s.lin([(ax, ay - 30), (ax + d, ay)], 2.4, '#3c4048') for d in (-14, 0, 14)], s.lin([(ax, ay - 62), (ax, ay - 28)], 3, '#5c626c'), s.ret(ax - 20, ay - 76, 40, 18, '#2c3038'), [s.ret(ax - 17 + k * 18, ay - 73, 15, 12, '#fff6d8', linha=0) for k in range(2)]), [-8, -8, 8, 0])
    Q('mesaP', lambda s: (s.ret(ax - 46, ay - 24, 92, 6, '#8c949c'), s.ret(ax - 48, ay - 44, 96, 21, '#c8d0d8'), [s.lin([(ax + d, ay - 18), (ax + d, ay)], 3, '#5c646c') for d in (-42, 42)], [s.ret(ax - 40 + k * 17, ay - 40, 12, 10, '#a8bccc') for k in range(3)], [s.lin([(ax - 37 + k * 17, ay - 33), (ax - 32 + k * 17, ay - 36)], 2.2, '#d8a838', linha=0) for k in range(3)], s.ret(ax + 14, ay - 42, 26, 14, '#3c424c'), s.ret(ax + 17, ay - 40, 20, 9, '#6c90b8', linha=0)), [-48, -30, 48, 0])
    Q('maleta', lambda s: (s.ret(ax - 13, ay - 12, 26, 12, '#30343e'), s.pol([(ax - 13, ay - 12), (ax + 13, ay - 12), (ax + 12, ay - 24), (ax - 12, ay - 24)], '#444a56'), [s.ret(ax - 9 + k * 7, ay - 20, 5, 5, c, linha=0) for k, c in enumerate(('#c8d0d8', '#d8a838', '#5c88c0'))]), [-13, -12, 13, 0])
    Q('latao', lambda s: (s.ret(ax - 10, ay - 26, 20, 26, '#a8b0bc'), s.ret(ax - 6, ay - 34, 12, 9, '#c0c8d2'), s.eli(ax, ay - 35, 8, 3, '#dce2ea'), s.lin([(ax - 10, ay - 17), (ax + 10, ay - 17)], 1.4, '#6c7484', linha=0)), [-10, -12, 10, 0])
    Q('leite', lambda s: (s.ret(ax - 18, ay - 28, 36, 28, '#b8946c'), s.ret(ax - 18, ay - 40, 36, 13, '#ceac84'), s.ret(ax - 9, ay - 22, 18, 14, '#f0f2f4', linha=0), s.pol([(ax - 3, ay - 11), (ax - 3, ay - 17), (ax - 1.4, ay - 20), (ax + 1.4, ay - 20), (ax + 3, ay - 17), (ax + 3, ay - 11)], '#3c70b0', linha=0)), [-18, -22, 18, 0])
    folha([v[0] for v in L.values()], 8, '../img/objetos4.png', OW, OH); return {n: v[1] for n, v in L.items()}
def cartucho():  # deitado, de perto: base à esquerda, boca à direita. A marca é desenhada no jogo.
    w, h = 340, 130; A = np.zeros((h, w, 4), 'uint8'); g0 = np.array([[58, 34, 16], [122, 80, 30], [196, 142, 56], [236, 190, 94], [255, 236, 170], [226, 176, 80], [170, 116, 44], [104, 66, 26], [58, 36, 20]], float)
    def faixa(x0, x1, y0, y1, k=1.):
        for y in range(y0, y1): t = (y - y0) / max(1, y1 - y0 - 1) * 8; i = min(7, int(t)); c = g0[i] + (g0[i + 1] - g0[i]) * (t - i); c = np.clip(np.floor(c * k / 7) * 7, 0, 255); A[y, x0:x1, :3] = c; A[y, x0:x1, 3] = 255
    faixa(14, 28, 14, 116); faixa(28, 40, 24, 106, .62); faixa(40, 298, 16, 114)
    for x in range(298, 316): q = (x - 298) * .5; faixa(x, x + 1, int(16 + q), int(114 - q), 1.02)
    A[22:108, 316:322] = (30, 18, 14, 255); [A.__setitem__((slice(16, 114), slice(x, x + 1), slice(0, 3)), np.clip(A[16:114, x:x + 1, :3] * .86, 0, 255)) for x in (60, 61, 286)]
    r = random.Random(2)
    for _ in range(90): x = r.randrange(44, 290); y = r.randrange(22, 108); n = r.randrange(4, 22); A[y, x:min(296, x + n), :3] = np.clip(A[y, x:min(296, x + n), :3].astype(float) * r.choice([.9, 1.08]), 0, 255)
    im = Image.new('RGBA', (w, h)); m = Image.fromarray(A); o = Image.new('RGBA', (w, h), (14, 10, 12, 255)); sh = m.split()[3].filter(ImageFilter.MaxFilter(5)); im.paste(o, (0, 0), sh); im.alpha_composite(m); return im
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool() as po: B = po.starmap(boneco, [(sp, L, p) for sp in B5.values() for L in 'bcl' for p in P5], 8)
    folha(B, len(P5), '../img/bonecos5.png', BW, BH); G, F = camadas(); ob = objetos4(); sr = salarec(); sr.quantize(160, dither=0).save('../img/salarec.png', optimize=True); fu = fundos(); ct = cartucho(); ct.save('../img/cartucho.png', optimize=True); CO = [costas(q) for q in ('det', 'pol', 'tec')]; co = Image.new('RGBA', (600, 230)); [co.paste(c, (i * 200, 0)) for i, c in enumerate(CO)]; co.save('../img/costas.png', optimize=True)
    open('../temporada-1/ep-04-marcas-do-passado/dados.js', 'w').write('// Gerado por atelie/ep04.py: elenco e objetos do EP 04.\nconst BN5 = ' + json.dumps(dict(p=P5, e=list(B5))) + ', OB4 = ' + json.dumps(dict(n=list(ob), s=ob)) + '; Object.assign(OB.s, OB4.s);\n')
    R = Image.new('RGBA', (1600, 1560), (84, 90, 106, 255)); I = lambda a: Image.fromarray(a); fr = lambda a: (lambda z: (z.paste(I(a), (FX, FY)), z)[1])(Image.new('RGBA', (W, H)))
    for i, (b, v, a, o, s_, bo) in enumerate([(0, 0, 0, 0, 0, 0), (0, 2, 4, 1, 1, 2), (0, 1, 8, 1, 2, 3), (16, 0, 0, 0, 0, 0), (16, 2, 4, 1, 1, 2), (16, 1, 8, 4, 2, 4)]):
        z = Image.new('RGBA', (W, H)); fb = 39 if b else 0; [z.alpha_composite(q) for q in ([I(G[b + 13 + v])] if b else []) + [I(G[b]), I(G[b + 1 + v]), fr(F[fb + v * 5 + o]), fr(F[fb + 15 + v * 3 + s_]), fr(F[fb + 24 + v * 5 + bo]), I(G[b + 4 + a])]]; R.alpha_composite(z.resize((380, 340), 0), (i % 3 * 390, i // 3 * 345))
    b5 = Image.open('../img/bonecos5.png').convert('RGBA'); [R.alpha_composite(b5.crop((c * BW, l * BH, c * BW + BW, l * BH + BH)).resize((126, 120), 0), (1170 + n * 78, 0 + l * 86)) for n, c in enumerate((0, 1, 5, 6, 7)) for l in range(8)]
    R.alpha_composite(co.resize((900, 345), 0), (0, 700)); R.alpha_composite(ct.resize((680, 260), 0), (900, 720)); R.paste(sr.resize((750, 330)), (0, 1060)); R.paste(fu.resize((320, 160)), (770, 1060)); R.paste(Image.open('../img/fundorec.png').resize((320, 160)), (1110, 1060)); o4 = Image.open('../img/objetos4.png').convert('RGBA'); R.alpha_composite(o4, (770, 1240)); R.save(O + 'e4.png')
