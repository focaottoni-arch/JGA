# Nota para o Claude · EP. 03

## Parte 01 e base do episódio

Trabalho feito sobre o commit `549d36f`, que contém a revisão da Temporada 2 e a nota de animação do Claude. O EP. 03 tem índice interno 16 e só abre depois do EP. 02, seguindo a ordem da campanha. A natação é uma cutscene. A escalada usa alternância A/B com janelas progressivamente mais estreitas. O confronto usa os controles originais e termina em nocaute, sem conotação letal. Na Parte 01, o 17 segue em frente depois de acionar o relógio.

## Arquivos criados

Os caminhos abaixo partem da pasta `jogos/claude/cao-de-caca-ep01/`.

| Caminho | O que contém |
|---|---|
| [temporada-2/ep-03-a-chegada-a-prisao/](GUIA.md) | Pasta do episódio e guia dos pontos salvos. |
| [cap-01-chegada-noturna.js](cap-01-chegada-noturna.js) | Barco à noite, primeira vista da prisão, salto, travessia e saída da água. |
| [cap-02-a-escalada.js](cap-02-a-escalada.js) | Câmera da muralha, controles, HUD e animações sincronizadas. |
| [ritmo-da-escalada.js](ritmo-da-escalada.js) | Regras de ritmo independentes da tela. |
| [cap-03-o-guarda.js](cap-03-o-guarda.js) | Encontro, surpresa do guarda, luta, derrota e retomada no terraço. |
| [acerto-do-relogio.js](acerto-do-relogio.js) | Guarda respirando, close do relógio e fim da Parte 01. |
| [pecas.js](pecas.js) | Palco, água, luz noturna e seleção das poses em cutscene e combate. |
| [dados.js](dados.js) e [img/](img/) | Metadados, folhas por personagem e ação, barco, prisão, torres, muralha, ondas, espuma, terraço e relógio. |
| [atelie/ep16.py](../../atelie/ep16.py) | Gera a arte. Usa as proporções e as cores oficiais do Fantasma Urbano e poses próprias do EP. 03. |
| [atelie/ep16-sprites/](../../atelie/ep16-sprites/) | Tiras separadas por personagem, ação e direção. Cada coluna tem um quadro de 84 × 80. O pé usa a âncora (42, 70). |
| [ferramentas/teste-ritmo-ep16.js](../../ferramentas/teste-ritmo-ep16.js) | Verifica tempo, tolerância, alternância e penalidades. |

## Arquivos existentes alterados

- `index.html`, `motor/episodios.js`, `motor/usos.js` e `motor/pastas.js` registram o episódio e seus recursos.
- `motor/base.js` e `motor/tela.js` ligam A/B no teclado, sprites e HUD do EP. 03. `motor/luta.js` acrescenta a condição de nocaute usada por esse guarda. `motor/som.js` contém os efeitos de motor, água, pedra, vento no terraço com o som da brisa existente, pulso, erro, passos e relógio.
- `android/AndroidManifest.xml`, `motor/tela.js` e `NOTAS-DE-ATUALIZACAO.md` identificam a prévia como v3.4.6. Os guias da temporada e do jogo apontam para a nova pasta. `atelie/NOTAS.md` registra o índice interno e o comando de arte. O `AGENTS.md` da raiz pede uma nota em cada entrega. `README.md`, `ACADEMIA.md` e `ANOTACOES.md` da galeria indicam que o EP. 03 está em desenvolvimento.

## Continuidade

- `RITMO16` usa quatro trechos de 18 pontos. Desde a v3.5.1, a pedido do autor, um "Perfeito" vale 3 e um "No ritmo" vale 2,25. O primeiro toque resolve a batida inteira. A mão alterna após acertos e os erros tiram 0,75 de progresso até o início do trecho já alcançado. O percurso no ritmo leva cerca de 28 segundos.
- A queda do guarda usa a sequência `nocaute` e fica no estado `caido`. O plano seguinte mantém as coordenadas do fim da luta e usa `inconsciente` para a respiração.
- A Parte 01 grava `S.eps[16].parte01` depois do terraço. O relógio é único e, desde a v3.5.0, começa em 01:30:00 na ativação. Conserve a marca `parcial` enquanto o episódio estiver aberto.
- Escolhas visuais desta entrega incluem o terraço com luz quente, o uniforme azul-acinzentado do guarda e as quatro janelas de ritmo. Nenhum diálogo novo, criança em cena, motivo para o prazo ou destino do 17 foi acrescentado.
- O APK oficial do repositório é o anterior. A prévia Android foi montada com o pacote separado `jogo.caodecaca.introducaot2` da build de teste, pois a chave oficial não está neste ambiente.

