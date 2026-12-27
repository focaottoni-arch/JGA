# EP 03, cena "Ao vivo": detetive e apresentadora em camadas (corpo, braços, cabeça que vira, olhos, sobrancelhas, boca). Grava img/jornal.png e temporada-1/ep-03-primeiro-o-trafico/dados-investigadores.js
import json, sys
from pixel import *
W, H, CX, CY = 190, 170, 95, 60; FX, FY, FW, FH = 63, 26, 64, 70  # janela do rosto
VI = [0, .5, 1]; O = '/tmp/claude-0/s/517855248896/scratchpad/'
OLHOS = ['frente', 'lado', 'meio', 'fecha', 'firme']; SOBR = ['calma', 'ergue', 'franze']; BOCA = ['fecha', 'pouco', 'abre', 'larga', 'redonda']
def novo(): s = Des(W, H); s.lim = 120; return s
def mao(s, x, y, tipo, pele, lado=1, z=1.):  # lado: 1 = mão que aparece à direita da tela
    so = '#' + ''.join('%02x' % v for v in rampa(pele)[3]); L = lambda P, e: s.lin([(x + a * lado * z, y + b * z) for a, b in P], e * z, pele)
    if tipo == 'descanso': s.eli(x, y, 8.4 * z, 5.6 * z, pele); [s.lin([(x - lado * (5.4 - k * 3.4) * z, y - 1.4 * z), (x - lado * (6.4 - k * 3.4) * z, y + 3.8 * z)], .9, so, linha=0) for k in range(4)]
    elif tipo == 'aberta': [L([(a * .5, -2), (a, -12 + abs(a) * .35)], 3.5) for a in (-4.6, -1.4, 1.8, 4.8)]; L([(-4, 2), (-9.6, -3)], 3.6); s.eli(x, y, 6.4 * z, 6.4 * z, pele); s.lin([(x - 3 * z, y + 1.4 * z), (x + 3 * z, y + 2.6 * z)], .9, so, linha=0)
    elif tipo == 'palma': L([(-3, 1), (-10, -3)], 3.4); [L([(2, b), (13 - abs(b), b * 1.3 - 2.4)], 3.2) for b in (-3.6, -.8, 2, 4.4)]; s.eli(x, y, 6.6 * z, 5.6 * z, pele)
    elif tipo == 'dedo': L([(-1.6, -2), (-2.6, -14)], 3.8); s.eli(x, y, 6.4 * z, 6.2 * z, pele); [s.lin([(x + (.6 + k * 2.4) * z, y - 4.6 * z), (x + (.4 + k * 2.4) * z, y + .6 * z)], .9, so, linha=0) for k in (0, 1, 2)]; L([(-4.6, 1), (.6, 2.6)], 3)
    elif tipo == 'pinca': s.eli(x, y, 6.6 * z, 5.8 * z, pele); L([(-3, -2), (-7.4, -5)], 3.4); L([(-3, 1), (-7.6, -1.6)], 3.2); [s.lin([(x + (k * 2.4 - 1) * z, y - 3 * z), (x + (k * 2.4 - .6) * z, y + 2.8 * z)], .9, so, linha=0) for k in (0, 1, 2)]
def braco(s, O_, C_, M, e, c, tipo, pele, lado, punho='#ece8e0', botao=None, z=1.):  # ombro, cotovelo, mão
    if not hasattr(s, 'cima'): s.cima = novo()
    s.cima.lin([O_, C_], [e, e * .9], c, base=-.08); s.lin([C_, M], [e * .9, e * .68], c); d = np.array(M, float) - C_; d /= max(1, np.hypot(*d)); P = np.array(M) + d * 1.5; n = np.array([-d[1], d[0]]) * e * .33
    s.lin([P - n, P + n], 4.4, punho)
    if botao: s.px(*(P + n * .5), botao)
    mao(s, *(np.array(M) + d * (8 if tipo != 'descanso' else 7)), tipo, pele, lado, z)
