# Notas do ateliê — Cão de Caça, EPs 01 a 09 (tem spoiler)

> O jogo está separado em pastas por episódio e capítulo: veja [GUIA.md](../GUIA.md). Antes de rodar qualquer arquivo daqui, use `python3 ferramentas/pastas.py junta`; depois, `separa`.

Jogo de história em pixel, visto de cima em 3/4: anda nas quatro direções e ainda dá para ver rosto e corpo.

## Como as peças se dividem
- `motor/luta.js`: só regras (andar, bater, colisão, chefe, fuga). Não desenha nada, então um robô joga centenas de lutas no Node em segundos.
- `motor/tela.js`: desenho, câmera e painel. `motor/roteiro.js`: a história, escrita como funções geradoras (`yield fala(...)`, `yield vai(...)`), que se lê de cima para baixo.
- `motor/dados/dados.js`: gerado pelo ateliê. Paredes e móveis sólidos saem do mesmo desenho dos mapas, para a imagem e a colisão combinarem.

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
- `motor/episodios.js`: a lista de episódios e o progresso. Para um episódio novo, escreva as cenas e acrescente uma linha na lista.
- `motor/encerramento.js`: a caminhada na chuva, a mensagem da CCA e a tela final. O episódio só é marcado como concluído na tela final.
- Regra do autor: todo episódio tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio. O fim de um episódio não é o fim da história.
- Depois de concluir, o menu não recomeça a campanha sozinho.

## Escolhas provisórias da história
O documento do autor não define nomes, falas exatas nem os ataques do chefe. O que está no jogo é provisório até o autor aprovar.

## EP 02 e EP 03: onde fica cada coisa
- `temporada-1/ep-02-alvo-novo/pecas.js` e `temporada-1/ep-03-primeiro-o-trafico/pecas.js`: as cenas. `atelie/ep02.py` e `atelie/ep03.py`: os mapas, bonecos e objetos de cada um (saem em `img/` e em `temporada-1/ep-02-alvo-novo/dados.js` e `temporada-1/ep-03-primeiro-o-trafico/dados.js`).
- Escuridão do bunker: uma folha escura com buracos de luz (`breu`). Só as luzes que aparecem na tela são desenhadas.
- Armas do EP 03: `pistolas(L)` liga o botão TIRO. São equipamento de fantasia, com mira automática, recarga sozinha e sem sangue. Escudo só abre de perto.
- Homem careca: `carecaIA` em `motor/luta.js`. `e.fase` muda o jeito dele (0 confiante, 1 desesperado, 2 em pânico) e `e.piso` é a vida em que a luta para e a cena entra.
- Falas: `motor/voz.js` toca um barulhinho por sílaba, com um timbre para cada personagem (tabela `BIP`). O autor não quer leitura por voz de IA. O 17 é o único que nunca varia de nota.

## Cena "Ao vivo" (fim do EP 03)
- `temporada-1/ep-03-primeiro-o-trafico/telejornal.js`: o telejornal, a sala com a TV e as legendas. `atelie/jornal.py` desenha o detetive e a apresentadora; `atelie/jornal_cenas.py`, o estúdio, a fábrica, a viatura e a sala.
- Cada pessoa é feita de camadas: corpo, cabeça em 3 giros, olhos, sobrancelhas, boca e braços. A boca segue a letra que está sendo escrita.
- Cortes de câmera ficam em `PLANO`; a cena pede `corte('det', 11)` e a câmera se aproxima sozinha.
- O detetive se chama Michael Aurora (nome dado pelo autor).
- Nomes provisórios: canal "Vértice" e fábrica "Leite Luares".

## Gravador e PULAR (1.4)
- `motor/gravador.js`: cada capítulo por onde o jogador passou vira uma fita. A mesma cena roda de novo, sem as partes jogáveis e sem mexer no progresso (`REVER`).
- Parte jogável nova precisa dizer onde o 17 terminaria: `jogando(f, poeEm(x, y))`. Capítulo que é só luta vai em `semFita`.
- PULAR só aparece no que já foi visto. `S.visto['3.7']` guarda quantos pedidos da cena já passaram; pular para sozinho no primeiro que for novo.
- `atelie/rua3.py`: a rua do galpão, o 17 andando de frente (16 quadros) e o homem sentado.

