"""Tiras originais da Parte 02, com o mesmo pivô e rig do EP 03."""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

import rig6
from ep16 import BASE, EP, FANTASMA, IMG, VIGIA, ciclo, junto_de, passos
from rig6 import H, W, CX, PE, figura, interp

FONTES = Path(__file__).with_name('ep16-interior') / 'pessoas'
ESTAGIOS = ('frente', 'costas', 'direita', 'esquerda')
UNIFORME = {**VIGIA, 'c': '#41606b', 'manga': '#465e6a', 'ante': '#506976',
           'pn': '#313e4b', 'braca': '#7c8a84', 'col9': '#4e6269', 'bone': '#425962'}
DETENTO = dict(c='#a67553', manga='#946345', ante='#856345', pn='#74614f', sap='#352f34',
               bota=False, aba=True, cinto='#4f473d', alt=.1, z=1.02)

SENTADO = dict(ln=5, pd=(84,11,87), pe=(83,12,89), bd=(13,14,43,9), be=(19,11,55,11))
LENDO = {**SENTADO, 'ln': 14, 'hd': 16, 'bd': (39,21,76,23), 'be': (41,21,83,24)}
COMENDO = {**SENTADO, 'ln': 12, 'hd': 12, 'bd': (35,17,57,13), 'be': (44,22,77,25)}
AJUSTA = {**BASE, 'ln': 5, 'hd': 13, 'bd': (58,12,112,25), 'be': (8,15,29,0)}
ANOTA = {**BASE, 'ln': 8, 'hd': 20, 'bd': (44,20,72,24), 'be': (52,19,82,26)}
TREINA = {**BASE, 'pd': (5,18,16), 'pe': (-4,20,16), 'bd': (12,11,29,10), 'be': (12,11,29,10)}
FALA = {**BASE, 'hy': 6, 'bd': (27,27,85,14), 'be': (7,17,26,3), 'exp':'f'}


def varre(a, b, c, d):
    return junto_de([a,b,c,d])


def boca(pose, expr):
    return {**pose, 'exp':expr}


def comuns(guarda=False):
    return {
        'parado': ciclo(BASE,{**BASE,'ln':3,'hd':-9,'be':(9,15,25,0)},6),
        'andando': passos(False,guarda),
        'conversando': varre(BASE,FALA, {**FALA,'tw':-10,'bd':(38,21,76,31),'exp':'s'}, BASE),
    }


def guarda(corte=None, **k):
    d={**UNIFORME, **k}
    if corte:
        d['tipo']=corte
    return d


def detento(pele, cor_cabelo, cabelo, **k):
    return {**DETENTO, 'pele':pele, 'h':cor_cabelo, 'tipo':cabelo, **k}


