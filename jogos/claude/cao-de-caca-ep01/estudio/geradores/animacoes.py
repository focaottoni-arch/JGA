"""Gerador de animações. Cada ação é uma sequência de poses do esqueleto: todo quadro é desenhado de novo, nada é esticado nem girado depois de pronto."""
from .comum import *
from .personagens import figura, ficha, versao, limpa as limpa_p, EXPRESSOES
import elenco18
from elenco18 import mira, solto, DESENHO, nrm
from consulta18 import anda, corre, pisca, SE, DE
from ep16 import passos, natacao

W, H = rig6.W, rig6.H
LADOS = dict(b='Frente', c='Costas', l='Direita', e='Esquerda')
ORDEM = 'bcle'                      # a mesma ordem de direções do motor: baixo, cima, direita, esquerda
JUNTAS = dict(ln=('Inclinar tronco', -60, 90), hd=('Cabeça', -50, 50), tw=('Girar ombros', -40, 40), rl=('Balanço', -20, 20), yw=('Virar corpo', -60, 60), pi=('Deitar', -90, 90), ar=('Altura do chão', -10, 34))
MEMBROS = dict(bd=('Braço direito', ('à frente', 'para o lado', 'cotovelo', 'torção')), be=('Braço esquerdo', ('à frente', 'para o lado', 'cotovelo', 'torção')), pd=('Perna direita', ('à frente', 'para o lado', 'joelho')), pe=('Perna esquerda', ('à frente', 'para o lado', 'joelho')))
LIM = dict(bd=((-120, 190), (-30, 110), (0, 150), (-90, 90)), be=((-120, 190), (-30, 110), (0, 150), (-90, 90)), pd=((-80, 125), (-20, 70), (0, 150)), pe=((-80, 125), (-20, 70), (0, 150)))


# ---------- objetos que vão na mão ----------
def _q(a, d, L): n = np.array([-d[1], d[0]]); return [tuple(a + d * u + n * v) for u, v in L]
def livro(s, a, d, J, pr, **o): k = '#7c3038'; s.pol([(a[0] - 4.6, a[1] - 3), (a[0] + 4.6, a[1] - 3), (a[0] + 5, a[1] + 1.8), (a[0] - 5, a[1] + 1.8)], k); s.pol([(a[0] - 3.8, a[1] - 3.6), (a[0] + 3.8, a[1] - 3.6), (a[0] + 4, a[1] + .4), (a[0] - 4, a[1] + .4)], '#e9dfc4', linha=0, chapado=1); s.lin([(a[0], a[1] - 3.4), (a[0], a[1] + .6)], .8, '#a79480', linha=0)
def celular(s, a, d, J, pr, **o): s.pol(_q(np.array(a), nrm((.25, -1)), [(-1.4, -1.5), (4, -1.5), (4, 1.5), (-1.4, 1.5)]), '#23242e'); s.px(a[0] + .6, a[1] - 2, '#9fd0d8'); s.px(a[0] + .6, a[1] - 1, '#6fa6b4')
def copo(s, a, d, J, pr, **o): s.pol([(a[0] - 1.8, a[1] - 3.6), (a[0] + 1.8, a[1] - 3.6), (a[0] + 1.4, a[1] + 1), (a[0] - 1.4, a[1] + 1)], '#e6dcc4'); s.px(a[0], a[1] - 1.4, '#a03b3e')
def caixa_(s, a, d, J, pr, **o): x, y = a; s.pol([(x - 6, y - 7), (x + 6, y - 7), (x + 6, y + 1.6), (x - 6, y + 1.6)], '#a5713f'); s.lin([(x - 5.4, y - 4), (x + 5.4, y - 4)], .9, '#6e4630', linha=0); s.lin([(x, y - 6.4), (x, y + 1)], 1.6, '#d8b483', linha=0)
def bola(s, a, d, J, pr, **o): x, y = a[0] + d[0] * 2, a[1] + d[1] * 2 + 1; s.eli(x, y, 4, 4, '#c06a30'); s.lin([(x - 3, y), (x + 3, y)], .7, '#4a2418', linha=0); s.lin([(x, y - 3), (x, y + 3)], .7, '#4a2418', linha=0)
def papel(s, a, d, J, pr, **o): x, y = a; s.pol([(x - 2.6, y - 5), (x + 3, y - 5.4), (x + 3.4, y + 1), (x - 2.4, y + 1.2)], '#efe8d2'); [s.lin([(x - 1.4, y - 4 + i * 1.5), (x + 2, y - 4.2 + i * 1.5)], .6, '#9a8f84', linha=0) for i in range(3)]
def mala(s, a, d, J, pr, **o): x, y = a; s.pol([(x - 6, y + 2), (x + 6, y + 2), (x + 6, y + 9.4), (x - 6, y + 9.4)], '#5a3a2c'); s.lin([(x - 5.4, y + 5), (x + 5.4, y + 5)], .8, '#33201c', linha=0); s.lin([(x - 2, y + 2), (x - 2, y), (x + 2, y), (x + 2, y + 2)], .9, '#c8a050', linha=0)
def radio(s, a, d, J, pr, **o): s.pol([(a[0] - 1.6, a[1] - 3.4), (a[0] + 1.6, a[1] - 3.4), (a[0] + 1.6, a[1] + 2), (a[0] - 1.6, a[1] + 2)], '#2a2f38'); s.lin([(a[0] - 1, a[1] - 3), (a[0] - 1, a[1] - 7)], .8, '#8a98a0', linha=0); s.px(a[0] + .6, a[1] - 2, '#c04a40')
def chave_(s, a, d, J, pr, **o): p = np.array(a); s.lin([tuple(p), tuple(p + d * 5)], 1, '#d0a848', linha=1); s.px(*(p + d * 5 + (0, 1.4)), '#d0a848')
DESENHO.update(livro=livro, celular=celular, copo=copo, caixa=caixa_, bola=bola, papel=papel, mala=mala, radio=radio, chave=chave_)
OBJETOS_MAO = dict(livro='Livro', celular='Celular', copo='Copo', caixa='Caixa', bola='Bola', papel='Papel', mala='Mala', radio='Rádio', chave='Chave', lupa='Lupa', esteto='Estetoscópio', termo='Termômetro', lanterna='Lanterna', prancheta='Prancheta')


