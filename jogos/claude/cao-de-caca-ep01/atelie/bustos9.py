# EP 09 — rostos grandes: Brayan da CCA (com máscara, olhos arregalados, máscara abaixada) e dois da ilha.
from bustos7 import *
BCC = {**BRA, 'b': 'cca9', 'c': '#262834', 'col': '#3a4152', 'mask': '#20222c', 'cord': 0, 'ir': 0}
BU9 = {'bcc': BCC, 'bccx': {**BCC, 'arr': 1}, 'bcm': {**BCC, 'mask': None, 'masb': '#20222c'}, 'bcmx': {**BCC, 'mask': None, 'masb': '#20222c', 'arr': 1},
  'il3': dict(pele='#e6bc9e', D=-1, w=19, qx=12, b='jaqueta', c='#4a4048', lap='#6c5c60', cam='#2c2c30', olho='#5c4c3c', sob='#7c4c30', gsob=2.8, cab='curto', h='#7c4c30', barba='#7c4c30', forte=1.04), 'il6': dict(pele='#efc9ae', D=-1, w=18, qx=10.6, b='terno', c='#8c887c', lap='#a8a498', cam='#e8e4d8', grav='#74343c', olho='#5c6470', sob='#6c6870', gsob=2.2, cab='tras', h='#8c8890', forte=.94, olheira=1)}
if __name__ == '__main__':
    G_, F = grava(BU9, 'bustos9'); Z = Image.new('RGBA', (190 * 6, 170 * 3), (58, 62, 86, 255))
    for i, e in enumerate(BU9):
        b = i * 8; fb = i * 39
        for r, (v, ol, so, bo) in enumerate(((1, 0, 0, 0), (2, 1, 1, 2), (0, 0, 2, 3))):
            X, Y = i * 190, r * 170; [Z.alpha_composite(Image.fromarray(q), (X, Y)) for q in (G_[b + 5 + v], G_[b], G_[b + 1 + v])]; [Z.alpha_composite(Image.fromarray(F[k]), (X + FX, Y + FY)) for k in (fb + v * 5 + ol, fb + 15 + v * 3 + so, fb + 24 + v * 5 + bo)]
    Z.resize((Z.width * 2, Z.height * 2), 0).convert('RGB').save(O + 't13/bu9.png')