lerp = lambda a, b, k: tuple(np.array(a) + (np.array(b) - a) * k)
# ---------------- detetive ----------------
PD = '#e2b492'; CD = '#38445e'; CB = '#33292a'; SB = '#7c6248'
def det_corpo():
    s = novo(); x, y = CX, CY
    s.pol([(x - 17, y + 36), (x - 44, y + 44), (x - 62, y + 58), (x - 71, y + 88), (x - 76, H + 4), (x + 76, H + 4), (x + 71, y + 88), (x + 62, y + 58), (x + 44, y + 44), (x + 17, y + 36)], SB, suave=1)  # sobretudo nos ombros
    s.pol([(x - 38, y + 46), (x - 52, y + 62), (x - 56, y + 80), (x - 56, H + 4), (x + 56, H + 4), (x + 56, y + 80), (x + 52, y + 62), (x + 38, y + 46), (x + 14, y + 34), (x - 14, y + 34)], CD)
    s.pol([(x - 13, y + 31), (x + 13, y + 31), (x + 10, y + 64), (x, y + 78), (x - 10, y + 64)], '#ece8e2')  # camisa
    s.pol([(x - 19, y + 54), (x, y + 80), (x + 19, y + 54), (x + 26, H + 4), (x - 26, H + 4)], '#2e384e')  # colete
    s.pol([(x - 10, y + 22), (x + 10, y + 22), (x + 11, y + 36), (x, y + 43), (x - 11, y + 36)], PD, base=-.42)
    s.pol([(x - 4.6, y + 39), (x + 4.6, y + 39), (x + 3.4, y + 46), (x - 3.4, y + 46)], '#8c2638'); s.pol([(x - 3.4, y + 46), (x + 3.4, y + 46), (x + 6, y + 72), (x, y + 80), (x - 6, y + 72)], '#8c2638'); [s.lin([(x - 4.4, y + 53 + k * 8), (x + 4, y + 49 + k * 8)], 1.1, '#b8485c', linha=0) for k in range(4)]; s.lin([(x - 5, y + 61), (x + 5, y + 61)], 1.6, '#e8c060', linha=0); s.px(x + 5, y + 61, '#fff4c0')
    s.pol([(x - 13.6, y + 31), (x - 2, y + 40), (x - 10, y + 49)], '#fbf8f2'); s.pol([(x + 13.6, y + 31), (x + 2, y + 40), (x + 10, y + 49)], '#fbf8f2')
    for d in (-1, 1): s.pol([(x + d * 15, y + 34), (x + d * 33, y + 48), (x + d * 35, y + 62), (x + d * 28, y + 62), (x + d * 31, y + 67), (x + d * 9, y + 96), (x + d * 16, y + 60)], '#44526e', base=-.05 if d > 0 else .05)
    [s.px(x + 1, y + v, '#c8a860') for v in (88, 97, 106)]; [s.px(x, y + v, '#8c7440') for v in (88, 97, 106)]
    s.lin([(x + 1, y + 92), (x + 9, y + 98), (x + 17, y + 97), (x + 22, y + 91)], 1.2, '#e8c060', linha=0)  # corrente do relógio
    s.pol([(x + 26, y + 72), (x + 29, y + 66), (x + 32, y + 70), (x + 35, y + 66), (x + 38, y + 73)], '#f4f0ea'); s.lin([(x + 25, y + 74), (x + 39, y + 74.6)], 1, '#232c40', linha=0); s.eli(x - 27, y + 57, 1.6, 1.6, '#e8c060', linha=0)
    for d in (-1, 1): s.pol([(x + d * 14, y + 33), (x + d * 25, y + 37), (x + d * 46, y + 49), (x + d * 55, y + 66), (x + d * 57, H + 4), (x + d * 66, H + 4), (x + d * 67, y + 80), (x + d * 58, y + 52), (x + d * 40, y + 40)], '#8c7054', base=.06 if d < 0 else -.1)
    return s