# ---------- biblioteca de ações ----------
AG = {**DE, 'ln': 24, 'hd': -10, 'pd': (70, 12, 96), 'pe': (44, 10, 104), 'bd': (30, 12, 40, 6), 'be': (34, 12, 44, 6)}       # agachado
def d_(**k): return {**DE, **k}
def com(p, *objs, **k): return {**p, 'objs': [dict(n=n, m=m, dir=list(v) if v else None) for n, m, v in objs], **k}
LIV = ('livro', 'd', (.6, 0, .5)); CEL = ('celular', 'd', (.2, 0, 1)); COP = ('copo', 'd', (.2, 0, 1)); CXA = ('caixa', 'd', (1, 0, 0)); BOL = ('bola', 'd', (.6, 0, -.4)); PAPE = ('papel', 'd', (.5, 0, .6)); PRA = ('prancheta', 'e', (1, 0, 0))

def acoes(sp):
    m = lambda p, **a: mira(sp, p, **a); z = sp.get('z', 1); kid = sp.get('alt', 0) < -1.5; R = lambda f, l, u: (f * z, l * z, u * (.72 if kid else 1) + (sp.get('alt', 0) if not kid else 0)); A = {}
    def poe(i, nome, cat, lados, quadros, fps, loop=1, pes=0): A[i] = dict(id=i, nome=nome, cat=cat, lados=lados, quadros=quadros, fps=fps, repete=loop, pes=pes)
    T = 'bcle'
    poe('parado', 'Parado, respirando', 'Movimento', T, pisca(DE), 5); poe('andando', 'Caminhada', 'Movimento', T, anda(sp, kid), 10); poe('cauteloso', 'Caminhada cautelosa', 'Movimento', T, anda(sp, kid, 1), 7); poe('correndo', 'Corrida', 'Movimento', T, passos(True), 13)
    poe('pulando', 'Salto', 'Movimento', T, corre([(d_(), 2), ({**AG, 'ln': 30, 'bd': (-46, 14, 20, 0), 'be': (-46, 14, 20, 0)}, 2), (d_(ar=9, ln=4, hd=-10, pd=(8, 6, 10), pe=(-6, 6, 14), bd=(130, 16, 26, 0), be=(122, 16, 26, 0)), 1), (d_(ar=17, ln=10, pd=(48, 9, 70), pe=(30, 9, 76), bd=(84, 30, 30, 0), be=(80, 30, 30, 0)), 2), (d_(ar=8, ln=8, pd=(22, 8, 20), pe=(8, 8, 16), bd=(40, 34, 24, 0), be=(40, 34, 24, 0)), 1), ({**AG, 'pd': (52, 12, 70), 'pe': (34, 12, 78)}, 2), (d_(), 1)]), 13, 0)
    poe('agachar', 'Agachar', 'Movimento', T, corre([(d_(), 3), ({**d_(), 'ln': 16, 'pd': (40, 10, 56), 'pe': (22, 9, 60)}, 2), (AG, 1)]), 12, 0); poe('agachado', 'Agachado', 'Movimento', T, pisca(AG), 5)
    poe('subindo', 'Escalar ou subir escada', 'Movimento', 'c', [d_(ln=6, ar=2 + 2 * (i % 4 > 1), pd=(20 + 44 * s, 14, 40 + 60 * s), pe=(20 + 44 * (1 - s), 14, 40 + 60 * (1 - s)), bd=(166 - 50 * s, 16, 20 + 50 * s, 0), be=(116 + 50 * s, 16, 70 - 50 * s, 0)) for i in range(8) for s in [(1 - math.cos(math.tau * i / 8)) / 2]], 8)
    SIT = [(DE, 2), (d_(ln=12, hd=8, pd=(22, 8, 34), pe=(18, 8, 32), bd=(-18, 14, 14, 0), be=(-14, 14, 14, 0)), 2), (d_(ln=30, hd=-8, pd=(62, 10, 74), pe=(58, 10, 72), bd=(-30, 16, 8, 0), be=(20, 12, 40, 6)), 2), ({**SE, 'ln': 14}, 2), (SE, 1)]
    poe('sentar', 'Sentar', 'Sentar e levantar', 'ble', corre(SIT), 11, 0, 1); poe('levantar', 'Levantar', 'Sentar e levantar', 'ble', corre([(SE, 2), ({**SE, 'ln': 30, 'hd': -14, 'bd': (46, 8, 20, 6), 'be': (46, 8, 20, 6)}, 2), (d_(ln=34, hd=-20, pd=(64, 10, 72), pe=(60, 10, 70), bd=(52, 8, 8, 6), be=(50, 8, 8, 6)), 2), (d_(ln=16, hd=-8, pd=(26, 8, 32), pe=(22, 8, 30), bd=(20, 10, 14, 0), be=(18, 10, 14, 0)), 2), (DE, 1)]), 11, 0, 1); poe('sentado', 'Sentado', 'Sentar e levantar', 'ble', pisca(SE), 5, 1, 1)
    g1, g2, g3 = m(d_(exp='f', hd=-3), bd=R(13, 6, 27)), m(d_(exp='n', hd=3), bd=R(11, 9, 23)), m(d_(exp='f', hd=-1, ln=4), bd=R(13, 7, 25), be=R(12, -7, 24)); poe('falando', 'Conversar em pé', 'Conversar', 'ble', corre([(d_(exp='f'), 2), (g1, 2), (g2, 2), (g3, 2)], 1), 8)
    poe('falando_sentado', 'Conversar sentado', 'Conversar', 'ble', corre([({**SE, 'exp': 'f'}, 2), (m({**SE, 'exp': 'f', 'hd': -4}, bd=R(15, 6, 24)), 2), (m({**SE, 'hd': 4}, bd=R(13, 9, 20)), 2)], 1), 8, 1, 1); poe('ouvindo', 'Ouvir, assentindo', 'Conversar', 'ble', corre([(DE, 2), (d_(hd=12, exp='d'), 2), (d_(hd=-2), 2), (d_(hd=9), 2)], 1), 6)
    nega = [d_(yw=18 * math.sin(math.tau * i / 6), hd=4, exp='w' if i % 3 else 'd') for i in range(6)]; poe('negando', 'Dizer não', 'Conversar', 'ble', nega, 8)
    poe('gritando', 'Gritar', 'Conversar', 'ble', corre([(d_(ln=-4, hd=-8), 2), (d_(exp='G', ln=16, hd=-12, bd=(-26, 24, 40, 0), be=(-26, 24, 40, 0)), 2), (d_(exp='G', ln=19, hd=-15, bd=(-30, 26, 46, 0), be=(-30, 26, 46, 0)), 2)], 1), 10)
    for k, nome in EXPRESSOES.items(): jeito = dict(s=dict(hd=-3), w=dict(hd=13, ln=7), a=dict(ln=-7, hd=-8, bd=(48, 18, 74, 8), be=(42, 16, 70, 8)), g=dict(ln=8, bd=(4, 18, 30, 0), be=(4, 18, 30, 0)), G=dict(ln=12, hd=-8), q=dict(hd=5, yw=8), b=dict(hd=15)).get(k, {}); poe('rosto_' + k, 'Rosto: ' + nome.lower(), 'Expressões', 'ble', pisca(d_(**jeito, exp=k), 4), 5)
    poe('nadando', 'Nadar', 'Natação', T, natacao(), 9); poe('boiando', 'Manter-se na superfície', 'Natação', 'ble', [d_(ar=round(1.5 * math.sin(a)), ln=6, hd=-6, pd=(26 * math.sin(a), 12, 34), pe=(-26 * math.sin(a), 12, 34), bd=(56, 62 + 16 * math.cos(a), 34, 0), be=(56, 62 - 16 * math.cos(a), 34, 0)) for a in [math.tau * i / 8 for i in range(8)]], 7)
    poe('mergulho', 'Mergulhar', 'Natação', 'le', corre([(d_(ln=10, bd=(-30, 12, 10, 0), be=(-30, 12, 10, 0)), 2), (d_(ln=40, hd=-20, ar=6, pd=(20, 6, 40), pe=(4, 6, 30), bd=(130, 8, 10, 0), be=(126, 8, 10, 0)), 2), (d_(pi=-60, ar=14, bd=(170, 6, 4, 0), be=(166, 6, 4, 0), pd=(-4, 4, 8), pe=(-10, 4, 12)), 2), (d_(pi=-84, ar=6, hd=-14, bd=(174, 6, 4, 0), be=(170, 6, 4, 0), pd=(2, 4, 8), pe=(-6, 4, 12)), 1)]), 11, 0)
    G = d_(ln=9, tw=10, pd=(26, 10, 26), pe=(-20, 10, 20), bd=(52, 12, 98, 14), be=(62, 10, 92, 14), exp='g'); poe('guarda', 'Guarda de luta', 'Ação arcade', T, pisca(G, 4), 7)
    poe('soco', 'Soco', 'Ação arcade', T, corre([(G, 1), ({**G, 'tw': -24, 'ln': 2, 'bd': (10, 14, 118, 10)}, 1), ({**G, 'tw': 30, 'ln': 17, 'bd': (88, 2, 4, 0), 'pd': (36, 9, 34)}, 2), ({**G, 'tw': 20, 'bd': (70, 8, 60, 8)}, 2), (G, 1)]), 15, 0); poe('chute', 'Chute', 'Ação arcade', 'ble', corre([(G, 1), ({**G, 'pd': (64, 8, 104), 'pe': (-8, 9, 12), 'ln': 2}, 2), ({**G, 'ln': -17, 'pd': (96, 4, 6), 'pe': (-6, 9, 10)}, 2), ({**G, 'pd': (56, 8, 88), 'ln': 0}, 2), (G, 1)]), 14, 0)
    poe('esquiva', 'Esquiva', 'Ação arcade', T, corre([(G, 1), ({**AG, 'ln': 44, 'hd': 4}, 1), ({**AG, 'ln': 62, 'hd': 18, 'pd': (88, 12, 126), 'pe': (74, 12, 122)}, 2), ({**AG, 'ln': 34}, 2), (G, 1)]), 15, 0); poe('dano', 'Levar golpe', 'Ação arcade', T, corre([(d_(exp='z', ln=-16, hd=-20, tw=-16, bd=(40, 34, 40, 0), be=(30, 30, 40, 0), pe=(-22, 9, 24)), 2), (d_(exp='z', ln=10, hd=8, bd=(30, 20, 60, 6), be=(26, 18, 60, 6)), 3), (DE, 1)]), 11, 0)
    poe('caindo', 'Cair', 'Ação arcade', 'ble', corre([(d_(ln=-12, hd=-16, exp='a', bd=(70, 36, 30, 0), be=(64, 34, 30, 0)), 1), (d_(pi=40, ar=3, exp='z', pd=(40, 10, 30), pe=(20, 10, 40), bd=(90, 40, 20, 0), be=(80, 40, 20, 0)), 2), (d_(pi=82, ar=-1, exp='d', pd=(12, 12, 16), pe=(4, 14, 10), bd=(30, 50, 20, 0), be=(24, 50, 20, 0)), 2), (d_(pi=84, ar=-2, exp='d', pd=(4, 12, 8), pe=(2, 14, 6), bd=(16, 46, 16, 0), be=(12, 48, 16, 0)), 1)]), 12, 0)
    ar1 = m(d_(ln=-6, hd=-6, tw=-22, pd=(16, 9, 16), pe=(-18, 9, 14)), bd=R(-10, 9, 34)); poe('arremesso', 'Arremessar', 'Ação arcade', 'ble', corre([(com(m(d_(), bd=R(10, 5, 22)), BOL), 2), (com(ar1, BOL), 2), (d_(tw=24, ln=20, hd=-6, bd=(112, 4, 6, 0), be=(-20, 16, 30, 0), pd=(26, 9, 24), pe=(-16, 9, 22)), 2), (d_(ln=12, tw=12, bd=(46, 6, 10, 0)), 2), (DE, 1)]), 13, 0)
    dr1, dr2 = m(d_(ln=16, hd=-14, pd=(28, 10, 34), pe=(-10, 10, 26)), bd=R(12, 7, 20)), m(d_(ln=18, hd=-14, pd=(28, 10, 36), pe=(-10, 10, 28)), bd=R(13, 7, 13)); poe('drible', 'Quicar a bola', 'Ação arcade', 'ble', corre([(com(dr1, BOL), 3), (com(dr2, BOL), 3)], 1), 12)
    sh = lambda u, f, **k: m(d_(**k), bd=R(f, 3, u), be=R(f - 1, -3, u - 1)); poe('cesta', 'Arremesso de basquete', 'Ação arcade', 'blec', corre([(com(sh(20, 11, ln=10, pd=(30, 9, 40), pe=(20, 9, 40)), BOL), 2), (com(sh(38, 9, hd=-14), BOL), 2), (com(sh(43, 9, hd=-20, ar=6), BOL), 1), (sh(42, 13, hd=-18, ar=8), 2), (sh(34, 13, hd=-10), 2), (DE, 1)]), 12, 0)
    pg, pc = m(d_(ln=48, hd=-8, pd=(44, 10, 60), pe=(24, 10, 58)), bd=R(17, 4, 8)), m(d_(ln=5, hd=6, exp='b'), bd=R(12, 3, 20), be=R(12, -3, 20))
    poe('pegar', 'Pegar do chão', 'Usar objetos', 'ble', corre([(DE, 2), (pg, 2), (com(pg, CXA), 2), (com(pc, CXA), 1)]), 9, 0); poe('carregar', 'Andar carregando', 'Usar objetos', T, [com({**q, 'bd': pc['bd'], 'be': pc['be'], 'hd': 0}, CXA) for q in anda(sp, kid)], 9); poe('colocar', 'Colocar no chão', 'Usar objetos', 'ble', corre([(com(pc, CXA), 2), (com(pg, CXA), 2), (pg, 2), (DE, 1)]), 9, 0)
    lr = m(d_(hd=14, exp='b', ln=4), bd=R(11, 2, 24), be=R(11, -2, 24)); poe('lendo', 'Ler', 'Usar objetos', 'ble', [com(q, LIV) for q in pisca(lr, 6)] + [com({**lr, 'be': (lr['be'][0] + 12, *lr['be'][1:])}, LIV), com(lr, LIV)], 6)
    ce = m(d_(hd=14, exp='b', ln=3), bd=R(11, 4, 25)); poe('celular', 'Olhar o celular', 'Usar objetos', 'ble', [com(q, CEL) for q in pisca(ce, 6)], 6); tf = m(d_(hd=3, exp='f', bd=(70, 10, 120, 10)), bd=R(4, 7.5, 34)); poe('telefone', 'Falar ao telefone', 'Usar objetos', 'ble', corre([(com(tf, CEL), 2), (com({**tf, 'exp': 'n', 'hd': 6}, CEL), 2), (com({**tf, 'hd': -2}, CEL), 2)], 1), 7)
    b1, b2 = m(d_(), bd=R(11, 4, 22)), m(d_(hd=-16, exp='d', ln=-4), bd=R(8, 2, 32)); poe('bebendo', 'Beber', 'Usar objetos', 'ble', corre([(com(b1, COP), 3), (com(b2, COP), 4), (com(b1, COP), 2)], 0), 8); es = lambda f, u: com(m(d_(hd=17, exp='b', ln=6), bd=R(f, 3, u), be=R(11, -4, 20)), PRA); poe('escrevendo', 'Escrever na prancheta', 'Usar objetos', 'ble', [es(11, 24), es(12.5, 23.6), es(14, 23.4), es(12, 22), es(13.5, 21.8), es(12.4, 23)], 8)
    lu = lambda f, u, **k: com(m(d_(ln=20, hd=8, exp='b', pd=(12, 9, 14), pe=(-12, 9, 10), **k), bd=R(f, 3, u), be=R(7, -5, 18)), ('lupa', 'd', (.9, 0, -.35))); poe('investigando', 'Examinar com a lupa', 'Usar objetos', 'ble', corre([(lu(15, 24), 2), (lu(17, 21), 2), (lu(18, 25), 2)], 1), 7); la = lambda f, u, dz: com(m(d_(ln=5, exp='g'), bd=R(f, 4, u)), ('lanterna', 'd', (1, 0, dz))); poe('lanterna', 'Iluminar com a lanterna', 'Usar objetos', 'ble', corre([(la(13, 25, 0), 3), (la(13, 28, .3), 3), (la(13, 22, -.35), 3)], 1), 7)
    tc = lambda l, u: m(d_(hd=10, exp='b', ln=8), bd=R(13, 3 + l, u), be=R(13, -3 + l, 47 - u)); poe('digitando', 'Digitar', 'Usar objetos', 'blec', [tc(0, 23), tc(.6, 24), tc(0, 22.6), tc(-.6, 24), tc(.4, 23), tc(0, 24.2)], 11); em = d_(ln=30, hd=-14, pd=(34, 9, 30), pe=(-26, 9, 12)); poe('empurrando', 'Empurrar', 'Usar objetos', T, [m({**em, 'pd': (34 * math.cos(a), 9, 26 + 16 * math.sin(a)), 'pe': (-34 * math.cos(a), 9, 26 - 16 * math.sin(a))}, bd=R(16, 4, 25), be=R(16, -4, 25)) for a in [math.tau * i / 8 for i in range(8)]], 8)
    dg = m(d_(ln=8), bd=R(17, 2, 24)); poe('entregar', 'Entregar algo', 'Com outra pessoa', 'ble', corre([(com(m(d_(), bd=R(8, 5, 20)), PAPE), 3), (com(dg, PAPE), 4), (dg, 2), (DE, 1)]), 9, 0); poe('aperto', 'Aperto de mão', 'Com outra pessoa', 'ble', corre([(DE, 3), (dg, 1), (m(d_(ln=9), bd=R(17, 2, 26)), 1), (m(d_(ln=9, exp='s'), bd=R(17, 2, 22)), 1), (m(d_(ln=9, exp='s'), bd=R(17, 2, 25)), 1), (dg, 2), (DE, 1)]), 9, 0)
    poe('ombro', 'Mão no ombro', 'Com outra pessoa', 'ble', corre([(DE, 3), (m(d_(ln=5, hd=3), bd=R(17, 3, 30)), 4), (m(d_(ln=5, hd=5, exp='d'), bd=R(17, 3, 30)), 3), (DE, 1)]), 8, 0); poe('abraco', 'Abraço', 'Com outra pessoa', 'ble', corre([(DE, 3), (d_(ln=6, bd=(78, 30, 20, 0), be=(74, 30, 20, 0)), 2), (m(d_(ln=12, hd=12, exp='d'), bd=R(13, -2, 26), be=R(13, 2, 23)), 6), (d_(ln=6, bd=(70, 28, 20, 0), be=(66, 28, 20, 0)), 2), (DE, 1)]), 9, 0)
    poe('ac_acenar', 'Acenar', 'Com outra pessoa', 'ble', [d_(exp='s', bd=(150, 34 + 14 * math.sin(math.tau * i / 6), 30, 0)) for i in range(6)], 9); poe('apontar', 'Apontar', 'Cinematográficas', T, corre([(DE, 3), (d_(ln=4, bd=(92, 3, 2, 0), hd=-2, exp='g'), 4), (d_(ln=6, bd=(90, 3, 2, 0), exp='g'), 1)]), 11, 0)
    kn = d_(ln=10, hd=16, pd=(8, 9, 98), pe=(8, 9, 98), bd=(10, 10, 20, 0), be=(10, 10, 20, 0), exp='w'); poe('ajoelhar', 'Cair de joelhos', 'Cinematográficas', 'ble', corre([(DE, 1), (d_(ln=16, hd=10, pd=(30, 9, 64), pe=(24, 9, 60)), 2), (kn, 3), ({**kn, 'ln': 18, 'hd': 22}, 1)]), 9, 0); poe('ajoelhado', 'De joelhos', 'Cinematográficas', 'ble', pisca({**kn, 'ln': 18, 'hd': 22}), 4)
    poe('olhar_ceu', 'Olhar para cima', 'Cinematográficas', T, corre([(DE, 3), (d_(ln=-7, hd=-27), 5), (d_(ln=-8, hd=-29, exp='d'), 2), (d_(ln=-7, hd=-27), 1)]), 7, 0); poe('pensando', 'Pensar', 'Cinematográficas', 'ble', pisca(m(d_(hd=9, bd=(60, 6, 110, 10)), bd=R(7, 1.5, 28.5), be=R(6, 4, 19))), 5)
    cr = m(d_(ln=-2), bd=R(7, -4, 25), be=R(7.6, 4, 23)); poe('bracos', 'Braços cruzados', 'Cinematográficas', 'blec', pisca(cr), 5); fc = m(d_(ln=10, hd=20, exp='d', bd=(70, 8, 120, 10), be=(70, 8, 120, 10)), bd=R(9, 3, 31), be=R(9, -3, 31)); poe('chorando', 'Mãos no rosto', 'Cinematográficas', 'ble', corre([(fc, 2), ({**fc, 'ln': 14, 'hd': 24}, 2), ({**fc, 'ln': 9}, 2)], 1), 7)
    poe('virar', 'Virar para trás', 'Cinematográficas', 'ble', corre([(DE, 2), (d_(yw=24, hd=-2), 2), (d_(yw=46, tw=12), 4), (d_(yw=46, tw=12, exp='q'), 2)]), 9, 0); poe('esfregar', 'Coçar a nuca', 'Cinematográficas', 'ble', [m(d_(hd=9, exp='s', bd=(120, 40, 120, 0)), bd=R(-4, 4 + (i % 2), 34 + (i % 3) * .7)) for i in range(6)], 8)
    poe('deitado', 'Deitado', 'Cinematográficas', 'ble', pisca(d_(pi=84, ar=-2, exp='d', pd=(4, 9, 8), pe=(2, 10, 6), bd=(8, 16, 10, 0), be=(6, 16, 10, 0)), 4), 3); poe('dancando', 'Comemorar', 'Cinematográficas', 'ble', [d_(ar=4 * abs(math.sin(a)), exp='s', rl=6 * math.cos(a), bd=(158, 20 + 10 * math.sin(a), 24, 0), be=(158, 20 - 10 * math.sin(a), 24, 0), pd=(10, 10, 14 + 14 * abs(math.cos(a))), pe=(-4, 10, 14 + 14 * abs(math.cos(a)))) for a in [math.tau * i / 8 for i in range(8)]], 10)
    return A


