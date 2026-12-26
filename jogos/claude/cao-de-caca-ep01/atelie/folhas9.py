# Monta as folhas de bonecos do EP 09 em img/ e devolve a lista para o jogo.
import sys; from lutadores9 import *; from multiprocessing import Pool
FO9 = [('lut_bcc', ['bcc', 'bcm']), ('ilha9g', ['il1', 'il2', 'il3']), ('ilha9h', ['il4', 'il5', 'il6'])]
def monta():
    T = [(e, L, k) for _, E in FO9 for e in E for L in 'bcl' for k in POS9[e]]
    with Pool() as po: A = dict(zip(T, po.map(cel9, T, 24)))
    F = []
    for n, E in FO9: K = list(POS9[E[0]]); folha([A[e, L, k] for e in E for L in 'bcl' for k in K], len(K), f'../img/{n}.png', W, H); F.append([dict(p=K, e=E), n])
    return F
if __name__ == '__main__': print(monta()[0][1])