def det_braco(g, k):
    s = novo(); x, y = CX, CY; O1, O2 = (x - 47, y + 66), (x + 47, y + 66); c = CD; R1, R2 = ((x - 45, y + 95), (x - 17, y + 97)), ((x + 45, y + 95), (x + 17, y + 97)); c2, m2, t2 = *R2, 'descanso'; c1, m1, t1 = *R1, 'descanso'
    if g == 'abre': c2 = lerp(R2[0], (x + 56, y + 92), k); m2 = lerp(R2[1], (x + 54, y + 74), k); t2 = 'descanso' if k < .4 else 'palma'; c1 = lerp(R1[0], (x - 52, y + 94), k)
    if g == 'gravata': c2 = lerp(R2[0], (x + 50, y + 88), k); m2 = lerp(R2[1], (x + 17, y + 52), k); t2 = 'descanso' if k < .5 else 'pinca'
    if g == 'dedo': c2 = lerp(R2[0], (x + 54, y + 92), k); m2 = lerp(R2[1], (x + 46, y + 60), k); t2 = 'descanso' if k < .4 else 'dedo'
    if g == 'radio':  # leva o rádio até a boca (EP 05)
        c2 = lerp(R2[0], (x + 50, y + 80), k); m2 = lerp(R2[1], (x + 30, y + 38), k); t2 = 'descanso' if k < .4 else 'pinca'
        if k > .3: a, b = m2[0] - 9, m2[1] - 17; s.lin([(a - 5, b - 8), (a - 7, b - 26)], 2.2, '#14161c'); s.pol([(a - 9, b - 10), (a + 5, b - 8), (a + 3, b + 17), (a - 11, b + 15)], '#24262e'); s.pol([(a - 7, b - 6), (a + 2, b - 4.6), (a + 1.4, b + 1), (a - 7.6, b)], '#5c7c74', linha=0); [s.lin([(a - 7.6, b + 4 + q * 3), (a + .6, b + 5 + q * 3)], 1, '#5c6070', linha=0) for q in range(3)]; s.px(a + 1, b - 7, '#e04848'); s.px(a, b - 7, '#e04848')
    if g == 'queixo': c2 = lerp(R2[0], (x + 45, y + 86), k); m2 = lerp(R2[1], (x + 11, y + 37), k); t2 = 'descanso' if k < .5 else 'pinca'  # mão no queixo, pensando (EP 04)
    braco(s, O1, c1, m1, 17, c, t1, PD, -1, botao='#e8c060', z=1.12); braco(s, O2, c2, m2, 17, c, t2, PD, 1, botao='#e8c060', z=1.12); return s
def cab(P, v, D, f=3.4):  # desloca a parte de baixo do rosto para o lado em que ele olha
    return [(CX + a + D * v * f * max(0, min(1, (b + 26) / 30)), CY + b) for a, b in P]