BASICAS = ['parado', 'andando', 'correndo', 'falando']           # todo personagem exportado leva estas
_g = {}
def acoes_de(cfg):
    sp = ficha(cfg); k = chave(sp.get('z'), sp.get('alt'))
    if k not in _g: _g[k] = acoes(sp); len(_g) > 12 and _g.pop(next(iter(_g)))
    return sp, _g[k]
def lista(): return [dict(id=a['id'], nome=a['nome'], cat=a['cat'], lados=a['lados'], fps=a['fps'], repete=a['repete'], n=len(a['quadros'])) for a in acoes_de({})[1].values()]


def limpa_pose(p):
    o = {}
    for k, (_, a, b) in JUNTAS.items():
        if k in p: o[k] = round(num(p[k], a, b, 0), 1)
    for k, L in LIM.items():
        if k in p: v = list(p[k]) + [0] * 4; o[k] = [round(num(v[i], *L[i], 0), 1) for i in range(len(L))]
    o['exp'] = p.get('exp', 'n') if p.get('exp', 'n') in list(EXPRESSOES) + ['z'] else 'n'
    if p.get('objs'): o['objs'] = [dict(n=q['n'], m='e' if q.get('m') == 'e' else 'd', dir=[num(v, -1, 1, 0) for v in q['dir']][:3] if q.get('dir') else None) for q in p['objs'][:3] if q.get('n') in DESENHO]
    return o
