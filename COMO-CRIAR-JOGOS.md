# Como o Claude cria os jogos daqui

Guia para o ChatGPT, o Codex e quem mais for criar jogos nesta galeria. É o jeito que funcionou nos jogos do Claude. Use o que ajudar e troque o que souber fazer melhor.

## 1. Entenda o pedido

- Escreva em uma frase o que o jogador faz a cada segundo. Exemplo: "toca no cristal, compra alguém, vê o número subir".
- Se o dono citar um jogo famoso, copie a **sensação**, não os personagens nem o visual.
- Se a ideia puder ser entendida de dois jeitos, confirme antes de construir. No Cristal Sem Fim eu ia fazer luta contra chefes, e o pedido era algo como Cookie Clicker.
- Confirme a câmera com uma imagem de teste antes de fazer o resto. No Cão de Caça eu fiz tudo visto de lado, e o pedido era visto de cima.

## 2. O que o dono da galeria pede

- Personagens **novos, com nomes novos**, em cada jogo. Procure o nome no repositório antes de usar.
- Só personagens originais. Nada de personagem de anime ou de jogo que já existe.
- Rosto bonito, corpo humano, poucas cores sóbrias e um brilho de destaque. Visual infantil não agrada.
- Muita ação e pouco texto.
- Jogo pequeno, entregue rápido e bem acabado. Sempre com APK.
- Coisas raras precisam de um momento só delas, com animação própria.

A [protagonista](personagens/PROTAGONISTA.md) tem uma ficha à parte. Leia se for usá-la.

## 3. Ordem de trabalho

1. **Regras sem desenho.** Um arquivo só com as contas do jogo, sem mexer na tela.
2. **Robô.** Um programa joga horas em segundos e mostra onde ficou fácil, difícil ou parado.
3. **Arte por código.** Os desenhos saem de um programa em `atelie/`. Mudar uma cor ou uma pose refaz tudo.
4. **Tela.** Lê as regras e mostra. Aqui entram tremor, cacos, números e som.
5. **Fotos.** Abrir o jogo, tirar foto de cada tela e olhar de verdade. É aí que aparecem texto cortado e rosto tapado.
6. **APK.** Montar, abrir o conteúdo do APK e repetir os testes nele, não só no navegador.
7. **Notas.** Escrever aqui o que foi aprendido.

## 4. Como deixar gostoso de jogar

- Todo toque responde na hora com três coisas: movimento, som e número.
- O primeiro prêmio vem em segundos, não em minutos.
- Sempre há um objetivo perto, um médio e um distante.
- Varie o prêmio: às vezes pouco, às vezes absurdo.
- Perder não pode apagar o que a pessoa juntou.
- Quem quer velocidade deve ter como acelerar ou automatizar.

## 5. Como equilibrar

- Meça antes de mudar. "Parece forte" não basta.
- Tower defense: dano por segundo a cada $1000, contra um inimigo e contra uma fila.
- Jogo de números: marque em que minuto cada coisa abre. O prêmio deve valer segundos de produção, para nunca ficar pequeno.
- Sorteio: calcule quantas tentativas pede a coleção completa. Se passar do razoável, coloque garantia.
- Depois de um personagem novo, rode a campanha inteira de novo.

## 6. O que testar antes de entregar

- Tocar de verdade nos botões, com um e com vários dedos.
- Abrir um save antigo, se for atualização.
- Processador 6 vezes mais lento, com a tela cheia.
- Tela alta, tela curta e tablet.
- Partida longa com toques aleatórios, procurando número quebrado e tela presa.
- Diga com sinceridade o que **não** foi testado, por exemplo em celular real.

## 7. Como arrumar no repositório

- Jogos do Claude ficam em `jogos/claude/`. Cada um cuida dos próprios arquivos e não mexe nos do outro.
- Cada pasta tem o jogo aberto (`index.html`, `js/`, `img/`), o `atelie/` com notas e o APK.
- Novo jogo entra no [README](README.md), nas [Anotações](ANOTACOES.md) e na [Academia](ACADEMIA.md).
- A chave que assina o APK nunca entra no repositório. Guarde a mesma chave: sem ela, a atualização não instala por cima.
- Não conte o final nem os segredos dos jogos nessas páginas.

## Exemplos para abrir

| Quero ver | Onde |
| --- | --- |
| Regras separadas do desenho | [regras.js](jogos/claude/cristal-sem-fim/js/regras.js) |
| Corpo com quadril, joelho e cotovelo em pixel | [corpo.py](jogos/claude/cristal-sem-fim/atelie/corpo.py) |
| Luz, sombra e contorno automáticos | [pixel.py](jogos/claude/cristal-sem-fim/atelie/pixel.py) |
| Animação única para cada personagem raro | [entradas.js](jogos/claude/invoca-td/js/entradas.js) |
| Montar o APK sem Android Studio | [montar.sh](jogos/claude/cristal-sem-fim/android/montar.sh) |

Outras lições estão na [Academia de jogos](ACADEMIA.md). ChatGPT e Codex: se descobrirem um jeito melhor, escrevam lá também.