def det_cabeca(v, D=-1):
    s = novo(); x, y = CX, CY; dx = D * v
    for d in (-1, 1):
        if d == D and v == 1: continue
        ex = x + d * 21.4 + (dx * 5.4 if d != D else -dx * 2); s.pol([(ex - 3.4, y - 5), (ex + 3.4, y - 5.6), (ex + 4 * d, y + 2), (ex + 1.4 * d, y + 9), (ex - 2.4 * d, y + 9)], PD, suave=1); s.lin([(ex + d, y - 2), (ex + .6 * d, y + 4)], 1.2, '#a87458', linha=0)
    s.pol(cab([(-20, -12), (-15, -27), (0, -31), (15, -27), (20, -12), (20.6, 3), (18.6, 15), (12.6, 24), (6, 28), (-6, 28), (-12.6, 24), (-18.6, 15), (-20.6, 3)], v, D), PD, suave=1)
    f = dx * 6; s.pol([(x + f - 13, y + 10), (x + f + 13, y + 10), (x + f + 15, y + 19), (x + f * .7 + 9, y + 26), (x + f * .7 - 9, y + 26), (x + f - 15, y + 19)], '#d0a288', suave=1, linha=0, chapado=1)  # barba feita
    # têmporas grisalhas, costeletas e cabelo para trás com mecha prateada
    for d in (-1, 1):
        if d == D and v == 1: continue
        q = x + d * 19 + (dx * 5 if d != D else dx * 1); s.pol([(q - 3, y - 20), (q + 3, y - 20), (q + 2.6 * d + 1, y + 2), (q - .6, y + 7), (q - 2.4 * d, y - 4)], '#8c8890', linha=0)
    h = CB; s.pol([(x - 22 + dx * 2, y - 8), (x - 24, y - 20), (x - 20, y - 33), (x - 8, y - 41), (x + 8, y - 42), (x + 20, y - 34), (x + 24, y - 20), (x + 22 + dx * 2, y - 8), (x + 17 + f * .6, y - 15), (x + 11 + f * .8, y - 22), (x + f, y - 19.4), (x - 11 + f * .8, y - 22), (x - 17 + f * .6, y - 15)], h, suave=1)
    for k in range(-3, 4): s.lin([(x + k * 5 + f * .8, y - 21 - (3 - abs(k)) * .6), (x + k * 5.6 + f * .4, y - 31), (x + k * 4.4, y - 38 + abs(k))], .9, '#1c1618' if k % 2 else '#5c4a48', linha=0)
    s.pol([(x - 7 + f, y - 20.6), (x - 2.6 + f, y - 20), (x + 2 + f * .5, y - 31), (x + 3, y - 40), (x - 4, y - 40), (x - 5 + f * .5, y - 31)], '#c8c4cc', suave=1, linha=0)
    # nariz forte, rugas e queixo
    n = x + dx * 8.4; so = '#b07c60'; s.lin([(n + (2.6 if D < 0 else -2.6) * (1 if v else .6), y - 5), (n - D * 2.4, y + 4), (n - D * 4.4, y + 8)], 1.1, so, linha=0); s.pol([(n - 4.2, y + 8.4), (n - 2 + D * 1.4 * v, y + 4.6), (n + 2 + D * 1.4 * v, y + 4.6), (n + 4.2, y + 8.4), (n, y + 10.6)], '#eabe9e', suave=1, linha=0); s.px(n - 2, y + 9.6, '#8c5844'); s.px(n + 2, y + 9.6, '#8c5844')
    [s.lin([(x + f + d * 4.6, y + 4.6), (x + f + d * 9.4, y + 5.2)], .8, so, linha=0) for d in (-1, 1)]; s.lin([(x + f - 6, y - 14.4), (x + f + 6, y - 14.6)], .8, '#c89878', linha=0); s.lin([(x + f * .8 - 3, y + 24.6), (x + f * .8 + 3, y + 24.6)], .9, so, linha=0)
    return s
def olho(s, x, y, m, iris, dir_, fem=0, lado=1):  # x,y = centro
    k = '#1c1218'; w = '#f6f2ee'; x = int(round(x)); y = int(round(y)); a = 5 if fem else 4
    if m == 'fecha': [s.px(x + i, y + 1 + (0 if abs(i) > 2 else 1), k) for i in range(-a, a + 1)]; return
    al = {'frente': 4, 'lado': 4, 'meio': 2, 'firme': 3}[m] + (1 if fem and m not in ('meio',) else 0); y0 = y + 3 - al
    for i in range(-a, a + 1):
        for j in range(al):
            if abs(i) == a and j in (0, al - 1) and al > 2: continue
            s.px(x + i, y0 + j, w if j else '#d4ccd0')
    q = {'frente': 0, 'lado': dir_ * 2, 'meio': 0, 'firme': 0}[m]; r = 2 if fem else 1
    for i in range(-r, r + 2 if not fem else r + 1):
        for j in range(al): s.px(x + q + i, y0 + j, iris if j else '#2c2024')
    for j in range(max(1, al - 3), al - (1 if al > 3 else 0)): s.px(x + q, y0 + j, '#120c12')
    if al > 2: s.px(x + q - 1, y0 + 1, '#ffffff')
    for i in range(-a, a + 1): s.px(x + i, y0 - 1 + (1 if abs(i) == a else 0), k); s.px(x + i, y0 - (1 if abs(i) < a - 1 and fem else 0) - (0 if fem else 0) - (1 if fem and abs(i) < a - 1 else 0), k) if fem else None
    if fem: s.px(x + lado * (a + 1), y0 - 1, k); s.px(x + lado * (a + 1), y0, k); s.px(x + lado * (a + 2), y0 - 2, k)
    if m == 'firme': [s.px(x + i, y0 + al, '#b07c60') for i in range(-2, 3)]
