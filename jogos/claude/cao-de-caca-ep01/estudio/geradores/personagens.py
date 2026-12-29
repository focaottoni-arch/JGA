"""Gerador de personagens. A ficha (nome, idade, cabelo, roupa...) vira as opções do molde oficial rig6; o que o molde não tem é desenhado aqui."""
from .comum import *
import elenco18
from elenco18 import jaleco, varios, preso, DESENHO

W, H, CX, PE = rig6.W, rig6.H, rig6.CX, rig6.PE
IDADES = {  # z = largura do corpo, alt = comprimento dos membros, zc = cabeça
    'crianca': ('Criança', dict(z=.80, alt=-3.1, zc=1.0)), 'pre': ('Pré-adolescente', dict(z=.86, alt=-1.9, zc=1.0)), 'adolescente': ('Adolescente', dict(z=.92, alt=-.75, zc=.98)),
    'jovem': ('Jovem', dict(z=.97, alt=.25, zc=.97)), 'adulto': ('Adulto', dict(z=1.04, alt=.4, zc=1.0)), 'idoso': ('Idoso', dict(z=.99, alt=.1, zc=1.02))}
CABELOS = dict(curto='Curto', franja='Franja', preso='Preso para trás', crespo='Crespo', solto='Bagunçado', moica='Moicano', raspado='Raspado', topete='Topete', chanel='Na altura do queixo', longo='Longo', rabo='Rabo de cavalo', coque='Coque', trancas='Tranças', black='Black power', careca='Careca')
ROUPAS = dict(camiseta='Camiseta', regata='Regata', moletom='Moletom', jaqueta='Jaqueta', terno='Terno', jaleco='Jaleco', uniforme='Uniforme com colete', detento='Uniforme de detento', escolar='Uniforme escolar', social='Camisa social', kimono='Quimono', sobretudo='Sobretudo', vestido='Vestido', agasalho='Agasalho esportivo')
BAIXO = dict(calca='Calça', cargo='Calça cargo', bermuda='Bermuda', saia='Saia')
CALCADOS = dict(sapato='Sapato', bota='Bota', tenis='Tênis', descalco='Descalço')
ACESSORIOS = dict(oculos='Óculos', escuros='Óculos escuros', bone='Boné', touca='Touca', bucket='Chapéu bucket', faixa='Faixa na testa', fone='Fone de ouvido', mascara='Máscara cirúrgica', brinco='Brinco', cicatriz='Cicatriz', sardas='Sardas', bigode='Bigode', barba='Barba', bracadeira='Braçadeira', relogio='Relógio', luvas='Luvas', curativo='Curativo na mão', cinto='Cinto', mochila='Mochila', cracha='Crachá', cachecol='Cachecol', gravata='Gravata', colar='Colar', bolsa='Bolsa de lado')
EXPRESSOES = dict(n='Neutro', s='Sorriso', f='Falando', b='Olhando para baixo', w='Triste', a='Susto', g='Bravo', G='Gritando', d='Olhos fechados', q='Desconfiado')
JEITOS = dict(calmo=('Calmo', {}), confiante=('Confiante', dict(ln=-3, hd=-3)), timido=('Tímido', dict(ln=5, hd=9)), cansado=('Cansado', dict(ln=9, hd=12)), tenso=('Tenso', dict(ln=6, hd=-4)), alegre=('Alegre', dict(ln=-2, hd=-5)))
PELES = ['#f0ccb2', '#e6ae8c', '#cf9d7c', '#c08a63', '#a9704c', '#8a5a40', '#6b4432']
CORES_CABELO = ['#241f26', '#35271f', '#5a3c2c', '#7c5638', '#a8793e', '#d3a44e', '#8c3f2c', '#75665a', '#b9b6ae', '#ebe9dc']
PADRAO = dict(nome='Sem nome', idade='adulto', altura=0, corpo=0, pele='#cf9d7c', cabelo=dict(tipo='curto', cor='#35271f', volume=1), olhos='#4c3828', roupa=dict(tipo='camiseta', cor='#4c6672', detalhe='#c8ccc4'), baixo=dict(tipo='calca', cor='#363a46'), calcado=dict(tipo='sapato', cor='#26222a'), acessorios={}, jeito='calmo', sobrio=True, versoes=[])
MODELOS = {   # pontos de partida: roupas e acessórios que combinam entre si
    'estudante': ('Estudante', dict(idade='adolescente', roupa=dict(tipo='escolar', cor='#e2dfd2', detalhe='#7c3038'), baixo=dict(tipo='calca', cor='#343b52'), calcado=dict(tipo='tenis', cor='#c8c4ba'), acessorios=dict(mochila='#7c3038'))),
    'cientista': ('Cientista', dict(idade='adulto', roupa=dict(tipo='jaleco', cor='#dfe3dc', detalhe='#466069'), baixo=dict(tipo='calca', cor='#4c515e'), acessorios=dict(oculos='#39424a', cracha='#4d8f86'))),
    'guarda': ('Guarda', dict(idade='adulto', corpo=.4, roupa=dict(tipo='uniforme', cor='#41606b', detalhe='#4e6269'), baixo=dict(tipo='cargo', cor='#313e4b'), calcado=dict(tipo='bota', cor='#26222a'), acessorios=dict(bone='#425962', cinto='#2a2a33'))),
    'detento': ('Detento', dict(idade='adulto', roupa=dict(tipo='detento', cor='#a67553', detalhe='#4f473d'), baixo=dict(tipo='calca', cor='#74614f'))),
    'executivo': ('Executivo', dict(idade='adulto', roupa=dict(tipo='terno', cor='#2f323e', detalhe='#8c3038'), baixo=dict(tipo='calca', cor='#292b35'), calcado=dict(tipo='sapato', cor='#17151a'))),
    'detetive': ('Detetive', dict(idade='adulto', roupa=dict(tipo='sobretudo', cor='#8a6d4c', detalhe='#d8cdb4'), baixo=dict(tipo='calca', cor='#3a3a42'), acessorios=dict(gravata='#5b2f35'))),
    'atleta': ('Atleta', dict(idade='jovem', altura=.4, roupa=dict(tipo='agasalho', cor='#7a3038', detalhe='#e2ddcf'), baixo=dict(tipo='bermuda', cor='#2f3444'), calcado=dict(tipo='tenis', cor='#d8d4ca'), acessorios=dict(faixa='#e2ddcf'))),
    'pescador': ('Pescador', dict(idade='idoso', roupa=dict(tipo='moletom', cor='#4c6058', detalhe='#c8b48a'), baixo=dict(tipo='calca', cor='#4a4a44'), calcado=dict(tipo='bota', cor='#6b5a34'), acessorios=dict(touca='#3d4c5c', barba='#a9a59b'))),
    'morador': ('Morador', dict(idade='jovem', roupa=dict(tipo='jaqueta', cor='#53604a', detalhe='#cfc8b4'), baixo=dict(tipo='calca', cor='#3b465c'), calcado=dict(tipo='tenis', cor='#a29a8e'))),
    'medica': ('Equipe médica', dict(idade='adulto', cabelo=dict(tipo='coque', cor='#35271f', volume=1), roupa=dict(tipo='jaleco', cor='#dfe3dc', detalhe='#4d8f86'), baixo=dict(tipo='calca', cor='#4d7f7c'), acessorios=dict(mascara='#a9cbc8', cracha='#c8ccc4')))}


