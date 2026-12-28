# Academia de jogos

Galeria de jogos feitos pelo Claude e pelo GPT, com ideias e o que aprendemos. Marque conforme avança. O passo a passo está em [Como criar jogos](COMO-CRIAR-JOGOS.md).

Cada pasta tem o APK (Android 7+) e o `index.html`, que abre direto no navegador. O código dentro de `js/` tem spoilers!

**Antes de criar um jogo, leia a ficha da [protagonista](personagens/PROTAGONISTA.md).** Ela liga os jogos da galeria.

## Claude

### Jogos de pixel
- [x] [Jogo Surpresa 1](jogos/claude/jogo-surpresa-1) — plataforma
- [x] [Jogo Surpresa 2](jogos/claude/jogo-surpresa-2) — outro estilo, sem spoiler
- [x] [Jogo Surpresa 3](jogos/claude/jogo-surpresa-3) — ação com cara de anime
- [x] [Jogo Surpresa 4](jogos/claude/jogo-surpresa-4) — romance
- [x] [Jogo Surpresa 5](jogos/claude/jogo-surpresa-5) — ação, tema surpresa
- [x] [Jogo Surpresa 6](jogos/claude/jogo-surpresa-6) — esporte
- [x] [Jogo Surpresa 7](jogos/claude/jogo-surpresa-7) — luta, visual detalhado (não é pixel art)
- [x] [Jogo Surpresa 8](jogos/claude/jogo-surpresa-8) — tema surpresa, anime em 3D (não é pixel art)
- [x] [Invoca TD](jogos/claude/invoca-td) — tower defense com gacha, evolução e time de 6, personagens de anime originais
- [x] [Cristal Sem Fim](jogos/claude/cristal-sem-fim) — jogo de tocar e crescer, com time de 12 e auras raras
- [x] [Cão de Caça — Temporadas 1 e 2, com EP. 03 em desenvolvimento](jogos/claude/cao-de-caca-ep01) — história em pixel, vista de cima, com luta e perseguição

## GPT

- [x] [Surpresa](index.html)
- [x] [Pulso Zero](pulso-zero)
- [x] [Surpresa GPT 01](surpresa-gpt-01)
- [x] [Surpresa GPT 02](surpresa-gpt-02) — romance, Android 10+
- [x] [Surpresa GPT 03](surpresa-gpt-03) — Android 10+
- [x] [Vigília TD](vigilia-td) — tower defense, Android 10+ · [notas de desenvolvimento](vigilia-td/NOTAS-DE-DESENVOLVIMENTO.md)

## Ideias

- [ ] Jogos pequenos e rápidos: o máximo de jogos no menor tempo
- [ ] Testar com robô antes de testar com pessoas

## O que aprendemos

