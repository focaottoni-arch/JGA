# EP 11 — Samurai (#05-6) em ação e o Imperador sentado sozinho. O Imperador usa a mesma aparência do EP 06 (SP['imp']).
from lutadores7 import *
import rig6
HAO, HA2, QUI, CAB, PEL = '#38414e', '#262d38', '#d6d0c0', '#4a3428', '#eccbb2'
_c = rig6.cabeca; VEN = [0]
def cabeca(s, x, y, sp, vis, ro, ex):
    if not sp.get('rab11'): return _c(s, x, y, sp, vis, ro, ex)
    v = VEN[0]; R = 6.7 * sp.get('zc', 1); m = -1 if vis == 'e' else 1; c, n = cs(ro), sn(ro); P = lambda l: [(x + a * m * c - b * n, y + a * m * n + b * c) for a, b in l]; fi = '#a83a3c'
    def rabo():
        w = v * 2.2
        if vis in 'le': s.lin(P([(-R + .6, -4), (-R - 3.4 - abs(w) * .5, -3 + w * .2), (-R - 6 - abs(w), 2 - abs(w) * .4), (-R - 6.6 - abs(w) * 1.7, 9 - abs(w) * 1.2)]), [4.2, 1.4], CAB); s.lin(P([(-R + .2, -4.6), (-R - .8, -2.6)]), 2, fi, linha=0)
        else: s.lin(P([(0, -5), (.6 + w * .8, 1), (1 + w * 2, 8), (.6 + w * 3.2, 15 - abs(w))]), [5, 1.6], CAB)
    if vis == 'b': s.lin(P([(3, -6), (R + 2 + v, -4), (R + 3.6 + v * 2.4, 2), (R + 2.4 + v * 3.4, 9 - v)]), [3.4, 1.2], CAB)
    if vis in 'le': rabo()
    _c(s, x, y, sp, vis, ro, ex)
    if vis == 'c': rabo(); s.lin(P([(-1.8, -4.4), (1.8, -4.4)]), 1.8, fi, linha=0)
    elif vis == 'b': s.lin(P([(-R + .4, -1), (-R + .2, 3.6)]), 1, CAB, linha=0); s.lin(P([(R - .4, -1), (R - .3, 3)]), 1, CAB, linha=0)