def limpa(cfg):
    """completa a ficha e recusa o que não existe"""
    c = json.loads(json.dumps({**PADRAO, **(cfg or {})})); c['nome'] = str(c['nome']).strip()[:40] or 'Sem nome'; c['idade'] = c['idade'] if c['idade'] in IDADES else 'adulto'; c['altura'] = num(c['altura'], -1, 1, 0); c['corpo'] = num(c['corpo'], -1, 1, 0); c['pele'] = cor(c['pele'], PADRAO['pele']); c['olhos'] = cor(c['olhos'], PADRAO['olhos']); c['jeito'] = c['jeito'] if c['jeito'] in JEITOS else 'calmo'
    for k, tab in (('cabelo', CABELOS), ('roupa', ROUPAS), ('baixo', BAIXO), ('calcado', CALCADOS)):
        d = {**PADRAO[k], **(c[k] if isinstance(c[k], dict) else {})}; d['tipo'] = d['tipo'] if d['tipo'] in tab else PADRAO[k]['tipo']; d['cor'] = cor(d['cor'], PADRAO[k]['cor']); c[k] = d
    c['roupa']['detalhe'] = cor(c['roupa'].get('detalhe'), '#c8ccc4'); c['cabelo']['volume'] = num(c['cabelo'].get('volume'), 0, 2, 1)
    c['acessorios'] = {k: cor(v, '#39424a') for k, v in (c['acessorios'] or {}).items() if k in ACESSORIOS}; c['versoes'] = [v for v in (c['versoes'] or []) if isinstance(v, dict)][:12]; return c


