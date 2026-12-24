from gente import *
L_FEM = [(0, .80), (30, .77), (58, .66), (80, .50), (96, .36), (115, .20), (150, .12), (180, .12)]
L_MAS = [(0, .82), (30, .80), (55, .70), (78, .52), (92, .40), (115, .26), (150, .18), (180, .18)]
R = lambda a, b: random.uniform(a, b)
def franja(s, C, L, **k): s.tubos('franja', [s.fio(az, v, w, daz=dz, alto=al, m=.10, sobe=2.6, g=2.6, **k) for az, v, w, dz, al in L], C)
def nuca(s, C, n, v1, w, a0=70, abre=.12, alto=.06, m=.2, var=.06, nome='nuca', livre=.36, v0=.93, daz=0, k0=1):
    s.tubos(nome, [s.fio(a0 + (360 - 2 * a0) * i / (n - 1), v1 + R(-var, var) + (var * 1.4 if i % 2 else 0), w * R(.9, 1.12), v0=v0 - .05 * (i % 2), daz=daz * (1 if i > n / 2 else -1) + R(-5, 5), alto=alto + .025 * (i % 2), abre=abre + R(-.04, .08), livre=livre, m=m, np=8) for i in range(n)], C)
def topo(s, C, n=14, v1=.55, w=.12, alto=.085): s.tubos('topo', [s.fio(i / n * 360 + 12, v1 + R(-.05, .05), w, v0=.985, alto=alto, livre=.2, daz=R(-9, 9), r0=.3) for i in range(n)], C)
# ---------- Lira ----------
def v_lira(s):
    C = mat('#1fc2bd', 'cabelo', .8, '#a4fff0'); J = mat('#ffc22e'); P = mat('#262038'); B = mat('#fff4ea'); K = mat('#ff4f8b'); X = mat('#342a52'); y = s.cint; pe = s.piv['pesc'][1]; q = s.piv['pelve'][1]
    s.tronco(P, q - .6, pe + .05, .07, .12, 'blusa'); s.perna(X, 1.0, q + .3, .05, 'legue', 3); s.calca(mat('#4a5fa8'), q - 1.75, y - .1, .20, base=.14, nome='short'); s.perna(mat('#c9d6ff'), q - 1.95, q - 1.6, .36, 'barra', 6)
    s.perna(K, 1.0, 4.9, .10, 'meiaD', 3, 'D'); s.perna(B, 4.55, 4.95, .13, 'meiaD2', 2, 'D'); s.perna(B, 1.0, 2.9, .10, 'meiaE', 3, 'E'); s.tenis(B, K, mat('#1fc2bd'))
    fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .62 - .1 * (s.V[:, 1] - y))); s.tronco(J, y - .55, pe - .1, lambda V: .24 + .14 * np.clip((s.piv['peito'][1] + 1 - V[:, 1]) / 2.5, 0, 1) + .16 * (np.abs(V[:, 0]) > 1.7), 1.78, 'jaqueta', 9, fr); s.tronco(P, y - .75, y - .3, .40, 0, 'cos', 4, fr)
    for S in 'ED': s.anel(P, S, .80, .24, .60); s.anel(B, S, .69, .05, .66); s.anel(mat('#ff4f8b'), S, .62, .05, .67)
    s.gola(J, pe - .12, .74, .40, .14, a0=42, a1=318, z=-.12); s.disco(K, s.frente(s.piv['peito'][1] + .35, 0), (0, .1, 1), .34, 'peito', esp=.04); s.disco(mat('#ffe066', 'luz', 0), s.frente(s.piv['peito'][1] + .35, 0, .14), (0, .1, 1), .15, 'peito', esp=.03); s.fone(K, mat('#a4fff0', 'luz', .5), P, True)
    s.couro(C, L_FEM); topo(s, C)
    franja(s, C, [(-60, .40, .085, -6, .07), (-46, .50, .09, -8, .085), (-31, .545, .092, -10, .095), (-17, .50, .092, -9, .10), (-3, .56, .088, -5, .105), (12, .53, .09, 7, .10), (26, .56, .09, 11, .095), (41, .49, .092, 10, .085), (57, .40, .085, 6, .07)])
    s.tubos('lado', [s.fio(g * a, v, w, daz=g * dz, alto=.06, m=.3, livre=.45, abre=ab, np=8) for g in (1, -1) for a, v, w, dz, ab in ((73, .02, .07, -4, .02), (82, -.08, .085, -6, .06), (93, .10, .085, 0, .10))], C)
    nuca(s, C, 13, .06, .125, 98, .22); t = s.w((-.30, .90, -.30)); H = s.hh; L = []  # rabo de cavalo alto, de um lado só
    for i in range(26): a = R(0, 1); b = R(-1, 1); c = R(-1, 1); L.append(dict(p=[t, t + H * np.array([-.16 + b * .06, .13 + a * .10, -.10 + c * .05]), t + H * np.array([-.34 + b * .13, .05 + a * .05 + b * .02, -.24 + c * .12]), t + H * np.array([-.42 + b * .17, -.32 - a * .06, -.30 + c * .17]), t + H * np.array([-.40 + b * .2, -.72 - a * .10, -.28 + c * .2]), t + H * np.array([-.34 + b * .16, -1.02 - a * .34, -.20 + c * .16])], w=.085 * H, e=.5, up=(b, .1, c + .3), m=2.2, r0=.35, n=16, g=2.6))
    s.tubos('rabo', L, C); s.bola(K, t + H * np.array([-.03, .03, -.02]), .105 * H, 'cabeca', (1, .8, 1)); s.tubos('ahoge', [dict(p=[s.w((.0, .97, .02)), s.w((.03, 1.12, .05)), s.w((.13, 1.19, .13)), s.w((.24, 1.12, .20))], w=.035 * H, e=.6, up=(0, 0, 1), m=.2)], C)
    for S in 'E': s.anel(mat('#ff4f8b'), S, .9, .06, .5, nome='puls')