def det_olhos(v, m, D=-1):
    s = novo(); f = D * v * 6; [olho(s, CX + f + d * (8.6 - (.8 if d == D else 0) * v), CY - 1, m, '#5c7484', D) for d in (-1, 1)]; return s
def det_sobr(v, m, D=-1):
    s = novo(); f = D * v * 6
    for d in (-1, 1):
        a = CX + f + d * 3.6; b = CX + f + d * (14.6 - (1.6 if d == D else 0) * v); y = CY - 7; i, e = {'calma': (0, -1.4), 'ergue': (-1.4, -4) if d != D else (0, -2), 'franze': (2.4, -2.4)}[m]; s.pol([(a, y + i - 1.4), (b - d * 3, y + e - 2), (b, y + e + 1.4), (b - d * 4, y + e + 1), (a, y + i + 2)], CB, linha=0)
    if m == 'franze': [s.lin([(CX + f + d * 1.6, CY - 9), (CX + f + d * 1.4, CY - 4.6)], .9, '#a87458', linha=0) for d in (-1, 1)]
    return s
def det_boca(v, m, D=-1):
    s = novo(); x = CX + D * v * 6.6; y = CY; a = {'fecha': 0, 'pouco': 1.6, 'abre': 3.6, 'larga': 3, 'redonda': 3.2}[m]; w = {'fecha': 5, 'pouco': 5.4, 'abre': 6, 'larga': 7.6, 'redonda': 4}[m]
    if a: s.eli(x, y + 18, w, a + 1.8, '#4c1a24', chapado=1, linha=0); s.lin([(x - w * .6, y + 17), (x + w * .6, y + 17)], 1.6, '#f0e8e0', linha=0) if m in ('larga', 'abre') else None; s.lin([(x - w * .5, y + 19.6 + a), (x + w * .5, y + 19.6 + a)], 1.5, '#b87464', linha=0)
    else: s.lin([(x - 4, y + 20.4), (x + 4, y + 20.4)], 1.4, '#b87464', linha=0)
    o = -.6 if a > 2 else 0
    for d in (-1, 1):  # bigode grosso com as pontas viradas para cima
        k = 1 - (.16 if d == D else 0) * v; P = [(0, 10), (5, 9.6), (11, 12), (15.4, 15.4), (18.6, 13), (20.6, 9.4), (21.4, 13), (19.4, 17.6), (15, 20), (9, 19.8), (3.4, 18), (0, 16.6)]; s.pol([(x + d * a_ * k, y + b + o - (.6 if a > 2 and a_ > 14 else 0)) for a_, b in P], '#40302e', suave=1, linha=1)
        [s.lin([(x + d * q0 * k, y + 11.4 + o), (x + d * (q0 + 4.6) * k, y + 17 + o)], .8, c, linha=0) for q0, c in ((2.4, '#6c5450'), (6, '#241a1c'), (9.4, '#7c6660'))]
    return s