## Conferência

Dentro da pasta do jogo, rode `python3 atelie/ep16.py` para gerar as tiras e as folhas de execução. `python3 ferramentas/pastas.py separa` atualiza a lista de imagens. Rode `node ferramentas/teste-ritmo-ep16.js` e `bash ferramentas/confere.sh` depois de editar.

- A sequência inteira passou no navegador simulando 640 × 360, 769 × 360 e 915 × 412, tanto no código-fonte quanto nos arquivos extraídos do APK assinado. A rodada com um erro intencional terminou a escalada em 84,8 s.
- Foram conferidos toque, teclado, tempo da pausa, derrota e retomada no terraço, nocaute, relógio, desbloqueio pelo menu em save vazio e retomada com save anterior. O robô também terminou o cap. 2 do EP. 03 da Temporada 1 e o cap. 6 do EP. 02 da Temporada 2.
- A escalada fez 50 quadros/s em uma amostra de 3,5 s a 640 × 360, com a CPU do navegador simulada 6× mais lenta. O APK teve assinatura e integridade verificadas. A instalação em aparelho Android físico segue sem conferência.

## Revisão das torres de vigia · v3.4.7

- O autor pediu uma prisão com planta quadrada, uma torre em cada canto, muralhas mais baixas e uma cabine simples de vigia no topo de cada torre. O plano do barco passou a mostrar o pátio e os quatro cantos.
- `atelie/ep16.py` gera a nova perspectiva e os pontos de luz de `VIGIAS16` em `dados.js`. Refeitos `img/prisao-distante16.png` e `img/torres16.png` na pasta do EP. 03. `pecas.js` ancora os holofotes nas cabines e limita a altura do quadro. `cap-01-chegada-noturna.js` reposiciona a prisão nos planos de chegada.
- `NOTAS-DE-ATUALIZACAO.md`, `android/AndroidManifest.xml` e `motor/tela.js` identificam o novo APK de teste. O roteiro, a travessia, a escalada e o ponto em que a Parte 01 termina seguem conforme a entrega anterior.
- A abertura e a transição para a escalada passaram com os arquivos do APK em 640 × 360, 769 × 360, 915 × 412 e 1040 × 360. A assinatura coincide com a da prévia anterior. A instalação em aparelho físico permanece sem conferência.

## Parte 02 · Dentro da prisão · v3.4.8

O 17 deixa o terraço, surge uniformizado na passarela e entra na galeria. A galeria liga o bloco de celas, o refeitório, a biblioteca, a academia, o pátio e a administração. A busca reúne pistas em mais de um caminho e termina quando o 17 reconhece Edgar na mesa do fundo da biblioteca. O último plano mostra os dois em silêncio. A próxima cena deve partir desse encontro e usar o mesmo tempo restante.

### Arquivos desta entrega