def limpa(cfg):
    """animação editável: {nome, lados, fps, repete, pes, quadros:[pose]}"""
    c = cfg or {}; q = [limpa_pose(p) for p in (c.get('quadros') or [])[:32] if isinstance(p, dict)] or [limpa_pose(DE)]
    return dict(nome=str(c.get('nome') or 'Animação')[:40], base=str(c.get('base') or ''), lados=''.join(l for l in ORDEM if l in (c.get('lados') or 'l')) or 'l', fps=int(num(c.get('fps'), 1, 24, 8)), repete=int(bool(c.get('repete', 1))), pes=int(bool(c.get('pes'))), quadros=q)
def abre(acao, cfg):
    """ação pronta -> animação editável, com as poses calculadas para este corpo"""
    a = acoes_de(cfg)[1][acao]; return limpa(dict(a, base=acao))
def passagem(a, b, k=.5): return limpa_pose(solto({q: tuple(v) if isinstance(v, list) and q != 'objs' else v for q, v in a.items()}, {q: tuple(v) if isinstance(v, list) and q != 'objs' else v for q, v in b.items()}, k))
def mao(cfg, pose, braco, f, l, u): p = mira(ficha(cfg), {k: tuple(v) if isinstance(v, list) and k != 'objs' else v for k, v in pose.items()}, **{braco: (f, l, u)}); return limpa_pose(p)