PERSONAGENS = {
    'u16': ('17-uniformizado', guarda('solto', pele=FANTASMA['pele'], h=FANTASMA['h'], vol=1.03,
                                    zc=FANTASMA.get('zc',1), z=1.04, alt=.35,
                                    olho=FANTASMA.get('olho','#634630'), mask=None, balaclava=None), {
        **comuns(True), 'correndo':passos(True), 'pulso':junto_de([BASE,{**ANOTA,'hd':13},
          {**ANOTA,'bd':(62,21,88,32),'be':(55,21,92,31)},BASE]),
        'atento':ciclo(BASE,{**BASE,'hy':27,'hd':-13,'tw':8},6),
    }),
    'lidia16': ('lidia', guarda('preso',pele='#8b6353',h='#2f2027',rabo=8,z=.9,alt=.15,
                            zc=.94,olho='#562c28',bone=None,c='#556674'), {
        **comuns(True), 'anotando':varre(ANOTA,{**ANOTA,'bd':(47,18,81,22),'hd':25},
          {**ANOTA,'bd':(53,17,75,30),'hy':10},ANOTA),
    }),
    'ramos16': ('ramos', guarda('curto',pele='#b68b71',h='#493734',barba='#563832', z=1.25,
                               alt=.75, zc=1.05, olho='#403931',braca='#86948d'), {
        **comuns(True), 'radio':varre(BASE,{**BASE,'be':(53,18,99,29),'hd':13},
           {**BASE,'be':(66,16,103,29),'hd':4,'exp':'f'},BASE),
    }),
    'ines16': ('ines', guarda('preso',pele='#cf9a79',h='#6a4133',coque=True,bone=None,z=.91,
                             alt=.3,zc=.92,olho='#404836', c='#526971'), {
        **comuns(True), 'anotando':varre(ANOTA,{**ANOTA,'bd':(49,17,85,20),'hy':8},
           {**ANOTA,'bd':(43,17,84,29),'hd':22},ANOTA),
    }),
    'ivo16': ('ivo',detento('#ba8666','#3d2926','franja',z=.94,alt=-.35,zc=.98,vol=1.55,
                          sob='#382828',marca=True), {
        **comuns(), 'comendo':varre(COMENDO, {**COMENDO,'bd':(44,14,101,19)},
                                  {**COMENDO,'bd':(58,14,109,26),'exp':'f'}, COMENDO),
    }),
    'bento16': ('bento',detento('#865b45','#392d2d','crespo',z=1.13,alt=.2,zc=1.07,
                              barba='#412e28',vol=1.22), {
        **comuns(), 'comendo':varre(COMENDO,{**COMENDO,'bd':(61,13,103,24)},
                                  {**COMENDO,'hd':22,'bd':(49,15,88,27)},COMENDO),
        'sentado':ciclo(SENTADO,{**SENTADO,'hd':10,'tw':-8},6),
    }),
    'rui16': ('rui',detento('#c6916c','#58413b','preso',z=.96,alt=.65,zc=.92, faixinha=True,
                          sob='#4e3833', sarda=True), {
        **comuns(), 'lendo':varre(LENDO,{**LENDO,'bd':(44,19,82,26),'hd':11},
                    {**LENDO,'hy':-14,'bd':(56,22,98,34),'hd':24}, LENDO),
    }),
    'dario16': ('dario',detento('#bd825b',None,'curto',z=1.26,alt=.38,zc=1.025,
                              barba='#49332e',sob='#483838'), {
        **comuns(), 'treino':varre(TREINA, {**TREINA,'bd':(35,15,103,19),'be':(37,15,102,19),'ln':8},
                                 {**TREINA,'bd':(46,17,117,23),'be':(44,17,116,21),'exp':'g'}, TREINA),
    }),
    'omar16': ('omar',detento('#9a6f5a','#272a35','curto',z=.99,alt=.86,zc=.95,
                             olho='#554844', sarda=True, vol=.35), {
        **comuns(), 'sentado':ciclo(SENTADO,{**SENTADO,'hd':-9,'hy':-18,'be':(9,25,71,13)},6),
        'conversa-sentado':varre(SENTADO,{**SENTADO,'bd':(34,26,85,13),'exp':'f'},
                                 {**SENTADO,'bd':(43,31,64,16),'tw':-18},SENTADO),
    }),
    'vicente16': ('vicente',detento('#d39e78','#69483b','crespo',z=1.06,alt=-.4,zc=1.03,
                                   marca=True,vol=.45), {
        **comuns(), 'sentado':ciclo(SENTADO,{**SENTADO,'hd':-14,'hy':19,'be':(16,20,61,16)},6),
        'conversa-sentado':varre(SENTADO,{**SENTADO,'be':(36,21,77,16),'exp':'f'},
                                 {**SENTADO,'be':(23,23,62,16),'tw':14},SENTADO),
    }),
    'nilo16': ('nilo',detento('#7d5848','#382a28','solto',z=1.08,alt=.55,zc=.95,vol=.87,
                            olho='#4b3029',sob='#2f2728'), {
        **comuns(), 'sentado':ciclo(SENTADO,{**SENTADO,'hd':-10,'tw':9,'ln':11},6),
    }),
    'edgar16': ('dr-edgar',detento('#bf947e','#edeae1','curto',z=.98,alt=.5,zc=1.03,
                                edgar=True,olho='#626d69',sob='#695851'), {
        **comuns(), 'sentado':ciclo(SENTADO,{**SENTADO,'hd':12,'ln':10},6),
        'comendo':varre(COMENDO,{**COMENDO,'bd':(53,18,104,25),'hy':8},
                       {**COMENDO,'bd':(60,20,108,29),'exp':'f'},COMENDO),
        'lendo':varre(LENDO,{**LENDO,'hd':22,'bd':(42,20,82,21)},
                     {**LENDO,'hy':-16,'bd':(53,13,92,28),'hd':15},LENDO),
        'conversando':varre(BASE,{**FALA,'bd':(33,18,92,27)}, {**FALA,'bd':(31,20,80,38),'exp':'n'},BASE),
        'oculos':varre(SENTADO,{**AJUSTA,'pd':SENTADO['pd'],'pe':SENTADO['pe']},
                      {**SENTADO,'hd':-6,'bd':(74,14,103,24)},SENTADO),
        'neutro':[boca(p,'n') for p in ciclo(BASE,{**BASE,'hd':-4,'hy':11},5)],
        'preocupado':[boca(p,'w') for p in ciclo(BASE,{**BASE,'hd':9,'hy':-9,'ln':6},5)],
        'assustado':[boca(p,'a') for p in junto_de([BASE,{**BASE,'ln':-10,'hd':-13,
                                          'bd':(33,22,59,7),'be':(22,24,67,10)},BASE])],
        'pensativo':[boca(p,'t') for p in ciclo(SENTADO,{**LENDO,'hd':24,'hy':-13},5)],
        'serio':[boca(p,'g') for p in ciclo(SENTADO,{**SENTADO,'hd':-10,'hy':16,'ln':1},5)],
    }),
}