## EP 04 (em desenvolvimento)
- `temporada-1/ep-04-marcas-do-passado/pecas.js`: as três cenas iniciais. `atelie/ep04.py`: Aurora em miniatura, policiais, perita, sala das gravações e cartuchos (saem em `temporada-1/ep-04-marcas-do-passado/dados.js`).
- Policial e perita usam as mesmas camadas do telejornal. `pessoa('pol')` cria um, `plano(fundo, [[pessoa, x, zoom, zoom final]])` filma de perto, e `retratoVivo` põe esse rosto na caixa de fala.
- `gravacao(...)` é a fita da câmera de rua: `T` é o segundo da fita, então pausar, voltar e repetir é só mudar `FT.v`. O sinal cai antes do desfecho, de propósito.
- `rotina(ator, passos)` dá um serviço repetido para cada policial.
- A marca das munições é a função `marca`. O significado dela não está decidido: não explicar.
- O episódio não tem final ainda (`dev: 1`).

## O que os EPs 02 e 03 ensinaram
1. Fundo desfocado barato: pinte bem pequeno e amplie com suavização, tudo de uma vez só.
2. Boneco pequeno ampliado perde o rosto. Em plano fechado, use o desenho grande.
3. Antes de abrir uma passagem nova, mostre na câmera o que mudou. A seta vai para o próximo passo, não para o objetivo atrás da parede.
4. Fundo desfocado em tela cheia: deixe pronto uma vez por plano e só copie. Ampliar a cada quadro custa caro.
5. O encerramento de cada episódio só marca "concluído" na tela final.

## Limites do autor
Não revelar onde está #12-7, não decidir o destino dele, não mudar a personalidade do 17, nada de sangue ou morte explícita e não inventar o próximo episódio.

## EP 05 — Caça ao Fantasma (em desenvolvimento)
- `temporada-1/ep-05-caca-ao-fantasma/pecas.js` + `atelie/ep05.py` (gera lado17, ladodet, gesto17, cabecas17, cima17, sapato, poente, perfil, telhados, queda, percurso, percurso2, escadaria, objetos5, fundorua e `temporada-1/ep-05-caca-ao-fantasma/dados.js`).
- **Perseguição (`CACA`)**: cada fase tem objetos, o caminho do 17 (`c`: ponto + manobra), pontos de volta (`cp`) e falas. O 17 regula a própria velocidade pela distância; as manobras (salta, mortal, escala, parede, derruba) são só animação. `MODO = 'caca'`, `passoCaca` e `painelCaca`.
- O detetive arranca devagar, tropeça em obstáculo baixo e perde fôlego. O policial da IA repete o rastro do jogador. Sem combate. Se a barra À VISTA zerar, volta ao último ponto do trecho.
- **Câmeras do telhado**: `cobertura` (de lado, estado em `T5`, `tr5(x, y, zoom, giro)`), `ombro` (por cima do ombro, estado em `V5`), `vao` (de cima), `olhos17`, `pe5`, `rosto5`. `T5.k` = velocidade do tempo; `T5.sol` = sol gigante da câmera lenta.
- Limites do autor: a polícia não descobre quem é o 17; nada de morte, combate ou disparo; o episódio não terminou e a próxima parte é pela perspectiva do 17, ainda por definir.
- Um episódio em desenvolvimento libera o seguinte quando todas as cenas foram vistas (`epVisto`).
- EP 03, "A saída": risco vermelho da testa ao chão no homem sentado (`sentado2`), pedido do autor.

## EP 06 — O Preço da Informação (em desenvolvimento, versão 1.7)
- `rig6.py` monta gente a partir de um esqueleto 3D simples; `lutadores6.py` tem as poses de cada lutador; `bustos6.py` os rostos grandes em camadas; `ep06.py` os figurantes, a torcida, os mapas e `temporada-1/ep-06-o-preco-da-informacao/dados.js`.
- `temporada-1/ep-06-o-preco-da-informacao/lutadores-da-arena.js` são as regras: `MOV6` descreve cada golpe em passos (preparo, golpe, recuperação, forma, alcance), `IA6` diz como cada um anda e escolhe, `fere6` como cada um se defende, `prende6`/`preso6` são os eventos de agarrão (equilíbrio, imobilização e clinch).
- `temporada-1/ep-06-o-preco-da-informacao/pecas.js` são as cenas, a torcida (`assaTorcida`), os telões, o chão que avisa o golpe (`chao6`) e as barras (`painel6`).
- Cada luta é um capítulo, então vencer já salva o ponto.
- Trilhas: `martelo`, `vertice`, `mandinga`, `tita`, `imperador` e `imperador3` (última fase) em `som.js`; o campo `x` tem os instrumentos próprios da música. A ginga do Mandinga segue `Som.fase()`.
- Inventado e provisório: nome do bar, aparência do Organizador e da balconista, falas fora do roteiro oficial.
- Não decidido (não inventar): o que o Organizador sabe, onde está o #12-7 e como o episódio termina de verdade.