# ---------- Bento ----------
def v_bento(s):
    C = mat('#ffcf4a', 'cabelo', .8, '#fff2b0'); L = mat('#ff7a2c'); P = mat('#22242e'); B = mat('#f6f2ea'); G = mat('#2fbf7a'); y = s.cint; pe = s.piv['pesc'][1]; q = s.piv['pelve'][1]
    s.tronco(B, y - .62, pe + .02, .07, .30, 'camisa'); s.calca(P, 2.6, y - .15, .62, base=.12, nome='bermuda'); s.perna(G, 2.5, 2.95, .70, 'listra', 6); s.perna(B, 1.0, 2.2, .09, 'meia', 3); s.tenis(L, B, P)
    fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .5)); s.tronco(L, y - .75, pe - .05, .27, .10, 'colete', 8, fr); s.tronco(P, y - .95, y - .5, .33, 0, 'cos', 4, fr); s.gola(L, pe - .12, .86, .55, .34, a0=30, a1=330, z=-.12)
    s.tubos('capuz', [dict(p=[(g * .9, pe + .25, s.piv['pesc'][2] - .35), (g * .8, pe + .1, s.piv['pesc'][2] - 1.15), (0, pe - .35, s.piv['pesc'][2] - 1.5)], w=.42, e=.6, fita=1, up=(0, 0, 1)) for g in (1, -1)], L, 'peito'); s.tubos('cordao', [dict(p=[(g * .42, pe - .05, s.piv['pesc'][2] + .85), s.frente(pe - .9, g * .42, .24), s.frente(pe - 1.8, g * .46, .24)], w=.05, e=1, fita=1, m=.3) for g in (1, -1)], B, 'peito')
    for S in 'ED': s.anel(P, S, .82, .22, .47); s.anel(G, S, .70, .06, .50); s.anel(B, S, .1, .1, .56, 'canela', 'faixa')
    s.couro(C, L_MAS); H = s.hh; L2 = []
    for i in range(46):  # cabelo espetado
        v = R(.62, .99); az = R(0, 360) if v > .8 else R(75, 285); a = s.cab.ponto(az, v, .0); d = s.cab.ponto(az, v, 1) - a; d = n1(d + np.array([0, .55, .12])); t = R(.20, .30); g = np.array([R(-.07, .07), -.05, R(-.04, .1)]); L2.append(dict(p=[s.w(a), s.w(a + d * t * .55), s.w(a + d * t + g)], w=.095 * H, e=.55, up=(d[2], .2, -d[0] + .1), m=.12, r0=.9, g=1.7, n=8))
    s.tubos('espeto', L2, C); franja(s, C, [(-58, .52, .09, -4, .09), (-42, .60, .095, 8, .12), (-25, .62, .095, 12, .135), (-8, .59, .095, 12, .14), (9, .62, .095, 13, .135), (26, .58, .09, 12, .12), (43, .60, .085, 9, .10), (60, .50, .085, 4, .08)], e=.5); s.tubos('lado', [s.fio(g * a, v, .075, alto=.06, m=.1, livre=.3) for g in (1, -1) for a, v in ((76, .36), (88, .32))], C); nuca(s, C, 11, .20, .115, 96, .3, m=.1)
    P1 = [s.w(s.cab.ponto(a, .68 + .015 * math.cos(math.radians(a)), .125)) for a in np.linspace(0, 360, 25)]; s.tubos('faixa', [dict(p=P1, w=.075 * H, e=.22, fita=1, up=(0, 1, 0), n=48)], G)
    s.tubos('pontas', [dict(p=[s.w((.08, .70, -.52)), s.w((.12 + .1 * i, .66, -.72)), s.w((.10 + .2 * i, .48 - .08 * i, -.92)), s.w((.10 + .3 * i, .30 - .1 * i, -.98))], w=.055 * H, e=.2, fita=1, up=(0, 1, .3), m=1.2, n=12) for i in (0, 1)], G)