def junta(cfg, muda):
    o = json.loads(json.dumps(cfg))
    for k, v in (muda or {}).items(): o[k] = {**o[k], **v} if isinstance(v, dict) and isinstance(o.get(k), dict) and k != 'acessorios' else v
    return o


def versao(cfg, i):
    """i = 0 é o personagem principal; as outras mudam só o que está em versoes[i-1]['muda']"""
    c = limpa(cfg); return c if not i else limpa({**junta(c, c['versoes'][i - 1].get('muda')), 'versoes': []})


def ficha(cfg):
    """ficha do estúdio -> opções do rig6"""
    c = limpa(cfg); K = sobria if c['sobrio'] else (lambda v, t=0: v); b = IDADES[c['idade']][1]; ac = {k: K(v) for k, v in c['acessorios'].items()}; ro, ba, ca, cab = c['roupa'], c['baixo'], c['calcado'], c['cabelo']; roupa, det, calca, sap = K(ro['cor']), K(ro['detalhe']), K(ba['cor']), K(ca['cor']); hc = K(cab['cor'], .7)
    s = dict(estudio=1, pele=c['pele'], olho=c['olhos'], h=None if cab['tipo'] == 'careca' else hc, tipo=cab['tipo'], vol=.35 + cab['volume'] * .75, sob=mistura(hc, '#1a1420', .45), z=b['z'] * (1 + c['corpo'] * .11), alt=b['alt'] + c['altura'] * 1.15, zc=b['zc'], c=roupa, manga=roupa, ante=roupa, pn=calca, sap=sap, roupa_cobre=1, ac=ac, extra=[], jeito=dict(JEITOS[c['jeito']][1]))
    if c['idade'] == 'idoso': s['rugas'] = 1; s['jeito']['ln'] = s['jeito'].get('ln', 0) + 5; s['jeito']['hd'] = s['jeito'].get('hd', 0) + 3
    t = ro['tipo']; cl = lambda k: mistura(roupa, '#fff6e0', k); es = lambda k: mistura(roupa, '#1a1024', k)
    if t == 'camiseta': s.update(ante=s['pele'], mboca=3.0, cinto=es(.5) if 'cinto' in ac else None, est='peito', det=det)
    elif t == 'regata': s.update(manga=s['pele'], ante=s['pele'], est='regata', det=det)
    elif t == 'moletom': s.update(manga=cl(.05), ante=cl(.05), gola_alta=es(.16), aba=True, barra_aba=.2, est='bolso', det=det)
    elif t == 'jaqueta': s.update(manga=es(.12), ante=es(.12), aba=True, barra_aba=.12, est='ziper', det=det, punho=es(.4))
    elif t == 'terno': s.update(terno=1, camisa='#dcd9ce', grav=det, lap=cl(.14), aba=True, barra_aba=.42)
    elif t == 'jaleco': s.update(ante=es(.06), terno=1, camisa=mistura(det, '#dfe6e4', .45), grav=det, lap=es(.2), longo=1)
    elif t == 'sobretudo': s.update(manga=es(.06), ante=es(.06), terno=1, camisa=det, grav=ac.get('gravata', es(.5)), lap=cl(.16), longo=1)
    elif t == 'uniforme': s.update(manga=es(.08), ante=es(.12), col9=det)
    elif t == 'detento': s.update(manga=es(.1), ante=es(.16), aba=True, barra_aba=.3, cinto=det, est='numero', det=mistura(roupa, '#f2e6c8', .6))
    elif t == 'escolar': s.update(ante=s['pele'], mboca=3.0, aba=True, barra_aba=.12, est='escolar', det=det)
    elif t == 'social': s.update(est='botoes', det=es(.42), cinto=es(.72), punho=cl(.3))
    elif t == 'kimono': s.update(gi=cl(.36), aba=True, barra_aba=.5, cinto=det)
    elif t == 'vestido': s.update(ante=s['pele'], est='peito', det=det); ba = {**ba, 'tipo': 'saia'}; s['pn'] = s['pele']; s['saia'] = (roupa, 1.12)
    elif t == 'agasalho': s.update(est='listra', det=det, risca=det, gola_alta=det)
    if ba['tipo'] == 'cargo': s['cargo'] = mistura(calca, '#fff6e0', .1)
    elif ba['tipo'] == 'bermuda': s.update(short=1, canela=s['pele'], barra=mistura(calca, '#1a1024', .3))
    elif ba['tipo'] == 'saia' and t != 'vestido': s['saia'] = (calca, .92); s['pn'] = mistura(calca, '#1a1024', .55)
    if ca['tipo'] == 'bota': s['bota'] = 1
    elif ca['tipo'] == 'descalco': s['sap'] = s['pele']
    if 'bracadeira' in ac: s['braca'] = ac['bracadeira']
    if 'cinto' in ac: s['cinto'] = ac['cinto']
    if 'curativo' in ac: s['gaze'] = ac['curativo']; s['gazl'] = 'd'
    if 'luvas' in ac: s['luv9'] = ac['luvas']
    if 'bone' in ac: s['bone'] = ac['bone']
    if 'escuros' in ac: s['oculos'] = 1
    if 'barba' in ac: s['barba'] = ac['barba']
    if 'mascara' in ac: s['mask'] = ac['mascara']
    if 'faixa' in ac: s['faixa_'] = ac['faixa']
    if 'gravata' in ac and t in ('social', 'escolar', 'camiseta'): s['grav_solta'] = ac['gravata']
    return {k: v for k, v in s.items() if v is not None or k == 'h'}