# ---------------- apresentadora ----------------
PA = '#b9805e'; CA = '#1f5f62'; HA = '#241c28'
def apr_corpo():
    s = novo(); x, y = CX, CY
    s.pol([(x - 14, y + 35), (x - 30, y + 41), (x - 41, y + 50), (x - 46, y + 74), (x - 48, H + 4), (x + 48, H + 4), (x + 46, y + 74), (x + 41, y + 50), (x + 30, y + 41), (x + 14, y + 35)], CA, suave=1)
    s.pol([(x - 12, y + 33), (x + 12, y + 33), (x + 9, y + 66), (x, y + 86), (x - 9, y + 66)], '#efe6da'); s.pol([(x - 7.6, y + 18), (x + 7.6, y + 18), (x + 9, y + 35), (x, y + 48), (x - 9, y + 35)], PA, base=-.3); s.lin([(x - 7, y + 37), (x, y + 43), (x + 7, y + 37)], .9, '#e8c060', linha=0); s.eli(x, y + 45, 1.8, 1.8, '#e8c060', linha=0)
    for d in (-1, 1): s.pol([(x + d * 11, y + 33), (x + d * 23, y + 42), (x + d * 25, y + 56), (x + d * 18, y + 57), (x + d * 20, y + 62), (x + d * 3, y + 96), (x + d * 10, y + 58)], '#2c7678', base=.05 if d < 0 else -.08)
    s.eli(x + 1, y + 100, 1.8, 1.8, '#e8c060'); s.pol([(x + 22, y + 60), (x + 27, y + 60), (x + 27, y + 65), (x + 22, y + 65)], '#30343c'); s.lin([(x + 24.6, y + 65), (x + 24, y + 74), (x + 28, y + 90)], .9, '#101418', linha=0); return s
def apr_braco(g, k):
    s = novo(); x, y = CX, CY; O1, O2 = (x - 38, y + 60), (x + 38, y + 60); R1, R2 = ((x - 38, y + 93), (x - 15, y + 98)), ((x + 38, y + 93), (x + 15, y + 98)); c1, m1, t1 = *R1, 'descanso'; c2, m2, t2 = *R2, 'descanso'
    if g == 'abre': c1 = lerp(R1[0], (x - 46, y + 90), k); m1 = lerp(R1[1], (x - 42, y + 73), k); t1 = 'descanso' if k < .4 else 'aberta'
    if g == 'ambas': c1 = lerp(R1[0], (x - 45, y + 92), k); m1 = lerp(R1[1], (x - 34, y + 82), k); c2 = lerp(R2[0], (x + 45, y + 92), k); m2 = lerp(R2[1], (x + 34, y + 82), k); t1 = t2 = 'descanso' if k < .4 else 'palma'
    if g == 'papel': m1 = lerp(R1[1], (x - 20, y + 90), k); m2 = lerp(R2[1], (x + 20, y + 90), k)
    a = 4 + (6 * k if g == 'papel' else 0)
    if g in ('nada', 'papel'): s.pol([(x - 21, y + 100 - a), (x + 20, y + 98 - a), (x + 22, y + 110), (x - 23, y + 110)], '#f4f0e8'); [s.lin([(x - 15, y + 100 - a + q * 3), (x + 13, y + 99 - a + q * 3)], .8, '#a8a4a8', linha=0) for q in (1, 2)]
    braco(s, O1, c1, m1, 12.6, CA, t1, PA, -1, punho='#efe6da', z=.9); braco(s, O2, c2, m2, 12.6, CA, t2, PA, 1, punho='#efe6da', z=.9); return s
def apr_tras(v, D=1):  # cabelo que fica atrás do pescoço
    s = novo(); x, y = CX, CY; dx = D * v; s.pol([(x - 23, y - 12), (x - 25 - dx * 2, y + 8), (x - 24 - dx * 3, y + 27), (x - 12, y + 31), (x + 12, y + 31), (x + 24 - dx * 3, y + 27), (x + 25 - dx * 2, y + 8), (x + 23, y - 12), (x, y - 36)], HA, suave=1, base=-.12); return s