def rosto_interno(s,x,y,sp,vis,ro,expressao):
    if not sp.get('edgar'):
        CABECA(s,x,y,sp,vis,ro,expressao)
        if vis != 'c' and (sp.get('marca') or sp.get('sarda')):
            sinal = 1 if vis in ('l','b') else -1
            if sp.get('marca'):
                s.lin([(x+sinal*3,y+2),(x+sinal*5,y+4)], .8, '#845749', linha=0)
            if sp.get('sarda'):
                for i in (2,4,-3):
                    s.px(x+sinal*i,y+2.2,'#926452')
        return

    # O Dr. Edgar tem máscara facial própria, com sobrancelhas, lentes claras,
    # cabelo bem rente, bigode estreito e pontos de barba por fazer.
    CABECA(s,x,y,{**sp,'h':None,'oculos':False},vis,ro,'n')
    m = -1 if vis == 'e' else 1
    c,n = math.cos(math.radians(ro)),math.sin(math.radians(ro))
    def p(a,b):
        return x+m*a*c-b*n,y+m*a*n+b*c
    def l(pontos, cor, w=1):
        s.lin([p(*v) for v in pontos],w,cor,linha=0)
    def ponto(a,b,cor):
        s.px(*p(a,b),cor)
    lado = vis in ('l','e')
    teto = [(-6.1,-3.1),(-5.5,-5),(-3.2,-6.6),(1.8,-7),(4.7,-5.7),(6.1,-3.5)]
    if vis == 'c':
        teto += [(6,1.6),(3,3.8),(-3.5,3.8),(-5.9,1.5)]
    elif lado:
        teto += [(3.4,-3.3),(0,-3.6),(-3.9,-1.45),(-6.1,2)]
    else:
        teto += [(4.5,-2.4),(2.5,-4),(-2.6,-4),(-4.7,-2.3)]
    s.pol([p(*v) for v in teto], '#ebe9dc', linha=0)
    l([(-4,-5.5),(-1,-6.1),(2,-5.9),(4,-5)], '#f7f4ec', .8)
    for i,b in [(-4,-4),(3,-4),(1,-5),(-2,-5)]:
        ponto(i,b,'#babcac')
    if vis == 'c':
        return

    olho_y = -.3 + (.7 if expressao == 't' else 0)
    arco = {'n':-1.9,'w':-2.65,'a':-3.3,'t':-1.7,'g':-1.25,'f':-2.0,'s':-2.1}.get(expressao,-1.9)
    for e in ([3.45] if lado else [-3.15,3.15]):
        s.pol([p(e-2.1,-1.35),p(e+2.1,-1.35),p(e+1.97,1.3),p(e-1.95,1.3)],
              '#b0a790',linha=0)
        l([(e-2.1,-1.25),(e+2.1,-1.25),(e+2.04,1.4),(e-2,1.4),(e-2.1,-1.25)],'#3f4747',.7)
        ponto(e+.4,olho_y,'#333c3c')
        if expressao == 'a':
            ponto(e-.45,olho_y-.65,'#ece7d4')
        l([(e-1.5,arco + (.65 if expressao=='w' else 0)),
           (e+1.3,arco + (.55 if expressao=='g' else 0))], '#6b6056', .74)
        ponto(e-1.2,2.2,'#a77e6b')
    l([(-3,-.85),(1.2,-.85)] if lado else [(-.7,-.53),(.9,-.53)],'#3f4747')
    nx = 4 if lado else 0
    l([(nx-1.5,3.15),(nx,2.75),(nx+1.45,3.15)], '#dedacf',1.1)
    l([(nx-1.1,4.2),(nx+1.12,4.25 if expressao!='w' else 4.7)],'#6d4b42',.65)
    if expressao in ('a','f'):
        ponto(nx,4.8,'#82514d')
    for a,b in [(nx-2,5),(nx+2,5),(nx-.9,5.8),(nx+1,5.6)]:
        ponto(a,b,'#a49788')
    if not lado:
        ponto(-4.6,2.65,'#a97f6c')
        ponto(4.65,2.75,'#a97f6c')