# ---------- Noa ----------
def v_noa(s):
    C = mat('#2a1c48', 'cabelo', .8, '#ff5cc0'); I2 = mat('#ff5cc0', 'cabelo', .8, '#ffb0e4'); P = mat('#1c1830'); V = mat('#8c4cf0'); B = mat('#f4f0fa'); K = mat('#ff5cc0'); y = s.cint; pe = s.piv['pesc'][1]; q = s.piv['pelve'][1]
    s.tronco(B, y - .5, pe + .12, .07, .22, 'blusa'); s.perna(P, 1.0, 2.3, .06, 'meia', 3); s.calca(P, 1.7, y + .1, .26, .10, .14); s.perna(V, 1.5, 1.95, .22, 'bainha', 4); s.tenis(P, B, V, 1.1); fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .55))
    s.tronco(V, y - 1.3, pe - .55, lambda A: .30 + .2 * np.clip((s.piv['peito'][1] + .5 - A[:, 1]) / 3, 0, 1) + .2 * (np.abs(A[:, 0]) > 1.6), 1.72, 'moletom', 9, fr & ((s.V[:, 1] < pe - .7) | (np.abs(s.V[:, 0]) > .9))); s.gola(P, pe + .02, .60, .30, .02, prende={'pesc': .7, 'peito': .3})
    for S in 'ED': s.anel(P, S, .76, .22, .62); s.anel(K, S, .64, .05, .68)
    s.tubos('gravata', [dict(p=[s.frente(pe - .2, 0, .15), s.frente(pe - .9, .03, .16), s.frente(pe - 1.9, 0, .18)], w=.20, e=.25, fita=1, ab=.5, m=.2)], K, 'peito'); s.couro(C, L_FEM); topo(s, C, 16, .5, .13, .07); franja(s, C, [(a, .555 + .012 * (i % 2) - abs(a) * .0007, .088, a * .04, .085 + .01 * (i % 2)) for i, a in enumerate((-50, -36, -22, -8, 7, 21, 35, 49))], af=.42, e=.38)
    s.tubos('lado', [s.fio(g * a, v, w, daz=g * -3, alto=.075, m=.2, livre=.5, abre=.02, np=8, af=.42) for g in (1, -1) for a, v, w in ((66, .08, .085), (78, .04, .09))], C); nuca(s, I2, 9, -1.15, .13, 110, .10, .02, m=2.0, var=.05, nome='rabo', livre=.42); nuca(s, C, 15, -1.28, .155, 92, .12, .055, m=2.2, var=.07, nome='rabo2', livre=.45); s.fone(V, mat('#ff9ce0', 'luz', .5), P); H = s.hh
    for g in (1, -1): o = s.w((g * .27, 1.03, -.04)); s.tubos('orelhinha', [dict(p=[o, o + H * np.array([g * .05, .11, 0]), o + H * np.array([g * .10, .23, 0])], w=.115 * H, e=.4, up=(0, 0, 1), r0=1, g=1.3, af=1, n=8)], V); s.tubos('orelhinha2', [dict(p=[o + (0, 0, .13), o + H * np.array([g * .045, .09, .045]), o + H * np.array([g * .085, .17, .04])], w=.066 * H, e=.3, up=(0, 0, 1), r0=1, g=1.3, af=1, n=8)], mat('#ff9ce0', 'luz', 0))