| Arquivo | Alteração |
|---|---|
| [cap-04-dentro-da-prisao.js](cap-04-dentro-da-prisao.js) | Passarela, atividade no refeitório e entrada do 17 na galeria. |
| [cap-05-a-procura-de-edgar.js](cap-05-a-procura-de-edgar.js) e [investigacao.js](investigacao.js) | Exploração, transições, duas pistas, dedução e encontro sem falas do Edgar. |
| [interior-da-prisao.js](interior-da-prisao.js), [mapas-interior.js](mapas-interior.js) e [atelie/mapa_interno16.py](../../atelie/mapa_interno16.py) | Montagem dos oito setores, profundidade, colisões, móveis, luzes e detalhes animados. |
| [pessoas-na-prisao.js](pessoas-na-prisao.js), [dados-interior.js](dados-interior.js) e [atelie/pessoas_interno16.py](../../atelie/pessoas_interno16.py) | Rotinas, falas e sprites próprios do 17 uniformizado, Dr. Edgar, guardas e prisioneiros. |
| [atelie/ep16-interior/](../../atelie/ep16-interior/) e [img/](img/) | Tiras originais por personagem, ação e direção, objetos em PNG individual e atlas usados no jogo. |
| [relogio-da-missao.js](relogio-da-missao.js), [acerto-do-relogio.js](acerto-do-relogio.js) e [ferramentas/teste-relogio-ep16.js](../../ferramentas/teste-relogio-ep16.js) | Ativação, HUD, relógio de pulso, salvamento, migração e testes. |
| `motor/episodios.js`, `motor/tela.js`, `motor/som.js`, `motor/usos.js`, `motor/pastas.js` e `index.html` | Inclusão de dois capítulos no mesmo episódio, atualização contínua do relógio, renderização e efeitos de ambiente. |
| `android/AndroidManifest.xml`, `NOTAS-DE-ATUALIZACAO.md`, `atelie/NOTAS.md` e os guias | Versão 3.4.8 e instruções para editar as cenas. |

### Continuidade do Dr. Edgar

Dr. Edgar tem 50 anos e apenas esse nome. Foi cientista do programa de criação e condicionamento dos agentes da CCA. Depois de desertar e ser perseguido, entregou-se às autoridades para sobreviver. Na prisão usa o uniforme padrão, ocupa uma cela comum e participa da rotina. Nenhum funcionário ou detento sabe de sua ligação com a CCA. A causa exata da deserção segue reservada para a história do autor.

As pistas do caderno verde, da mesa sob a luminária e as falas do cotidiano foram criadas para esta investigação. A origem de Edgar permanece fora dos diálogos desta parte.

### Relógio e retomada

- `S.eps[16].relogio` contém os segundos da missão. São 5.400 segundos (01:30:00), um para um com o tempo real (v3.5.0). A ativação ocorre no plano do pulso. Só conta enquanto a pessoa joga: cutscene, conversa e pausa não gastam.
- `S.eps[16].relogioV` identifica a mudança do formato anterior. A migração conserva o tempo já gasto e leva quem fechou a Parte 01 à passarela. O replay usa um relógio separado do save.
- `S.eps[16].busca` grava o último setor, a posição, as pistas e o encontro. A marca `parcial` do episódio permanece. Em 00:00:00, o jogador continua no controle até a decisão do autor sobre a consequência.

### Conferência da Parte 02

- A versão dos arquivos extraídos do APK de teste foi jogada em 640 × 360, 769 × 360 e 915 × 412. Conferidos toque, partida antes da ativação, o prazo no pulso e no HUD, pausa, retorno de save, mudança de setor durante a contagem, as duas pistas, erro de identificação, encontro e continuidade em 00:00:00.
- Os testes numerados em `ferramentas/` passaram para o ritmo da escalada e o relógio. Foram conferidas 244 tiras do elenco novo correspondentes a 1.648 quadros direcionais. O APK de teste usa a assinatura e o pacote da prévia anterior. A instalação em celular físico mantém-se sem conferência.

## APK de teste montado pelo Claude · v3.4.8

Feito sobre o commit `7a56977`, sem mudar o código do jogo nem a história. A história para no mesmo ponto: o encontro silencioso com o Edgar na biblioteca.

| Arquivo | O que é |
|---|---|
| [cao-de-caca-teste-ep03.apk](../../cao-de-caca-teste-ep03.apk) | APK de teste. Pacote `jogo.caodecaca.testeep03`: instala ao lado do oficial, com save separado. |
| [android/montar_teste.py](../../android/montar_teste.py) | Monta esse APK sem o Android SDK. Desde a v3.5.0 compila `Principal.java`; os recursos ainda vêm do APK oficial, então só serve enquanto `android/res/` não mudar. |
| [ferramentas/teste-ep16-completo.js](../../ferramentas/teste-ep16-completo.js) | Robô que joga os cinco capítulos em sequência, incluindo a escalada e a busca. |

- **Conferido:** `confere.sh`, os testes de ritmo e de relógio, a assinatura v2 e uma partida completa em 800 × 360 com os arquivos extraídos do APK, sem erros.
- **Não conferido:** instalação em celular físico, som, desempenho e outras larguras de tela.
- **Chave:** é uma chave de teste e está fora do repositório. O `cao-de-caca.apk` oficial continua sendo o 3.4.5.

