"""Plantas, objetos e cenários da Parte 02 do EP 03."""
import json
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont

from ep16 import EP, IMG, guarda_png

FONTES = Path(__file__).with_name('ep16-interior') / 'objetos'
TILE_W, TILE_H = 112, 96
PIVO = (56, 82)
FERRO = ('#4a5e62', '#334246', '#222d35', '#83928f')
MADEIRA = ('#815940', '#573d35', '#3b2b2a', '#ac7750')
TECIDO = ('#9b7353', '#75523d', '#4c3b34', '#bd9671')
CONCRETO = ('#718279', '#53665e', '#364849', '#a2a99a')
ALUMINIO = ('#879a9d', '#5f7179', '#414f5c', '#bac7c4')
LIVROS = ['#a15145', '#b68956', '#537977', '#879468', '#625876', '#b3997b', '#936a57']
PERFIL = {
    'entrada':       ('#263b47','#3d565b','#3f514f','#516864','#65817e','#9ab5ad'),
    'galeria':       ('#2c393c','#465653','#3b474b','#49575a','#66766d','#a3ab91'),
    'celas':         ('#282f3c','#414c58','#40454d','#4c5159','#647280','#a2a78e'),
    'refeitorio':    ('#392e35','#63494b','#5c4d43','#6c5b4d','#856d57','#d1ad7d'),
    'biblioteca':    ('#312a31','#4e3c37','#504134','#695642','#8a6b49','#c5a271'),
    'academia':      ('#25343a','#3f5355','#39474b','#46565c','#627e7e','#9ac1b5'),
    'patio':         ('#253c42','#3e5a51','#384b3f','#455d49','#617355','#9db281'),
    'administracao': ('#293640','#475c67','#475559','#59666a','#6d8386','#abccd1'),
}
try:
    FONTE_PLACA = ImageFont.truetype('DejaVuSansMono.ttf',10)
except OSError:
    FONTE_PLACA = ImageFont.load_default(size=10)

NOMES = {
    'entrada': 'Passarela do mar', 'galeria': 'Galeria central', 'celas': 'Bloco de celas',
    'refeitorio': 'Refeitório', 'biblioteca': 'Biblioteca', 'academia': 'Academia',
    'patio': 'Pátio', 'administracao': 'Administração',
}


def rect(d, x, y, w, h, c, o=None):
    d.rectangle((x, y, x+w-1, y+h-1), c, o)


def pol(d, pontos, c, o=None):
    d.polygon(pontos, c, o)


def linha(d, pontos, c, largura=1):
    d.line(pontos, c, width=largura)


def bloco(d, x, y, w, h, dep, pal):
    """Sólido visto de cima, com a frente apoiada na linha y+h+dep."""
    c, frente, lateral, luz = pal
    pol(d, [(x,y),(x+w,y),(x+w+dep,y+dep),(x+dep,y+dep)], c, lateral)
    pol(d, [(x+dep,y+dep),(x+w+dep,y+dep),(x+w+dep,y+dep+h),(x+dep,y+dep+h)], frente, lateral)
    pol(d, [(x,y),(x+dep,y+dep),(x+dep,y+dep+h),(x,y+h)], lateral)
    linha(d, [(x+1,y),(x+w-1,y)], luz)


def pernas(d, x, y, w, h, c='#28343a'):
    for dx, dy in [(0,-2),(w,0),(4,5),(w-2,7)]:
        rect(d,x+dx,y+dy,3,h,c)


def painel(d, x, y, w, h, c='#36474e'):
    rect(d,x,y,w,h,c,'#1e2b33')
    linha(d,[(x+1,y+1),(x+w-2,y+1)],'#7b8d88')


def pilha_livros(d, x, y, w=17):
    for i, (cor, dx) in enumerate([('#965951',0),('#a78958',2),('#628785',-1)]):
        rect(d,x+dx,y-i*3,w,3,cor,'#454144')
        linha(d,[(x+3+dx,y-i*3+1),(x+w-3+dx,y-i*3+1)],'#c7b794')


def folha(d, x, y, tol=0):
    pol(d,[(x,y),(x+15,y+tol),(x+19,y+10),(x+3,y+10)],'#c7c4ac','#68777a')
    for j in range(3):
        linha(d,[(x+4+j,y+3+j*2),(x+12+j,y+3+j*2)],'#86938b')


