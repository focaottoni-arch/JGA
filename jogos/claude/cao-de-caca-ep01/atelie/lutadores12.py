# EP 12 — o 17 com as pistolas, o Brayan de uniforme preto como adversário, os homens da sede e a queda do Líder.
from lutadores9 import *
OURO = '#e0a83c'
SP12 = {'l12o': {**SP7['l8o'], 'pistolas': OURO}, 'l12': {**SP7['l8'], 'pistolas': OURO}, 'b12': dict(UNI), 'lid12': SP7['lid']}
VE = '#3f7a5c'; CX2 = dict(pn='#2a2c33', sap='#1a181e', bota=1, braca=VE, pistolas='#59626e')  # faixa verde: a cor da organização
SP12.update({
  'o1': dict(pele='#d8a888', c='#3c4048', manga='#d8a888', h='#241c1c', tipo='curto', vol=.6, **CX2),
  'o2': dict(pele='#8c5c40', c='#4a4c52', manga='#4a4c52', barba='#1c1412', z=1.1, alt=.3, **CX2),
  'o3': dict(pele='#e8c4a4', c='#33363e', manga='#33363e', bone='#24262c', h='#4c3424', vol=.5, **CX2),
  'o4': dict(pele='#c89470', c='#44484f', manga='#c89470', h='#1c1614', tipo='preso', rabo=9, z=.94, alt=.7, **CX2),
  'o5': dict(pele='#d8a27c', c='#50545a', manga='#d8a27c', barba='#5c3a28', z=1.26, alt=.6, **CX2),
  'o6': dict(pele='#e6bc9e', c='#2c2e36', manga='#2c2e36', camisa='#d8d4cc', grav=VE, lap='#4c505c', terno=1, h='#5c4030', tipo='franja', vol=1.2, oculos=1, **CX2)})