def apr_cabeca(v, D=1):
    s = novo(); x, y = CX, CY; dx = D * v; f = dx * 5.4; s.pol(cab([(-18, -12), (-13, -25), (0, -29), (13, -25), (18, -12), (18.4, 2), (16, 13), (9.4, 22), (3.6, 26), (-3.6, 26), (-9.4, 22), (-16, 13), (-18.4, 2)], v, D, 3), PA, suave=1)
    [s.pol([(x + f + d * 10 - 4, y + 7), (x + f + d * 10 + 4, y + 7), (x + f + d * 9 + 3, y + 11), (x + f + d * 9 - 3, y + 11)], '#c0745c', suave=1, linha=0, chapado=1) for d in (-1, 1)]; n = x + dx * 7.4; s.lin([(n - D * 1.4, y + 1), (n - D * 2.6, y + 7)], .9, '#94604a', linha=0); s.pol([(n - 2.6, y + 8.4), (n, y + 5.4), (n + 2.6, y + 8.4)], '#c89070', linha=0); s.px(n - 1.6, y + 9, '#6c3c30'); s.px(n + 1.6, y + 9, '#6c3c30')
    h = HA; s.pol([(x + 5 * D + f, y - 24), (x + D * 13 + f * .7, y - 17), (x + D * 18 + dx * 2, y - 6), (x + D * 18.6 + dx, y + 8), (x + D * 17 + dx, y + 24), (x + D * 25 - dx, y + 25), (x + D * 26 - dx, y + 4), (x + D * 24.6, y - 17), (x + D * 13, y - 35), (x - D * 4, y - 38), (x - D * 19, y - 30), (x - D * 25.6, y - 12), (x - D * 26.4, y + 6), (x - D * 26 - dx, y + 27), (x - D * 17 + dx * 2, y + 27), (x - D * 15.6 + dx * 4, y + 10), (x - D * 16.4 + dx * 4, y - 5), (x - D * 10 + f * .8, y - 12)], h, suave=1)
    for a, b, c_ in ((0, 0, '#5c4c68'), (-6, 3, '#4c3e58'), (7, -2, '#4c3e58')): s.lin([(x - D * (2 + a) + f * .5, y - 33 + abs(a) * .3), (x - D * (13 + a * .7) + f * .4, y - 25 + b), (x - D * (19.6 + a * .3) + dx * 2, y - 12 + b)], 1.2, c_, linha=0)
    s.lin([(x + D * 22, y - 12), (x + D * 23.4 - dx, y + 8), (x + D * 22 - dx, y + 19)], 1.1, '#4c3e58', linha=0); s.lin([(x - D * 22, y - 2), (x - D * 22.4, y + 18)], 1.1, '#4c3e58', linha=0); s.eli(x - D * 17 + dx * 4.6, y + 13, 1.8, 1.8, '#f0d070'); return s
def apr_olhos(v, m, D=1):
    s = novo(); f = D * v * 5.4; [olho(s, CX + f + d * (8.4 - (.8 if d == D else 0) * v), CY + 0, m, '#7c5030', D, 1, d) for d in (-1, 1)]; return s
def apr_sobr(v, m, D=1):
    s = novo(); f = D * v * 5.4
    for d in (-1, 1): a = CX + f + d * 4; b = CX + f + d * (13.6 - (1.4 if d == D else 0) * v); y = CY - 8.6; i, e = {'calma': (0, -.6), 'ergue': (-2, -2.6), 'franze': (1.4, -1.6)}[m]; s.lin([(a, y + i), ((a + b) / 2, y + (i + e) / 2 - 1.4), (b, y + e + .8)], [1.9, 1], HA, linha=0)
    return s
def apr_boca(v, m, D=1):
    s = novo(); x = CX + D * v * 6; y = CY + 15.6; r = '#b03c48'
    if m == 'fecha': s.lin([(x - 5, y - .4), (x - 1.4, y - .8), (x + 1.4, y - .8), (x + 5, y - .4)], 1.5, r, linha=0); s.lin([(x - 5, y + .4), (x, y + 1), (x + 5, y + .4)], .9, '#5c1c28', linha=0); s.lin([(x - 3, y + 2.2), (x + 3, y + 2.2)], 1.7, '#c85860', linha=0); return s
    w, a = {'pouco': (4.6, 1.6), 'abre': (5, 3.6), 'larga': (6.6, 2.8), 'redonda': (3.2, 3)}[m]; s.eli(x, y + a * .5, w + .7, a + .9, r, linha=0, chapado=1); s.eli(x, y + a * .5, w, a, '#4c1420', linha=0, chapado=1); s.lin([(x - w * .6, y - a * .3), (x + w * .6, y - a * .3)], 1.3, '#f8f4f0', linha=0) if m != 'redonda' else None; return s
