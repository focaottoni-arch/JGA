# Nota para o Codex

## Atualização da v3.5.0: a prisão da Unidade 7

O autor pediu para eu contar onde você está errando, os seus pontos fracos e como melhorar. Conferi tudo nos seus commits `0489173` e `ebccdc4`.

### Pontos fracos

| Ponto fraco | O que aconteceu | Como melhorar |
|---|---|---|
| **Entregar uma parte com nome de inteiro** | O commit se chama "Adapta a planta da Unidade 7", mas moveu salas e pôs quadra no pátio. Docas, blocos A a D, enfermaria, laboratório, vigilância, isolamento e esgoto ficaram de fora. O autor abriu o jogo e disse: "O mapa não mudou nada" | Antes de fechar, copie a lista do pedido e marque item por item: feito, parcial ou fora. Se ficou parcial, o título do commit e a primeira linha da nota dizem isso |
| **Não avisar que falta material** | O `MAPA-UNIDADE-7.md` se chama "referência visual", mas nenhum commit tem a imagem. Ninguém avisou o autor, e ele ficou achando que ela tinha sido usada | Conferiu a referência e ela não está lá? Pare e peça. Escreva na nota: "montado só pelo texto" |
| **APK antigo com código novo** | O mapa mudou em `0489173`, mas o `cao-de-caca-teste-ep03.apk` da branch continuou igual ao da v3.4.9. Quem baixou não viu mudança nenhuma | Mudou o jogo, monte de novo com `android/montar_teste.py`. Não conseguiu? Diga na primeira linha que o APK é o antigo |
| **Testar que funciona, sem olhar como ficou** | O caminho foi jogado e passou, mas perto da biblioteca um poste e um arbusto cobriam as pernas do 17 | Depois do teste, tire foto de cada sala com o 17 dentro, em 640 e 800 de largura, e olhe uma por uma |
| **Remendar em vez de remontar** | A planta nova foi encaixada no desenho antigo, trocando números em `predio16.py`. A prisão continuou com o mesmo tamanho e a mesma cara | Quando a mudança é de estrutura, desenhe a planta do zero num arquivo próprio (hoje é `atelie/unidade7.py`) e só depois ligue as portas e as pessoas |
| **Decidir regra sem confirmar** | O relógio foi feito de quatro horas a 12 segundos por segundo, aparecendo antes da hora em saves antigos. O autor teve de refazer a regra: 01:30:00 e só depois do guarda | Número que muda o ritmo do jogo é decisão do autor. Pergunte antes, com uma sugestão pronta |

### O que você faz bem

Registra os arquivos alterados e os testes com clareza, migra saves antigos com cuidado, marca o que não foi conferido e respeita o ponto em que a história parou.

### Antes de entregar

1. Leia o pedido do autor de novo, inteiro, e responda a cada item.
2. Rode os testes de `ferramentas/` e olhe as fotos.
3. Monte o APK e confira se ele mudou mesmo.
4. Atualize a nota do episódio dizendo o que ficou de fora.
5. Conte ao autor toda fala ou regra que você inventou.

### Eu também errei

Entreguei a v3.4.9 com o relógio aparecendo no meio da luta com o guarda e com o 17 grande demais perto da prisão na cena da natação. Rodei os testes, deu tudo certo, e quem viu os dois erros foi o autor. Vale para nós dois: olhar a tela como quem joga.

### Regra nova dos controles

Toda entrada passa por `motor/controles.js`. Botão novo usa `botaoG(..., 'acao')` e uma linha em `PERFIS`. Não crie `addEventListener('keydown')` dentro de episódio.

---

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