# ---- 17 ----
MI = dict(bd=(90, 3, 0, 8), be=(90, 3, 0, 8), pis='de'); BX = dict(bd=(10, 16, 34, 6), be=(12, 16, 36, 6), pis='de'); BASE = dict(pd=(-20, 9, 12), pe=(24, 8, 26))
T1 = G(ln=6, tw=0, hd=0, **MI, **BASE); T2 = mix(T1, ln=0, bd=(104, 5, 14, 10), be=(96, 5, 8, 10), pe=(22, 8, 22))
P12 = {**P8, 't1': T1, 't2': T2, **{f'tm{i}': mix(p, ln=9, **MI) for i, p in enumerate(AND)}, **{f'wa{i}': mix(p, ln=3, **BX) for i, p in enumerate(AND)}, 'ga0': G(ln=5, tw=12, pd=(-14, 9, 14), pe=(18, 8, 22), **BX), 'ga1': G(ln=7, tw=12, pd=(-12, 9, 18), pe=(20, 8, 28), **BX), **{f'rg{i}': mix(p, ln=24, pis='de') for i, p in enumerate(COR)},
  # sequência de tiros do FOCO
  'k0': G(tw=0, ln=0, pd=(4, 22, 20), pe=(4, 22, 20), bd=(20, 86, 0, 0), be=(20, 86, 0, 0), pis='de', exp='g'), 'k1': G(tw=10, ln=8, pd=(-20, 10, 20), pe=(30, 8, 40), bd=(88, -16, 0, 0), be=(86, -16, 0, 0), pis='de', exp='g'), 'k2': G(tw=30, ln=-4, pd=(-26, 10, 14), pe=(26, 10, 30), bd=(-86, 14, 0, 0), be=(92, 4, 0, 0), pis='de', exp='g'), 'k3': G(ln=34, tw=-20, pd=(84, 14, 104), pe=(-30, 10, 60), bd=(76, 6, 0, 0), be=(150, 20, 10, 0), pis='de', exp='g'), 'k4': G(ar=8, ln=-18, tw=-10, pd=(70, 10, 40), pe=(20, 8, 90), bd=(78, 6, 0, 0), be=(82, 6, 0, 0), pis='de', exp='G'), 'k5': G(yw=0, tw=60, ln=4, pd=(-10, 14, 20), pe=(20, 14, 26), bd=(90, 30, 0, 0), be=(90, 40, 0, 0), pis='de', exp='G'),
  'ds': G(ln=-34, hd=22, pd=(96, 8, 6), pe=(70, 14, 100), bd=(96, 6, 0, 0), be=(92, 8, 0, 0), pis='de'), 'rec': G(ln=8, hd=16, bd=(56, 6, 60, 26), be=(48, 6, 70, 34), pis='d', **BASE), 'cob': G(ln=16, hd=-6, pd=(76, 12, 108), pe=(-4, 10, 92), bd=(58, 8, 84, 10), be=(40, 10, 60, 20), pis='d'),
  # disputa com o Brayan: antebraço trava o fuzil, a outra pistola procura espaço
  'tr0': G(ln=16, tw=-10, pd=(-34, 9, 14), pe=(38, 8, 42), bd=(84, 6, 50, 10), be=(100, 16, 80, 30), pis='de', exp='g'), 'tr1': G(ln=26, tw=-30, pd=(-42, 9, 20), pe=(46, 8, 46), bd=(96, 4, 24, 10), be=(112, 14, 70, 40), pis='de', exp='G'), 'tr2': G(ln=-4, tw=20, pd=(-10, 9, 24), pe=(16, 8, 40), bd=(70, 10, 80, 10), be=(90, 14, 100, 30), pis='de', exp='d'),
  # preparação e conversa
  'luv': G(ln=6, hd=20, bd=(58, 4, 74, 40), be=(52, 6, 92, 50)), 'pal': G(ln=2, hd=6, bd=(40, 30, 110, 50), be=(40, 30, 110, 50)), 'arr': G(ln=24, hd=16, bd=(62, 10, 20, 10), be=(58, 10, 24, 10)), 'arg': G(ln=6, hd=12, bd=(70, 8, 40, 14), be=(60, 8, 60, 20), pis='de'), 'col': G(bd=(-34, 24, 60, 20), be=(-34, 24, 60, 20), ln=2, hd=2, pis='de'), 'par': G(tw=8, **BX), 'mu': G(tw=4, ln=2, bd=(72, 6, 6, 4), be=(8, 14, 20), pis='de'), 'can': G(ln=18, hd=12, pd=(-8, 10, 16), pe=(14, 10, 26), bd=(20, 18, 40, 10), be=(30, 18, 40, 10), pis='de', exp='d')}
