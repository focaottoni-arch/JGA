# CCA — Unidade 7, prisão oceânica

Referência visual do autor para o EP. 03 da Temporada 2 de Cão de Caça. O norte corresponde ao topo da imagem.

## Distribuição dos setores

| Posição no mapa | Setores |
| --- | --- |
| Norte | Docas de chegada no centro, ligadas ao controle e à revista por uma passarela. |
| Noroeste e nordeste | Bloco de celas A à esquerda e bloco B à direita, cada um ao lado do controle. |
| Oeste | Refeitório, cozinha e academia, nessa ordem de cima para baixo. |
| Centro | Pátio de convivência com bancos, quadra e circulação ao redor. |
| Leste | Biblioteca, enfermaria, laboratório e sala de vigilância, nessa ordem de cima para baixo. |
| Sul | Bloco C à esquerda, isolamento de alta segurança no centro e bloco D à direita. |
| Extremo sul | Acesso ao esgoto. O detalhe da imagem apresenta o esgoto como rota fictícia até uma saída no mar. |

## Como montar a fase

- Use uma planta quadrada cercada pelo oceano. Coloque uma torre de vigia alta em cada canto, com uma cabine pequena no topo. Ligue as quatro torres por muralhas mais baixas.
- Use o pátio como referência para orientar o jogador. Faça as docas e o controle aparecerem na chegada, e deixe os corredores internos conectarem o pátio às alas laterais.
- Diferencie as áreas com placas, móveis e silhuetas próprias. Use luz quente nas janelas, tons frios na pedra e no mar, e luz vermelha pontual no isolamento. Inclua o barco nas docas, espuma junto à muralha e feixes de luz nas torres.
- Preserve a estética pixel art e as proporções do jogo. Use a imagem como referência de composição, iluminação e posição dos setores.
- Mantenha o percurso já definido até o encontro silencioso com o Dr. Edgar na biblioteca. O isolamento e o esgoto ficam registrados como partes do mapa. A abertura desses trechos no roteiro depende da próxima parte definida pelo autor.

## Personagens e sprites

| Personagem | Passo a passo na fase | Arte |
| --- | --- | --- |
| 17, Fantasma Urbano | Avista a prisão no barco, mergulha, nada até a muralha, sobe alternando A e B, enfrenta o guarda sem matá-lo e aciona o relógio. | [Tiras da Parte 01](../../atelie/ep16-sprites/17/) |
| 17, uniformizado | Surge na passarela, entra na galeria, conversa com os moradores, coleta as pistas e reconhece Edgar na biblioteca. | [Tiras da Parte 02](../../atelie/ep16-interior/pessoas/17-uniformizado/) |
| Guarda do terraço | Caminha, reage à chegada do 17, luta e permanece vivo após o nocaute. | [Tiras do guarda](../../atelie/ep16-sprites/guarda/) |
| Ramos, Lídia e Inês | Ramos patrulha a passarela e usa o rádio, Lídia faz anotações na galeria e Inês trabalha na administração. | [Ramos](../../atelie/ep16-interior/pessoas/ramos/) · [Lídia](../../atelie/ep16-interior/pessoas/lidia/) · [Inês](../../atelie/ep16-interior/pessoas/ines/) |
| Nilo, Ivo, Bento e Rui | Nilo circula pelo bloco de celas, Ivo e Bento comem no refeitório e Rui lê na biblioteca. | [Nilo](../../atelie/ep16-interior/pessoas/nilo/) · [Ivo](../../atelie/ep16-interior/pessoas/ivo/) · [Bento](../../atelie/ep16-interior/pessoas/bento/) · [Rui](../../atelie/ep16-interior/pessoas/rui/) |
| Dario, Omar e Vicente | Dario treina na academia. Omar e Vicente se sentam e conversam no pátio. | [Dario](../../atelie/ep16-interior/pessoas/dario/) · [Omar](../../atelie/ep16-interior/pessoas/omar/) · [Vicente](../../atelie/ep16-interior/pessoas/vicente/) |
| Dr. Edgar | Tem 50 anos, cabelo branco rente, bigode discreto, barba por fazer, óculos retangulares e uniforme comum. Aparece ao fundo no refeitório e depois lê na biblioteca. Na identificação, ajusta os óculos e encara o 17 em silêncio. | [Tiras e expressões do Edgar](../../atelie/ep16-interior/pessoas/dr-edgar/) |

### Passo a passo para animar e montar

1. Comece pelas tiras originais do personagem. Cada quadro mede 84 × 80 pixels e usa o pé como âncora em (42, 70). As direções estão separadas em frente, costas, direita e esquerda.
2. Desenhe poses de início, ação e retorno. Intercale quadros movendo braços, pernas, tronco e expressão. Para Edgar, confira as tiras de caminhada, assento, refeição, leitura, conversa, ajuste dos óculos e as cinco expressões.
3. Monte cada setor com o seu fundo e os objetos separados. Use os [sprites de portas, janelas, móveis, vegetação e equipamentos](../../atelie/ep16-interior/objetos/) e ordene a profundidade pelo ponto de apoio no chão. Ajuste as colisões ao redor do mobiliário.
4. Ligue as rotinas e as falas de cada NPC em [pessoas-na-prisao.js](pessoas-na-prisao.js). Mantenha o relógio compartilhado entre o HUD e o pulso em [relogio-da-missao.js](relogio-da-missao.js). A contagem parte de 04:00:00 ao acionar o relógio e preserva o restante entre ambientes e saves.
5. Gere as folhas e os fundos na pasta do jogo com `python3 atelie/ep16.py`, `python3 atelie/pessoas_interno16.py`, `python3 atelie/mapa_interno16.py` e `python3 ferramentas/pastas.py separa`. As folhas usadas pelo jogo ficam em [img/](img/).
6. Rode `bash ferramentas/confere.sh`, `node ferramentas/teste-ritmo-ep16.js` e `node ferramentas/teste-relogio-ep16.js`. Confira no jogo as poses durante movimento e interação, as travessias entre salas e a sincronia do relógio. O último plano desta parte é o encontro na biblioteca.

A [nota para o Claude](NOTA-PARA-O-CLAUDE.md) reúne o histórico do trabalho, os caminhos dos arquivos e as decisões de continuidade.