## Reformulação da arte · v3.4.9

Pedido do autor: a arte parecia protótipo e, depois da primeira versão, "bonitinha demais" para uma cadeia. A história, as falas, as pistas e o relógio não mudaram. **A história para no mesmo ponto:** o encontro silencioso com o Edgar na biblioteca.

### O que mudou

- **Um prédio só.** Os oito mapas separados viraram uma imagem contínua de 1236 × 860. As coordenadas de `pessoas-na-prisao.js` são do prédio inteiro.
- **Portas de verdade.** Cada porta tem 7 desenhos, abre quando o 17 chega perto, fecha depois e barra a passagem enquanto está fechada. Não há mais botão IR nem etiqueta de porta.
- **Penumbra.** As salas onde o 17 não está ficam escuras e acendem quando ele atravessa a porta.
- **Clima.** Concreto, grade, ferrugem, infiltração, arame farpado e luz fria. Só a biblioteca tem luz quente, por causa da pista da luminária.
- **Escala.** O jogo usa zoom 1 no interior e no terraço, para o pixel não borrar. O close do encontro usa zoom 2.
- **Cap. 04** foi remontado: o 17 anda da passarela até a galeria pela porta, com o plano do refeitório no meio.
- **Saves antigos:** `busca.v` diferente de 2 leva o jogador para a porta do setor em que estava, com as pistas mantidas.

### Arquivos

| Arquivo | Situação |
|---|---|
| `atelie/pincel16.py`, `atelie/objetos16.py`, `atelie/predio16.py`, `atelie/terraco16.py` | Criados. Geram toda a arte nova. |
| `atelie/mapa_interno16.py`, `atelie/ep16-interior/objetos/`, `img/interno-*.png`, `img/objetos-interno16.png` | Removidos. Foram trocados pelos de cima. |
| `img/predio16.png`, `img/moveis16.png`, `img/janela-da-muralha16.png` | Criados. |
| `img/terraco16.png`, `img/muralha16.png`, `img/cais16.png`, `mapas-interior.js` | Refeitos. |
| `interior-da-prisao.js`, `cap-04-dentro-da-prisao.js` | Reescritos. |
| `cap-01-chegada-noturna.js`, `cap-03-o-guarda.js`, `cap-05-a-procura-de-edgar.js`, `investigacao.js`, `pessoas-na-prisao.js`, `pecas.js`, `atelie/ep16.py`, `motor/usos.js`, `motor/pastas.js`, `motor/tela.js`, `android/AndroidManifest.xml`, `ferramentas/teste-ep16-completo.js` | Ajustados. |

Para mexer: edite `mobilia()` (posição dos móveis), `luzes()` ou `objetos16.py` e rode `python3 atelie/predio16.py`. Quem senta precisa ter o pé alinhado com a cadeira.

### Conferência

- `confere.sh`, ritmo e relógio passaram. O robô jogou o episódio inteiro, visitando os oito ambientes, em 640, 769 e 915 de largura, e até a luta em 1040.
- Conferidos também: save antigo nos oito setores, porta fechada barrando e aberta deixando passar, e o replay do encontro.
- **Não conferido:** celular físico, som e desempenho no aparelho.
- O APK de teste foi assinado com uma chave nova, porque a anterior não estava neste ambiente. Quem tem a prévia 3.4.8 precisa desinstalar antes.

O que falta está no fim desta nota.

## Unidade 7 · revisão da planta sobre a v3.4.9