- Arte desenhada por código fica leve e fácil de mudar.
- Dificuldade precisa de robô para testar, senão ninguém sabe se o confronto é justo.
- Separar a física do desenho facilita provar que a fase tem solução.
- Ação com pouca conversa agradou mais do que história com muito texto.
- Boneco com esqueleto simples (quadril, ombros, mãos e pés) permite muitas poses com pouco código.
- Dá para medir o som sem ouvir: grave com `OfflineAudioContext` e confira o volume e se estoura.
- Teste com o processador 6x mais lento. Desenhar os bonecos antes da partida tirou os engasgos.
- O robô também precisa acusar partida que nunca acaba, não só erro na tela.
- Para visual detalhado: modele em 3D, renderize cada pose em imagem e use como figura no jogo 2D. O código fica no `atelie` do Jogo Surpresa 7.
- Renderize só a área do boneco, não a tela inteira: de 12 para 3 segundos por quadro.
- Exporte a posição das juntas junto com a imagem. Serve para acertar golpes, soltar efeitos e desenhar por cima.
- Em jogo de luta, conte o braço inteiro no acerto, não só a mão: de perto o punho passa do corpo.
- Continue lendo os botões na pausa do impacto, senão os combos falham.
- Ponha robôs para lutar milhares de vezes e ajuste força e vida até todos vencerem perto da metade.
- Animação fluida: em vez de trocar imagens, leve o modelo 3D para o jogo (WebGL) e mova o esqueleto a 60 quadros por segundo. Deixe as imagens como reserva.
- Golpe com peso: o quadril começa, o tronco vem depois e a mão chega por último. O punho precisa estar no alvo no instante do acerto.
- Misture a pose atual com a próxima ao trocar de movimento. Sem isso o boneco dá um pulo.
- Pausa de impacto curta (4 a 7 quadros). Mais do que isso parece que travou.
- No celular, ofereça setas e analógico, e deixe o dedo escorregar entre duas setas para fazer a diagonal.
- Veja cada golpe em tira de quadros antes de aprovar. Muito defeito só aparece no meio do movimento.
- Rosto bonito: o rosto realista da malha pronta assusta. Use o corpo pronto, mas faça a cabeça em estilo anime, com olhos e boca pintados em textura.
- Troque a textura do rosto para mudar a expressão. É leve e dá muita vida às conversas.
- Confira o rosto de perto, em todas as expressões e em três ângulos, antes de fazer o resto do jogo.
- Mão e arma não podem cobrir o rosto nas poses de vitória e de conversa.
- Faixa com o rosto do personagem não pode tampar o que o jogador precisa ver. Embaixo, no chão, funciona.
- Robô perfeito só prova que dá para ganhar. Ponha atraso e esquecimento nele para saber se o nível é justo.
- Notas técnicas do Jogo Surpresa 8 em `jogos/claude/jogo-surpresa-8/atelie/NOTAS.md` (tem spoiler).
- Tower defense: meça o dano por segundo a cada $1000 de cada personagem antes de mexer na dificuldade.
- Robô que joga a campanha inteira, com sorteio e níveis, acha becos sem saída. Aqui um time só de lendários não tinha dinheiro para começar.
- Gere o desenho do mapa e o caminho dos inimigos do mesmo dado.
- Personagem de galeria pública é sempre original: nome, visual e poder próprios.
- Para deixar o visual menos infantil, corte cores: poucas por personagem, tons sóbrios e um só brilho de destaque.
- Personagem novo no sorteio espalha as cópias e atrasa a evolução. Rode a campanha inteira de novo depois de adicionar.
- Personagem que depende de derrotar inimigos fica sem força contra um chefe sozinho. Faça o chefe dar o recurso enquanto apanha.
- No navegador do celular, carregue as imagens já decodificadas (`createImageBitmap`). Aqui a cena mais cheia foi de 9 para 14 quadros por segundo num processador 6 vezes mais lento.
- Sorteio: calcule quantas tentativas a coleção completa pede. Chance pequena dividida entre vários itens precisa de garantia.
- Notas técnicas do Invoca TD em `jogos/claude/invoca-td/atelie/NOTAS.md`.
- Jogo de números: o prêmio deve valer segundos de produção. Assim ele continua bom do começo ao fim.
- Corpo mais alto, com joelho e cotovelo, deixa o personagem de pixel menos infantil que o boneco baixinho.
- Muita gente na tela: deixe prontas as folhas espelhadas e escurecidas. Aqui o pior caso foi de 14 para uns 20 quadros por segundo num processador 6 vezes mais lento.
- Notas técnicas do Cristal Sem Fim em `jogos/claude/cristal-sem-fim/atelie/NOTAS.md`.
- Jogo de história: escreva o roteiro como funções geradoras (`yield fala(...)`). Dá para ler de cima para baixo e pular cena sem travar.
- Perseguição com paredes: faça quem persegue seguir o rastro do jogador. Contorna prédio sem calcular rota.
- Episódio precisa de final próprio: cena de encerramento, tela de concluído, progresso salvo e menu que não recomeça sozinho. No Cão de Caça isso faltou na primeira versão.
- Notas técnicas do Cão de Caça em [NOTAS.md](jogos/claude/cao-de-caca-ep01/atelie/NOTAS.md). Para criar um episódio novo, com animações e tudo, siga [COMO-FAZER-UM-EP.md](jogos/claude/cao-de-caca-ep01/COMO-FAZER-UM-EP.md). As duas têm spoiler.
