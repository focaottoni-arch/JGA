# EP 13 — o 17 depois da lembrança (l13), com raiva (l13r), algemado (l13a); o menino e a mãe. Os golpes são os mesmos do EP 8: o que muda é o corpo.
from lutadores12 import *
AM = '#c8d0dc'
SP13 = {'l13': dict(SP7['l8']), 'l13r': {**SP7['l8'], 'pele': '#eac4b0'}, 'l13a': {**SP7['l8'], 'pulso': (AM, AM)},
  'cri13': dict(pele='#f0d6c4', c='#c2a878', manga='#c2a878', pn='#5c6880', sap='#4c3c34', h='#25242e', tipo='franja', vol=1.1, z=.74, alt=-3.7, zc=.98, olho='#6c88a8'),
  'mae13': dict(pele='#f0d4c0', c='#a4604a', manga='#a4604a', pn='#4c4454', sap='#3c3038', h='#282530', tipo='solto', vol=1.3, rabo=15, z=.94, aba=1, ante='#f0d4c0', olho='#6c88a8')}
AL = dict(bd=(34, 0, 34, 20), be=(34, 0, 34, 20)); JO1 = dict(pd=(84, 10, 88), pe=(4, 10, 96)); JO2 = dict(pd=(12, 12, 104), pe=(12, 12, 104)); SE = dict(pd=(88, 6, 84), pe=(88, 6, 84)); TR = dict(pd=(-6, 9, 8), pe=(8, 9, 10))
NOVAS = {
  'aj0': G(ln=12, hd=14, bd=(26, 14, 30), be=(56, 10, 40), **JO1), 'aj1': G(ln=30, hd=20, bd=(62, 10, 24, 10), be=(62, 10, 30, 10), **JO1), 'aj2': G(ln=16, hd=30, bd=(16, 12, 24), be=(16, 12, 24), exp='d', **JO2), 'aj3': G(ln=2, hd=-4, bd=(6, 12, 14), be=(6, 12, 14), **JO2),
  'tf0': G(ln=10, hd=8, bd=(66, 6, 96, 24), be=(16, 12, 24), **JO2), 'tf1': G(ln=10, hd=6, bd=(82, 4, 106, 20), be=(16, 12, 24), **JO2), 'olm': G(ln=10, hd=20, bd=(56, 6, 66, 24), be=(16, 12, 24), **JO2), 'tfp': G(ln=4, hd=6, bd=(82, 4, 106, 20), be=(6, 12, 16), **TR), 'olp': G(ln=4, hd=20, bd=(54, 6, 66, 24), be=(6, 12, 16), **TR),
  'tr0': G(ln=8, hd=18, bd=(48, 10, 60, 24), be=(50, 10, 62, 24), exp='g', **TR), 'tr1': G(ln=9, hd=18, bd=(52, 13, 56, 20), be=(46, 13, 66, 28), exp='g', **TR), 'pu0': G(ln=4, hd=6, bd=(-10, 20, 30, 6), be=(-10, 20, 30, 6), exp='G', pd=(-10, 12, 10), pe=(12, 12, 14)), 'pu1': G(ln=9, hd=2, bd=(-14, 25, 34, 6), be=(-14, 25, 34, 6), exp='G', pd=(-10, 12, 14), pe=(12, 12, 20)),
  'gri': G(ln=-8, hd=-24, bd=(-24, 40, 46, 10), be=(-24, 40, 46, 10), pd=(-12, 14, 16), pe=(16, 14, 26), exp='G'), 'gr2': G(ln=14, hd=-14, bd=(-34, 34, 50, 10), be=(-34, 34, 50, 10), pd=(-16, 14, 22), pe=(24, 14, 34), exp='G'),
  'alg': G(ln=2, hd=2, **AL), 'alb': G(ln=6, hd=20, **AL), **{f'aw{i}': mix(p, ln=3, **AL) for i, p in enumerate(AND)}, **{f'ar{i}': mix(p, ln=20, **AL) for i, p in enumerate(COR)}, 'ald': G(ln=26, hd=10, bd=(70, 2, 60, 20), be=(70, 2, 60, 20), pd=(50, 10, 90), pe=(-20, 10, 50)), 'alx': G(ln=0, hd=0, bd=(74, 0, 20, 14), be=(74, 0, 20, 14), pd=(-10, 9, 10), pe=(12, 9, 14)), 'als': G(ln=2, bd=(24, 16, 40), be=(24, 16, 40), **TR),
  'se0': G(bd=(40, 2, 34, 18), be=(40, 2, 34, 18), **SE), 'se1': G(ln=12, hd=24, bd=(44, 2, 30, 18), be=(44, 2, 30, 18), **SE), 'se2': G(ln=-2, hd=-8, bd=(40, 2, 34, 18), be=(40, 2, 34, 18), **SE), 'se3': G(ln=6, hd=8, bd=(64, 2, 84, 24), be=(64, 2, 84, 24), **SE),
  'ren': G(bd=(24, 56, 116, -10), be=(24, 56, 116, -10), **TR), 'te0': G(ln=2, hd=18, bd=(56, 6, 62, 20), be=(4, 13, 14), **TR), 'te1': G(ln=2, hd=2, bd=(80, 16, 118, 10), be=(4, 13, 20), **TR), 'cat': G(ln=54, hd=0, bd=(50, 8, 10), be=(10, 14, 20), pd=(30, 10, 56), pe=(-10, 10, 46)), 'arf0': G(ln=22, hd=10, bd=(26, 16, 24), be=(26, 16, 24), pd=(-10, 12, 26), pe=(16, 12, 36), exp='d'), 'arf1': G(ln=28, hd=14, bd=(30, 16, 26), be=(30, 16, 26), pd=(-10, 12, 32), pe=(16, 12, 42), exp='d')}
