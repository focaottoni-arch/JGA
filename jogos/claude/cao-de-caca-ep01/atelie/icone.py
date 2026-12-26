# Ícone do aplicativo: rosto do 17 sobre vermelho escuro.
from PIL import Image, ImageDraw
A = Image.open('../img/atores.png').convert('RGBA'); i = 3 * 42; h = A.crop((i % 21 * 136 + 38, i // 21 * 116 + 26, i % 21 * 136 + 80, i // 21 * 116 + 68)); I = Image.new('RGBA', (48, 48), (124, 28, 46, 255)); d = ImageDraw.Draw(I)
for k in range(-48, 48, 12): d.polygon([(k, 48), (k + 5, 48), (k + 53, 0), (k + 48, 0)], fill=(148, 38, 58, 255))
I.alpha_composite(h, (3, 6)); d.rectangle([0, 0, 47, 47], outline=(20, 14, 22, 255), width=2); I.resize((192, 192), 0).save('../android/res/drawable-nodpi/icone.png')