def desenha(cfg, anim, ajustes=None):
    """{lado: [quadros numpy]}. ajustes: {'l-3': imagem retocada à mão} troca o quadro desenhado"""
    sp = ficha(cfg); a = anim if 'quadros' in anim else acoes_de(cfg)[1][anim['id']]; o = {}
    for l in a['lados']: o[l] = [np.asarray(ajustes[f'{l}-{i}'].convert('RGBA')) if ajustes and f'{l}-{i}' in ajustes else figura(sp, l, p, a.get('pes')) for i, p in enumerate(a['quadros'])]
    return o
def tira(q, fundo=None): im = Image.new('RGBA', (W * len(q), H), fundo or (0, 0, 0, 0)); [im.alpha_composite(Image.fromarray(np.ascontiguousarray(f)), (i * W, 0)) for i, f in enumerate(q)]; return im


def folha(cfg, lista_acoes, nome):
    """folha no formato do motor: células recortadas, SPRITES16 (ação -> arquivo, quadros, linha) e RECORTE16. lista_acoes: [(id, animação, ajustes)]"""
    linhas, S, F = [], {}, {}
    for i, a, aj in lista_acoes:
        d = desenha(cfg, a, aj); prim = d[next(iter(d))]; S[i] = [nome, len(prim), len(linhas)]; F[i] = [a['fps'], a.get('repete', 1)]
        for l in ORDEM: linhas.append(d.get(l) or (d['l'] if l in 'be' and 'l' in d else prim))
    todos = np.stack([f for l in linhas for f in l]); m = todos[..., 3].max(0) > 0; ys, xs = np.where(m); x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1; col = max(map(len, linhas))
    im = Image.new('RGBA', ((x1 - x0) * col, (y1 - y0) * len(linhas)))
    for j, l in enumerate(linhas): [im.paste(Image.fromarray(np.ascontiguousarray(f[y0:y1, x0:x1])), (k * (x1 - x0), j * (y1 - y0))) for k, f in enumerate(l)]
    return im, S, [x0, y0, x1 - x0, y1 - y0], F