P13 = {**P8, **NOVAS}
def bravo(k, v):  # com raiva o corpo entra no golpe: mais inclinado, passada maior, dentes à mostra
    if k in NOVAS or v.get('exp') == 'd': return v
    if k in ('id', 'g0', 'g1'): return {**NOVAS['pu0' if k != 'g1' else 'pu1'], **({'bd': (34, 18, 96, 20), 'be': (52, 14, 80, 20), 'ln': 14 if k == 'g0' else 18} if k != 'id' else {})}
    f = {**v, 'exp': 'G'}
    if k not in ('ro', 'ro2', 'ca'): f['ln'] = f.get('ln', 0) + 7
    return f
P13R = {k: bravo(k, v) for k, v in P13.items()}
GC = {'id': G(bd=(4, 12, 12), be=(4, 12, 12)), **{f'w{i}': p for i, p in enumerate(AND)}, **{f'r{i}': {**p, 'exp': 's'} for i, p in enumerate(COR)}, 'hu': DOR, 'jo': G(**JO1), 'ca': CAI, 'ri': G(ln=-2, hd=-4, bd=(10, 16, 30), be=(10, 16, 30), exp='s'), 'ab0': G(ln=6, bd=(60, 40, 20, -10), be=(60, 40, 20, -10), exp='s', **TR), 'ab1': G(ln=10, hd=6, bd=(66, 40, 10, -10), be=(66, 40, 10, -10), exp='s', **JO2), 'abr': G(ln=20, hd=14, bd=(74, 14, 54, 50), be=(74, 14, 54, 50), exp='d', **JO2), 'abk': G(ln=12, hd=8, bd=(88, 20, 30, 40), be=(88, 20, 30, 40), exp='d', **TR), 'ace0': G(bd=(30, 60, 100, -10), be=(4, 12, 12), exp='s', **TR), 'ace1': G(bd=(30, 76, 70, -20), be=(4, 12, 12), exp='s', **TR), 'car': G(ln=14, hd=18, bd=(58, 6, 20), be=(10, 14, 20), exp='s', **TR), 'mao': G(ln=4, hd=14, bd=(40, 14, 10), be=(4, 12, 12), exp='s', **TR), 'olh': G(hd=-20, bd=(4, 12, 12), be=(4, 12, 12), **TR), 'des': G(ln=26, hd=20, bd=(56, 14, 40), be=(30, 20, 30), pd=(74, 26, 120), pe=(74, 26, 120)), 'sen': G(bd=(34, 8, 50, 6), be=(34, 8, 50, 6), **SE), 'bal': G(ln=-8, bd=(20, 20, 116, 10), be=(20, 20, 116, 10), exp='s', pd=(88, 6, 50), pe=(88, 6, 50)), 'tri': G(ln=4, hd=20, bd=(6, 10, 14), be=(6, 10, 14), exp='d', **TR), 'pux': G(ln=-10, bd=(80, 6, 4), be=(10, 20, 20), exp='G', pd=(30, 9, 20), pe=(-10, 9, 20))}
POS13 = {'l13': P13, 'l13r': P13R, 'l13a': P13, 'cri13': GC, 'mae13': GC}
FO13 = [('lut_l13', ['l13', 'l13r', 'l13a']), ('gente13', ['cri13', 'mae13'])]
def cel13(a): e, L, k = a; return figura(SP13[e], L, POS13[e][k])
def monta13(grava=1):
    F = [[dict(p=list(POS13[E[0]]), e=E), n] for n, E in FO13]
    if not grava: return F
    from multiprocessing import Pool; T = [(e, L, k) for _, E in FO13 for e in E for L in 'bcl' for k in POS13[e]]
    with Pool() as po: A = dict(zip(T, po.map(cel13, T, 12)))
    for n, E in FO13: K = list(POS13[E[0]]); folha([A[e, L, k] for e in E for L in 'bcl' for k in K], len(K), f'../img/{n}.png', W, H)
    return F
if __name__ == '__main__':
    F = monta13(); print([len(f[0]['p']) for f in F]); D = '/tmp/claude-0/s/517855248896/scratchpad/e13/'
    for n, E in FO13:
        a = Image.open(f'../img/{n}.png').convert('RGBA'); K = list(POS13[E[0]]); print(a.size)
        for i0, e in enumerate(E):
            K2 = [k for k in K if n != 'lut_l13' or k in NOVAS or e == 'l13r']; N = 16; R = Image.new('RGBA', (N * W, -(-len(K2) // N) * 3 * 74), (128, 120, 124, 255))
            for i, k in enumerate(K2): [R.alpha_composite(a.crop((K.index(k) * W, (i0 * 3 + j) * H + 6, K.index(k) * W + W, (i0 * 3 + j) * H + H)), (i % N * W, (i // N * 3 + j) * 74)) for j in range(3)]
            R.convert('RGB').save(f'{D}{e}.png')