- Base jogável: `ef740ed`. Referência da revisão do Termux: `e118e29`, registrada em [MAPA-UNIDADE-7.md](MAPA-UNIDADE-7.md). A planta de referência cobre a prisão toda; esta adaptação cobre o trecho jogável da Parte 02.
- Pátio central aberto, com quadra, canteiros, luminárias e a mesa de Omar e Vicente. A circulação da galeria contorna a quadra. A administração fica ao norte, a biblioteca passa para leste e o antigo pátio lateral vira terraço. Refeitório e academia permanecem no lado oeste.
- As cabines de vigia, muralhas, chegada, escalada e nocaute seguem a v3.4.9. A passarela jogável permanece na posição original em relação ao interior, ao sul. Isolamento e esgoto seguem como referências para a próxima parte.
- [atelie/predio16.py](../../atelie/predio16.py) é a fonte da planta e gera [mapas-interior.js](mapas-interior.js), [img/predio16.png](img/predio16.png) e [img/moveis16.png](img/moveis16.png). Rode `python3 atelie/predio16.py` dentro da pasta do jogo.
- [interior-da-prisao.js](interior-da-prisao.js) distingue o pátio dentro da galeria, com luz compartilhada. [pessoas-na-prisao.js](pessoas-na-prisao.js) reposiciona moradores. [investigacao.js](investigacao.js) migra a posição de saves antigos para a entrada do setor e mantém as pistas e o relógio. [cap-05-a-procura-de-edgar.js](cap-05-a-procura-de-edgar.js) ajusta a posição de repetição da cena na biblioteca.
- A história termina na mesa de Edgar, antes da conversa. O episódio segue parcial e o relógio conserva o saldo da missão.
- Conferência no Chromium a 769 × 360, da chegada até Edgar, coletando as duas pistas. Conferidos também o carregamento de saves da v3.4.9, o contador e o ritmo da escalada.
- A rodada final a 640 × 360 também passou da chegada até Edgar, com a pista alternativa de Omar no pátio e passagem pelo terraço leste. A retomada dos saves da v3.4.9 passou a 640 × 360 e 769 × 360.

## Unidade 7, investigação, basquete, relógio e controles · v3.5.0

Feito sobre o commit `ebccdc4`. **A história para no mesmo ponto:** o encontro silencioso com o Edgar na biblioteca, com "FIM DA PARTE 02".

### Arquivos

| Arquivo | Situação |
|---|---|
| `atelie/unidade7.py`, `atelie/basquete16.py`, `atelie/cenas16.py` | Criados. Planta e salas da Unidade 7; sprites do basquete; lembrança da CCA, mesa de perto e prisão vista do mar |
| `atelie/predio16.py`, `atelie/pincel16.py`, `atelie/ep16.py` | Ajustados. A prisão distante antiga e as torres saíram de `ep16.py` |
| `basquete-regras.js`, `basquete-na-prisao.js`, `basquete-cenas.js`, `dados-basquete.js` | Criados |
| `investigacao.js` (era `busca-por-edgar.js`), `acerto-do-relogio.js` (era `as-quatro-horas.js`) | Renomeados e reescritos |
| `pistas-da-prisao.js` | Criado |
| `cap-04`, `cap-05`, `interior-da-prisao.js`, `pessoas-na-prisao.js`, `relogio-da-missao.js`, `mapas-interior.js` | Reescritos para a planta e as regras novas |
| `cap-01`, `cap-02`, `cap-03`, `pecas.js`, `dados.js` | Ajustados: escala da chegada, comandos e uniforme |
| `motor/controles.js` | Criado. Toda entrada do jogo passa por ele |
| `motor/base.js`, `motor/tela.js`, `motor/roteiro.js`, `motor/som.js`, `motor/usos.js`, `motor/pastas.js`, `index.html` | Ajustados |
| `temporada-1` (EP 01, 05, 09 e 13) e `temporada-2/ep-01` | Só a leitura dos comandos e as instruções na tela. Nada da história mudou |
| `android/src/jogo/surpresa/Principal.java`, `android/montar.sh`, `android/montar_teste.py`, `android/AndroidManifest.xml` | Ponte dos controles e versão 3.5.0 (código 36) |
| `ferramentas/teste-pistas-ep16.js` | Criado: 120 ordens das pistas |
| `ferramentas/teste-relogio-ep16.js`, `ferramentas/teste-ep16-completo.js` | Reescritos |

### Regras que não podem quebrar

- O Edgar só entra em cena com as cinco pistas **e** `busca.deduziu`. Cada pista grava na hora, uma vez.
- O relógio só existe depois do nocaute (`ROT.relogio16` ou capítulo acima do 3). `ativaRelogio16()` enche o prazo e apaga `busca`: é uma missão nova.
- `S.eps[16].relogioV` é 3 e `busca.v` é 4. Mudou o formato, suba o número e escreva a migração.
- Comando novo: use `botaoG(..., 'acao')` e acrescente a ação em `PERFIS`, em `motor/controles.js`. Não leia tecla com `addEventListener` no episódio. Instrução de tela passa por `comoFaz()`.