# ---------- Cael ----------
def v_cael(s):
    C = mat('#b4c4f0', 'cabelo', .8, '#f0f6ff'); A = mat('#2c4c9c'); B = mat('#fbfaff'); P = mat('#1e2440'); O = mat('#f0c050', 'metal'); y = s.cint; pe = s.piv['pesc'][1]; q = s.piv['pelve'][1]
    s.tronco(B, y - .35, pe + .1, .10, 1.8, 'camisa', 6); s.perna(P, 1.0, 2.3, .06, 'meia', 3); s.calca(P, 1.5, y - .05, .16, .10, .15); s.tenis(mat('#5a3824'), P, None, .9); s.tronco(mat('#6c8ce0'), y - .75, pe - .5, .22, .02, 'colete', 6, ~((s.V[:, 2] > 0) & (s.V[:, 1] > pe - 1.2 - 1.3 * np.abs(s.V[:, 0]) + 0) & (np.abs(s.V[:, 0]) < .8)))
    fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .95)); s.tronco(A, y - .6, pe - .05, .25, 1.55, 'casaco', 8, fr); s.saia(A, y - .45, q - 3.6, 1.42, 2.1, 42, 318, .10, 'aba', .7, 7, mv=.5); s.gola(A, pe - .05, .80, .55, .28, a0=40, a1=320, z=-.08)
    for S in 'ED': s.anel(A, S, .60, .28, .62); s.anel(O, S, .52, .05, .66); s.anel(B, S, .86, .12, .44)
    for k in range(3): s.disco(O, s.frente(y + .2 + k * .55, 0, .17), (0, 0, 1), .085, 'sp2' if k < 1 else 'peito', esp=.05)
    s.tubos('laco', [dict(p=[s.frente(pe - .32, 0, .2), s.frente(pe - .32, 0, .2) + (g * .3, .16, .08), s.frente(pe - .32, 0, .2) + (g * .52, -.02, 0)], w=.2, e=.4, r0=.4, up=(0, 0, 1), af=.4) for g in (1, -1)], mat('#d8405c'), 'peito'); s.bola(mat('#d8405c'), s.frente(pe - .32, 0, .24), .12, 'peito'); s.couro(C, L_MAS); topo(s, C, 15, .5, .125, .10)
    franja(s, C, [(-62, .34, .09, -6, .08), (-46, .44, .095, -12, .11), (-30, .50, .095, -17, .13), (-13, .47, .095, -20, .145), (3, .56, .09, -20, .145), (17, .60, .085, 14, .13), (32, .55, .09, 16, .12), (48, .45, .09, 12, .10), (63, .34, .085, 5, .08)], e=.48); s.tubos('lado', [s.fio(g * a, v, .08, alto=.07, m=.15, livre=.35, abre=.1) for g in (1, -1) for a, v in ((78, .22), (90, .16))], C); nuca(s, C, 13, .06, .12, 98, .25, .08, m=.2)
