# Exporta as folhas de desenho usadas pelo jogo.
import json, herois, icones, monstros, chibi; from pixel import *
ORD = ['luma', 'taro', 'bia', 'pipo', 'nina', 'ze', 'goro', 'cicuta', 'raiko', 'cacau', 'neko', 'tuca', 'ignis', 'hana', 'kage', 'cofre', 'akari', 'yumi', 'tic', 'ossa', 'nulo', 'sol', 'kaizen', 'kryon', 'chronos', 'razek', 'caos', 'breu', 'pavio', 'brigida', 'corvino', 'isolda', 'mirra', 'valete']; PL = dict(brigida=chibi.PELE2, valete=chibi.PELE3, cacau='#b87850', kryon='#c08058', chronos='#9c6444', breu=chibi.PELE3, caos=chibi.PELE3, pavio=chibi.PELE3, ossa='#f0e8f4', nulo='#c8a8d8', sol=chibi.PELE3); L = []
for n in ORD:
    for e in (0, 1):
        for i in range(5): s = chibi.Chibi(i, PL.get(n, chibi.PELE)); herois.G[n](s, e); L.append(s.fim())
folha(L, 10, '../img/herois.png', 56, 56); L = []
for f in monstros.B.values():
    for i in range(4): s = monstros.Bicho(i); f(s); L.append(s.fim())
folha(L, 4, '../img/bichos.png', 36, 36); L = []
for f in monstros.C.values():
    for i in range(4): s = monstros.Chefe(i); f(s); L.append(s.fim())
folha(L, 4, '../img/chefes.png', 96, 96); L = []
for f in icones.I.values(): s = Des(16, 16); s.lim = 100; f(s); L.append(s.fim())
folha(L, 20, '../img/icones.png', 16, 16); import guardiao, gelo; guardiao.exporta(); gelo.exporta(); [m.exporta() for m in (herois.cronos, herois.vitral, herois.parque, herois.porcelana, herois.fornalha, herois.turma)]
print(list(monstros.B), list(monstros.C), list(icones.I))
