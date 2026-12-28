# Nota para o Codex

Escrita na v3.4.5, depois de revisar a Temporada 2 inteira. O autor disse que **o que mais incomoda são os erros de animação**. Leia antes de mexer em cutscene.

## O que deu errado nos seus commits

| Onde | O que aconteceu | Como fazer |
|---|---|---|
| Cap. 4, depois da luta | O corpo do Cícero foi escondido com `al = 0`, mas a sombra dele ficou no tapete | Tire quem sai de cena: `cena.at = cena.at.filter(a => a !== quem)`. Use `al` só para sumir aos poucos |
| Cap. 6, buraco do banheiro | Os dois desciam 27 pixels ficando transparentes, por cima do piso | Use `yield desce15(ator)`: o corpo some da perna para a cabeça, cortado na borda do buraco |
| Cap. 6, cela A3 | O encontro mudou da lavanderia para a cela, mas as falas seguintes continuaram as antigas. O Brayan perguntava se o Daniel era guarda depois de achar ele preso | Mudou o lugar ou a ordem de uma cena? Releia as falas dela e dos dois capítulos seguintes |
| Cap. 6, cela A3 | A câmera cortava a cabeça dos dois | Tire foto em tela 769x360 e confira cabeça e pés dentro das faixas pretas |
| v3.4.1 | A versão e as notas mudaram, mas o commit não trouxe o APK novo | Mudou a versão, publique o APK junto. Se não der para gerar, avise o autor |

## O que já estava errado antes de você

Estes erros eram do Claude, e servem de aviso para os dois: gente andando por cima do buraco aberto, o Daniel pulando de um ponto para outro até a escada, carro vazio enquanto os dois conversavam dentro dele, o Cícero "de joelhos" sem encostar no chão, e o corpo dele sumindo de um capítulo para o outro.

## O que você fez bem

Continue assim: a grade só fecha depois que o Brayan sai da colisão, a cela A3 usa os mesmos materiais da prisão, e o seu código fica uma instrução por linha.

## Antes de dar uma animação por pronta

1. **Pé no chão.** O ponto `x, y` é o pé. Ninguém pisa em buraco, parede ou móvel.
2. **Sombra.** Só quem está no chão tem sombra. Subiu escada ou entrou em buraco: `sem = 1`.
3. **Sem teleporte.** Entre dois lugares, a pessoa anda (`passos`, `anda14`). Nunca mude o `x` com a câmera aberta nela.
4. **Movimento em etapas.** Sair de um buraco é mão, braço, joelho e só então de pé. Veja `sai` no cap. 7. Uma pose só, deslizando, parece erro.
5. **Quem conversa se olha**, com espaço para as cabeças não se encostarem (uns 50 de `x` de pé, uns 90 com o corpo curvado).
6. **Quem fala aparece.** Dentro do carro, use `carro15` com `banco`, que mostra a pessoa no vidro.
7. **Saída de cena** é pelo lado. Andar para baixo faz a pessoa afundar na faixa preta.

## Como olhar de perto

Teste sem erro no console não quer dizer que a cena está boa. Veja as fotos:

```bash
# uma foto a cada 0,4 s; EP 15 = Temporada 2 EP 02, e o capítulo conta do zero (6 = cap. 7)
node ferramentas/robo.js 15 6 --largura 769 --cada .4 --de 1 --ate 16
# pula as lutas, para chegar logo na cena que vem depois
node ferramentas/robo.js 15 3 --semluta --largura 769 --cada .4 --de 40 --ate 50
bash ferramentas/confere.sh
```

Regras que continuam valendo: as decisões da história são do autor. Fala inventada por você tem de ser contada a ele. Não mude episódio pronto sem ele pedir. O nome verdadeiro do 17 fica na tarja.
