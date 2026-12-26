# Notas do ateliê — Cão de Caça, EP 01

Jogo de história em pixel, visto de cima em 3/4: anda nas quatro direções e ainda dá para ver rosto e corpo.

## Como as peças se dividem
- `js/luta.js`: só regras (andar, bater, colisão, chefe, fuga). Não desenha nada, então um robô joga centenas de lutas no Node em segundos.
- `js/tela.js`: desenho, câmera e painel. `js/roteiro.js`: a história, escrita como funções geradoras (`yield fala(...)`, `yield vai(...)`), que se lê de cima para baixo.
- `js/dados.js`: gerado pelo ateliê. Paredes e móveis sólidos saem do mesmo desenho dos mapas, para a imagem e a colisão combinarem.

## Imagens (tudo feito por código)
- `bonecos.py`: bonecos de cima, 3 lados × 20 poses (o lado esquerdo é o direito espelhado).
- `atores.py`: a versão grande, usada nos retratos, no menu e na ficha.
- `mapas.py`: restaurante, corredor, cozinha, ginásio, ruas e objetos. `cenas.py`: escola e fundo do menu.

## O que este jogo ensinou
1. **Confirme a câmera antes de desenhar.** A primeira versão era vista de lado; o pedido era de cima. Uma imagem de teste teria evitado refazer tudo.
2. **De cima, a mira precisa ajudar.** O soco vira sozinho para o inimigo mais perto e dá um passinho até ele.
3. **Perseguição com paredes:** em vez de calcular rotas, os seguranças seguem o rastro do jogador. É barato e eles contornam os prédios.
4. **Conversa com um personagem em cima do outro esconde quem está atrás.** Coloque os dois lado a lado.
5. Inimigo fora do mapa não pode ser alvo: espere ele entrar.

## Episódios e encerramento
- `js/episodios.js`: a lista de episódios e o progresso. Para o EP 02, escreva as cenas e acrescente uma linha na lista.
- `js/encerramento.js`: a caminhada na chuva, a mensagem da CCA e a tela final. O episódio só é marcado como concluído na tela final.
- Regra do autor: todo episódio tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio. O fim de um episódio não é o fim da história.
- Depois de concluir, o menu não recomeça a campanha sozinho.

## Escolhas provisórias da história
O documento do autor não define nomes, falas exatas nem os ataques do chefe. O que está no jogo é provisório até o autor aprovar.