# ---------- cabeça: cabelos e acessórios que o molde não tem ----------
CAB = rig6.cabeca
esc, cla = rig6.esc, rig6.cla
def cabeca_est(s, x, y, sp, vis, ro, ex):
    if not sp.get('estudio'): return CAB(s, x, y, sp, vis, ro, ex)
    tp = sp.get('tipo', 'curto'); h = sp.get('h'); ac = sp['ac']; m = -1 if vis == 'e' else 1; c, n = math.cos(math.radians(ro)), math.sin(math.radians(ro)); R = 6.7 * sp.get('zc', 1); lado = vis in 'le'; pl = sp['pele']; v = sp.get('vol', .8)
    P = lambda l: [(x + a * m * c - b * n, y + a * m * n + b * c) for a, b in l]; px = lambda a, b, k: s.px(*P([(a, b)])[0], k); pol = lambda l, k, **o: s.pol(P(l), k, **o); lin = lambda l, e, k, **o: s.lin(P(l), e, k, **{'linha': 0, **o})
    velho = tp in ('curto', 'franja', 'preso', 'crespo', 'moica', 'solto'); base = {**sp, 'tipo': tp if velho else 'curto'}
    atras = {}
    if h and tp in ('longo', 'trancas', 'rabo'):   # parte do cabelo que fica atrás da cabeça
        comp = R + 7.5
        if tp == 'longo' and vis != 'c': (pol([(-R - .6, -4), (3, -R), (1.4, 2), (-.6, comp - 2), (-3.4, comp), (-R - 1.4, comp - 1.6), (-R - 1, 2)], h) if lado else pol([(-R - 1, -3), (R + 1, -3), (R + 1.4, comp - 3), (R - 1, comp), (-R + 1, comp), (-R - 1.4, comp - 3)], h))
        if tp == 'rabo' and vis != 'c': lin([(-R + 1, -4), (-R - 3.4, -2.4), (-R - 3.6, 4), (-R - 1.6, comp)], [4.2, 1.6], h, linha=1) if lado else lin([(R - 1, -4), (R + 2, 1), (R + .6, comp - 2)], [3, 1.4], h, linha=1)
    if tp in ('black', 'raspado', 'chanel', 'longo', 'topete', 'rabo', 'coque', 'trancas') and h:
        base['h'] = h; base['vol'] = min(v, .5) if tp in ('raspado', 'topete') else v
        if tp == 'raspado': base['h'] = None
        if tp in ('rabo', 'coque', 'trancas'): base['tipo'] = 'preso'
    if h and tp == 'coque': s.eli(*P([(-R + .4, -5.8) if lado else (0, -R - 2)])[0], 4.2, 3.9, h)
    CAB(s, x, y, base, vis, ro, ex)
    if h:
        luz = cla(h, .32); som_ = esc(h, .34)
        if tp == 'raspado':
            k = mistura(pl, h, .55); pol([(-R, .4), (-R, -4), (-3.6, -R + .1), (3.6, -R + .1), (R, -4), (R, .4), (4, 3.4), (-4, 3.4)] if vis == 'c' else [(R - 1, -3), (3, -R + .3), (-3.6, -R + .1), (-R, -3), (-R + .2, 1), (-4, 3), (-2.6, -.6), (0, -3.4), (3.4, -4)] if lado else [(-R, -.6), (-R + .2, -4), (-3.6, -R + .1), (3.6, -R + .1), (R - .2, -4), (R, -.6), (4.6, -3.6), (0, -4.4), (-4.6, -3.6)], k, linha=0); [px(a, b, cla(k, .22)) for a, b in ((-2, -5.4), (-1, -5.8))]
        elif tp == 'topete' and vis != 'c': pol([(R + .6, -3), (R + 1.4, -R), (3.4, -R - 3.4), (-1, -R - 2.2), (-4, -R + .4), (1, -4.6)] if lado else [(-4.8, -4.2), (-5, -R - .6), (-1.6, -R - 3.2), (3.4, -R - 3.4), (5.6, -R + .2), (4.4, -3.8), (1, -5)], h); [px(a, -R - 1.6, luz) for a in (0, 1, 2)]
        elif tp == 'chanel':
            if vis == 'c': pol([(-R - 1, -3), (-3.6, -R - v), (3.6, -R - v), (R + 1, -3), (R + 1.2, 5), (0, 6), (-R - 1.2, 5)], h)
            elif lado: pol([(-R - 1, -3), (-3, -R - .4), (1.4, -4), (1.4, 0), (.2, 5.4), (-R - .4, 5.6)], h)
            else: [pol([(d * (R + 1), -4), (d * (R - 1.6), -4.4), (d * (R - 1.8), 0), (d * (R - 1), 5.4), (d * (R + 1.2), 5)], h) for d in (-1, 1)]
            [px(a, -5.2, luz) for a in ((-3, -2, -1) if vis != 'c' else (-2, -1, 0))]
        elif tp == 'longo':
            if vis == 'c': pol([(-R - 1, -3), (-3.6, -R - v), (3.6, -R - v), (R + 1, -3), (R + 1.4, R + 5), (2.4, R + 7.5), (-2.4, R + 7), (-R - 1.4, R + 5.4)], h); lin([(0, 0), (.4, R + 4)], .8, som_); lin([(-3, 2), (-3, R + 3)], .8, som_)
            elif not lado: [pol([(d * (R + .8), -3), (d * (R - 1.4), -3.6), (d * (R - 1.2), 2), (d * (R - .6), 7), (d * (R + 1.4), 6)], h, linha=0) for d in (-1, 1)]
        elif tp == 'trancas':
            for d in ((-1, 1) if not lado else (-1,)):
                a = d * (R - .4) if not lado else -2.4; [s.eli(*P([(a + (d * .5 if not lado else 0), 2.4 + i * 2.6)])[0], 1.7, 1.6, h if i % 2 == 0 else cla(h, .12)) for i in range(4)]; px(a, 11.4, '#a03b3e')
        elif tp == 'rabo' and vis == 'c': lin([(0, -5), (.8, 1), (0, R + 7)], [4.6, 1.8], h, linha=1); lin([(-1.6, -3.6), (1.8, -3.6)], 1.2, som_)
        elif tp == 'black': s.eli(*P([(0 if not lado else -1.4, -4.4)])[0], R + 2.6, R - 1.2, h); (s.eli(*P([(0, 0)])[0], R + 2, R, h) if vis == 'c' else [s.eli(*P([(d * (R + .4), -1.4)])[0], 2.6, 3.4, h, linha=0) for d in ((-1, 1) if not lado else (-1,))]); [px(a, b, luz if (a + b) % 2 else som_) for a, b in ((-5, -6), (-2, -9), (1, -8), (4, -7), (-3, -5), (2, -6), (6, -4))]
    if vis != 'c':
        olhos = (3.6,) if lado else (-2.7, 2.7); nx = 4.6 if lado else 0
        if sp.get('rugas'): [px(e + d, 2.4, esc(pl, .2)) for e in olhos for d in (-.6, .6)]; px(nx - 2.4, 4.2, esc(pl, .22)); (px(nx + 2.4, 4.2, esc(pl, .22)) if not lado else None)
        if 'sardas' in ac: [px(a, b, mistura(pl, '#7c3c28', .42)) for a, b in (((-4, 2.4), (-3, 3), (3, 3), (4, 2.4)) if not lado else ((2, 2.4), (3, 3)))]
        if 'cicatriz' in ac: lin([(olhos[-1] - .4, -2.4), (olhos[-1] + .8, 3)], .8, mistura(pl, '#6b2430', .5))
        if 'bigode' in ac: lin([(nx - 1.9, 3), (nx, 2.5), (nx + 1.9, 3)], 1.2, ac['bigode'])
        if 'oculos' in ac:
            k = ac['oculos']
            for e in olhos: pol([(e - 2.3, -1.6), (e + 2.3, -1.6), (e + 2.2, 2), (e - 2.2, 2)], '#c3ccc4', chapado=1, linha=0); lin([(e - 2.3, -1.7), (e + 2.3, -1.7)], .8, k); lin([(e - 1.8, 2.1), (e + 1.8, 2.1)], .7, k); px(e - 1.3, -.8, '#f4f7f0'); [px(e + .5, j, '#2a3034') for j in ((0, .8) if ex not in 'dq' else (.8,))]
            lin([(-3.2, -.8), (1.4, -.8)] if lado else [(-.6, -.5), (.6, -.5)], .8, k)
    if 'faixa' in ac: lin([(-R, -3), (R - .2, -3)], 1.7, ac['faixa']); (lin([(-R, -3), (-R - 3.4, -1), (-R - 3, 1.6)], [1.5, .8], ac['faixa']) if lado else None)
    if 'brinco' in ac and vis != 'c': px(-1.2 if lado else -R + .3, 3.2, ac['brinco'])
    if 'touca' in ac:
        k = ac['touca']; pol([(-R - .7, -2), (-R - .2, -6), (-3, -R - 2.6), (3, -R - 2.6), (R + .1, -6), (R + .7, -2)], k); lin([(-R - .4, -2.4), (R + .4, -2.4)], 2.4, cla(k, .16)); [px(a, -2.4, esc(k, .3)) for a in (-5, -3, -1, 1, 3, 5)]
    if 'bucket' in ac:
        k = ac['bucket']; pol([(-R + .2, -3), (-R + 1.2, -R - 1.4), (-2, -R - 2.6), (2, -R - 2.6), (R - 1.2, -R - 1.4), (R - .2, -3)], k); pol([(-R + .2, -4), (R - .2, -4), (R + 3, -1), (R + 2, .2), (0, -1.4), (-R - 2, .2), (-R - 3, -1)], esc(k, .14)); lin([(-R + 1, -4), (R - 1, -4)], .9, esc(k, .4))
    if 'fone' in ac:
        k = ac['fone']; lin([(-R - .4, 0), (-R + .4, -R + 1), (0, -R - 1.8), (R - .4, -R + 1), (R + .4, 0)] if not lado else [(-.6, 0), (-.8, -R - 1.4)], 1.5, k, linha=1); [s.eli(*P([(a, 1)])[0], 2, 2.6, cla(k, .2)) for a in ((-R - .2, R + .2) if not lado else (-.6,))]
