# Ícone do aplicativo: a Rainha Luma saindo do portal.
from pixel import *
s = Des(64, 64); s.ret(-2, -2, 70, 70, '#3c1c78', linha=0, luz=.6); s.eli(32, 32, 29, 29, '#e8b04c'); s.eli(32, 32, 25.5, 25.5, '#1c0c38', linha=0, luz=.3)
for k in range(3): s.lin([(32 + math.cos(k * 2.09 + i * .24) * (24 - i * 1.4), 32 + math.sin(k * 2.09 + i * .24) * (24 - i * 1.4)) for i in range(14)], [4, 1.4], ['#c86cff', '#5cd8ff', '#ff6cc8'][k], linha=0)
o = Image.fromarray(s.fim(0)); h = Image.open('../img/herois.png').crop((280, 0, 336, 56)); o.alpha_composite(h, (5, 6)); o.convert('RGB').resize((512, 512), 0).save('../android/res/drawable-nodpi/icone.png', optimize=True)