# ---------- Maestro ----------
def v_maestro(s):
    C = mat('#3c2834', 'cabelo', .8, '#6c4c58'); G = mat('#e8e0ec', 'cabelo', .8, '#ffffff'); P = mat('#1c1a28'); B = mat('#fbf8f4'); O = mat('#f4c860', 'metal'); V = mat('#7c2c50'); y = s.cint; pe = s.piv['pesc'][1]; q = s.piv['pelve'][1]
    s.tronco(B, y - .35, pe + .12, .08, 1.9, 'camisa', 5); s.perna(P, 1.0, 2.4, .06, 'meia', 3); s.calca(P, 1.4, y - .05, .16, .1, .15); s.tenis(P, mat('#3a2c30'), None, .7); s.tronco(V, y - .85, pe - .6, .22, .02, 'colete', 6, ~((s.V[:, 2] > 0) & (s.V[:, 1] > pe - 1.4 - 1.2 * np.abs(s.V[:, 0])) & (np.abs(s.V[:, 0]) < .8))); fr = ~((s.V[:, 2] > 0) & (np.abs(s.V[:, 0]) < .85)); s.tronco(P, y - .55, pe - .05, .28, 1.72, 'fraque', 8, fr)
    for a0, a1 in ((95, 176), (184, 265)): s.saia(P, y - .35, q - 5.2, 1.35, 1.55, a0, a1, .06, 'cauda', .55, 5, mv=1.0)
    s.gola(V, pe - .02, .78, .42, .34, a0=35, a1=325, z=-.06)
    for S in 'ED': s.anel(B, S, .88, .14, .46); s.anel(O, S, .78, .05, .56); s.disco(O, s.frente(pe - .35, .75 if S == 'E' else -.75, .28), (0, .3, 1), .16, 'peito', esp=.06)
    for g in (1, -1): s.disco(O, s.piv['braco' + ('E' if g > 0 else 'D')] + (g * .1, .52, 0), (g * .3, 1, 0), .42, 'clav' + ('E' if g > 0 else 'D'), esp=.12)
    s.tubos('lenco', [dict(p=[s.frente(pe - .25, 0, .16), s.frente(pe - .7, g * .06, .3), s.frente(pe - 1.25, g * .14, .2)], w=.3, e=.35, r0=.6, af=.3, up=(0, 0, 1)) for g in (1, -1)], B, 'peito'); s.couro(C, L_MAS); topo(s, C, 15, .5, .125, .08)
    franja(s, C, [(-60, .30, .085, -4, .08), (-45, .42, .09, -14, .10), (-28, .50, .09, -24, .12), (22, .60, .09, 18, .13), (38, .50, .09, 18, .115), (53, .40, .09, 10, .09), (66, .28, .08, 3, .08)], e=.45); franja(s, G, [(-10, .50, .09, -34, .15), (6, .57, .085, 28, .145)], e=.45); s.tubos('lado', [s.fio(g * a, v, .08, alto=.07, m=.25, livre=.4, abre=.06, np=8) for g in (1, -1) for a, v in ((78, .02), (90, .10))], C); nuca(s, C, 13, .02, .12, 98, .05, .05, m=.2); t = s.w((0, .10, -.42)); H = s.hh
    s.tubos('rabo', [dict(p=[t, t + H * np.array([b * .05, -.18, -.16]), t + H * np.array([b * .13, -.62, -.18 + c * .06]), t + H * np.array([b * .10, -1.1 - R(0, .25), -.10 + c * .08])], w=.09 * H, e=.55, up=(b, .1, 1), m=2, r0=.5, n=14) for b, c in [(R(-1, 1), R(-1, 1)) for _ in range(14)]], C); s.bola(O, t + (0, -.1, -.12), .11 * H, 'cabeca', (1, .6, 1))
