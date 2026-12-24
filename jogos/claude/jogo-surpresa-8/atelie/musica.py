"""Compõe as músicas, separa em base e solo, e tira delas o mapa de notas de cada dificuldade.
Uso: python musica.py <qual> <pasta de saída> [so-mapa]"""
import sys, json, os, subprocess, base64
from sinte import *
ESC = dict(maior=[0, 2, 4, 5, 7, 9, 11], menor=[0, 2, 3, 5, 7, 8, 10])
def grau(g, esc, ton):  # '6#' = grau 6 meio tom acima
    s = str(g); d = s.count('#') - s.count('b'); i = int(s.strip('#b')); return ton + 12 * (i // 7) + ESC[esc][i % 7] + d
def melodia(txt):  # 'grau:semicolcheias'; r = pausa; padrão 2
    o = []; t = 0
    for q in txt.replace('|', ' ').split(): a, _, b = q.partition(':'); n = int(b or 2); (o.append((t, a, n)) if a != 'r' else 0); t += n
    return o, t
BAT = {  # 16 passos por compasso
 'rock': dict(k='x.....x.x.x.....', s='....x.......x...', h='x.x.x.x.x.x.x.x.'), 'rockf': dict(k='x..x..x.x.x..x..', s='....x.......x...', r='x...x...x...x...', h='..x...x...x...x.'), 'intro': dict(k='x.......x.......', h='x...x...x...x...'), 'sobe': dict(k='x...x...x...x...', s='x...x...x.x.xxxx'), 'toms': dict(k='x.......x.......', s='....x.......x...', t='x.xx..x.x.xx..x.'),
 'casa': dict(e='x...x...x...x...', c='....x.......x...', o='..x...x...x...x.', h='x.xxx.xxx.xxx.xx'), 'casaleve': dict(e='x...x...x...x...', h='..x...x...x...x.'), 'meia': dict(e='x.........x.....', c='........x.......', h='x.x.xxx.x.x.x.xx'),
 'dnb': dict(k='x.........x.....', s='....x.......x...', h='x.x.x.x.x.x.x.x.', r='x...x...x...x...'), 'dnbf': dict(k='x.....x...x.....', s='....x..x.x..x...', h='x.xxx.x.x.xxx.x.', r='x...x...x...x...'), 'dnbl': dict(h='x...x...x...x...', p='....x.......x...'),
 'orq': dict(z='x.......x.......', h=''), 'metal': dict(k='x.xxx.x.x.xxx.x.', s='....x.......x...', r='x...x...x...x...'), 'duplo': dict(k='xxxxxxxxxxxxxxxx', s='....x.......x...', r='x...x...x...x...', z='x...............'), 'marcha': dict(z='x.....x.x.......', s='x..xx.x.x..xx.xx'),
 'lofi': dict(k='x.....x...x.....', c='....x.......x...', h='x.x.x.xxx.x.x.x.'), 'nada': {}, 'pausa': dict(k='x...............', h='x...x...x...x...'),
}
# acordes: grau da fundamental na escala; tipo pela escala. 'M' força maior (dominante)
def acorde(c, esc, ton):
    c = str(c); d = int(c.strip('M')); f = [grau(d + k, esc, ton) for k in (0, 2, 4)]
    if 'M' in c: f[1] = f[0] + 4
    return f
class Musica:
    def __init__(s, bpm, ton, esc, partes, solo, base, cauda=1.6):
        s.bpm = bpm; s.p = 60 / bpm / 4; s.partes = []; c = 0; s.ton = ton; s.esc = esc; s.fnsolo = solo; s.fnbase = base; s.nivel = 0
        for q in partes: q = dict(q); q['ini'] = c; n = len(q['ac']); q['n'] = q.get('n', n); c += q['n']; s.partes.append(q)
        s.comp = c; s.dur = c * 16 * s.p + cauda; s.N = int(s.dur * SR); s.T = {}
    def poe(s, faixa, t16, x, g=1., pan=0.):
        T = s.T.setdefault(faixa, np.zeros((2, s.N + SR * 4))); i = max(0, int(t16 * s.p * SR)); a = (pan + 1) * math.pi / 4; n = min(len(x), T.shape[1] - i); T[0, i:i + n] += x[:n] * g * math.cos(a) * 1.414; T[1, i:i + n] += x[:n] * g * math.sin(a) * 1.414
    def bateria(s, q, t0, n):
        for b in range(n):
            pd = BAT[q['bat'] if not (b == n - 1 and q.get('vira', 1) and q['bat'] not in ('nada', 'pausa', 'intro', 'dnbl')) else q['bat']]; T = t0 + b * 16; vira = b == n - 1 and q.get('vira', 1) and q['bat'] not in ('nada', 'pausa', 'intro', 'dnbl', 'sobe')
            for k, l in pd.items():
                for i, c in enumerate(l):
                    if c != 'x' or (vira and i >= 8 and k in 'hstrc'): continue
                    hum = rg.normal() * .02; v = dict(k=.95, e=1.0, s=.85, c=.8, h=.26 if i % 4 else .34, o=.34, r=.30, t=.7, z=.8, p=.35)[k] * (1 + rg.normal() * .05); s.poe('bk' if k in 'ke' else 'bat', T + i + (hum if k in 'hr' else 0), bat(k, (i // 4) % 4 if k == 't' else 0), v, dict(h=.25, o=-.2, r=.35, t=(-.4, -.1, .2, .45)[(i // 4) % 4]).get(k, 0))
            if vira:
                for i, (k, v) in enumerate((('s', 0), ('t', 0), ('s', 0), ('t', 1), ('t', 1), ('t', 2), ('s', 0), ('t', 3))): s.poe('bat', T + 8 + i, bat(k, v), .55 + .05 * i, (-.4, -.3, 0, -.1, .1, .3, 0, .45)[i])
        if q.get('prato', 1): s.poe('bat', t0, bat('x'), .55, -.15)
        if q.get('sobe'): m = q['sobe'] * 16; s.poe('fx', t0 + n * 16 - m, sobe(m * s.p), .7)
    def toca(s):
        for q in s.partes:
            t0 = q['ini'] * 16; s.bateria(q, t0, q['n']); ton = s.ton + q.get('sobeton', 0)
            for b in range(q['n']):
                c = q['ac'][b % len(q['ac'])]; cs = c.split('/') if isinstance(c, str) and '/' in c else [c]; L = 16 // len(cs)
                for i, cc in enumerate(cs): s.fnbase(s, q, t0 + b * 16 + i * L, L, acorde(cc, s.esc, ton), b)
            for t, g, n in q['mel']: s.fnsolo(s, q, t0 + t, grau(g, s.esc, ton), n)
    def mistura(s, ganhos, ecos, salas, sc=None, vol=.92):
        s.toca(); N = s.N; B = np.zeros((2, N)); A = np.zeros((2, N)); solo = np.zeros((2, N)); rb = np.zeros((2, N)); rs = np.zeros((2, N)); g = np.ones(N)
        if sc:  # tudo "respira" com o bumbo
            for q in s.partes:
                for b in range(q['n']):
                    for i, c in enumerate(BAT[q['bat']].get('e', '')):
                        if c == 'x': a = int((q['ini'] * 16 + b * 16 + i) * s.p * SR); m = min(N - a, int(.28 * SR)); g[a:a + m] = np.minimum(g[a:a + m], 1 - sc * np.exp(-np.arange(m) / SR / .085))
        for k, T in s.T.items():
            T = T[:, :N] * ganhos.get(k, 1)
            if k not in ('bk', 'bat', 'solo', 'solo2', 'fx'): T = T * g
            if k in ecos: T = T + eco(T, ecos[k][0] * s.p, ecos[k][1])
            if k.startswith('solo'): solo += T; rs += T * salas.get(k, .2)
            else: B += T; rb += T * salas.get(k, .12)
        B += sala(rb, 1.5, 4800, 2); solo += sala(rs, 1.9, 5600, 3); at = np.abs(solo.mean(0)); at = at > np.percentile(at, 45); r = lambda x: np.sqrt((x[:, at] ** 2).mean()); solo *= r(B) / r(solo) * 10 ** ((s.nivel - 4.0) / 20); tot = B + solo; pico = np.percentile(np.abs(tot), 99.7); k = 1.0 / pico; f = np.ones(N); m = int(.9 * SR); f[-m:] = np.linspace(1, 0, m) ** 1.5; q = lambda x: np.tanh(x * k * .95) * vol * f
        lim_ = lambda x: x; return q(B) * .78, q(solo) * .78
# ---------- mapa de notas ----------
GAP = [.38, .19, .13]
def mapa(M, dif):
    """tipos: 0 nota · 1 dupla · 2 segura · 3 martela · 4 obstáculo · 5 coração"""
    o = []; peso = lambda t: 8 if t % 16 == 0 else 6 if t % 8 == 0 else 4 if t % 4 == 0 else 2 if t % 2 == 0 else 0; gap = max(1, math.ceil(GAP[dif] / M.p - .05))
    for q in M.partes:
        if q.get('livre'): continue
        t0 = q['ini'] * 16; fim = t0 + q['n'] * 16; ev = [(t0 + t, grau(g, M.esc, 60), n) for t, g, n in (q.get('ritmo') or q['mel'])]; mart = [(t0 + a * 16, b * 16) for a, b in q.get('martela', [])]; ev = [e for e in ev if not any(a - 3 <= e[0] < a + b + 3 for a, b in mart)]
        esc = []  # as mais fortes primeiro, respeitando a distância mínima
        for e in sorted(ev, key=lambda e: (-peso(e[0]) - min(4, e[2] / 3), e[0])):
            ok = all(abs(e[0] - x[0]) >= (gap if e[0] < x[0] or x[2] < 12 or dif == 0 and 0 else max(gap, x[2] - 1)) for x in esc) and (e[2] < 12 or all(not (0 < x[0] - e[0] < e[2] + 1) for x in esc)); ok = ok and (dif != 1 or peso(e[0]) > 2 or sum(abs(e[0] - x[0]) <= 2 for x in esc) < 2); esc += [e] if ok else []
        esc.sort(); ult = None; faixa = 0; rep = 0
        for i, (t, m, n) in enumerate(esc):
            viz = [x[1] for x in esc[max(0, i - 3):i + 4]]; med = sum(viz) / len(viz); nova = 1 if m > med + .4 else 0 if m < med - .4 else (faixa if ult == m else 1 - faixa); rep = rep + 1 if nova == faixa else 0
            if rep > (3 if dif else 5): nova = 1 - nova; rep = 0
            faixa = nova; ult = m
            if n >= 12 and t + n - 2 < fim + 2: o.append([t, 2, faixa, n - 4 if n >= 14 else n - 3])
            elif dif and t % 32 == 0 and (n >= 4) and (dif == 2 or t % 64 == 0): o.append([t, 1, 0, 0])
            else: o.append([t, 0, faixa, 0])
        for a, b in mart: o.append([a, 3, 0, b - 4])
        occ = sorted((x[0], x[0] + (x[3] if x[1] in (2, 3) else 0)) for x in o); livre = lambda t, f: all(t + f <= a or t - f >= b + (2 if b > a else 0) for a, b in occ)
        # obstáculos nos espaços: chão pede pulo, alto pede ficar embaixo
        if dif and not q.get('sem_obst'):
            f = [6, 4, 3][dif]; L = 0; k = 0
            for t in range(t0 + 8, fim - 4, 4):
                if t - L >= (40 if dif == 1 else 24) and livre(t, f): o.append([t, 4, k % 3 == 2, 0]); k += 1; L = t; occ.append((t, t))
        # onde a melodia respira, a bateria chama
        if q['bat'] not in ('nada', 'intro', 'pausa', 'dnbl', 'orq') and not q.get('fim'):
            pd = BAT[q['bat']]; f = [max(gap, 8), max(gap, 4), max(gap, 2)][dif]; passo = [8, 4, 2][dif]
            for t in range(t0, fim - 1, passo):
                k = t % 16; q1 = any(pd.get(x, '.' * 16)[k:k + 1] == 'x' for x in 'kesczt')
                if q1 and livre(t, f): o.append([t, 0, int(any(pd.get(x, '.' * 16)[k:k + 1] == 'x' for x in 'sc')), 0]); occ.append((t, t))
        if q.get('cor'):
            for t in range(t0 + q['cor'] * 16, fim, 2):
                if livre(t, 2 if dif else 4) or t % 4 == 2 and livre(t, 1): o.append([t, 5, 1 if q['cor'] % 2 else 0, 0]); break
    o = [[int(a), int(b), int(c), int(d)] for a, b, c, d in o]; return sorted(o)
def vez(txt, n=None):
    m, t = melodia(txt); return m
def P(bat, ac, mel, **k): return dict(bat=bat, ac=ac, mel=vez(mel) if isinstance(mel, str) else mel, **k)
def corrida(a, n=28): return ' '.join(f'{a + (0, 1, 2, 1)[i % 4] + i // 4}:1' for i in range(n)) + f' r:{(16 - n % 16) % 16 or 16}'
# ===== 1: pop-rock do fim de tarde (ré maior, 150) =====
R1 = "4:2 7:2 9:4 8:2 7:4 8:2 | 8:6 6:2 4:4 r:2 4:2 | 4:2 6:2 8:4 7:2 6:4 7:2 | 5:6 7:2 9:4 r:2 8:1 9:1 | 10:4 9:2 8:4 7:2 8:4 | 8:2 9:2 10:2 11:4 8:2 6:2 4:2 |"
def m1():
    ref = R1 + "9:4 8:2 7:4 6:2 7:4 | 7:8 r:4 4:2 4:2"; ref2 = R1 + "11:4 10:2 9:4 8:2 7:4 | 7:14 r:2"
    partes = [P('intro', [3, 4, 2, 5], "4:2 7:2 9:4 8:2 7:4 8:2 | 8:6 6:2 4:8 | 4:2 6:2 8:4 7:2 6:4 7:2 | 5:6 7:2 9:4 r:4", sobe=1, leve=1, sem_obst=1),
      P('rock', [0, 4, 5, 3, 0, 4, 3, 4], "0:2 2:2 4:4 4:2 5:2 4:4 | 4:2 3:2 2:4 1:4 r:4 | 5:2 5:2 7:4 5:2 4:2 2:4 | 3:4 2:2 1:2 2:4 r:4 | 0:2 2:2 4:4 7:4 6:4 | 6:2 5:2 4:4 2:4 r:4 | 3:2 4:2 5:4 5:2 6:2 7:4 | 8:8 r:4 4:2 4:2", cor=5, abafa=1),
      P('rockf', [1, 3, 4, 4, 3, 4, 5, '3/4'], "1:4 2:4 3:4 5:4 | 4:6 3:2 2:4 r:4 | 3:4 4:4 5:4 7:4 | 8:12 r:4 | 5:2 5:2 5:4 7:4 5:4 | 6:2 6:2 6:4 8:4 6:4 | 7:2 7:2 7:4 9:4 10:4 | 11:8 8:4 r:4", sobe=2),
      P('rockf', [3, 4, 2, 5] * 2, ref, cor=4, cheio=1),
      P('toms', [5, 3, 0, 4, 5, 3, 4, '4/4M'], "5:2 5:2 r:2 5:2 7:2 5:2 r:4 | 5:2 5:2 r:2 5:2 8:2 7:2 r:4 | 4:2 4:2 r:2 4:2 7:2 4:2 r:4 | 8:2 8:2 7:2 6:2 4:4 r:4 | 5:2 5:2 r:2 5:2 7:2 9:2 r:4 | 10:2 9:2 7:2 5:2 7:4 r:4 | " + corrida(4), chefe=1, martela=[(6, 1.75)], riff=1, sobe=2),
      P('rockf', [3, 4, 2, 5, 3, 4, 3, 0], ref2, cheio=1, chefe=1, cor=2),
      P('rock', [3, 4, 0, 0], "7:2 8:2 9:4 11:4 9:4 | 8:4 7:2 8:6 r:4 | 7:4 r:12 | r:16", chefe=1, sem_obst=1, vira=0, fim=1)]
    def base(s, q, t, L, ac, b):
        r = ac[0] - 24; d = s.p; a0 = r + 12; pw = (a0, a0 + 7, a0 + 12)
        if q.get('fim') and b >= 2:
            if b == 2: s.poe('gE', t, guitarra(pw, 26 * d), .8, -.6); s.poe('gD', t, guitarra(pw, 26 * d + .003), .8, .6); s.poe('baixo', t, baixo(r, 24 * d, .2), .9)
            return
        if q.get('leve'): s.poe('gE', t, guitarra(pw, L * d, 0, 3), .5, -.5); [s.poe('piano', t + i, piano(ac[k % 3] + 12 * (k // 3), 2 * d), .30, .3) for i, k in zip(range(0, L, 2), (0, 1, 2, 3, 2, 1, 2, 3))]; s.poe('baixo', t, baixo(r + 12, L * d), .5); return
        for i in range(0, L, 2): s.poe('baixo', t + i, baixo(r + (12 if q.get('cheio') and i % 8 == 6 else 0), 1.9 * d, .2), .85)
        if q.get('abafa'):
            for i in range(0, L, 2): ab = i % 16 not in (0, 6); [s.poe('g' + l, t + i, guitarra(pw[:2] if ab else pw, (1.9 if ab else 3.5) * d + e, int(ab)), .7, p) for l, p, e in (('E', -.7, 0), ('D', .7, .002))]
        elif q.get('riff'):
            for i in (0, 2, 6, 8, 10): [s.poe('g' + l, t + i, guitarra(pw, 1.8 * d + e, int(i in (2, 10))), .8, p) for l, p, e in (('E', -.7, 0), ('D', .7, .002))]
        else:
            for i, n in ((0, 6), (6, 4), (10, 6)) if L == 16 else ((0, 8),): [s.poe('g' + l, t + i, guitarra(pw, n * d * .98 + e), .75, p) for l, p, e in (('E', -.75, 0), ('D', .75, .002))]
        if q.get('cheio'): [s.poe('pad', t, almofada(m + 12, L * d), .5, p) for m, p in zip(ac, (-.4, 0, .4))]; [s.poe('piano', t + i, piano(ac[k] + 12, 2 * d), .22, .2) for i, k in ((0, 0), (3, 1), (6, 2), (8, 1), (11, 2), (14, 1)) if i < L]
        else: [s.poe('pad', t, almofada(m + 12, L * d), .3, p) for m, p in zip(ac, (-.4, 0, .4))]
    def lead(s, q, t, m, n): s.poe('solo', t, solo(m, n * s.p * .97), .9 if not q.get('leve') else .6); s.poe('solo2', t, super(m + 12, n * s.p * .9), .3, .25); q.get('cheio') and q['ini'] > 30 and s.poe('solo2', t, solo(m + 12, n * s.p * .95), .28, -.35)
    M = Musica(150, 62, 'maior', partes, lead, base); return M, dict(ganhos=dict(bk=1, bat=.82, baixo=.62, gE=.30, gD=.30, pad=.5, piano=.7, solo=.62, solo2=.6, fx=.4), ecos=dict(solo=(3, .22)), salas=dict(bat=.18, gE=.08, gD=.08, piano=.3, bk=.03, solo=.22, baixo=0))
# ===== 2: eletrônica da noite (fá menor, 128) =====
def m2():
    ref = "7:3 7:3 9:2 8:3 7:3 4:2 | 5:3 5:3 7:2 9:6 r:2 | 9:3 9:3 11:2 9:3 8:3 7:2 | 8:3 8:3 6:2 8:4 r:2 4:2 | 7:3 7:3 9:2 11:3 12:3 11:2 | 12:3 11:3 9:2 7:6 r:2 | 9:3 9:3 11:2 9:3 8:3 7:2 |"
    partes = [P('nada', [0, 5, 2, 6], "7:2 r:2 4:2 r:2 7:2 r:2 9:2 r:2 | 7:2 r:2 5:2 r:2 9:4 r:4 | 7:2 r:2 4:2 r:2 9:2 r:2 11:2 r:2 | 10:4 8:4 6:4 r:4", arp=1, sobe=2, sem_obst=1),
      P('casaleve', [0, 5, 2, 6] * 2, "0:2 r:2 4:2 r:2 3:2 2:2 0:4 | 5:2 r:2 4:2 r:2 3:4 2:4 | 2:2 r:2 4:2 r:2 6:2 4:2 2:4 | 1:4 3:4 1:4 r:4 | 0:2 r:2 4:2 r:2 3:2 2:2 0:2 2:2 | 5:2 r:2 7:2 r:2 5:4 4:4 | 2:2 4:2 7:2 r:2 6:2 4:2 2:4 | 3:4 4:4 6:4 r:4", arp=1, bx=1, cor=5),
      P('sobe', [5, 6, 0, '6/4M'], "9:4 9:4 9:4 7:4 | 8:4 8:4 8:4 6:4 | 7:2 7:2 7:2 7:2 9:2 9:2 9:2 9:2 | 11:2 11:2 11:2 11:2 r:8", arp=1, sobe=4, sem_obst=1, vira=0),
      P('casa', [0, 5, 2, 6] * 2, ref + "8:2 8:2 r:2 8:2 9:2 8:2 6:2 r:2", cheio=1, bx=1, cor=4),
      P('meia', [0, 0, 5, 6, 0, 0, 5, '4M'], "0:2 0:1 0:1 r:4 2:2 3:2 r:4 | 4:2 4:1 4:1 r:4 3:2 2:2 0:4 | 5:2 5:1 5:1 r:4 7:2 5:2 r:4 | 6:2 6:2 4:2 6:2 8:4 r:4 | 7:2 7:1 7:1 r:4 9:2 7:2 r:4 | 11:2 9:2 7:2 4:2 7:4 r:4 | " + corrida(4), chefe=1, uau=1, martela=[(6, 1.75)], sobe=2),
      P('casa', [0, 5, 2, 6, 0, 5, 2, 6], ref + "8:2 9:2 r:2 11:2 9:2 8:2 r:4", cheio=1, bx=1, chefe=1, cor=3),
      P('casa', [5, 6, 0, 0], "9:3 9:3 7:2 9:3 11:3 9:2 | 8:3 8:3 6:2 8:4 r:4 | 7:4 r:12 | r:16", chefe=1, cheio=1, bx=1, vira=0, sem_obst=1, fim=1)]
    def base(s, q, t, L, ac, b):
        d = s.p; r = ac[0] - 24; q8 = [ac[0], ac[1], ac[2], ac[0] + 12]
        if q.get('fim') and b >= 2:
            if b == 2: [s.poe('sup', t, super(m + e, 20 * d), .5, p) for m, e, p in zip(ac * 2, (0, 0, 0, 12, 12, 12), (-.6, 0, .6, -.3, .3, 0))]; s.poe('baixo', t, baixo_synth(r, 20 * d), .9)
            return
        if q.get('arp'): [s.poe('arp', t + i, dedo(q8[(0, 2, 1, 3, 2, 1, 3, 2)[i % 8]] + 12, 1.2 * d), .34 * (.6 + .4 * (i % 4 == 0)), .5 * math.sin(i)) for i in range(0, L)]; [s.poe('pad', t, almofada(m + 12, L * d), .7, p) for m, p in zip(ac, (-.5, 0, .5))]
        if q.get('bx'): [s.poe('baixo', t + i, baixo_synth(r + (12 if i % 8 == 6 else 0), 1.8 * d), .85) for i in range(2 if q.get('cheio') else 0, L, 4 if not q.get('cheio') else 2)]
        if q.get('uau'): [s.poe('uau', t + i, uau(r + e, n * d, lf / d / 16), .95) for i, n, lf, e in ((0, 6, 4, 0), (6, 4, 8, 0), (10, 6, (4, 12)[b % 2], 12 if b % 4 == 3 else 0))]
        if q.get('cheio'): [s.poe('sup', t + i, super(m + e, n * d, 1), .34, p) for i, n in ((0, 3), (3, 3), (6, 4), (10, 3), (13, 3)) if i < L for m, e, p in zip(ac + ac[:2], (0, 0, 0, 12, 12), (-.7, -.2, .7, .3, .5))]
    def lead(s, q, t, m, n):
        if q.get('cheio'): s.poe('solo', t, super(m + 12, n * s.p * .92, 0, 9500), .85); s.poe('solo2', t, dedo(m + 24, n * s.p * .8), .4, .3); s.poe('solo2', t, super(m, n * s.p * .9), .35, -.3)
        else: s.poe('solo', t, dedo(m + 12, max(2, n) * s.p), .8); s.poe('solo2', t, sino(m + 12, n * s.p * .7), .5, .2)
    M = Musica(128, 53 + 0, 'menor', partes, lead, base); return M, dict(ganhos=dict(bk=1, bat=.72, baixo=.62, arp=.62, pad=.62, sup=.42, uau=.75, solo=.66, solo2=.55, fx=.5), ecos=dict(solo=(3, .28), solo2=(3, .35), arp=(3, .3)), salas=dict(bat=.10, sup=.16, arp=.3, bk=0, solo=.22, solo2=.35, baixo=0, uau=.05), sc=.62)
# ===== 3: violino e bateria rápida no frio (ré menor, 174) =====
def m3():
    t1 = "7:6 8:2 9:4 11:4 | 12:6 11:2 9:8 | 11:6 9:2 7:4 9:4 | 8:12 r:4 | 7:6 8:2 9:4 11:4 | 14:6 12:2 11:8 | 10:4 11:4 12:4 10:4 | 11:8 8:4 r:4 |"
    t2 = "14:6 15:2 16:4 14:4 | 12:6 14:2 16:8 | 16:6 14:2 11:4 9:4 | 8:4 9:4 10:4 8:4 | 7:6 8:2 9:4 11:4 | 14:6 12:2 11:8 | 10:4 9:4 8:4 6#:4 | 7:12 r:4"
    ver = "4:2 4:2 r:4 5:2 4:2 r:4 | 2:2 2:2 r:4 3:2 2:2 r:4 | 4:2 5:2 7:4 4:4 r:4 | 3:4 2:4 1:4 r:4 | 4:2 4:2 r:4 5:2 7:2 r:4 | 9:2 8:2 r:4 7:2 5:2 r:4 | 3:4 5:4 7:4 5:4 | 6#:8 8:4 r:4"
    ac = [0, 5, 2, 6, 0, 5, 3, '4M']
    partes = [P('dnbl', [0, 5, 3, '4M'], "7:8 9:8 | 12:8 11:8 | 10:8 8:8 | 6#:8 8:4 r:4", calmo=1, sem_obst=1, sobe=1),
      P('dnb', ac, ver, stac=1, cor=5), P('dnbf', ac * 2, t1 + t2, cheio=1, cor=6),
      P('dnb', [0, 0, 5, '4M', 0, 0, 3, '4M'], "7:4 r:4 7:2 8:2 9:4 | 11:4 r:4 9:2 8:2 7:4 | 12:4 r:4 11:2 9:2 7:4 | 6#:4 8:4 11:4 r:4 | 14:4 r:4 14:2 12:2 11:4 | 9:4 11:4 14:4 r:4 | " + corrida(7), chefe=1, stac=1, duro=1, martela=[(6, 1.75)], sobe=2),
      P('dnbf', ac * 2, t1.replace('8:12 r:4', '8:8 9:4 r:4') + t2, cheio=1, chefe=1, cor=5),
      P('pausa', [5, 6, 0, 0], "16:8 14:8 | 15:8 13:4 r:4 | 14:4 r:12 | r:16", chefe=1, calmo=1, sem_obst=1, vira=0, fim=1)]
    def base(s, q, t, L, ac, b):
        d = s.p; r = ac[0] - 24; r = r + 12 if r < 34 else r; e8 = [ac[0], ac[1], ac[2], ac[0] + 12, ac[1] + 12, ac[0] + 12, ac[2], ac[1]]
        if q.get('fim') and b >= 2:
            if b == 2: [s.poe('cordas', t, cordas(m + e, 26 * d), .7, p) for m, e, p in zip(ac * 2, (0, 0, 0, 12, 12, 12), (-.6, 0, .6, -.3, .3, 0))]; [s.poe('piano', t + i, piano(m + 12, 16 * d), .6) for i, m in enumerate(ac + [ac[0] + 12])]
            return
        for i in range(0, L, 2): s.poe('piano', t + i, piano(e8[i // 2 % 8] + 12, 2 * d, .8 if i % 8 else 1.), .34 if q.get('cheio') else .46, .35 * math.sin(i))
        [s.poe('cordas', t, cordas(m, L * d), .6 if q.get('cheio') else .4, p) for m, p in zip(ac, (-.6, 0, .6))]
        if q.get('calmo'): s.poe('baixo', t, baixo_synth(r, L * d, .5), .5); return
        if q.get('stac'): [s.poe('stac', t + i, cordas(ac[0] + 12 * (i % 4 == 2), 1.8 * d, 1), .5, -.3) for i in range(0, L, 2)]
        for i, n in (((0, 6), (6, 4), (10, 6)) if L == 16 else ((0, 8),)): s.poe('baixo', t + i, (uau(r, n * d, 2 / d / 16) if q.get('duro') else baixo_synth(r, n * d * .95)), .9)
        if q.get('cheio'): [s.poe('g' + l, t, guitarra((r + 12, r + 19, r + 24), L * d * .98 + e), .5, p) for l, p, e in (('E', -.75, 0), ('D', .75, .002))]
    def lead(s, q, t, m, n):
        if q.get('stac') and n <= 2: s.poe('solo', t, violino(m, n * s.p, 1.15, 1), .95); s.poe('solo2', t, piano(m + 12, n * s.p), .5, .2)
        else: s.poe('solo', t, violino(m, n * s.p * 1.02), .95)
        s.poe('solo2', t, sino(m + 12, min(n, 4) * s.p), .22, .3)
        if q.get('cheio'): s.poe('solo2', t, violino(m + 12, n * s.p), .3, -.3)
    M = Musica(174, 62, 'menor', partes, lead, base); return M, dict(ganhos=dict(bk=.95, bat=.72, baixo=.62, piano=.62, cordas=.46, stac=.5, gE=.17, gD=.17, solo=.92, solo2=.6, fx=.45), ecos=dict(solo=(4, .2)), salas=dict(bat=.12, piano=.35, cordas=.3, stac=.25, solo=.34, solo2=.4, bk=0, baixo=0))
# ===== 4: rock com orquestra (dó menor, 160) =====
def m4():
    tema = "0:6 0:2 4:6 3:2 | 2:6 1:2 0:8 | 3:6 3:2 7:6 5:2 | 4:12 r:4 | 7:6 7:2 11:6 10:2 | 9:6 8:2 7:8 | 5:4 7:4 10:4 9:4 |"
    ost = "0:2 0:2 2:2 0:2 4:2 0:2 r:4 | 5:2 5:2 4:2 2:2 0:4 r:4 | 3:2 3:2 5:2 3:2 7:2 3:2 r:4 | 4:2 4:2 6#:2 8:2 4:4 r:4 | 0:2 0:2 2:2 0:2 4:2 0:2 7:2 r:2 | 9:2 7:2 5:2 7:2 2:4 r:4 | 3:2 5:2 7:2 5:2 10:2 9:2 7:2 5:2 | 4:4 6#:4 8:4 r:4"
    ac = [0, 5, 3, '4M', 0, 5, 3, '4M']
    partes = [P('orq', [0, 5, 3, '4M'], "0:8 4:8 | 2:8 0:8 | 3:8 7:8 | 4:12 r:4", sobe=2, sem_obst=1), P('metal', ac, ost, stac=1, cor=5), P('metal', ac, tema + "8:8 6#:4 8:4", cheio=1, cor=3),
      P('duplo', [0, 0, 5, 6, 0, 0, 3, '4M'], "7:2 7:1 7:1 9:2 7:2 11:2 7:2 r:4 | 7:2 7:1 7:1 9:2 7:2 12:2 11:2 r:4 | 9:2 9:1 9:1 11:2 9:2 7:2 9:2 r:4 | 10:2 8:2 6:2 8:2 10:4 r:4 | 14:2 11:2 9:2 7:2 9:2 11:2 r:4 | 12:2 11:2 9:2 8:2 7:4 r:4 | " + corrida(7), chefe=1, stac=1, martela=[(6, 1.75)], sobe=2),
      P('nada', [5, 6, 0, 0, 5, 6, 3, '4M'], "4:4 r:4 2:4 r:4 | 3:4 r:4 1:4 r:4 | 2:4 1:4 0:4 r:4 | r:16 | 4:4 5:4 7:8 | 8:4 9:4 10:8 | 9:4 10:4 12:4 14:4 | 11:12 r:4", calmo=1, sobe=3, sem_obst=1, vira=0),
      P('metal', ac, tema + "8:8 6#:4 8:4", cheio=1, sobeton=2, chefe=1, cor=4),
      P('duplo', [5, 6, 0, 2, 5, 6, 3, '4M'], "9:4 9:2 9:2 7:4 9:4 | 10:4 10:2 10:2 8:4 10:4 | 11:6 12:2 11:4 9:4 | 11:12 r:4 | 12:4 12:2 12:2 9:4 12:4 | 13:4 13:2 13:2 10:4 13:4 | 14:4 12:4 10:4 12:4 | 11:4 13#:4 15:4 r:4", cheio=1, sobeton=2, chefe=1, cor=3),
      P('orq', [0, 0], "14:4 r:12 | r:16", sobeton=2, chefe=1, sem_obst=1, vira=0, fim=1)]
    def base(s, q, t, L, ac, b):
        d = s.p; r = ac[0] - 24; r += 12 if r < 33 else 0
        if q.get('fim'):
            if b == 0: [s.poe('cordas', t, cordas(m + e, 26 * d), .8, p) for m, e, p in zip(ac * 2, (0, 0, 0, 12, 12, 12), (-.6, 0, .6, -.3, .3, 0))]; [s.poe('metais', t, metais(m, 22 * d), .7) for m in ac]; s.poe('baixo', t, baixo(r, 20 * d, .3), .9); [s.poe('g' + l, t, guitarra((r, r + 7, r + 12), 22 * d + e), .7, p) for l, p, e in (('E', -.7, 0), ('D', .7, .002))]
            return
        if q.get('calmo'): [s.poe('piano', t + i, piano(m + 12, 6 * d), .5, .2) for i, m in ((0, ac[0]), (4, ac[1]), (8, ac[2]), (12, ac[1])) if i < L]; b >= 4 and [s.poe('cordas', t, cordas(m + 12, L * d), .2 + .1 * (b - 4), p) for m, p in zip(ac, (-.6, 0, .6))]; return
        [s.poe('cordas', t, cordas(m + (12 if m < 64 else 0), L * d), .5, p) for m, p in zip(ac, (-.6, 0, .6))]; [s.poe('coro', t, coro(m + 12, L * d), .5 if q.get('cheio') or q.get('chefe') else .28, p) for m, p in zip(ac, (-.4, .1, .5))]
        if q['bat'] == 'orq': s.poe('baixo', t, baixo(r, L * d), .7); return
        for i in range(0, L, 2): s.poe('stac', t + i, cordas([ac[0], ac[0], ac[1], ac[0], ac[2], ac[0], ac[1], ac[0]][i // 2 % 8] + 12, 1.8 * d, 1), .55, .35); s.poe('baixo', t + i, baixo(r, 1.9 * d, .35), .8)
        for i in range(0, L, 2): ab = i % 8 != 0; [s.poe('g' + l, t + i, guitarra((r, r + 7) if ab else (r, r + 7, r + 12), (1.8 if ab else 2.2) * d + e, int(ab)), .75, p) for l, p, e in (('E', -.75, 0), ('D', .75, .002))]
        if q.get('cheio'): [s.poe('metais', t, metais(m, L * d * .95), .42, p) for m, p in zip(ac, (-.3, 0, .3))]
    def lead(s, q, t, m, n):
        if q.get('calmo'): s.poe('solo', t, piano(m, n * s.p), 1.0); q['ini'] and t % 128 >= 0 and s.poe('solo2', t, violino(m, n * s.p), .35, .2); return
        if n <= 2 and not q.get('cheio'): s.poe('solo', t, violino(m, n * s.p, 1.2, 1), .95); s.poe('solo2', t, cordas(m + 12, n * s.p, 1), .5, -.3); s.poe('solo2', t, dedo(m, n * s.p), .35, .3)
        else: s.poe('solo', t, violino(m, n * s.p), .8); s.poe('solo2', t, metais(m if m < 76 else m - 12, n * s.p), .8, .15); s.poe('solo2', t, cordas(m + 12, n * s.p), .35, -.3)
    M = Musica(160, 60, 'menor', partes, lead, base); return M, dict(ganhos=dict(bk=.85, bat=.74, baixo=.55, cordas=.36, coro=.50, stac=.5, gE=.24, gD=.24, metais=.34, piano=.75, solo=.85, solo2=.62, fx=.5), ecos={}, salas=dict(bat=.2, cordas=.35, coro=.4, stac=.25, metais=.3, piano=.4, solo=.34, solo2=.34, bk=.03, baixo=0, gE=.06, gD=.06))
# ===== 5: a última, com todo mundo (mi maior, 165) =====
R5 = "4:2 4:2 7:4 8:2 9:4 7:2 | 8:6 9:2 8:4 4:4 | 5:2 5:2 7:4 8:2 9:4 11:2 | 10:6 9:2 7:8 | 12:4 11:2 10:4 9:2 10:4 | 11:4 10:2 9:4 8:2 9:4 | 9:2 8:2 7:4 5:2 7:4 8:2 |"
def m5():
    ac = [0, 4, 5, 3, 3, 4, '2/5', '1/4']
    am = R1.split('|')[0] + '|' + R1.split('|')[1] + '| 9:4 8:2 7:4 6:2 7:4 | ' + corrida(4, 12)
    partes = [P('intro', [3, 4, 2, 5], "4:4 7:4 8:4 9:4 | 8:8 4:8 | 5:4 7:4 8:4 9:4 | 7:8 r:8", sobe=2, leve=1, sem_obst=1),
      P('rock', [0, 4, 5, 3, 0, 4, 3, 4], "4:2 4:2 5:4 4:2 2:2 4:4 | 1:2 1:2 2:4 1:4 r:4 | 5:2 5:2 7:4 5:2 4:2 5:4 | 3:4 4:2 5:2 4:4 r:4 | 4:2 4:2 5:4 7:2 8:2 9:4 | 8:2 7:2 6:4 4:4 r:4 | 3:2 4:2 5:4 7:4 5:4 | 8:8 r:4 4:2 4:2", cor=4),
      P('rockf', ac, R5 + "8:4 7:4 8:4 r:4", cheio=1, cor=5),
      P('toms', [3, 4, 2, 5], am, quem='guitarra', dupla='bento', martela=[(3, .75)]),
      P('casa', [5, 3, 0, 4], "5:3 5:3 7:2 9:3 8:3 7:2 | 7:3 7:3 8:2 9:6 r:2 | 11:3 11:3 9:2 8:3 7:3 4:2 | 8:3 8:3 6:2 8:4 r:4", quem='synth', dupla='noa'),
      P('dnbf', [5, 3, 0, 4], "5:6 6:2 7:4 9:4 | 10:6 9:2 7:8 | 9:6 11:2 12:4 11:4 | 11:12 r:4", quem='violino', dupla='cael'),
      P('metal', [5, 3, 1, 4], "5:6 5:2 9:6 8:2 | 7:6 8:2 9:8 | 8:6 10:2 12:6 10:2 | 11:12 r:4", quem='metais', dupla='maestro', sobe=1),
      P('nada', [3, 4, 5, '4/4'], "3:4 4:4 5:4 7:4 | 8:4 7:4 6:4 4:4 | 5:4 7:4 9:4 11:4 | 12:4 11:4 11:4 r:4", leve=1, sobe=3, sem_obst=1, vira=0),
      P('rockf', ac, R5 + "8:4 9:4 11:4 r:4", cheio=1, sobeton=2, chefe=1, cor=4),
      P('duplo', ac, "11:2 11:2 14:4 11:2 9:4 11:2 | 8:6 9:2 11:4 8:4 | 12:2 12:2 14:4 12:2 11:4 9:2 | 10:6 9:2 7:8 | 12:4 11:2 10:4 9:2 10:4 | 11:4 10:2 9:4 8:2 9:4 | 9:2 8:2 7:4 r:8 | " + corrida(7, 12), cheio=1, sobeton=2, chefe=1, cor=3, martela=[(7, .75)]),
      P('rockf', [3, 4, 0, 0], "10:4 9:2 7:4 9:2 10:4 | 11:4 11:2 13:4 11:2 r:4 | 14:4 r:12 | r:16", cheio=1, sobeton=2, vira=0, sem_obst=1, fim=1)]
    def base(s, q, t, L, ac, b):
        d = s.p; r = ac[0] - 24; r += 12 if r < 33 else 0; pw = (r + 12, r + 19, r + 24)
        if q.get('fim') and b >= 2:
            if b == 2: [s.poe('g' + l, t, guitarra(pw, 28 * d + e), .8, p) for l, p, e in (('E', -.7, 0), ('D', .7, .002))]; [s.poe('cordas', t, cordas(m + 12, 28 * d), .7, p) for m, p in zip(ac, (-.6, 0, .6))]; [s.poe('metais', t, metais(m, 24 * d), .6) for m in ac]; s.poe('baixo', t, baixo(r, 26 * d, .2), .9)
            return
        if q.get('leve'): [s.poe('piano', t + i, piano(ac[k % 3] + 12 * (k // 3) + 12, 3 * d), .5, .3 * math.sin(i)) for i, k in zip(range(0, L, 2), (0, 1, 2, 3, 2, 1, 2, 3))]; [s.poe('cordas', t, cordas(m + 12, L * d), .4, p) for m, p in zip(ac, (-.6, 0, .6))]; s.poe('baixo', t, baixo(r, L * d), .55); return
        ele = q.get('quem') == 'synth'
        for i in range(0, L, 2): s.poe('baixo', t + i, baixo_synth(r + (12 if i % 4 == 2 else 0), 1.8 * d) if ele else baixo(r + (12 if q.get('cheio') and i % 8 == 6 else 0), 1.9 * d, .2), .82)
        if ele: [s.poe('sup', t + i, super(m + 12, n * d, 1), .4, p) for i, n in ((0, 3), (3, 3), (6, 4), (10, 3), (13, 3)) if i < L for m, p in zip(ac, (-.7, 0, .7))]
        else:
            for i, n in ((0, 6), (6, 4), (10, 6)) if L == 16 else ((0, 8),): [s.poe('g' + l, t + i, guitarra(pw, n * d * .98 + e), .75, p) for l, p, e in (('E', -.75, 0), ('D', .75, .002))]
        if q.get('cheio') or q.get('quem') in ('violino', 'metais'): [s.poe('cordas', t, cordas(m + 12, L * d), .5, p) for m, p in zip(ac, (-.6, 0, .6))]; [s.poe('piano', t + i, piano(ac[k] + 12, 2 * d), .26, .2) for i, k in ((0, 0), (3, 1), (6, 2), (8, 1), (11, 2), (14, 1)) if i < L]
        if q.get('sobeton'): [s.poe('coro', t, coro(m + 12, L * d), .5, p) for m, p in zip(ac, (-.5, 0, .5))]; [s.poe('metais', t, metais(m, L * d * .95), .3, p) for m, p in zip(ac, (-.3, 0, .3))]
    def lead(s, q, t, m, n):
        k = q.get('quem'); D = n * s.p
        if q.get('leve'): s.poe('solo', t, piano(m + 12, D), .8); s.poe('solo2', t, violino(m + 12, D), .4, .3); return
        if k == 'synth': s.poe('solo', t, super(m + 12, D * .92, 0, 9500), .85); s.poe('solo2', t, dedo(m + 24, D * .8), .4, .3); return
        if k == 'violino': s.poe('solo', t, violino(m + 12, D), 1.05); s.poe('solo2', t, violino(m, D), .4, -.3); return
        if k == 'metais': s.poe('solo', t, metais(m, D), 1.0); s.poe('solo2', t, cordas(m + 12, D), .8, -.2); return
        s.poe('solo', t, solo(m + 12, D * .97), .85); s.poe('solo2', t, super(m + 12, D * .9), .22, .25)
        if q.get('cheio'): s.poe('solo2', t, violino(m + 12, D), .42, -.35)
    M = Musica(165, 64 - 12 + 0, 'maior', partes, lambda s, q, t, m, n: lead(s, q, t, m + 0, n), base); return M, dict(ganhos=dict(bk=.95, bat=.78, baixo=.58, gE=.26, gD=.26, piano=.6, cordas=.38, sup=.40, coro=.42, metais=.36, solo=.72, solo2=.62, fx=.45), ecos=dict(solo=(3, .2)), salas=dict(bat=.18, piano=.3, cordas=.32, coro=.4, metais=.25, solo=.26, solo2=.3, bk=.02, baixo=0))
# ===== menu: a melodia da última, devagar =====
def m0():
    ac = [3, 4, 2, 5, 3, 4, 0, 0]; partes = [P('nada', ac, "r:4 4:2 7:2 8:4 9:4 | 8:8 r:4 4:2 5:2 | 7:4 8:2 9:6 8:2 7:2 | 5:8 r:8 | r:4 5:2 7:2 8:4 9:4 | 11:8 r:2 9:2 8:2 9:2 | 7:16 | r:16", prato=0), P('lofi', ac, "r:4 4:2 7:2 8:4 9:4 | 8:8 r:4 4:2 5:2 | 7:4 8:2 9:6 8:2 7:2 | 5:8 r:8 | r:4 5:2 7:2 8:4 9:4 | 11:8 r:2 9:2 8:2 9:2 | 7:16 | r:16", prato=0, vira=0)]
    def base(s, q, t, L, ac, b): d = s.p; [s.poe('piano', t + i * .35, piano(m + 12, L * d * .9, .5), .42, p) for i, (m, p) in enumerate(zip(ac + [ac[0] + 11 if b % 4 == 0 else ac[1] + 12], (-.3, 0, .3, .1)))]; [s.poe('pad', t, almofada(m + 12, L * d), .5, p) for m, p in zip(ac, (-.5, 0, .5))]; [s.poe('baixo', t + i, baixo(ac[0] - 24 + (12 if ac[0] - 24 < 33 else 0), n * d), .7) for i, n in ((0, 7), (10, 5))]
    def lead(s, q, t, m, n): s.poe('solo', t, sino(m + 12, n * s.p), .6, .15); s.poe('solo2', t, piano(m + 12, n * s.p, .6), .4)
    M = Musica(88, 52, 'maior', partes, lead, base, 0); return M, dict(ganhos=dict(bk=.6, bat=.4, baixo=.6, piano=.62, pad=.5, solo=.6, solo2=.6), ecos=dict(solo=(3, .3)), salas=dict(piano=.35, bat=.12, solo=.45, solo2=.4, baixo=0, bk=0))
MUS = {'0': m0, '1': m1, '2': m2, '3': m3, '4': m4, '5': m5}
if __name__ == '__main__':
    q, D = sys.argv[1:3]; M, mx = MUS[q](); os.makedirs(D, exist_ok=True); tmp = os.environ.get('TMP8', D)
    if q != '0':
        mp = [mapa(M, d) for d in range(3)]; pts = [[p['ini'], p['n'], int(bool(p.get('chefe'))), p.get('dupla', ''), int(bool(p.get('cheio')))] for p in M.partes]; open(f'{D}/n_{q}.js', 'w').write(f'MAPA[{q}]={json.dumps(dict(bpm=M.bpm, dur=round(M.dur, 3), comp=M.comp, partes=pts, n=mp), separators=(",", ":"))};\n')
        for d, l in enumerate(mp): t = [x[0] * M.p for x in l if x[1] in (0, 1, 2)]; df = np.diff(t); print(q, 'dif', d, 'notas', len(t), 'tipos', [sum(x[1] == k for x in l) for k in range(6)], 'menor vão %.2f' % df.min(), 'média/s %.2f' % (len(t) / (t[-1] - t[0])), 'altas %.0f%%' % (100 * np.mean([x[2] for x in l if x[1] in (0, 2)])))
    if len(sys.argv) > 3: sys.exit()
    B, L = mx.pop('x', None) or M.mistura(**mx); r = {}
    if q == '0':  # emenda perfeita: a cauda volta para o começo
        n = int(M.comp * 16 * M.p * SR); B = B[:, :n]; L = L[:, :n]; B = B + L; L = None
    for nome, x, ch, qual in (('b', B, 2, '2.2'), ('s', L, 1, '2.0')):
        if x is None: continue
        y = x if ch == 2 else x.mean(0, keepdims=True); raw = (np.clip(y.T, -1, 1) * 32767).astype('<i2').tobytes(); f = f'{tmp}/{nome}{q}.ogg'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-ar', '44100', '-c:a', 'libvorbis', '-q:a', qual, f], input=raw, check=True); r[nome] = base64.b64encode(open(f, 'rb').read()).decode(); print(q, nome, 'pico %.2f' % np.abs(y).max(), 'rms %.1f dB' % (20 * np.log10(np.sqrt((y ** 2).mean()))), os.path.getsize(f) // 1024, 'KB')
    if L is not None: tot = (B + L.mean(0)); fx = lambda x: ' '.join('%d:%.0f' % (c, 10 * math.log10((np.abs(np.fft.rfft(x)) ** 2)[int(c / 1.41 * len(x) / SR):int(c * 1.41 * len(x) / SR)].sum() / (np.abs(np.fft.rfft(x)) ** 2).sum())) for c in (60, 125, 250, 500, 1000, 2000, 4000, 8000)); print(q, 'faixas', fx(tot.mean(0)), '| solo', fx(L.mean(0))); print(q, 'soma pico %.2f' % np.abs(tot).max(), 'rms %.1f' % (20 * np.log10(np.sqrt((tot ** 2).mean()))), 'dur %.1f' % M.dur)
    open(f'{D}/m_{q}.js', 'w').write(f'SONS[{q}]={json.dumps(r)};\n')