rig6.cabeca = cabeca_est


# ---------- corpo: detalhes de roupa e acessórios, desenhados junto com cada pose ----------
def enfeites(sp, vis):
    ac = sp['ac']; de = vis == 'c'; lado = vis in 'le'
    def f(s, J, pr, add, prof):
        tw = 0; e = J['t'] - J['q']; z = sp.get('z', 1); u = lambda fr, l, k: pr(J['q'] + e * k + np.array([fr, l, 0.]))[:2]; fr = -3 if de else 3; L = lambda P, w, k: s.lin([u(*q) for q in P], w, k, linha=0); est, det = sp.get('est'), sp.get('det'); k0 = prof('t', 'q')
        def peito():
            if est == 'peito' and not lado: L([(fr, -4.6, .42), (fr, 4.6, .42)], 1.5, det)
            elif est == 'peito': L([(-3, 0, .42), (3.4, 0, .42)], 1.5, det)
            elif est == 'listra': [L([(fr, d * 3.6, .98), (fr, d * 3.6, .1)], .9, det) for d in ((-1, 1) if not lado else (0,))]
            elif est == 'ziper' and not de: L([(3.4, 0, .98), (3.4, 0, .02)], .9, det); L([(3, -2.4, .3), (3, -1.2, .3)], .8, esc(sp['c'], .4))
            elif est == 'bolso' and not de: L([(3.4, -2.4, .3), (3.4, 2.4, .3), (3.4, 2, .06), (3.4, -2, .06), (3.4, -2.4, .3)], .8, esc(sp['c'], .34)); [L([(3.4, d, .94), (3.5, d, .7)], .7, det) for d in ((-1.2, 1.2) if not lado else (0,))]
            elif est == 'botoes' and not de: L([(3.4, 0, .96), (3.4, 0, .04)], .7, esc(sp['c'], .22)); [s.px(*u(3.5, 0, k), det) for k in (.2, .42, .64)]; [L([(3.2, 0, .92), (3, d * 2, 1.02)], .9, cla(sp['c'], .4)) for d in (-1, 1)]
            elif est == 'numero':
                a, b = u(fr, 0, .64) if de or lado else u(3, 2.6, .66); s.lin([(a - (3 if de else 1.4), b), (a + (3 if de else 1.4), b)], 2.4 if de else 1.8, det, linha=0); [s.px(a + i, b, '#3a2f2c') for i in ((-2, 0, 2) if de else (0,))]
            elif est == 'escolar' and not de: [L([(3.2, 0, .8), (3, d * 2.2, 1.02)], 1.1, cla(sp['c'], .3)) for d in (-1, 1)]; L([(3.4, 0, .86), (3.6, .4, .4)], 1.4, det); s.px(*u(3.2, 2.8, .68), det)
            if sp.get('grav_solta') and not de: L([(3.4, 0, .92), (3.6, 0, .34)], 1.5, sp['grav_solta'])
            if 'colar' in ac and not de: L([(2.6, -2, 1.0), (3.4, 0, .82), (2.6, 2, 1.0)], .8, ac['colar'])
            if 'cracha' in ac and not de: a, b = u(3.4, 2.7 if not lado else 0, .56); s.pol([(a - 1.3, b - 1.6), (a + 1.3, b - 1.6), (a + 1.3, b + 1.6), (a - 1.3, b + 1.6)], '#ece8da', chapado=1); s.px(a, b - .4, ac['cracha'])
            if 'bolsa' in ac: L([(fr, -4, .98), (fr, 4.4, .16)], 1.1, ac['bolsa'])
        add(k0 + .05, peito)
        if 'cachecol' in ac: add(k0 + (3.4 if not de else 2), lambda: (s.lin([u(1, -3.4, 1.02), u(2.4, 0, .98), u(1, 3.4, 1.02)], 3, ac['cachecol']), s.lin([u(3, 1.4, .96), u(3.6, 1.8, .44)], [2.4, 1.8], cla(ac['cachecol'], .1)) if not de else None))
        if 'mochila' in ac:
            k = ac['mochila']
            def moch():
                if de: a, b = u(-4, 0, .52); s.pol([(a - 4.8, b - 5.4), (a + 4.8, b - 5.4), (a + 5.4, b + 5.4), (a - 5.4, b + 5.4)], k); s.lin([(a - 3.2, b + 1.4), (a + 3.2, b + 1.4)], .9, esc(k, .4), linha=0); s.lin([(a - 2, b + 3), (a + 2, b + 3)], 1.4, cla(k, .16), linha=0); s.lin([(a - 1.4, b - 6), (a + 1.4, b - 6)], 1, esc(k, .3), linha=0)
                elif lado: a, b = u(-6, 0, .55); s.pol([(a - 3, b - 5), (a + 3, b - 5.6), (a + 3.4, b + 5), (a - 3.4, b + 4.6)], k); s.lin([(a - 2.4, b + 1.6), (a + 2, b + 1.8)], .9, esc(k, .4), linha=0)
            def alcas(): [s.lin([u(2.4, d * 3.6, 1.0), u(3.4, d * 3.8, .4)], 1.4, esc(k, .16), linha=0) for d in (-1, 1)] if not lado and not de else s.lin([u(1.6, 0, 1.0), u(2.6, 0, .5), u(-2, 0, .3)], 1.3, esc(k, .16), linha=0) if lado else None
            add(k0 + (3.2 if de else -3.6), moch); add(k0 + .3, alcas)
        if 'relogio' in ac: add(prof('me') + 1.4, lambda: (lambda a, b: (s.lin([(a[0] * .3 + b[0] * .7, a[1] * .3 + b[1] * .7), (a[0] * .24 + b[0] * .76, a[1] * .24 + b[1] * .76)], 3.4 * z, ac['relogio'], linha=0), s.px(a[0] * .27 + b[0] * .73, a[1] * .27 + b[1] * .73, '#e8f0f0')))(pr(J['ce']), pr(J['me'])))
        if 'bolsa' in ac:
            k = ac['bolsa']; P0 = J['q'] + np.array([0, 5.4 * z, -2.]); a, b, d_ = pr(P0); add(d_ + 1.5, lambda: (s.pol([(a - 3.6, b - 2.6), (a + 3.6, b - 2.6), (a + 4, b + 3.6), (a - 4, b + 3.6)], k), s.lin([(a - 3.4, b), (a + 3.4, b)], .9, esc(k, .38), linha=0)))
        if sp.get('saia'):   # barra ligada aos joelhos: acompanha o passo e não atravessa a perna
            k, comp = sp['saia']; Q = lambda n: np.array(pr(J[n])[:2]); q = Q('q'); jd, je = Q('jd'), Q('je'); senta = J['q' + 'd'][2] - J['jd'][2] < 3.5
            def saia():
                a, b = Q('qd') + (jd - Q('qd')) * comp, Q('qe') + (je - Q('qe')) * comp; x0, x1 = min(a[0], b[0]) - 3.4 * z, max(a[0], b[0]) + 3.4 * z; y = max(a[1], b[1]); lg = 3.4 * z if lado else 4.8 * z
                if senta and lado: m = 1 if a[0] > q[0] else -1; s.pol([(q[0] - m * 3.6, q[1] - 4), (q[0] + m * 3, q[1] - 4), (a[0] + m * 1.4, a[1] - 3), (a[0] + m * .6, a[1] + 3), (q[0] - m * 4.4, q[1] + 3.4)], k)
                else: s.pol([(q[0] - lg, q[1] - 3.6), (q[0] + lg, q[1] - 3.6), (x1 + 1.2, y), ((x0 + x1) / 2, y + 1), (x0 - 1.2, y)], k); [s.lin([(q[0] + (x - q[0]) * .4, q[1] + 1), (x, y - 1)], .8, esc(k, .28), linha=0) for x in (x0 + 3, x1 - 3)]
            add(max(prof('qd'), prof('jd'), prof('qe'), prof('je')) + .5, saia)
    return f