def adereco(im, lado, p, spec, acao, i):
    if acao not in ('lendo','comendo','treino','anotando','radio'):
        return im
    z=spec.get('z',1)
    j=rig6.pontos(p,z,spec.get('alt',0))
    a=math.radians(rig6.VIS[lado]+p.get('yw',0))
    c,s=math.cos(a),math.sin(a)
    def proj(h):
        u,v,w=j[h]
        return round(CX+u*c-v*s),round(PE-w+(u*s+v*c)*.42)
    xd,yd=proj('md')
    xe,ye=proj('me')
    x,y=(xd+xe)//2,(yd+ye)//2
    layer=Image.new('RGBA',im.size)
    d=ImageDraw.Draw(layer)
    if acao in ('lendo','anotando'):
        if acao=='lendo':
            d.polygon([(x-9,y-5),(x-3,y-7),(x,y-4),(x+6,y-7),(x+9,y-4),
                       (x+8,y+3),(x,y+5),(x-8,y+2)],'#415a4e','#273e36')
            d.polygon([(x-8,y-5),(x-2,y-6),(x,y-3),(x+6,y-6),(x+8,y-4),
                       (x+7,y+1),(x,y+3),(x-7,y+1)],'#d2c5a2','#675c45')
            d.line((x,y-3,x,y+3),'#927f57')
            d.line((x+2,y-1,x+6,y-3),'#a99471')
        else:
            d.polygon([(xe-4,ye-4),(xe+5,ye-6),(xe+10,ye+4),(xe+1,ye+7)],'#715f48','#313b40')
            d.polygon([(xe-2,ye-4),(xe+4,ye-5),(xe+8,ye+3),(xe+2,ye+5)],'#b9b49c')
            d.line((xd,yd-2,xd+3,yd+2),'#826a41')
    elif acao=='comendo':
        d.line((xd-1,yd,xd+4,yd-2),'#9ca599')
        d.point((xd+4,yd-2),'#c6a785')
        d.arc((xe-5,ye-2,xe+6,ye+4),0,205,'#a1a89c')
    elif acao=='treino':
        for a,b in [(xd,yd),(xe,ye)]:
            d.line((a-5,b,a+5,b),'#a49e87')
            d.rectangle((a-6,b-3,a-3,b+3), '#39464f','#161f29')
            d.rectangle((a+3,b-3,a+6,b+3), '#49565d','#1e2835')
    elif i in (1,2,3,4,5):
        d.rectangle((xe-2,ye-6,xe+2,ye+2),'#465861','#232b36')
        d.line((xe+1,ye-7,xe+2,ye-9),'#667d7b')
    return Image.alpha_composite(layer,im) if lado=='c' else Image.alpha_composite(im,layer)


CABECA = rig6.cabeca


def gera_sprites():
    rig6.cabeca = rosto_interno
    dados = {}
    for nome, (identidade, spec, acoes) in PERSONAGENS.items():
        arquivo='pessoa-'+identidade+'16'
        atlas=Image.new('RGBA',(max(len(p) for p in acoes.values())*W, len(acoes)*H*4))
        dados[nome]={}
        for linha,(acao,quadros) in enumerate(acoes.items()):
            pasta=FONTES/identidade/acao
            pasta.mkdir(parents=True,exist_ok=True)
            for k,(lado,direcao) in enumerate(zip('bcll',ESTAGIOS)):
                tira=Image.new('RGBA',(len(quadros)*W,H))
                for i,p in enumerate(quadros):
                    quadro=Image.fromarray(figura(spec,lado,p))
                    quadro=adereco(quadro,lado,p,spec,acao,i)
                    if k==3:
                        quadro=ImageOps.mirror(quadro)
                    tira.paste(quadro,(i*W,0))
                tira.save(pasta/(direcao+'.png'),optimize=True)
                atlas.paste(tira,(0,(linha*4+k)*H))
            dados[nome][acao]=[arquivo,len(quadros),linha*4]
        atlas.save(IMG/(arquivo+'.png'),optimize=True)
    return dados


if __name__ == '__main__':
    s = '// Gerado por atelie/pessoas_interno16.py.\n'
    s += 'const ELENCO_INTERNO16 = '+json.dumps(gera_sprites(),ensure_ascii=False, indent=2)+';\n'
    s += 'Object.assign(SPRITES16, ELENCO_INTERNO16);\n'
    (EP/'dados-interior.js').write_text(s,encoding='utf-8')