# ---- Brayan ----
UNP = {k: {**v, 'rif': 'c'} for k, v in PB.items() if k in ('g0', 'g1', 'jb', 'cz0', 'cz', 'gn0', 'gn', 'up0', 'up', 'ov0', 'ov', 'jo0', 'jo1', 'pi0', 'pi1', 'cb0', 'cb', 'vo', 'es0', 'es1', 'hu2', 'to0', 'to1')}
def _mira(**k): return {**MR, **k}
PB12 = {**{k: PC[k] for k in ('id', 'hu', 'ca', 'jo', 'q', 'w0', 'w1', 'w2', 'w3', 'r0', 'r1', 'r2', 'r3', 'm0', 'm1', 'm2', 'm3', 'rg', 't1', 't2', 'bl', 'p1', 'p2', 'k1', 'ga', 'ro', 'ro2', 'irr', 'soc', 'sur')}, **UNP,
  **{f'tm{i}': {**p, 'ln': 8, 'tw': 14, **MR} for i, p in enumerate(AND)}, 'ds': G(ln=-26, hd=18, pd=(94, 8, 6), pe=(64, 14, 100), **MR), 'cb1': G(**AG, bd=(34, 16, 80, 20), be=(56, 10, 60, 20), rif='m'), 'cs': G(ln=20, hd=-8, pd=(66, 12, 78), pe=(-10, 12, 74), **MR),
  'gr0': G(tw=50, ln=-14, bd=(-40, 40, 60, 10), be=(80, 14, 20, 0), pe=(26, 8, 26), pd=(-20, 8, 14), exp='g'), 'gr1': G(tw=-46, ln=24, bd=(100, 20, 10, 10), be=(-10, 26, 40, 0), pe=(38, 8, 42), pd=(-34, 8, 14), exp='G'), 'va0': G(ar=6, ln=30, pd=(100, 14, 90), pe=(70, 20, 80), bd=(60, 20, 10), be=(-40, 40, 30)), 'va1': G(ar=9, ln=10, pd=(92, 8, 10), pe=(80, 20, 40), bd=(20, 60, 20), be=(-30, 50, 30), exp='G'), 'av0': mix(COR[0], ln=34, bd=(-50, 14, 60), be=(60, 10, 90), exp='G', rif='c'), 'av1': mix(COR[2], ln=34, bd=(60, 10, 90), be=(-50, 14, 60), exp='G', rif='c'),
  'co0': mix(PC['bl'], tw=50, ln=-4, exp='g'), 'co1': G(tw=-50, ln=24, bd=(80, 30, 60, 20), be=(104, 10, 40, 20), pe=(44, 8, 46), pd=(-36, 8, 16), rif='m', exp='G'),
  'tr0': G(ln=16, tw=10, pd=(-34, 9, 14), pe=(38, 8, 42), bd=(64, 14, 84, 30), be=(92, 10, 50, 20), rif='m', exp='g'), 'tr1': G(ln=28, tw=30, pd=(-44, 9, 20), pe=(46, 8, 46), bd=(70, 14, 70, 30), be=(108, 8, 30, 20), rif='m', exp='G'), 'tr2': G(ln=-6, tw=-10, pd=(-10, 9, 24), pe=(16, 8, 40), bd=(50, 14, 90, 30), be=(80, 10, 70, 20), rif='m', exp='d'),
  # cena com o Líder: fala com o corpo todo, aponta sem olhar
  'par': G(ln=4, bd=(20, 16, 84, 34), be=(40, 14, 60, 34), rif='m', pe=(10, 9, 10)), 'fal': G(ln=8, hd=-4, bd=(60, 40, 60, -20), be=(20, 16, 40), exp='G', pe=(14, 8, 12)), 'fa1': G(ln=4, hd=4, bd=(40, 20, 100, 30), be=(20, 16, 40), exp='g', pe=(10, 8, 10)), 'ape': G(ln=10, bd=(90, 4, 4, 0), be=(10, 20, 40), exp='G', pe=(18, 8, 18), pd=(-10, 8, 8)), 'olh': G(ln=0, hd=0, hy=-70, bd=(10, 14, 20), be=(12, 14, 30), pe=(6, 9, 8)), 'tir': G(ln=0, tw=0, hy=-90, bd=(88, 6, 4, 0), be=(10, 18, 40), rif='c', pe=(10, 10, 10), pd=(-8, 10, 8), pis='d'), 'bai': G(ln=14, hd=18, bd=(8, 14, 20), be=(10, 14, 24), rif='c', pis='d', exp='d'), 'tre': G(ln=10, hd=14, bd=(20, 20, 60, 20), be=(20, 20, 60, 20), exp='g', pis='d'), 'gri': G(ln=16, hd=-22, bd=(-20, 40, 50), be=(-20, 40, 50), pd=(-10, 12, 20), pe=(14, 12, 30), exp='G', pis='d')}
