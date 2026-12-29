"""Gera as folhas e os palcos de A Fuga."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw
from ep16 import BASE, VIGIA, FANTASMA, passos, natacao
from rig6 import W, H, figura

IMG = Path(__file__).resolve().parents[1] / 'temporada-2/ep-04-a-fuga/img'
ROUPA = dict(VIGIA, bone='', c='#587277', manga='#5c777b', ante='#81999a',
             pn='#505961', bota=False)
PESSOAS = [
    dict(ROUPA, z=.77, alt=-3.5, h='#413132'),
    dict(ROUPA, z=.86, alt=-2, h='#413132'),
    dict(ROUPA, z=.94, alt=-.6, h='#413132'),
    dict(ROUPA, z=1.05, alt=.4, h='#413132'),
    dict(ROUPA, z=.78, alt=-3.4, h='#be9b52', c='#777363'),
    dict(ROUPA, z=.79, alt=-3.3, h='#264042', pele='#885e49'),
    dict(ROUPA, z=1.08, alt=.8, h='#65564e', c='#b6c3b1', manga='#b6c3b1'),
    VIGIA,
    FANTASMA,
]

def folhas():
    for i, visual in enumerate(PESSOAS):
        poses = [BASE, *passos(False), dict(BASE, bd=(55,12,45,0), hd=12),
                 dict(BASE, bd=(75,25,40,4), hd=16)]
        folha = Image.new('RGBA', (W * len(poses), H * 3))
        if i == 8:
            poses = [BASE, *natacao(), *poses[-2:]]
        for j, lado in enumerate('bcl'):
            for k, pose in enumerate(poses):
                folha.paste(Image.fromarray(figura(visual, lado, pose)), (k * W, j * H))
        folha.save(IMG / f'elenco-fuga-{i}.png')

def palco(nome, parede, piso, luz, objetos):
    rng = Random(nome)
    im = Image.new('RGB', (900, 430), piso[0])
    d = ImageDraw.Draw(im)
    for y in range(0, 112, 13):
        for x in range(-18 * (y // 13 % 2), 900, 36):
            d.rectangle((x, y, x + 34, y + 11), fill=rng.choice(parede))
    for y in range(112, 430, 24):
        for x in range(0, 900, 38):
            d.rectangle((x, y, x + 36, y + 22), fill=rng.choice(piso))
            d.point((x + rng.randrange(35), y + rng.randrange(22)), fill=piso[-1])
    d.rectangle((0, 103, 899, 116), fill='#252635')
    d.line((0,117,899,117), fill=luz, width=2)
    for x in (76, 270, 455, 642, 825):
        d.rectangle((x-16, 23, x+16, 29), fill='#20212b')
        d.line((x-12, 26, x+12, 26), fill=luz, width=2)
    for x, y, w, h, c in objetos:
        d.ellipse((x-8,y+h-6,x+w+12,y+h+6),fill=piso[0])
        d.rectangle((x,y,x+w,y+h),fill=c,outline='#222432',width=2)
        d.line((x+3,y+3,x+w-3,y+3),fill=luz)
        if nome == 'enfermaria-fuga':
            d.rounded_rectangle((x+6,y+5,x+w-5,y+h-9), radius=5, fill='#a9bcad')
            d.rounded_rectangle((x+9,y+8,x+34,y+h-12), radius=4, fill='#d6dac3')
            d.rectangle((x+41,y+10,x+w-10,y+h-10),fill='#617e79')
            for a in (x+9, x+w-10):
                d.line((a,y+h-7,a,y+h+4), fill='#263745', width=4)
        elif nome == 'galeria-fuga':
            d.rectangle((x+5,y+6,x+w-5,y+h-7),fill='#232533')
            d.rectangle((x+9,y+9,x+w-9,y+h-11),fill='#303547')
            for a in range(x+12,x+w-8,9):
                d.line((a,y+9,a,y+h-10),fill='#777482',width=2)
                d.line((a+2,y+9,a+2,y+h-10),fill='#4d485a')
            d.line((x+5,y+19,x+w-5,y+19),fill='#777482',width=2)
            d.rectangle((x+w-22,y+h//2,x+w-14,y+h//2+7),fill='#9a805f')
        elif nome == 'patio-cca-fuga':
            for b in range(y+5,y+h-3,6):
                d.line((x+5,b,x+w-5,b),fill='#363c38',width=2)
            for a in (x+10,x+w-10):
                d.line((a,y+h-4,a,y+h+6),fill='#292a34',width=4)
        else:
            d.line((x+3,y+4,x+w-3,y+h-4),fill='#9b8872',width=3)
            d.line((x+w-3,y+4,x+3,y+h-4),fill='#8c7865',width=3)
            d.rectangle((x+4,y+6,x+w-4,y+h-6),outline='#484857',width=2)
    if nome == 'enfermaria-fuga':
        for x in (100, 390, 670):
            d.rectangle((x,55,x+144,104),fill='#384b52',outline='#2b383f',width=3)
            d.rectangle((x+7,62,x+137,97),fill='#77928e')
            for a in range(x+15,x+136,28):
                d.line((a,62,a,97),fill='#53716d',width=2)
        d.rectangle((436,68,465,92),fill='#c6d1bb')
        d.rectangle((448,72,453,88),fill='#8b5054')
        d.rectangle((443,77,458,82),fill='#8b5054')
    elif nome == 'galeria-fuga':
        for x in (125,350,637):
            d.rectangle((x,66,x+120,103),fill='#262735',outline='#757078',width=2)
            for a in range(x+8,x+118,10):
                d.line((a,67,a,101),fill='#69646d',width=2)
            d.ellipse((x+48,54,x+62,61),fill='#e67564')
        for x in range(20,880,16):
            d.polygon(((x,349),(x+5,349),(x+12,354),(x+7,354)),fill='#977362')
    elif nome == 'patio-cca-fuga':
        d.rectangle((180,215,730,395),outline='#9b8772',width=2)
        d.line((455,216,455,395),fill='#9b8772',width=2)
        d.ellipse((417,268,493,342),outline='#9b8772',width=2)
    else:
        for x in range(30,900,52):
            d.line((x,310,x,376),fill='#222e3a',width=5)
            d.line((x+2,314,x+2,343),fill='#818a80')
        d.line((0,330,900,330),fill='#65706c',width=4)
        d.line((0,341,900,341),fill='#4f615e',width=3)
    for _ in range(4900):
        x,y = rng.randrange(900),rng.randrange(430)
        if rng.random() < .66:
            r,g,b = im.getpixel((x,y))
            delta = rng.choice((-8,-3,4,8))
            d.point((x,y),fill=tuple(max(0,min(255,v+delta)) for v in (r,g,b)))
    im.save(IMG / (nome+'.png'))

if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    folhas()
    palco('enfermaria-fuga', ['#6d7976','#65736e','#74827b'],
          ['#495657','#60716e','#647573'], '#d3e6bd',
          [(130,149,118,34,'#9db2a8'),(398,148,98,43,'#68817d'),(630,148,124,30,'#a6b4ab')])
    palco('patio-cca-fuga', ['#574e4e','#6c5d54','#63534f'],
          ['#594a43','#6c5b4e','#726252'], '#dbb781',
          [(135,156,120,27,'#66735d'),(380,156,70,46,'#75645b'),(640,156,120,27,'#66735d')])
    palco('galeria-fuga', ['#432e3b','#53323c','#624047'],
          ['#302d3d','#443443','#51404b'], '#c96b6a',
          [(120,134,130,48,'#5f5968'),(350,134,128,48,'#5f5968'),(637,134,130,48,'#605c65')])
    palco('cais-fuga', ['#243c4c','#2a4452','#304b5b'],
          ['#263644','#374954','#41565c'], '#8bb8b3',
          [(80,133,60,38,'#64777a'),(230,137,70,32,'#627079'),(674,133,123,33,'#50656f')])