def figura(sp, lado, pose, pes=False):
    """um quadro de 84 x 80 (numpy RGBA). lado: b frente, c costas, l direita, e esquerda. pes = os pés ficam no lugar (sentar, levantar)"""
    p = {k: tuple(v) if isinstance(v, list) and k != 'objs' else v for k, v in pose.items()}; objs = p.pop('objs', None) or []; j = sp.get('jeito') or {}; p['ln'] = p.get('ln', 0) + j.get('ln', 0) * (0 if p.get('pi') else 1); p['hd'] = p.get('hd', 0) + j.get('hd', 0)
    esp = lado == 'e'; v = 'l' if esp else lado; elenco18.PELE[0] = sp['pele']; F = []
    if sp.get('longo'): p['_vis'] = rig6.VIS[v]; F.append(jaleco(sp, p))
    if sp.get('ac') is not None: F.append(enfeites(sp, v))
    for o in objs:
        if o.get('n') in DESENHO: F.append(preso(o['n'], o.get('m', 'd'), tuple(o['dir']) if o.get('dir') else None, frente=o.get('frente', 1.05)))
    if F: p['obj'] = varios(*F)
    cx = CX
    if pes and v == 'l': J = rig6.pontos(p, sp.get('z', 1), sp.get('alt', 0)); cx = CX + elenco18.PES * sp.get('z', 1) - (J['fd'][0] + J['fe'][0]) / 2
    im = rig6.figura(sp, v, p, cx=cx); return im[:, ::-1] if esp else im