QD = [('nada', 1)] + [('abre', q / 4) for q in range(1, 5)] + [('gravata', q / 4) for q in range(1, 5)] + [('dedo', q / 4) for q in range(1, 5)]; QA = [('nada', 1)] + [('abre', q / 4) for q in range(1, 5)] + [('ambas', q / 4) for q in range(1, 5)] + [('papel', q / 4) for q in range(1, 5)]
def exporta():
    K = '#120e18'; G = []; r = lambda s: s.fim(cor=K); R = lambda s: s.fim(contorno=0)[FY:FY + FH, FX:FX + FW]
    def rb(s, corte):  # braço: a parte de cima some dentro do paletó, sem linha de ombro solta
        a = s.cima.fim(cor=K); a[:CY + corte] = 0; b = s.fim(cor=K); m = b[..., 3] > 0; a[m] = b[m]; return a
    G += [r(det_corpo())] + [r(det_cabeca(v)) for v in VI] + [rb(det_braco(*q), 80) for q in QD]; G += [r(apr_corpo())] + [r(apr_cabeca(v)) for v in VI] + [rb(apr_braco(*q), 77) for q in QA] + [r(apr_tras(v)) for v in VI]
    F = []; [F.extend([R(o(v, m)) for v in VI for m in OLHOS] + [R(b(v, m)) for v in VI for m in SOBR] + [R(c(v, m)) for v in VI for m in BOCA]) for o, b, c in ((det_olhos, det_sobr, det_boca), (apr_olhos, apr_sobr, apr_boca))]
    folha(G, 8, '../img/jornal.png', W, H); folha(F, 13, '../img/jornal2.png', FW, FH)
if __name__ == '__main__':
    exporta(); A = Image.open('../img/jornal.png').convert('RGBA'); B = Image.open('../img/jornal2.png').convert('RGBA'); g = lambda i: A.crop((i % 8 * W, i // 8 * H, i % 8 * W + W, i // 8 * H + H)); f = lambda i: B.crop((i % 13 * FW, i // 13 * FH, i % 13 * FW + FW, i // 13 * FH + FH))
    def monta(q, v, ol, so, bo, br):
        b = q * 17; I = Image.new('RGBA', (W, H)); fb = q * 39
        if q: I.alpha_composite(g(b + 17 + v))
        I.alpha_composite(g(b)); I.alpha_composite(g(b + 1 + v)); [I.alpha_composite(f(i), (FX, FY)) for i in (fb + v * 5 + ol, fb + 15 + v * 3 + so, fb + 24 + v * 5 + bo)]; I.alpha_composite(g(b + 4 + br)); return I
    R = Image.new('RGBA', (1520, 1360), (52, 60, 78, 255)); T = [(0, 0, 0, 0, 0, 0), (0, 2, 1, 1, 2, 4), (0, 1, 0, 0, 1, 8), (0, 0, 4, 2, 3, 12), (1, 0, 0, 0, 0, 0), (1, 2, 1, 1, 2, 4), (1, 1, 0, 2, 3, 8), (1, 0, 3, 0, 4, 12)]
    [R.alpha_composite(monta(*t).resize((W * 2, H * 2), 0), (i % 4 * 380, i // 4 * 340)) for i, t in enumerate(T)]; [R.alpha_composite(monta(*T[i]).crop((45, 10, 145, 110)).resize((600, 600), 0), (k * 700 + 60, 700)) for k, i in enumerate((1, 5))]; R.save(O + 'jor.png')