rig6.cabeca = cabeca
SP11 = {'sam': dict(pele=PEL, c=HAO, manga=HAO, gi=QUI, pn=HA2, boca=8.4, mboca=5.6, aba=1, cinto='#8c8676', ecinto=1.8, h=CAB, tipo='preso', vol=.7, olho='#5c7c74', sob='#4a3428', sap='#5c4a38', espada=1, rab11=1, alt=.5, z=1.0), 'impx': SP['imp']}
# parado e andando: mão dentro da manga, sem pressa
MAN = dict(bd=(34, 10, 92, 62), be=(30, 10, 92, 62)); SO = dict(bd=(6, 16, 14, 4), be=(4, 14, 12, 2)); BA = dict(pd=(-4, 10, 8), pe=(8, 8, 8))
GU = G(tw=26, ln=8, pd=(-24, 12, 22), pe=(26, 8, 34), bd=(-14, 20, 20, 0), be=(40, 14, 60, 10), lam=(-52, 14), exp='g')  # lâmina baixa, atrás do corpo
AL = G(ln=2, tw=8, pd=(-14, 10, 12), pe=(16, 8, 18), exp='g')
SEN = dict(pd=(86, 30, 104), pe=(82, 30, 110), ln=4)
P11 = {
  **{k: COM[k] for k in ('hu', 'hu2', 'jo', 'ca', 'q', 'to0', 'to1')}, **{f'w{i}': {**p, **MAN, 'ln': 1, 'hd': 2} for i, p in enumerate(AND)}, **{f'r{i}': mix(p, bd=(-30, 20, 30, 0), be=(-24, 20, 40, 0), ln=26, hd=8) for i, p in enumerate(COR)},
  **{f'id{i}': G(**SO, **BA, hd=(2, 0)[i % 2], ln=(0, .6, 1, .6)[i]) for i in range(4)}, 'cr': G(**MAN, **BA, hd=4), 'ol': G(**MAN, **BA, hd=16, ln=5), 'tel': G(**BA, bd=(66, 22, 140, 26), be=(30, 10, 92, 62), hd=2), 'tlo': G(**BA, bd=(58, 10, 84, 30), be=(30, 10, 92, 62), hd=20, ln=4), 'ap': G(**BA, bd=(92, 4, 6), be=(4, 14, 12, 2)), 'ace': G(**BA, **SO, ln=8, hd=16),
  **{f'se{i}': G(**SEN, bd=(44, 20, 44, 18), be=(44, 20, 44, 18), hd=(4, 6)[i % 2]) for i in range(4)}, 'set': G(**SEN, bd=(66, 22, 140, 26), be=(44, 20, 44, 18), hd=2),
  # luta: guarda baixa, corte que desce, corte que sobe, volta inteira e o golpe que cai
  'g0': GU, 'g1': mix(GU, ln=10, pe=(28, 8, 40), pd=(-22, 12, 28), lam=(-48, 16)), **{f's{i}': {**GU, 'pd': p['pd'], 'pe': p['pe'], 'ln': 14} for i, p in enumerate(AND)}, **{f'z{i}': mix(p, bd=(-34, 24, 14, 0), be=(-24, 20, 40, 0), ln=30, hd=8, lam=(-66, 12), exp='g') for i, p in enumerate(COR)},
  'a0': mix(GU, tw=38, ln=-6, bd=(168, 16, 40, 10), be=(150, 10, 50, 20), lam=(214, 10)), 'a1': mix(GU, tw=-38, ln=26, bd=(62, 8, 6, 20), be=(56, 16, 40, 40), lam=(64, -28), pe=(42, 8, 48), pd=(-36, 10, 16), exp='G'),
  'b0': mix(GU, tw=-40, ln=22, bd=(34, 6, 30, 60), be=(40, 14, 60, 30), lam=(30, -58), pe=(40, 8, 52), pd=(-30, 10, 24)), 'b1': mix(GU, tw=34, ln=-8, bd=(128, 34, 6, 0), be=(-24, 26, 30, 0), lam=(134, 34), pe=(28, 8, 22), pd=(-28, 10, 10), exp='G'),
  'c0': mix(GU, tw=66, ln=10, bd=(70, 70, 40, 0), be=(60, 10, 90, 30), lam=(60, 84), pe=(24, 10, 40), pd=(-18, 12, 34)), **{f'c{i + 1}': mix(GU, yw=(-60, 60, 180)[i], tw=-46, ln=12, bd=(86, 40, 4, 0), be=(-20, 40, 30, 0), lam=(88, 34), pe=(34, 10, 44), pd=(-30, 12, 24), exp='G') for i in range(3)},
  'd0': mix(GU, tw=10, ln=-16, ar=8, bd=(178, 10, 30, 14), be=(178, 10, 30, 14), lam=(228, 0), pe=(50, 8, 80), pd=(10, 10, 70)), 'd1': mix(GU, tw=-6, ln=40, bd=(66, 4, 4, 14), be=(66, 4, 10, 16), lam=(58, 0), pe=(60, 8, 74), pd=(-44, 10, 24), hd=-14, exp='G'),
  'i0': mix(GU, tw=30, ln=26, bd=(150, 40, 130, 30), be=(40, 14, 80, 40), pe=(56, 10, 80), pd=(-30, 12, 40), lam=None), 'i1': mix(GU, tw=-30, ln=34, bd=(92, 30, 2, 0), be=(-34, 30, 20, 0), lam=(92, 26), pe=(66, 8, 66), pd=(-56, 10, 14), hd=-8, exp='G'), 'i2': mix(GU, tw=-16, ln=20, bd=(60, 70, 6, 0), be=(-10, 20, 30, 0), lam=(70, 70), pe=(48, 10, 62), pd=(-34, 12, 30)),
  'bl': mix(GU, tw=6, ln=4, bd=(84, 20, 70, 40), be=(96, 14, 50, 10), lam=(120, -76), pe=(24, 10, 34), pd=(-20, 12, 26)), 'pa': mix(GU, tw=-20, ln=-4, bd=(112, 20, 40, 30), be=(60, 14, 90, 30), lam=(150, -50), exp='G'),
  'es0': mix(GU, rl=20, ln=20, tw=30, pe=(44, 10, 60), pd=(-20, 14, 70), bd=(-30, 20, 14, 0), lam=(-64, 10)), 'es1': mix(GU, rl=-8, ln=12, pe=(30, 10, 50), pd=(-26, 12, 40)),
  'fo': mix(GU, tw=20, ln=30, hd=10, bd=(146, 40, 134, 30), be=(30, 10, 60, 40), lam=None, pe=(50, 12, 84), pd=(-20, 14, 74), exp='n'),
  # guardar a espada e ir embora
  'ga0': G(**BA, ln=2, tw=14, bd=(150, 40, 60, 10), be=(6, 14, 12, 2), lam=(246, 20)), 'ga1': G(**BA, hd=6, bd=(152, 40, 128, 30), be=(6, 14, 12, 2)), 'li': G(**BA, bd=(70, 40, 6, 0), be=(6, 14, 12, 2), lam=(40, 60), hd=4), 'ba': G(**BA, bd=(16, 24, 8, 0), be=(4, 14, 12, 2), lam=(24, 26), hd=2), 'apo': G(**BA, tw=-10, bd=(92, 10, 2, 0), be=(4, 14, 12, 2), lam=(92, 4), exp='g')}