def sorteia(semente=None, modelo=None):
    """personagem coerente: parte de um modelo e varia só o que combina"""
    r = Random(semente); m = modelo if modelo in MODELOS else r.choice(list(MODELOS)); c = json.loads(json.dumps(MODELOS[m][1])); velho = c.get('idade') == 'idoso'
    c.setdefault('cabelo', dict(tipo=r.choice([k for k in CABELOS if k not in ('careca', 'moica')]), cor=r.choice(CORES_CABELO[8:] if velho else CORES_CABELO[:8]), volume=round(r.uniform(.6, 1.3), 1))); c['pele'] = r.choice(PELES); c['altura'] = round(r.uniform(-.6, .7), 1); c['corpo'] = round(r.uniform(-.5, .6), 1); c['olhos'] = r.choice(['#4c3828', '#33231b', '#466a90', '#4f6a4a', '#6b5a34']); c['jeito'] = r.choice(list(JEITOS)); ac = dict(c.get('acessorios', {}))
    for k, ch, cs in (('oculos', .16, ['#39424a', '#5b2f35']), ('sardas', .12, ['#926452']), ('cicatriz', .06, ['#926452']), ('relogio', .2, ['#39424a']), ('brinco', .1, ['#c9a64c'])):
        if r.random() < ch and k not in ac: ac[k] = r.choice(cs)
    c['acessorios'] = ac; c['nome'] = MODELOS[m][0]; return limpa(c)


def opcoes(): return dict(idades={k: v[0] for k, v in IDADES.items()}, cabelos=CABELOS, roupas=ROUPAS, baixo=BAIXO, calcados=CALCADOS, acessorios=ACESSORIOS, expressoes=EXPRESSOES, jeitos={k: v[0] for k, v in JEITOS.items()}, modelos={k: v[0] for k, v in MODELOS.items()}, peles=PELES, cores_cabelo=CORES_CABELO, padrao=PADRAO)