- Continuidade com o EP 07 (v2.5, pedido do autor): na luta do Titã o Brayan entra pela esquerda e senta na cadeira do meio; na do Imperador já está sentado. `cadeiras6` em `temporada-1/ep-06-o-preco-da-informacao/pecas.js` copia pontos, velocidade e poses do EP 07. Não pode ter fala, som, marcador nem câmera. A luta 4 usa um enquadramento aberto do começo ao fim (`cena.corredor`, em `cam6`), para a chegada aparecer sem a câmera se mexer; no agarrão ele espera. Só o analógico fica mais transparente quando está na frente dele (`cena.atras`).

## EP 07 — O Outro Lado da Moeda (versão 1.8)

- Joga-se só com o Brayan (#12-7), ao mesmo tempo que o EP 06. `temporada-1/ep-07-o-outro-lado-da-moeda/pecas.js` (cenas), `temporada-1/ep-07-o-outro-lado-da-moeda/brigas-de-rua.js` (homens comuns, o Bêbado e os golpes dele), `atelie/ep07.py` e `atelie/lutadores7.py` (imagens).
- Limites do autor: ninguém morre, sem gore, não revelar se Brayan é o nome verdadeiro, não antecipar o confronto entre os dois. O 17 não percebe que está sendo observado.
- Inventado aqui, provisório: as falas que não estavam no roteiro, os rostos e as roupas da cúpula, as lojas da rua, os amigos do Bêbado e o golpe do chinelo.

## EP 08 — Uma Nova Aparência (em desenvolvimento, versão 1.8)

- `temporada-1/ep-08-uma-nova-aparencia/pecas.js`. Ordem obrigatória: barbearia, oito homens, combate, aviso. O autor ainda não quer o final do episódio.
- O moicano vale daqui para a frente (`l8` sem óculos, `l8o` com óculos). Episódios anteriores e lembranças continuam com o visual antigo.
- Provisório: o aviso da VÁLVULA antes da barbearia, o barbeiro e os rostos dos oito.

## Memória

- O autor relatou que a 1.7 fechou sozinha uma vez. A causa não foi reproduzida; o suspeito é memória, porque todas as imagens ficavam abertas o tempo todo.
- `motor/base.js` agora abre cada imagem quando o capítulo precisa e fecha as paradas ao passar do limite (120 MB, 80 em aparelho fraco, 48 no modo leve). `motor/usos.js` lista as imagens de cada capítulo e deve ser refeito quando um episódio novo entrar.
- Medido no navegador do computador, passando pelos EPs 01 a 06: ao abrir, de 374 para 110 MB; no pico, de 515 para 375 MB.
- `Principal.java`: se o Android derrubar a tela do jogo, ela é refeita no mesmo capítulo (`#volta`); se cair duas vezes em 90 s, volta no modo leve (`#leve`). `montar.sh` usa uma classe de mentira só para compilar; ela não vai no APK.
- Armadilha: teste com relógio manual chama `quadro` direto e não percebe se o jogo deixou de dar a partida sozinho. Sempre rodar também um teste em tempo real.

## EP 09 — O Projeto de Eliminação (em desenvolvimento, versão 1.9)
- Cenas em `temporada-1/ep-09-o-projeto-de-eliminacao/pecas.js`; motor da ilha em `temporada-1/ep-09-o-projeto-de-eliminacao/exploracao-da-ilha.js`; mapas, objetos e bonecos em `temporada-1/ep-09-o-projeto-de-eliminacao/dados.js` (gerados por `atelie/ep09.py`, `lutadores9.py` e `bustos9.py`).
- `MODO 'ilha'` = exploração (barco, nado, furtividade). Se um guarda dá o alarme, os que estão perto viram inimigos de `luta.js` e o MODO vira `'luta'`; depois volta. Quem cai fica desmaiado, ninguém morre.
- Terreno em `MP.ilha9.t`: células de 20 px, 0 fundo, 1 raso, 2 terra.
- O uniforme preto do Brayan (`bcc`, `bcm` sem máscara) só existe neste flashback. No presente ele é o `bra` de sempre.
- Fatos do autor: os sentimentos não foram o motivo da saída; só #02-7 e #17-7 são "perfeitos"; os dois também estão na lista e o motivo é segredo; o 17 não acredita; ninguém luta no banco.
- Inventado e provisório: 21 nomes na lista, as anotações sobre os integrantes, os guardas, o arquivista, o sorvete e as falas.
- `q.esp = 1` espelha um busto: em `dupla7`, quem está à direita sempre olha para a esquerda.

## EP 10 — O Cão de Caça (versão 2.0)
- Joga-se com o detetive Michael Aurora. Cenas em `temporada-1/ep-10-o-cao-de-caca/pecas.js`, minijogos do computador em `temporada-1/ep-10-o-cao-de-caca/computador-do-detetive.js`, imagens em `temporada-1/ep-10-o-cao-de-caca/dados.js` (geradas por `atelie/ep10.py`, `lutadores10.py` e `bustos10.py`).
- Pedido do autor: a rede é toda inventada ("O Poço") e nada nela imita um jeito real de entrar em rede nenhuma. Não trocar por procedimento de verdade.
- Os oito homens machucados (`h1x` a `h8x`) só existem no EP 10. Os originais (`h1` a `h8`) não mudaram e são eles que aparecem na gravação.
- A gravação (`quadroVideo10`) é desenhada na hora, com trilhas em `TR10`: tempo, lugar e pose de cada um. Se o confronto do EP 08 mudar, rever as trilhas.
- O símbolo da CCA é a mesma `marca()` das cápsulas do EP 04.
- O detetive agora sabe: o nome CCA, a sigla por extenso, que o símbolo é a assinatura da munição, e como é o homem que ele perseguiu. Não sabe: o número 17, quantos são, quem manda, a equipe 7, a lista, o Brayan.
- Fatos do autor: ele contratou os oito; o encontro no beco não foi coincidência; a última fala ("Então esse é..." / "O Cão de Caça.") não muda.
- Inventado e provisório: o apartamento, o Poço, os fóruns, os três grupos descartados, o gelo, os relatos dos oito e as outras falas.

## Galeria de personagens
- `motor/galeria.js`, lista `GENTE`: retratos, textos e o capítulo em que cada coisa se abre (`[episódio, capítulo]`, o capítulo conta do zero). Quem não apareceu fica em sombra, sem nome.
- Personagem novo: uma linha em `GENTE`. Não escrever ali nada que a história ainda não mostrou.

## EP 11 — Samurai (v2.1)
- Arte: `atelie/bustos11.py` (rosto), `montes11.py` e `ep11.py` (montanha, cachoeira, avião), `lutadores11.py` (63 poses do Samurai), `ep11b.py` (topo do prédio, rua do bar de manhã, corte do elevador vazio).
- Código: `temporada-1/ep-11-samurai/luta-do-samurai.js` (combate só dele) e `temporada-1/ep-11-samurai/pecas.js` (sete capítulos). O rabo de cavalo é desenhado no jogo, elo por elo (`mecha11`), e entra por `F4.sam.antes`.
- Combate: CORTE deixa marcas (até cinco), SAQUE atravessa e abre as marcas, GUARDA na hora certa apara e revida sozinha, PASSO é a esquiva, FOCO vira "Silêncio". O Imperador é o mesmo do EP 06 (mesma IA e golpes).
- Arena vazia: `AR.vazia = 1` desliga torcida, telões e gritos; `arena6()` zera isso.
- Falas do roteiro oficial: "#17-7 e #12-7...", "Dois da equipe perfeita?", "Será fácil...". Todo o resto dos diálogos é provisório.
- Limites do autor: não dizer quem ligou nem quem contratou o Samurai; o detetive não sabe quem ele é; o fim do Imperador é só sugerido.

## EP 12 — Lealdade e Traição (v2.2)
- Arte: `atelie/ep12.py` (mapas, estrada, maleta, objetos; `python3 ep12.py mapas` pula os bonecos) e `lutadores12.py`. Código: `temporada-1/ep-12-lealdade-e-traicao/pistolas-e-duelo.js` (ambiente e duelo) e `temporada-1/ep-12-lealdade-e-traicao/pecas.js` (sete capítulos). Dados em `temporada-1/ep-12-lealdade-e-traicao/dados.js`.
- O 17 usa o visual novo (moicano e terno) com as duas pistolas douradas: `l12o` com óculos, `l12` sem. Só neste episódio o dano dele é 75% maior (`L.mult = 1.75`, dado por `J12`), a pedido do autor.
- Cenário que ajuda na luta: `carga` (caixa pendurada), `estante` e `barril`. São `L.barris`; os que têm `cai` tombam em vez de explodir (`cai12`).
- `conversa12(E)`: falas durante a luta sem parar o jogo. Pôr `[quem, texto]` em `E.fila`. Enquanto alguém fala, dicas descem e gritos ficam mudos.
- Duelo: `L.d12 = 1` liga; `b.piso` é o mínimo de vida do Brayan (50% na primeira fase, 8% na segunda). Ele nunca chega a zero. Ele troca de fuzil para corpo a corpo sozinho (`e.modo`).
- Limites do autor: ninguém é definitivamente derrotado; o Brayan fica de máscara; o Samurai não aparece; o fim do Líder é só sugerido (o disparo é fora do quadro). O final fica em aberto.
- Inventado e provisório: todas as falas, os nomes dos setores, os guardas do pátio, a maleta e os óculos que caem.

## EP 13 — O Terceiro Cão, e o epílogo da primeira temporada (v2.3)
- Arte: `atelie/ep13.py` (casa, delegacia, interrogatório, saguão, objetos, a palma e os punhos de perto), `bustos13.py` (rostos) e `lutadores13.py` (17 de moicano, a criança e a mãe). Código: `temporada-1/ep-13-o-terceiro-cao/chefe-samurai.js` (o chefe), `temporada-1/ep-13-o-terceiro-cao/pecas.js` (capítulos 1 a 12) e `temporada-1/ep-13-o-terceiro-cao/epilogo.js` (entrevista e créditos). Dados em `temporada-1/ep-13-o-terceiro-cao/dados.js`.
- **O verdadeiro nome do 17 é segredo, por decisão do autor.** Na tela fica a tarja (`NOME13`, no começo de `temporada-1/ep-13-o-terceiro-cao/pecas.js`) e um som abafa a palavra. Não é coisa faltando: não invente, não troque e não dê pistas do nome.
- Rostos do 17: `l13` neutro, `l13s` abalado (`q.lag` desce a lágrima, `q.mao` sobe a mão), `l13r` com raiva. A troca acontece no capítulo "O despertar".
- Samurai: cada corte deixa uma marca (`j.marca`), o SAQUE abre todas; "Silêncio" escurece a sala e risca o chão (`risca13`). Três fases. Quem cai volta para a fase em que estava (`VOLTA13`).
- `perigo13` é uma parte de sobreviver sem inimigo na tela. `forca13` é o botão de toque rápido. `L.alg = 1` deixa só a ESQUIVA.
- Epílogo: `TJ.nots`, `TJ.hora` e `TJ.arte` trocam letreiro, relógio e imagens da TV sem mexer na entrevista do EP 3.
- Limites do autor: mortes só sugeridas; nada de poder; o detetive esconde a CCA, os números, as equipes, o projeto de eliminação e o interrogatório, e **ninguém explica por quê**; não dizer onde o 17 está; não adiantar a segunda temporada; não dizer se Brayan é o nome verdadeiro.
- A frase do 190 é do autor e não muda: "Caso você veja este rapaz, não tente abordá-lo. Entre imediatamente em contato com a polícia pelo número 190."
- **Palco (v2.4), `temporada-1/ep-13-o-terceiro-cao/palco-das-cutscenes.js`**: cutscene em plano lateral, com corpo inteiro, câmera e luz. `const P = palco('arm' | 'sag', { esc })` liga o cenário; `P.a(sprite, x, direção, pose)` põe um ator; `P.corta(x, y, zoom)` corta a câmera e `P.vai(x, y, zoom, velocidade)` desliza. `diz13(ator, 'fala')` legenda, `anda13(P, ator, x, velocidade)` anda, `olhos13(rosto)` faz a faixa dos olhos, `golpe13(cor, vultos)` faz o instante do corte, `marca13(pontos)` desenha o corte no uniforme (em `ator.depois`). Zoom 3 é aberto, 5 médio, 7 perto.
- O autor não gostou das primeiras cutscenes dos EPs 12 e 13: rosto parado demais, fala demais, câmera sem graça. Regra que ficou: corpo inteiro atuando, fala curta, rosto grande só no pico da cena.
- Pedidos do autor na v2.4: o corte do Brayan aparece no corpo; o fim do Samurai aparece (o 17 toma a espada dele e dá um corte só, em silhueta); o detetive derruba a porta do arquivo, encontra o 17 no saguão e o vê sair. O rosto com raiva é sóbrio, sem olheira vermelha nem dentes quadriculados.
- Rever cenas: no máximo 8 fitas por página (`PAGF`, em `motor/gravador.js`).
- Inventado e provisório: as falas, a folha com o nome escrito dez vezes, a casa, a denúncia anônima, o Protocolo Equipe 7 e a frase do Samurai de que ouviu o nome no escuro.

## Para continuar o jogo
- O passo a passo de um episódio novo está em [COMO-FAZER-UM-EP.md](../COMO-FAZER-UM-EP.md). `ferramentas/novo_ep.py` cria o esqueleto, `previa.py` mostra uma animação e `robo.js` joga e fotografa.

## v2.7 · acertos do EP 13
- Corte na roupa: `a.corte = marca13(pontos, k)`. Ele é pintado dentro do quadro do boneco (`cortado13`), nunca por cima da tela. Desenho solto em `a.depois` não gira com `a.gira` e parece adesivo.
- `anda13` para a animação de andar ao chegar; antes a pessoa conversava andando parada no lugar.
- `perita.py` põe o coque e os óculos no boneco da Perita (rodar uma vez, depois de `ep04.py`).
- No armazém visto de cima, o 17 e o Brayan são sólidos, e o Brayan fica coberto.

## v2.8 · o Brayan sentado e a coberta
- Poses novas `en0`, `en1` e `en2` (lutadores9.py, colunas 57 a 59 de `lut_bcc`): sentado no chão, costas na caixa.
- A coberta sai de `manta13.py` (gera `temporada-1/ep-13-o-terceiro-cao/coberta.js`) e é pintada dentro do boneco por `cortado13`, com `a.corte.manta` de 0 a 1. Se a pose `en2` mudar, rode `manta13.py` de novo.
- No armazém visto de cima ele fica na mesma pose, com a mesma caixa e a mesma coberta.

## Temporada 2 · EP 01 · Introdução

- O índice interno do episódio é 14, com quatro pontos salvos. Os dois primeiros capítulos ficam disponíveis em Rever cenas. O jogador controla a preparação e a direção, e pode voltar ao menu enquanto dirige.
- `atelie/arte14.py` desenha os cenários, a parede, as armas, a xícara, o carro por dentro, os carros e as fachadas. Rode `python arte14.py previa.png` para ver tudo numa folha.
- Rode `python atelie/ep14.py` para refazer a sala, o painel e as folhas do 17. `l14casa` usa o rosto do EP 13 e cabelo solto. `l14fantasma` usa o mesmo cabelo, jaqueta de gola alta, cargo, botas, luvas e balaclava pretas. A troca de roupa ocorre no meio da animação do guarda-roupa.
- `temporada-2/ep-01-introducao/pecas.js` liga a câmera, a exploração e a apresentação da pista. `temporada-2/ep-01-introducao/direcao-do-carro.js` calcula tráfego, mudança de faixa, ultrapassagens e penalidades, com distâncias em metros. `rua14` desenha a cidade num quadro menor: cada coluna da tela usa uma fatia de `fachadas14`. `PISTA14.dura` é a duração do trecho. A direção recomeça ao retomar o quarto capítulo.
- Definidos pelo autor: os planos da parede, os objetos, a fala do detetive e o traje. A abertura guarda o significado dos X, o estado do detetive, o tempo passado e o destino do 17. A direção termina com o carro sumindo na cidade e a tela "Continua..."; o episódio segue em aberto.

## Temporada 2 · EP 01 — Cutscene 03 e classificação (v3.2)
- **REGRA PERMANENTE DO AUTOR:** 17 (#17-7), SAMURAI (#05-6) e BRAYAN (#12-7) são **6 estrelas**, nunca 5. DANIEL OTTONI começa com **5**. Não mudar a classificação de mais ninguém sem o autor pedir. Tabela em `temporada-1/ep-06-o-preco-da-informacao/lutadores-da-arena.js` (`ESTRELA6` e `dif` em `DADOS6`); quem desenha é `estrelas()`.
- Arte em `atelie/porto14.py` (gera imagens e `temporada-2/ep-01-introducao/dados-porto.js`); cenas em `temporada-2/ep-01-introducao/mar-e-barco.js` (`litoral14`, `daniel14`, `partida14`).
- Daniel: chapéu bucket amarelo com duas faixas brancas (sem marca nenhuma), cabelo preto, cacheado e bem volumoso, traje todo preto, sem máscara. Falante e descontraído; o 17 é o contrário.
- Não revelar: para onde o 17 vai, o passado do Daniel, nem o que ele é do 17. O episódio continua depois da viagem de barco.

## Temporada 2 · EP 02 — QUEM É DANIEL? (v3.3, índice interno 15)
- Arte em `atelie/ep15.py` (gera imagens e `temporada-2/ep-02-quem-e-daniel/dados.js`); cenas e fases em `temporada-2/ep-02-quem-e-daniel/pecas.js`. `cena.era` = 1 (praça à noite, azul) ou 2 (anos da CCA, filme antigo); `troca15` faz as passagens (`agua` e `fita`).
- **Do autor:** a estrutura do episódio, as duas instruções, a carta, o alvo único, e a roupa do Daniel na prisão: **de prisioneiro, sem o chapéu amarelo**. O chapéu só aparece no EP 01 (presente).
- **Inventado (o autor pode trocar):** Cícero Vance (3 estrelas) e a cela E5, a van da lavanderia, o Daniel ser "o da A3", o carro azul, o café, o sorvete, as falas, e o 17 pedir um barco.
- **Não revelar:** o conteúdo da carta, o que o Daniel fazia na prisão, o passado dele, o destino do barco. A cena do alvo termina fora do quadro.
- Aliado: `ally15`/`passoAlly15` (segue, vai a um ponto combinado em `A15.alvo` ou briga ao lado). O robô (`ferramentas/robo.js`) agora sabe explorar.

## Temporada 2 · EP 03 — A Chegada à Prisão, Parte 01 (índice interno 16)

- `atelie/ep16.py` cria as poses e o cenário. As tiras de `atelie/ep16-sprites/` ficam divididas por personagem, ação e direção. As quatro direções entram nas folhas de `temporada-2/ep-03-a-chegada-a-prisao/img/` usadas pelo jogo.
- A natação é cinematográfica. A escalada tem 72 movimentos e usa `ritmo-da-escalada.js`. O guarda mantém a pose de nocaute no lugar onde caiu. O relógio começa em 01:30:00 durante a ativação, e o tempo restante fica em `S.eps[16].relogio`.
- Leia a [nota para o Claude](../temporada-2/ep-03-a-chegada-a-prisao/NOTA-PARA-O-CLAUDE.md) para os caminhos de integração e os pontos de continuidade. O EP permanece em desenvolvimento ao fim desta parte.

## Temporada 2 · EP 03 — Dentro da prisão, Parte 02

- `atelie/unidade7.py` guarda a planta da Unidade 7 (salas, portas, móveis e luzes). `atelie/basquete16.py` gera os sprites do basquete, com poses próprias. `atelie/cenas16.py` gera a lembrança da CCA, a mesa de perto e a prisão vista do mar.
- `atelie/predio16.py` gera o prédio inteiro da prisão (pisos, paredes, portas, luz, móveis e colisão). `atelie/objetos16.py` desenha cada objeto e seus quadros. `atelie/pincel16.py` guarda paletas, pincéis e letras. `atelie/terraco16.py` gera o terraço, a muralha, o cais e a janela. `atelie/pessoas_interno16.py` gera folhas por personagem e tiras de origem separadas por ação e direção. O material de origem fica em `atelie/ep16-interior/`.
- O Dr. Edgar tem 50 anos, cabelo branco rente, óculos retangulares e uniforme de detento. O passado dele é mantido em continuidade na nota para o Claude. A cena da biblioteca termina antes do diálogo com 17.
- O tempo do episódio usa `relogio-da-missao.js` depois do acionamento, com valor inicial de 01:30:00, em tempo real, parado em cutscenes, conversas e pausas. O relógio trava em 00:00:00, e o jogo segue à espera da decisão do autor sobre essa consequência.