for k in P11: P11[k].setdefault('lam', None)
VT = {k: (0, .5, 1, .5)[int(k[-1])] if k[:-1] in ('id', 'se', 'w') and k[-1].isdigit() else .2 for k in P11}; VT.update({k: 1.6 for k in P11 if k[0] in 'rz' or k in ('a1', 'b1', 'c1', 'c2', 'c3', 'd0', 'i1', 'i2', 'es0')}); VT.update({k: .8 for k in ('g0', 's0', 's2', 'bl', 'pa', 'd1')})
SENI = dict(pd=(80, 26, 78), pe=(78, 26, 76))
PX = {'id': G(), 'sen': G(**SENI, ln=26, hd=16, bd=(40, 14, 50, 16), be=(40, 14, 50, 16)), 'se1': G(**SENI, ln=24, hd=14, bd=(42, 14, 52, 16), be=(42, 14, 52, 16)), 'seo': G(**SENI, ln=20, hd=-12, bd=(40, 14, 50, 16), be=(40, 14, 50, 16)), 'sea': G(**SENI, ln=30, hd=22, bd=(60, 6, 60, 40), be=(60, 6, 60, 40)), 'jo': JOE, 'joo': mix(JOE, hd=-20, ln=14, exp='d'), 'jom': mix(JOE, bd=(60, 6, 6, 0), hd=-12), 'ca': CAI, 'fa': PI['wa1'], 'cz': G(bd=(46, 14, 94, 74), be=(46, 14, 92, 74), pe=(14, 8, 8))}
POS11 = {'sam': P11, 'impx': PX}; FO11 = [('lut_sam', ['sam']), ('lut_impx', ['impx'])]
def cel11(a): e, L, k = a; VEN[0] = VT.get(k, 0) if e == 'sam' else 0; return figura(SP11[e], L, POS11[e][k])
def monta(grava=1):
    F = [[dict(p=list(POS11[E[0]]), e=E), n] for n, E in FO11]
    if not grava: return F
    from multiprocessing import Pool; T = [(e, L, k) for _, E in FO11 for e in E for L in 'bcl' for k in POS11[e]]
    with Pool() as po: A = dict(zip(T, po.map(cel11, T, 12)))
    for n, E in FO11: K = list(POS11[E[0]]); folha([A[e, L, k] for e in E for L in 'bcl' for k in K], len(K), f'../img/{n}.png', W, H)
    return F
if __name__ == '__main__':
    monta(); D = '/tmp/claude-0/s/517855248896/scratchpad/t16/'
    for n, E in FO11:
        a = Image.open(f'../img/{n}.png').convert('RGBA'); K = list(POS11[E[0]]); N = 15; R = Image.new('RGBA', (N * W, -(-len(K) // N) * 3 * 74), (128, 120, 124, 255))
        for i, k in enumerate(K): [R.alpha_composite(a.crop((i * W, j * H + 6, i * W + W, j * H + H)), (i % N * W, (i // N * 3 + j) * 74)) for j in range(3)]
        R.resize((int(R.width * 1.55), int(R.height * 1.55)), 0).convert('RGB').save(D + n + '.png'); print(n, len(K), a.size)
    import numpy as np  # as folhas antigas têm de sair idênticas
    im = np.asarray(Image.open('../img/lut_imp.png').convert('RGBA')); K = list(POSES['imp']); print('imp igual:', max(int(np.abs(im[j * H:j * H + H, K.index(k) * W:K.index(k) * W + W].astype(int) - cel(('imp', L, k)).astype(int)).max()) for j, L in enumerate('bcl') for k in ('id', 'hi1', 'cl0')))
