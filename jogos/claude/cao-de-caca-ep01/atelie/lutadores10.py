# EP 10 — os oito homens depois do beco: olho roxo, faixa, curativo, braço enfaixado, tipoia e roupa amassada. Só existem neste episódio; os originais (h1 a h8) não mudam.
from lutadores7 import *
import rig6
GZ = '#ece6da'; CU = '#ecd2a4'
_c = rig6.cabeca
def cabeca(s, x, y, sp, vis, ro, ex):
    _c(s, x, y, sp, vis, ro, ex); g = sp.get
    if not g('mac'): return
    R = 6.7 * g('zc', 1); m = -1 if vis == 'e' else 1; c, n = cs(ro), sn(ro); T = lambda a, b: (x + (a * m) * c - b * n, y + (a * m) * n + b * c); P = lambda l: [T(*q) for q in l]; px = lambda a, b, k: s.px(*T(a, b), k); f = g('mac')
    if 'o' in f and vis != 'c':  # olho roxo (sempre o mesmo lado do rosto)
        e = 2.7 if vis == 'b' else 3.6; rx = '#7a4a74'
        if not g('oculos'): [px(e + a, b, rx) for a, b in ((-1, 1.9), (0, 2.2), (1, 2.2), (1.9, 1.2), (1.9, .2))]
        else: [px(e + a, 2.8, rx) for a in (-1, 0, 1)]
    if 'f' in f:  # faixa na cabeça
        s.lin(P([(-R - .2, -2.6), (0, -3.4 if vis != 'c' else -2.6), (R + .2, -2.8)]), 2.8, GZ, linha=0); s.lin(P([(-R + 1, -2), (R - 1, -3.2)]), .7, '#b8aea0', linha=0)
    if 'c' in f and vis != 'c': s.lin(P([(-4.4, 2.2), (-2.4, 3.6)] if vis == 'b' else [(0, 2.4), (2, 3.6)]), 1.7, CU, linha=0)
    if 'n' in f and vis != 'c': s.lin(P([(-1.4, 1.8), (1.4, 1.8)] if vis == 'b' else [(4, 1.8), (6, 1.8)]), 1.6, CU, linha=0)
    if 'x' in f: [s.lin(P(q), 1.5, CU, linha=0) for q in ([(-4, -6), (-1, -3.6)], [(-1, -6), (-4, -3.6)])]
rig6.cabeca = cabeca
MAC = {'h1': dict(mac='oc'), 'h2': dict(mac='f', amas=1), 'h3': dict(mac='n', gaze=GZ, gazl='d'), 'h4': dict(mac='c', tip=1, gaze='#c4ccd4', gazl='e'), 'h5': dict(mac='of'), 'h6': dict(mac='on', amas=1), 'h7': dict(mac='x', gaze=GZ, gazl='e', amas=1), 'h8': dict(mac='fc', amas=1, gaze=GZ, gazl='d')}
SP10 = {e + 'x': {**SP7[e], **q} for e, q in MAC.items()}
TIP = (34, 2, 104, 44)
K10 = ['id', 'w0', 'w1', 'w2', 'w3', 'fa', 'fa2', 'ri', 'cr', 'ap', 'enc', 'mt', 'mt1', 'cel', 'go', 'vi']
NOV = {'mca': G(ln=2, hd=6, rl=3, bd=(128, 34, 132, 52), be=(8, 12, 16), exp='d'), 'cos': G(ln=12, hd=8, rl=-4, bd=(4, 26, 84, 50), be=(-24, 26, 80, 30), exp='g'), 'mos': G(ln=5, bd=(82, 4, 20, 10), be=(8, 12, 16)), 'enc2': G(bd=(20, 20, 60, 30), be=(24, 20, 70, 30), ln=4), 'sen': G(pd=(86, 14, 86), pe=(84, 14, 86), ln=10, hd=10, bd=(40, 14, 60, 26), be=(36, 14, 60, 20)), 'env': G(ln=4, hd=26, bd=(16, 16, 40, 20), be=(14, 16, 40, 20))}
POS10 = {e: {**{k: POS7[e[:2]][k] for k in K10}, **NOV} for e in SP10}
POS10['h4x'] = {k: {**p, 'be': TIP} for k, p in POS10['h4x'].items()}
FO10 = [('homens10', ['h1x', 'h2x', 'h3x', 'h4x']), ('homens10b', ['h5x', 'h6x', 'h7x', 'h8x'])]
def cel10(a): e, L, k = a; return figura(SP10[e], L, POS10[e][k])
def monta(grava=1):
    F = [[dict(p=list(POS10[E[0]]), e=E), n] for n, E in FO10]
    if not grava: return F
    from multiprocessing import Pool; T = [(e, L, k) for _, E in FO10 for e in E for L in 'bcl' for k in POS10[e]]
    with Pool() as po: A = dict(zip(T, po.map(cel10, T, 24)))
    for n, E in FO10: K = list(POS10[E[0]]); folha([A[e, L, k] for e in E for L in 'bcl' for k in K], len(K), f'../img/{n}.png', W, H)
    return F
if __name__ == '__main__':
    import numpy as np; D = '/tmp/claude-0/s/517855248896/scratchpad/t14/'; K = ['id', 'fa', 'cr', 'mca', 'cos', 'cel', 'mos', 'w1', 'sen', 'env']; R = Image.new('RGBA', (16 * 60, 8 * 72), (96, 92, 104, 255))
    for i, e in enumerate(SP10):
        for j, k in enumerate(K): R.alpha_composite(Image.fromarray(cel10((e, 'b', k))).crop((12, 8, 72, 80)), (j * 60, i * 72))
        for j, (L, k) in enumerate((('l', 'id'), ('l', 'w1'), ('c', 'id'), ('l', 'mos'), ('l', 'ri'))): R.alpha_composite(Image.fromarray(cel10((e, L, k))).crop((12, 8, 72, 80)), ((j + 10) * 60, i * 72))
    R.resize((R.width * 2, R.height * 2), 0).convert('RGB').save(D + 'h10.png')
    # os originais têm de sair idênticos aos publicados
    im = np.asarray(Image.open('../img/homens7.png').convert('RGBA')); P = list(POS7['h1']); ok = 0
    for i, e in enumerate(('h1', 'h2', 'h3', 'h4')):
        for j, L in enumerate('bcl'):
            for k in ('id', 'cel', 'w1'): c = P.index(k); a = cel7((e, L, k)); ln = (i * 3 + j) * H; ok += int(np.abs(im[ln:ln + H, c * W:c * W + W].astype(int) - a.astype(int)).max())
    print('diferença dos originais (0 = iguais, até a paleta):', ok)