SP12['b12']['pistolas'] = '#59626e'
# ---- homens da sede ----
PO = {**PI9, 't1': {**PI9['t1'], 'pis': 'd'}, 'lp': G(bd=(40, 10, 70, 20), be=(10, 14, 20), pis='d'), 'co0': G(ln=12, hd=8, pd=(-4, 9, 10), pe=(8, 9, 10), bd=(56, 14, 50, 10), be=(56, 14, 50, 10)), 'ru': G(ln=20, hd=-30, rl=8, pd=(30, 12, 40), pe=(-20, 12, 30), bd=(150, 30, 40), be=(150, 30, 40), exp='G'), 'fu0': mix(COR[0], bd=(120, 40, 60), be=(130, 30, 60), exp='G'), 'fu1': mix(COR[2], bd=(130, 30, 60), be=(120, 40, 60), exp='G')}
PO = {k: v for k, v in PO.items() if k not in ('x0', 'x1', 'x2', 'x3', 'dig', 'cho', 'drm', 'sut', 'bo0', 'pes', 'l0', 'l1', 'l2', 'l3')}
# ---- o Líder ----
PLD = {**{k: ep06.PG[k] for k in ('id', 'w0', 'w1', 'w2', 'w3', 'fa', 'fa2', 'ab', 'ap', 'cr')}, 'ind': G(ln=8, hd=-6, bd=(60, 46, 60, -20), be=(60, 46, 60, -20), exp='G'), 'ex': G(ln=12, bd=(100, 6, 20, 0), be=(12, 20, 40), exp='G', pe=(14, 8, 12)), 'of': G(ln=4, hd=-2, bd=(64, 30, 20, -10), be=(8, 14, 20), exp='s'), 'ri2': G(ln=-6, hd=-8, bd=(34, 26, 50, -10), be=(34, 26, 50, -10), exp='s'), 'su': G(ln=-10, hd=-6, bd=(40, 20, 100, 10), be=(40, 20, 100, 10), exp='d', pe=(-14, 8, 10)),
  'q0': G(ln=-20, hd=-26, bd=(16, 30, 20), be=(16, 30, 20), exp='d', pd=(10, 9, 16), pe=(-14, 9, 14)), 'q1': G(ln=-34, hd=-20, pd=(50, 12, 90), pe=(30, 12, 100), bd=(30, 40, 20), be=(20, 46, 20), exp='d'), 'ca': {**CAI, 'exp': 'd'}}
POS12 = {'l12o': P12, 'l12': P12, 'b12': PB12, 'lid12': PLD, **{f'o{i}': PO for i in range(1, 7)}}
FO12 = [('lut_l12', ['l12o', 'l12']), ('lut_b12', ['b12']), ('lut_lid12', ['lid12']), ('sede12a', ['o1', 'o2', 'o3']), ('sede12b', ['o4', 'o5', 'o6'])]
def cel12(a): e, L, k = a; return figura(SP12[e], L, POS12[e][k])
def monta(grava=1):
    F = [[dict(p=list(POS12[E[0]]), e=E), n] for n, E in FO12]
    if not grava: return F
    from multiprocessing import Pool; T = [(e, L, k) for _, E in FO12 for e in E for L in 'bcl' for k in POS12[e]]
    with Pool() as po: A = dict(zip(T, po.map(cel12, T, 12)))
    for n, E in FO12: K = list(POS12[E[0]]); folha([A[e, L, k] for e in E for L in 'bcl' for k in K], len(K), f'../img/{n}.png', W, H)
    return F
if __name__ == '__main__':
    import json; F = monta(); D = '/tmp/claude-0/s/517855248896/scratchpad/t16/'
    for n, E in FO12:
        a = Image.open(f'../img/{n}.png').convert('RGBA'); K = list(POS12[E[0]]); K2 = [k for k in K if n != 'lut_l12' or k not in P8]; N = 14; R = Image.new('RGBA', (N * W, -(-len(K2) // N) * 3 * 74), (128, 120, 124, 255))
        for i, k in enumerate(K2): [R.alpha_composite(a.crop((K.index(k) * W, j * H + 6, K.index(k) * W + W, j * H + H)), (i % N * W, (i // N * 3 + j) * 74)) for j in range(3)]
        R.convert('RGB').save(D + n + '.png'); print(n, len(K), a.size, R.size)