def arvores(d, x, y, rng, escala=1):
    rect(d,x-2,y-28,6,29,'#5b4b43')
    linha(d,[(x,y-1),(x+1,y-31),(x+10,y-39)],'#8a7054',2)
    for a,b,w in [(0,-44,18),(-13,-37,13),(12,-37,15),(-9,-49,13),(10,-51,10),(0,-57,10)]:
        d.ellipse((x+a-w,y+b-w//2,x+a+w,y+b+w//2), '#354e41', '#243d3a')
        d.ellipse((x+a-w+2,y+b-w//2,x+a+w-5,y+b+w//2-3), '#4c6647')
    for _ in range(43):
        a,b=rng.randint(-23,23),rng.randint(-58,-35)
        if ((a/23)**2+((b+46)/17)**2)<1:
            linha(d,[(x+a,y+b),(x+a+rng.randint(1,3),y+b)],rng.choice(['#61794f','#7a8957','#435c42']))


def objetos():
    destino = IMG / 'objetos-interno16.png'
    fonte = {}
    FONTES.mkdir(parents=True, exist_ok=True)
    def novo(nome):
        im = Image.new('RGBA',(TILE_W,TILE_H))
        fonte[nome] = im
        return ImageDraw.Draw(im)

    d = novo('porta'); rect(d,33,17,46,65,'#3f4e50','#253138')
    rect(d,38,22,36,59,'#4b5d5e','#879891'); rect(d,44,30,25,15,'#263a42','#a1a79b')
    linha(d,[(47,32),(65,32)],'#738886'); rect(d,62,57,8,4,'#ada17d')
    linha(d,[(39,78),(73,78)],'#273a42',2)
    d = novo('soleira')
    pol(d,[(22,66),(86,66),(97,81),(16,81)],'#35484a','#263637')
    pol(d,[(25,68),(84,68),(90,73),(21,73)],'#728179','#4d605b')
    linha(d,[(20,79),(93,79)],'#889084',2)
    for x in (23,84):
        bloco(d,x,66,6,11,4,FERRO)
    d = novo('grade')
    for i in range(29,85,8): rect(d,i,18,4,64,'#39464f','#29333f'); rect(d,i,20,1,59,'#74818a')
    for y in [20,64,80]: rect(d,25,y,61,3,'#66747f','#414b59')
    d = novo('janela'); rect(d,4,20,104,61,'#475e63','#2d414d')
    painel(d,9,24,94,47,'#283d50')
    for i in range(12,97,11):
        linha(d,[(i,46+i%5),(i+6,46+i%5)],'#496579')
        linha(d,[(i+2,59-i%5),(i+9,59-i%5)],'#567286')
    linha(d,[(11,38),(101,38)],'#71868c')
    for x in [6,37,71,102]: rect(d,x,24,3,48,'#667b7c'); rect(d,x,25,1,45,'#99a6a2')
    bloco(d,5,72,99,3,5,ALUMINIO)
    d = novo('arandela'); rect(d,48,48,16,33,'#303d3d'); bloco(d,36,52,34,8,4,FERRO)
    rect(d,41,58,31,4,'#d8c5a0','#666d64')
    d = novo('pilar')
    bloco(d,31,9,37,62,9,CONCRETO)
    for y in range(24,74,14): linha(d,[(40,y),(76,y)],'#3d5153')
    bloco(d,28,69,42,4,10,CONCRETO)
    d = novo('mesa-ref'); pernas(d,20,60,73,14); bloco(d,10,47,84,6,10,ALUMINIO)
    for x in (19,45,70):
        pol(d,[(x,49),(x+16,49),(x+21,55),(x+6,55)],'#586a72','#a4aba5')
        rect(d,x+8,51,6,3,'#a88a64')
    d = novo('banco-ref'); pernas(d,19,69,65,9); bloco(d,14,63,69,5,7,TECIDO)
    d = novo('balcao')
    bloco(d,5,43,94,24,11,ALUMINIO)
    for x in (15,43,73):
        painel(d,x,48,20,10,'#948568')
        linha(d,[(x+4,51),(x+14,51)],'#cdb99c',2)
    linha(d,[(18,68),(105,68)],'#b9b2a0')
    d = novo('estante'); bloco(d,14,14,74,51,8,MADEIRA)
    rng = Random(167)
    for y in (28,46,63):
        rect(d,24,y-9,62,13,'#3d2d29')
        for x in range(26,83,4):
            he = rng.randint(6,12)
            rect(d,x,y+3-he,3,he,rng.choice(LIVROS)); rect(d,x,y+1-he,2,1,'#bda37e')
        rect(d,22,y+4,67,3,'#9c724c','#5e4539')
    d = novo('mesa-leitura'); pernas(d,21,59,68,15); bloco(d,12,47,77,6,10,MADEIRA)
    pilha_livros(d,30,51); folha(d,62,52,-1)
    d = novo('cadeira')
    pernas(d,45,63,18,13); bloco(d,41,61,25,4,5,MADEIRA)
    painel(d,40,45,25,16,'#6e5141')
    rect(d,45,49,14,7,'#997052')
    d = novo('livros'); pilha_livros(d,45,76,24)
    d = novo('halter')
    bloco(d,39,70,31,4,4,FERRO); rect(d,38,69,6,9,'#212c36','#727e79'); rect(d,67,69,7,10,'#273341','#7b8a85')
    d = novo('rack'); pernas(d,20,60,73,14); bloco(d,13,52,76,16,10,FERRO)
    for x in range(22,82,13):
        rect(d,x,55,10,5,'#788985'); rect(d,x,54,3,7,'#303f48'); rect(d,x+7,54,3,7,'#303f48')
    d = novo('bicicleta')
    linha(d,[(31,81),(77,81)],'#849496',3)
    d.ellipse((55,59,76,80),'#263941','#92a3a1')
    linha(d,[(40,79),(53,60),(61,79),(72,50),(81,45)],'#677f79',4)
    linha(d,[(47,57),(56,57)],'#ac987b',3); linha(d,[(72,46),(82,41)],'#9facaa',2)
    d = novo('saco')
    linha(d,[(53,8),(53,28),(58,34),(59,8)],'#859490')
    d.rounded_rectangle((44,29,68,78),radius=7,fill='#925f49',outline='#463d40')
    rect(d,49,33,15,6,'#b17e59'); rect(d,46,70,21,5,'#664c43')
    linha(d,[(48,41),(47,68)],'#c09164')
    d = novo('tapete'); bloco(d,10,56,81,2,15,('#617b71','#37504e','#303f43','#839a81'))
    linha(d,[(31,66),(93,66)],'#536e65'); linha(d,[(24,62),(92,62)],'#536e65')
    d = novo('vaso')
    pol(d,[(45,61),(67,61),(64,79),(49,81)],'#866449','#423b38')
    d.ellipse((44,57,67,64),'#bc936a','#59483e')
    for x,y in [(43,51),(62,48),(53,34),(68,34),(45,30),(57,43)]:
        linha(d,[(55,60),(x,y)],'#486b53',2); d.ellipse((x-5,y-3,x+7,y+4),'#76906a','#49644e')
    d = novo('arvore'); arvores(d,57,82,Random(43))
    d = novo('canteiro'); bloco(d,11,53,88,15,10,CONCRETO)
    pol(d,[(13,54),(92,54),(101,60),(21,61)],'#4f674b','#384e42')
    for x in range(25,90,10):
        d.ellipse((x-4,51-x%3,x+5,57+x%3),'#779765','#536e4d')
        if x%3: rect(d,x+2,54,2,2,'#ab9564')
    d = novo('banco-patio')
    pernas(d,22,66,59,12); bloco(d,14,60,69,4,10,MADEIRA)
    painel(d,17,46,67,12,'#795d47')
    for y in (49,53): linha(d,[(19,y),(81,y)],'#ae8b65')
    d = novo('cama')
    pernas(d,21,65,65,11); bloco(d,13,47,76,14,13,ALUMINIO)
    pol(d,[(18,49),(41,49),(49,56),(26,57)],'#a9aaa0','#64747a')
    pol(d,[(43,48),(84,47),(96,57),(53,59)],'#7b8c7d','#455b57')
    linha(d,[(52,57),(94,55)],'#9aa999',2)
    d = novo('armario'); bloco(d,39,33,32,38,9,FERRO)
    for y in [45,58,71]: painel(d,49,y,28,9)
    for y in [48,61,74]: rect(d,63,y,10,2,'#9dafa8')
    d = novo('lavatorio')
    bloco(d,41,58,29,10,8,ALUMINIO); d.ellipse((49,61,72,67),'#5b777f','#b8ccc7')
    linha(d,[(58,63),(57,55),(65,53),(64,59)],'#8dabad',2)
    d = novo('mesa-admin')
    pernas(d,22,54,72,19); bloco(d,12,48,81,7,11,MADEIRA)
    bloco(d,21,61,23,12,4,MADEIRA)
    rect(d,30,67,9,2,'#aa9679')
    d = novo('monitor')
    bloco(d,44,68,23,4,3,FERRO); rect(d,54,57,5,13,'#546e71')
    painel(d,38,38,37,27); rect(d,42,42,29,19,'#52777b','#889c90')
    for y in (46,50,54): linha(d,[(47,y),(63-y%5,y)],'#9db9a5')
    ret = [(44,75),(72,75),(77,80),(49,80)]
    pol(d,ret,'#70868a','#394b51')
    d = novo('documentos'); folha(d,43,64,2); folha(d,48,66,-1); rect(d,60,64,11,2,'#9c7858')
    d = novo('arquivo')
    bloco(d,31,26,43,47,9,FERRO)
    for y in (42,54,66):
        painel(d,43,y,38,10,'#64797a'); rect(d,56,y+2,13,4,'#aaa892','#485d61')
    d = novo('ventilador')
    rect(d,52,57,5,22,'#586f75'); bloco(d,44,77,23,2,3,FERRO)
    d.ellipse((40,33,70,64),'#4b6d73','#a1b0a3')
    d.ellipse((44,37,66,60),'#233841','#788c8f')
    d = novo('chaleira')
    bloco(d,44,62,24,14,6,ALUMINIO)
    linha(d,[(51,62),(52,56),(61,55),(65,62)],'#617677',2)

    atlas = Image.new('RGBA',(TILE_W*8,TILE_H*((len(fonte)+7)//8)))
    indice = {}
    for i,(nome,img) in enumerate(fonte.items()):
        img.save(FONTES/(nome+'.png'), optimize=True)
        x,y = i%8*TILE_W,i//8*TILE_H
        atlas.paste(img, (x,y))
        l,_,r,b = img.getbbox()
        indice[nome] = [x,y,round((l+r)/2)-PIVO[0],b-PIVO[1],r-l]
    atlas.save(destino, optimize=True)
    return indice


class Sala:
    def __init__(self, nome, w, h, piso, inicio=102):
        self.nome, self.w, self.h, self.inicio = nome,w,h,inicio
        self.fundo,self.parede,self.base,self.luz,self.linha,self.acento = PERFIL[nome]
        self.im=Image.new('RGB',(w,h),self.fundo)
        self.d=ImageDraw.Draw(self.im)
        self.rng=Random(sum(map(ord,nome)))
        self.s=[[0,0,w,inicio+2],[0,0,12,h],[w-12,0,w,h],[0,h-13,w,h]]
        self.obj=[]
        self.lamp=[]
        self.portas={}
        self.piso(piso)
        self.paredes()
        rect(self.d,0,self.h-9,self.w,9,self.fundo)
        linha(self.d,[(0,self.h-10),(self.w,self.h-10)],self.linha,2)

    def piso(self, tipo):
        d=self.d
        r=self.rng
        fundo=self.base
        rect(d,0,self.inicio,self.w,self.h-self.inicio,fundo)
        if tipo == 'madeira':
            for y in range(self.inicio,self.h,13):
                cor=r.choice(['#564737','#604f3d','#65523e','#4d4034'])
                rect(d,0,y,self.w,12,cor)
                for x in range(-(y*7)%84-84,self.w,91):
                    linha(d,[(x,y),(x,y+11)],'#453932')
                    for _ in range(3):
                        a,b=x+r.randint(5,78),y+r.randint(2,10)
                        linha(d,[(a,b),(a+r.randint(7,16),b)],'#795c44')
        elif tipo == 'borracha':
            for y in range(self.inicio,self.h,27):
                for x in range(0,self.w,27):
                    c=['#3c5053','#35484d','#42565b'][(x//27+y//27)%3]
                    rect(d,x,y,26,26,c)
                    for k in range(11):
                        a,b=x+r.randint(2,24),y+r.randint(3,24)
                        d.point((a,b),r.choice(('#586b68','#354148')))
        elif tipo == 'grama':
            for _ in range(self.w*self.h//85):
                x,y=r.randrange(self.w),r.randrange(self.inicio,self.h)
                linha(d,[(x,y),(x+r.randint(1,4),y+1)],r.choice(('#4f6748','#5d754c','#334b40','#768767')))
        else:
            tw,th=(27,19) if tipo=='mosaico' else ((54,36) if tipo=='lajota' else (40,25))
            for q,y in enumerate(range(self.inicio,self.h,th)):
                for x in range(-tw//2 if q%2 and tipo!='mosaico' else 0,self.w,tw):
                    c=self.luz if tipo=='mosaico' and (q+x//tw)%4==0 else self.base
                    rect(d,x,y,tw-1,th-1,c)
                    linha(d,[(x+1,y),(x+tw-2,y)],self.linha)
                    for _ in range(6):
                        a,b=x+r.randint(2,tw-4),y+r.randint(3,th-3)
                        linha(d,[(a,b),(a+2,b)],r.choice((self.luz,self.fundo)))

    def paredes(self):
        d=self.d
        h=self.inicio
        rect(d,0,11,self.w,h-11,self.parede)
        rect(d,0,h-28,self.w,28,self.fundo)
        rect(d,0,h-27,self.w,2,self.linha)
        rect(d,0,h-4,self.w,4,'#263638')
        linha(d,[(0,11),(self.w,11)],self.linha,2)
        for x in range(-32,self.w,79):
            rect(d,x,13,1,h-43,self.fundo)
        for i in range(self.w//3):
            x,y=self.rng.randrange(self.w),self.rng.randrange(17,h-29)
            linha(d,[(x,y),(x+self.rng.randint(1,5),y)],self.rng.choice((self.linha,self.parede)))

    def piso_detalhe(self, box, cor, borda):
        x,y,w,h=box
        d=self.d
        rect(d,x,y,w,h,borda)
        rect(d,x+4,y+3,w-8,h-6,cor)
        linha(d,[(x+9,y+8),(x+w-10,y+8)],borda)
        linha(d,[(x+9,y+h-9),(x+w-10,y+h-9)],borda)

    def oceano(self, y=106):
        d=self.d
        rect(d,0,0,self.w,y,'#263d54')
        for linha_y in range(12,y,9):
            rect(d,0,linha_y,self.w,6,['#394f60','#293f56','#31485e'][linha_y%3])
        for _ in range(self.w//2):
            x,h=self.rng.randrange(self.w),self.rng.randrange(19,y-2)
            linha(d,[(x,h),(x+self.rng.randrange(4,24),h)],self.rng.choice(('#40596b','#547180','#2b455b')))
        for x in range(18,self.w,63):
            rect(d,x,44,7,y-43,'#374f52','#243b46')
            linha(d,[(x+2,47),(x+2,y-2)],'#788d87')
        rect(d,0,y-28,self.w,4,'#768986','#253e48')
        rect(d,0,y-9,self.w,6,'#627775','#273c42')

    def ladrilho_parede(self, largura=32):
        d=self.d
        for r,y in enumerate(range(16,self.inicio-27,12)):
            for x in range(-(largura//2)*(r%2),self.w,largura):
                linha(d,[(x,y),(x+largura-2,y)],self.fundo)
                linha(d,[(x,y),(x,y+10)],self.fundo)
                linha(d,[(x+2,y+1),(x+largura-5,y+1)],self.linha)

    def placa(self, x, y, texto, c=None):
        d=self.d
        w=round(d.textlength(texto,font=FONTE_PLACA))+14
        rect(d,x-w//2,y,w,15,'#263337',self.linha)
        rect(d,x-w//2+2,y+3,2,9,c or self.acento)
        d.text((x-w//2+8,y+1),texto,font=FONTE_PLACA,fill='#d8dfcb')

    def prop(self, nome, x,y, sol=None, camada=0):
        self.obj.append([nome,x,y,camada])
        if sol:
            l,t,r,b=sol
            self.s.append([x+l,y+t,x+r,y+b])

    def porta(self, alvo, x, y, parede='n', titulo=None):
        if parede == 'n':
            self.prop('porta',x,self.inicio+3,camada=-9)
            if titulo:
                self.placa(x,self.inicio-77,titulo)
        else:
            self.prop('soleira',x,y+16,camada=-200)
        self.portas[alvo]=[x,y]

    def lampiao(self, x,y, cor=None):
        self.prop('arandela',x,y,camada=-14)
        self.lamp.append([x,y-24,cor or [223,199,143]])

    def metadados(self):
        nome='interno-'+self.nome+'16'
        guarda_png(self.im,nome)
        return {'img':nome,'nome':NOMES[self.nome],'w':self.w,'h':self.h,
                's':self.s,'obj':self.obj,'lamp':self.lamp,'portas':self.portas}


def entrada():
    s=Sala('entrada',522,298,'lajota',108)
    s.oceano(105)
    s.prop('pilar',46,123,(-20,-7,22,4)); s.prop('pilar',290,120,(-20,-7,22,4))
    s.prop('pilar',465,122,(-20,-7,22,4)); s.prop('banco-patio',202,112,(-36,-7,38,3))
    s.prop('vaso',406,166,(-12,-8,12,4)); s.lampiao(46,164,[133,192,203])
    s.lampiao(474,181,[173,205,190]); s.porta('galeria',456,250,'s')
    s.placa(175,110,'PASSARELA DO MAR')
    return s


def galeria():
    s=Sala('galeria',608,365,'lajota')
    s.piso_detalhe((23,143,560,147),'#535e5d','#647570')
    for x in (96,352): s.prop('janela',x,96,camada=-20)
    for x in (183,435): s.lampiao(x,114,[169,194,166])
    for x in (21,584): s.prop('pilar',x,125,(-17,-6,19,4))
    for x in (42,555): s.prop('vaso',x,241,(-12,-6,13,5))
    s.porta('celas',76,132,titulo='CELAS')
    s.porta('refeitorio',224,132,titulo='REFEITÓRIO')
    s.porta('biblioteca',380,132,titulo='BIBLIOTECA')
    s.porta('administracao',531,132,titulo='ADMINISTRAÇÃO')
    s.porta('entrada',94,322,'s')
    s.porta('academia',302,322,'s')
    s.porta('patio',510,322,'s')
    s.prop('banco-patio',122,215,(-30,-8,34,3))
    s.prop('banco-patio',490,220,(-32,-8,35,3))
    s.placa(302,42,'GALERIA CENTRAL')
    return s


def celas():
    s=Sala('celas',555,337,'lajota',108)
    s.ladrilho_parede(38)
    for x in (38,216,392):
        s.piso_detalhe((x-14,105,152,75),'#4e5259','#596670')
        s.prop('cama',x+27,150,(-43,-8,40,5)); s.prop('lavatorio',x+105,146,(-12,-8,18,4))
        s.prop('armario',x-7,123,(-18,-7,18,3))
    for x in (30,195,366,534): s.prop('pilar',x,179,(-15,-8,17,6))
    for x in (76,135,230,354,414,469,525): s.prop('grade',x,179)
    s.s.extend([[16,170,263,182],[329,170,540,182]])
    for x,n in [(107,'A'),(282,'B'),(460,'C')]: s.placa(x,42,'BLOCO '+n)
    s.lampiao(181,189,[163,180,200]); s.lampiao(488,192,[176,185,200])
    s.porta('galeria',99,294,'s')
    return s


def refeitorio():
    s=Sala('refeitorio',568,362,'mosaico',96)
    s.ladrilho_parede(28)
    for x in (65,182,438): s.prop('balcao',x,143,(-47,-19,48,6))
    s.prop('chaleira',182,116,camada=1); s.prop('chaleira',439,117,camada=1)
    for x,y in ((153,213),(402,209),(334,290),(95,290)):
        s.prop('mesa-ref',x,y,(-47,-15,47,5))
        s.prop('banco-ref',x,y+19,(-38,-4,36,4))
    s.lampiao(304,122,[238,173,111])
    s.lampiao(500,160,[232,197,135])
    s.placa(302,33,'REFEITÓRIO')
    s.porta('galeria',503,320,'s')
    return s


def biblioteca():
    s=Sala('biblioteca',548,376,'madeira',96)
    s.piso_detalhe((38,160,471,144),'#504442','#866b55')
    for x in (74,185,326,439):
        s.prop('estante',x,132,(-41,-9,39,5))
    s.prop('janela',498,91,camada=-24)
    for x,y in ((150,234),(397,258)):
        s.prop('cadeira',x-35,y-6,(-12,-5,13,5),camada=-8)
        s.prop('mesa-leitura',x,y,(-39,-14,43,7))
        s.prop('cadeira',x+35,y+24,(-11,-5,13,5),camada=-8)
    s.prop('livros',472,312); s.prop('vaso',64,311,(-12,-8,12,6))
    s.lampiao(245,119,[237,184,110]); s.lampiao(402,191,[239,198,126])
    s.placa(246,27,'BIBLIOTECA')
    s.porta('galeria',102,337,'s')
    return s


def academia():
    s=Sala('academia',533,329,'borracha',96)
    s.piso_detalhe((207,161,170,111),'#4f6762','#758e7e')
    for x in (65,162): s.prop('bicicleta',x,164,(-24,-7,26,6))
    s.prop('rack',414,145,(-44,-9,44,5)); s.prop('halter',399,165,(-19,-4,18,4))
    s.prop('saco',474,202,(-10,-11,11,4))
    s.prop('tapete',287,225,camada=-120)
    s.prop('janela',247,95,camada=-19)
    s.prop('ventilador',121,104)
    s.lampiao(321,117,[144,200,185]); s.lampiao(449,122,[160,197,189])
    s.placa(119,32,'ACADEMIA')
    s.porta('galeria',97,291,'s')
    return s


def patio():
    s=Sala('patio',596,377,'grama',109)
    s.oceano(108)
    s.piso_detalhe((170,112,263,243),'#5d6657','#73816a')
    s.piso_detalhe((29,196,536,59),'#616b59','#77816a')
    for x,y in ((65,160),(483,162),(500,292),(77,304)):
        s.prop('canteiro',x,y,(-44,-13,45,8))
        s.prop('arvore',x-11,y-5,(-7,-5,8,3))
    for x,y in ((146,205),(379,209),(407,300)):
        s.prop('banco-patio',x,y,(-38,-8,38,6))
    s.lampiao(140,134,[186,194,137]); s.lampiao(437,131,[202,200,154])
    s.placa(305,77,'PÁTIO')
    s.porta('galeria',296,334,'s')
    return s


def administracao():
    s=Sala('administracao',488,327,'lajota',103)
    s.prop('janela',145,99,camada=-20); s.prop('janela',379,99,camada=-22)
    for x in (62,261,333): s.prop('arquivo',x,132,(-26,-7,26,6))
    for x,y in ((135,197),(343,213)):
        s.prop('cadeira',x-7,y-28,(-12,-5,13,5))
        s.prop('mesa-admin',x,y,(-37,-16,45,5))
        s.prop('monitor',x-10,y-24,camada=30)
        s.prop('documentos',x+28,y-22,camada=28)
    s.prop('ventilador',414,137,(-12,-8,12,4))
    s.prop('vaso',450,243,(-12,-8,12,5))
    s.lampiao(230,121,[163,212,220]); s.lampiao(449,158,[151,196,231])
    s.placa(246,26,'ADMINISTRAÇÃO')
    s.porta('galeria',99,285,'s')
    return s


def gera_mapa():
    salas = [entrada(),galeria(),celas(),refeitorio(),biblioteca(),academia(),patio(),administracao()]
    return {s.nome:s.metadados() for s in salas}, objetos()


if __name__ == '__main__':
    mapas, prop = gera_mapa()
    (EP/'mapas-interior.js').write_text(
        '// Gerado por atelie/mapa_interno16.py\nconst SETORES16 = '+json.dumps(mapas,ensure_ascii=False,indent=2)
        + ';\nconst OBJETOS_INTERNOS16 = '+json.dumps(prop,indent=2)+';\n'
        + 'for (const a of Object.values(SETORES16)) MP[a.img] = a;\n', encoding='utf-8')