F0 = macro('female', 'young', 'averagemuscle', 'minweight'); M0 = macro('male', 'young', 'averagemuscle', 'minweight')
ELENCO = {
 'lira': dict(alvos=F0, pele='#ffdcc4', pele2='#f0a898', hh=3.25, perna=1.08, torso=.92, fino=.94, veste=v_lira),
 'bento': dict(alvos=M0, pele='#b9744e', pele2='#8c4c34', hh=3.2, homem=1, pesc=.60, jfino=.05, perna=1.0, torso=.90, fino=.90, veste=v_bento),
 'noa': dict(alvos=F0, pele='#ffe4d8', pele2='#f0aca4', hh=3.2, perna=1.1, torso=.92, fino=.93, veste=v_noa),
 'cael': dict(alvos=M0, pele='#ffe2d0', pele2='#eeaca0', hh=3.1, homem=1, pesc=.56, jfino=.06, perna=1.06, torso=.92, fino=.88, queixo=-.012, veste=v_cael),
 'maestro': dict(alvos=M0, pele='#f6d4bc', pele2='#dca08c', hh=3.05, homem=1, pesc=.6, jfino=.13, perna=1.14, torso=.96, fino=.92, veste=v_maestro),
}
if __name__ == '__main__':
    n, D = sys.argv[1:3]; s = Pessoa(ELENCO[n]); hexc = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); CAD = {'rabo': 0, 'rabo2': 0, 'pontas': 2, 'capa': 1}
    P = []; N = []; W = []; C = []; M = []; X = []; T = []; b = 0; cad = {}
    for o in s.obs:
        if o['fio'] is None and o['mov'] is None and o['N'] is None and len(o['F']) > 500: alivia(o, .5 if o['nome'] == 'pele' else .34)
        p = o['P'].copy(); F = o['F']; nn = normais(p, F) if o['N'] is None else o['N']; k = len(p); w = o['W'].copy(); m = o['mat']; fio = np.zeros((k, 3)) if o['fio'] is None else o['fio']; mv = np.zeros(k) if o['mov'] is None else o['mov']; sol = o['solid']
        if sol > .01:
            cont = {}
            for f in F:
                for x, y in zip(f, f[1:] + f[:1]): cont.setdefault((min(x, y), max(x, y)), []).append((x, y))
            bd = [v[0] for v in cont.values() if len(v) == 1]; ids = sorted({x for e in bd for x in e}); mp = {v: k + i for i, v in enumerate(ids)}; pi = p[ids]; p = np.concatenate([p + nn * sol, pi]); F = F + [[y, x, mp[x], mp[y]] for x, y in bd]; nn = np.concatenate([nn, nn[ids]]); w = np.concatenate([w, w[ids]]); fio = np.concatenate([fio, fio[ids]]); mv = np.concatenate([mv, mv[ids]])
        c = np.repeat(hexc(m['cor'])[None], len(p), 0)
        if m['cor2']: q = np.clip((fio[:, 1] - .5) / .5, 0, 1)[:, None] ** 1.3; c = c * (1 - q) + hexc(m['cor2']) * q
        g = CAD.get(o['nome'], -1) if mv.max() > 0 else -1
        if g >= 0: t = fio[:, 1]; cad.setdefault(g, dict(p=[], w=w[0])); cad[g]['p'].append(([p[np.abs(t - x) < .06].mean(0) for x in (0, .34, .67, 1)], len(p)))
        for f in F:
            for i in range(2, len(f)): T.append([b + f[0], b + f[i - 1], b + f[i]])
        P.append(p); N.append(nn); W.append(w); C.append(c); X.append(np.concatenate([np.clip(fio[:, :1], 0, 1), np.clip(fio[:, 1:2], 0, 1), (fio[:, 2:3] * .1) % 1, np.full((len(p), 1), (g + 1) / 255)], 1)); M.append(np.stack([np.full(len(p), TIPO[m['tipo']] / 255), np.full(len(p), m['cont'] * .6), np.zeros(len(p)), np.clip(mv / 4, 0, 1) if g < 0 else 0 * mv], 1)); b += len(p)
    P, N, W, C, M, X = map(np.concatenate, (P, N, W, C, M, X)); T = np.array(T); bvh = BVHTree.FromPolygons(P.tolist(), T.tolist()); rg = np.random.default_rng(3); G = rg.normal(size=(26, 3)); G /= np.linalg.norm(G, axis=1, keepdims=True); ao = np.ones(len(P)); us = np.zeros(len(P), bool); us[T.ravel()] = True
    for i in np.where(us & (np.round(M[:, 0] * 255) != 1))[0]:
        v = G + N[i]; v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-9; a = Vector(P[i] + N[i] * .05); h = 0
        for q in v:
            r = bvh.ray_cast(a, Vector(q), 2.6)
            if r[0] is not None: h += 1 - (r[3] / 2.6) ** .7
        ao[i] = 1 - h / len(G)
    od = np.where(us)[0]; inv = np.zeros(len(P), int); inv[od] = np.arange(len(od)); T = inv[T]; P, N, W, C, M, X, ao = (z[od] for z in (P, N, W, C, M, X, ao)); bi = np.argsort(-W, 1)[:, :4]; bw = np.take_along_axis(W, bi, 1); bw /= bw.sum(1, keepdims=True); q8 = np.round(bw * 255).astype(int); q8[:, 0] += 255 - q8.sum(1)
    b64 = lambda a: base64.b64encode(a.tobytes()).decode(); r = lambda v: [round(float(x), 4) for x in v]
    j = dict(n=len(P), t=len(T), piv={c: r(s.piv[c]) for c in CT}, L={S: r(s.L[S]) for S in 'ED'}, esc=round(float(s.esc), 5), alt=round(float(s.c0[1] + s.hh), 3), cab=r([*s.c0, s.hh]), cad={g: dict(p=[r(sum(np.array(x[0][i]) * x[1] for x in v['p']) / sum(x[1] for x in v['p'])) for i in range(4)], b=CT[int(np.argmax(v['w']))]) for g, v in cad.items()}, P=b64(np.round(P * 32767 / 32).astype('<i2')), N=b64(np.round(N * 127).astype('i1')), I=b64(bi.astype('u1')), W=b64(q8.astype('u1')), C=b64(np.round(np.concatenate([C, ao[:, None] * 255], 1)).astype('u1')), M=b64(np.round(M * 255).astype('u1')), X=b64(np.round(X * 255).astype('u1')), T=b64(T.astype('<u2')))
    assert len(P) < 65536; os.makedirs(D, exist_ok=True); open(f'{D}/m_{n}.js', 'w').write(f'MODELO.{n}={json.dumps(j, separators=(",", ":"))};\n'); print(n, 'pontos', len(P), 'triângulos', len(T), 'alt', j['alt'], 'cab', j['cab'], 'esc', j['esc'], {k: r(s.piv[k]) for k in ('pelve', 'sp2', 'peito', 'pesc', 'cabeca', 'bracoE', 'maoE', 'canelaE', 'peE')}, os.path.getsize(f'{D}/m_{n}.js') // 1024, 'KB')