### Inventado pelo Claude, o autor pode trocar

As escolhas da conversa com o Ivo, os textos das pistas, as fichas do arquivo, a frase do bilhete, a dica do presidiário, as falas da dedução (fora "Agora tudo faz sentido.", que é do autor) e a frase da Inês sobre o fichário.

### Conferência

- `confere.sh`, ritmo, relógio e pistas. Episódio inteiro pelo robô, com pistas em ordens diferentes. Basquete até o fim com toque, controle e teclado com mouse; derrota e revanche.
- Controles simulados em luta, perseguição, barco, direção, escalada, basquete, menus e quebra-cabeças: conexão, desconexão com o analógico empurrado, reconexão com botão preso, troca de botões e troca de aparelho.
- **Não conferido:** celular físico, controle físico, som e desempenho no aparelho.

### v3.5.1: folhas em branco no celular

O autor mandou vídeos em que o 17 ficava invisível em movimentos inteiros (`17-bracos16`, `17-pernas16`, `17-escalando16` e `17-basquete-ataque16`). Os arquivos estão certos e o defeito não apareceu no computador. A causa provável é a abertura da imagem falhar no aparelho, já que o jogo guardava a folha vazia sem conferir. `motor/base.js` agora abre pela memória comum, confere (`visivel`), repete a conferência durante o jogo (`confereImg`) e refaz a folha que falhar. Teste: `ferramentas/teste-imagens.js`. **Falta o autor confirmar no celular dele.** O número de folhas refeitas aparece ao lado da versão, no menu.

### v3.5.2: jogo fechando no celular e fim do basquete

- O autor contou que o jogo fechou. O caso não se repetiu no computador, com 5 nem com 6 pontos, então a causa mais provável é falta de memória no aparelho. **Não está confirmada.** `localStorage['cao-diario']` guarda a cena, a memória e o último erro, e aparece no menu na abertura seguinte.
- `ferramentas/recorta.py` corta as folhas de 84 x 80 e gera `recortes.js`. Rode depois do ateliê. Para um arquivo do ateliê que leia folhas prontas (`basquete16.py`), rode antes `recorta.py volta`. Todo desenho passa por `celula16()`; não use `IMG` dessas folhas direto.
- Pedido do autor: com 5 pontos, `bandejaDecisiva16` e depois `enterradaFinal16`; com 6, só a enterrada, com o instrutor e o 17 em câmera lenta.

### O que falta

1. **Decisões do autor, pergunte antes de escrever:** o que acontece depois do encontro com o Edgar, como os dois saem da prisão e o que ocorre quando o relógio chega a 00:00:00. Hoje o jogo só continua.
2. **Imagem da planta.** O autor citou uma foto do mapa, mas nenhum commit tem a imagem, só o texto de `MAPA-UNIDADE-7.md`. A planta foi montada por ele. Quando a imagem chegar, compare.
3. **Testar controles de verdade** (PlayStation, Xbox, genérico e telescópico, por Bluetooth e USB) e o jogo num celular.
4. **Branch `claude/ep03-revisao`: não junte.** Decisão do autor.
5. **APK oficial:** só com a chave do autor, por `android/montar.sh`.

### v3.5.3: lotação da Unidade 7

Pedido do autor: "coloca mais pessoas nas fases, mais npc". **Só nas fases da cadeia**; os outros episódios ficam como estão.

- `multidao-na-prisao.js` guarda quem está em cada sala; `atelie/multidao16.py` desenha. Depois do gerador, rode `python3 ferramentas/recorta.py` e registre folha nova em `motor/pastas.js`.
- Figurante não dá pista e não conta história: a fala é só do dia a dia. **As falas e os nomes foram inventados** e o autor pode trocar.
- `figurante: 1` faz a pessoa virar para o 17 na conversa e esperar quando ele está na frente. `olha` é o lado para onde ela vira quando há partida (`amb.fixo`), com a ação `torcendo` (sentada) ou `vibra` (em pé).
- Pessoas não entram na colisão, então nenhuma trava porta, pista ou corredor.
