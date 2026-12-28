# Como fazer um EP novo de Cão de Caça

Guia para o Codex, o ChatGPT ou quem for continuar o jogo. Cobre o caminho inteiro: do pedido do autor até o APK, com as animações no meio. **Tem spoiler.**

Todos os comandos rodam dentro desta pasta (`jogos/claude/cao-de-caca-ep01`). Precisa de Python 3 com `numpy` e `pillow`, e de Node com Playwright (`npm i playwright && npx playwright install chromium`).

## Caminho curto

```bash
python3 ferramentas/novo_ep.py 2 3 "TÍTULO DO EPISÓDIO"   # temporada 2, EP 03: cria a pasta do episódio, que já funciona, e liga no jogo
python3 ferramentas/previa.py ep13 n13 "id:.2 wi:.35 sw:.18 id:.25"   # vê uma animação antes de usar
node ferramentas/robo.js 13 0                             # um robô joga o capítulo e tira fotos
bash ferramentas/confere.sh                               # erro de escrita ou nome repetido
```

O primeiro comando cria três capítulos simples: cutscene, luta e encerramento. Não é o episódio. É um esqueleto para você trocar pelo que o autor pediu. As falas vêm entre colchetes para ninguém esquecer uma lá dentro.

## 1. Antes de escrever

1. Leia o pedido do autor inteiro. Separe o que ele **decidiu** do que ele deixou para você criar.
2. Leia [as notas do ateliê](atelie/NOTAS.md), principalmente "Limites do autor" de cada episódio.
3. Abra o código do episódio mais parecido com o que foi pedido:

| O EP pede | Olhe |
| --- | --- |
| Várias salas com inimigos e portões | `temporada-1/ep-12-lealdade-e-traicao/pecas.js`, `temporada-1/ep-03-primeiro-o-trafico/pecas.js` |
| Chefe com golpes próprios | `temporada-1/ep-06-o-preco-da-informacao/lutadores-da-arena.js`, `temporada-1/ep-12-lealdade-e-traicao/pistolas-e-duelo.js` |
| Conversa sem parar a luta | `conversa12` em `temporada-1/ep-12-lealdade-e-traicao/pistolas-e-duelo.js` |
| Personagem jogável com outro jeito de lutar | `temporada-1/ep-11-samurai/luta-do-samurai.js` |
| Perseguição | `temporada-1/ep-05-caca-ao-fantasma/pecas.js` |
| Exploração, barco e furtividade | `temporada-1/ep-09-o-projeto-de-eliminacao/exploracao-da-ilha.js`, `temporada-1/ep-09-o-projeto-de-eliminacao/pecas.js` |
| Investigação e computador | `temporada-1/ep-10-o-cao-de-caca/computador-do-detetive.js`, `temporada-1/ep-10-o-cao-de-caca/pecas.js` |
| Cutscene com rosto grande | `temporada-1/ep-07-o-outro-lado-da-moeda/pecas.js`, `temporada-1/ep-11-samurai/pecas.js` |

### Regras do autor que valem sempre

- Todo EP tem introdução, desenvolvimento, gameplay, cutscenes animadas e encerramento próprio.
- **Não invente o próximo episódio.** Fala, nome de lugar e figurante podem ser criados. Fato importante, não.
- Não mude a personalidade do 17: calmo, frases curtas, não se explica, segue a missão.
- Não revele se Brayan é o nome verdadeiro dele.
- Sem sangue exagerado e sem morte explícita. Quando a história pede, sugira: corte, som, tela preta.
- Quem conversa precisa estar olhando um para o outro.
- Fala não tem voz de IA. É barulhinho por sílaba, um para cada personagem.
- Preserve os episódios anteriores.
- Visto de cima em 3/4. Nunca de lado, estilo rua.
- Muita ação, pouco texto, poucas cores sóbrias com um destaque. Rosto bonito, corpo humano, nada infantil.
- Personagem novo é original, com nome novo.
- Pausa de impacto existe, mas curta.

### Onde a história parou (fim do EP 13, fim da primeira temporada)

- Brayan morreu, e o Samurai (#05-6) foi quem o atacou, por ordem direta da CCA. Antes de morrer, Brayan devolveu ao 17 o nome verdadeiro, escolhido pela mãe. **O nome é segredo, por decisão do autor**: o jogador vê só a tarja (`NOME13`, em `temporada-1/ep-13-o-terceiro-cao/pecas.js`). Não invente nem revele.
- O 17 lembrou da mãe, chorou pela primeira vez e sentiu raiva. Venceu o Samurai na delegacia: tomou a espada dele e o matou com um corte só. A raiva não passou.
- O 17 ligou para a CCA e disse que vai atrás dela. É a primeira missão que ele escolhe. O paradeiro dele é segredo.
- O detetive Michael Aurora sobreviveu. Derrubou a porta do arquivo, encontrou o 17 no saguão, ofereceu proteção e perguntou o nome. O 17 respondeu "Deixe em branco." e saiu na chuva.
- O detetive Michael Aurora foi à TV, chamou o caso de rixa pessoal e escondeu a CCA. O motivo não foi explicado, e só o autor pode dizer.
- A cidade conhece o rosto do 17, mas não o nome.

O que vem depois disso é decisão do autor. Se ele não disse, pergunte.

Para cutscenes, use o palco de `temporada-1/ep-13-o-terceiro-cao/palco-das-cutscenes.js` (explicado em `atelie/NOTAS.md`, na parte do EP 13): corpo inteiro, câmera andando e fala curta. Rosto grande só no momento mais forte.

## 2. Planeje em capítulos

Escreva a lista antes do código. Cada capítulo é um ponto salvo e dura de 1 a 2 minutos. O EP 12 ficou assim:

| Capítulo | Tipo |
| --- | --- |
| A localização | cutscene, preparação, viagem, primeira luta |
| Os galpões, O depósito, A administração | gameplay, cada um com um cenário que ajuda na luta |
| 17 contra Brayan | conversa curta e duelo |
| O único alvo | cutscene |
| Lealdade e traição | segunda fase e final |

Cada parte de gameplay deve ter algo que a anterior não tinha: um objeto que cai, um tipo de inimigo, um formato de sala.

## 3. Como as peças se encaixam

| Pasta | O que é |
| --- | --- |
| `atelie/` | Python que desenha tudo. Não vai no APK |
| `temporada-*/ep-*/img/`, `motor/img/` e `dados*.js` | Saída do ateliê. Não edite à mão |
| `motor/luta.js`, `temporada-1/ep-06-o-preco-da-informacao/lutadores-da-arena.js` | Regras da luta. Não desenham nada |
| `motor/tela.js` | Desenho do mundo, câmera, efeitos |
| `motor/controles.js` | Toque, controle, teclado e mouse. Botão novo: `botaoG(..., 'acao')` e uma linha em `PERFIS`. Nunca leia tecla direto no episódio; instrução de tela passa por `comoFaz()` |
| `motor/roteiro.js` | Motor das cenas |
| `temporada-*/ep-*/` | As cenas de cada episódio, um arquivo por capítulo. Veja [GUIA.md](GUIA.md) |
| `motor/som.js`, `motor/voz.js` | Sons, músicas e fala em barulhinhos, tudo gerado por código |

Todos os arquivos `.js` do jogo **dividem o mesmo espaço de nomes**. Dois `const` iguais em arquivos diferentes param o jogo inteiro. Por isso tudo termina com o número do EP: `sala13`, `foge13`.

### Antes de rodar o ateliê

Os programas do ateliê leem e gravam em `img/`, que é só uma pasta de passagem:

```
python3 ferramentas/pastas.py junta    # traz todas as imagens para img/
(cd atelie && python3 epN.py)
python3 ferramentas/pastas.py separa   # devolve cada uma para a pasta do episódio
```

### O que o `novo_ep.py` liga

Se precisar ligar algo a mais, os lugares são estes:

| Arquivo | O que entra |
| --- | --- |
| `index.html` | o `dados.js` do episódio antes de `usos.js`; `pecas.js` e os `cap-….js` antes de `galeria.js` |
| `motor/pastas.js` | em que pasta está cada imagem. `ferramentas/pastas.py separa` escreve sozinho |
| `motor/tela.js` | folhas de bonecos em `FOL` (`...F13`); folhas de objetos em `EXO` |
| `motor/tela.js` | rosto pequeno de figurante: a regra de `retrato`. Nome na caixa: `NOMES` |
| `motor/episodios.js` | título, capítulos e cenas. `semFita` = capítulos que são só luta |
| `motor/usos.js` | imagens de cada capítulo. O robô escreve essa linha pronta no fim do teste |

## 4. Animações

Cada boneco é um esqueleto em 3D (`atelie/rig6.py`) que vira pixel. Você escreve ângulos, e ele desenha frente, costas e lado.

### A pose

```python
G(ln=-22, tw=-34, pd=(94, 16, 6), pe=(-6, 8, 12), bd=(50, 34, 50, 0), be=(-34, 24, 50, 0), exp='G')   # chute
```

| Campo | O que faz (graus) |
| --- | --- |
| `pd`, `pe` | perna direita e esquerda: coxa para a frente, para fora, dobra do joelho |
| `bd`, `be` | braço direito e esquerdo: para a frente, para fora, dobra do cotovelo, para dentro |
| `ln` | tronco: positivo vai para a frente, negativo para trás |
| `tw` | gira os ombros. É o que dá força ao golpe |
| `rl` | tomba para o lado |
| `hd`, `hy` | `hd` positivo abaixa a cabeça e negativo levanta; `hy` vira para o lado |
| `yw` | gira o corpo inteiro |
| `ar` | altura do pé fora do chão, em pixels |
| `inv`, `pi` | gira o corpo de lado (estrela) e para trás (cair, deitar) |
| `exp` | rosto: `n` neutro, `g` bravo, `G` gritando, `d` dor, `s` sorriso |
| `pis`, `rif`, `lam` | pistolas (`'d'`, `'e'`, `'de'`), fuzil (`'m'` nas mãos, `'c'` nas costas), espada |

O pé encosta no chão sozinho. `mix(pose, ln=10)` copia uma pose mudando só um campo. `interp(a, b, .5)` cria a pose do meio. `AND` e `COR` são os quatro quadros prontos de andar e correr.

A aparência fica separada, em um `dict` com `pele`, `c` (roupa), `pn` (calça), `h` e `tipo` (cabelo), `z` (tamanho), `alt` (altura) e outros. Mudar uma cor não mexe nas poses.

### O movimento

Um golpe tem três partes: **preparo, golpe, volta**. São poucas poses. A força vem do tempo de cada uma.

| Movimento | Tempo usado no jogo |
| --- | --- |
| Andar e correr | 4 poses, 8 e 11 por segundo |
| Guarda parada | 2 poses, troca a cada 0,2 s |
| Soco do jogador | 0,03 s de preparo e 0,15 s de golpe |
| Chute forte do jogador | 0,08 s de preparo e 0,26 s de golpe |
| Golpe de inimigo | 0,4 a 0,8 s de preparo, 0,12 a 0,3 s de golpe, 0,1 a 0,6 s de volta |

O jogador ataca quase sem preparo, para responder na hora. O inimigo avisa bem antes, para dar tempo de reagir. Golpe forte tem volta longa: é a hora de revidar.

Para o golpe ter peso:

- No preparo, vá para o **lado contrário** do golpe. O `tw` troca de sinal entre as duas poses.
- A silhueta precisa mudar muito entre preparo e golpe. Se as duas poses se parecem, ninguém vê o ataque.
- Nunca deixe os dois braços iguais nem as duas pernas iguais.
- O corpo avança um pouco durante o golpe (`v`), senão parece que ele bate no lugar.

**Sempre veja a prévia** antes de ligar no jogo. O `previa.py` faz uma tira com todas as poses e um GIF com o tempo certo. Sem a lista de poses, ele mostra todas as que o boneco já tem.

### A folha

Cada quadro tem 84 × 80, com o pé em (42, 70). As colunas são as poses. Cada boneco ocupa três linhas: frente, costas e direita. A esquerda é a direita espelhada pelo jogo. Bonecos na mesma folha usam a mesma lista de poses.

No jogo, a direção é um número: `0` baixo, `1` cima, `2` direita, `3` esquerda.

Um capanga comum precisa pelo menos de `id w0-w3 r0-r3 wi sw p1 hu ca jo t1 fa`. O `PO` de `lutadores12.py` já traz todas.

### O impacto

O acerto junta tudo no mesmo instante:

1. **Pausa** (`L.para`): 0,04 s em golpe leve, 0,075 s em golpe forte, 0,1 s no que derruba. Passou disso, parece travado.
2. O atingido fica branco por 0,07 s (`piscar`).
3. Estrela e faíscas na direção do golpe (`impacto`).
4. Tremor de 1,5 no leve e 4 no forte (`treme`).
5. Som, número do dano e empurrão.

`luta.js` já faz isso para inimigo comum e `arena6.js` para chefe. Efeitos prontos: `poeira`, `cacos`, `fx('anel', …)`, `fx('estrela', …)`, `fx('rastro', …)`, `brilho = .4` (clarão) e `L.lento` (câmera lenta).

## 5. Inimigos e chefes

**Inimigo comum** é uma linha em `TIPO`:

```js
Object.assign(TIPO, { n13: { hp: 74, v: 62, d: 9, pre: .5, al: 44 } });   // vida, velocidade, dano, aviso, alcance
```

`soco: 1` usa a pose `p1` no lugar de `sw`. `atira: 1` faz mirar de longe. `peso` é para homem grande: o golpe dele derruba, e quanto menor o número, menos ele é empurrado. `esc: 1` tem escudo.

**Chefe** usa `ia: 1` e três tabelas:

- `MOV6.nome`: os golpes, cada um em passos `{ p: preparo, q: golpe, pre, at, pos, t: forma, al: alcance, d: dano, v: avanço, f: 1 derruba }`. As formas são `arco`, `linha`, `circ`, `alvo` e `nada` (finta).
- `IA6.nome`: como anda, de que distância gosta e qual golpe escolhe.
- `DADOS6.nome`: nome, cor e música da barra de vida.

Dê a cada chefe um ritmo próprio, uma defesa própria e um erro que o jogador possa punir. Não deixe ele repetir o mesmo golpe duas vezes seguidas. `b.piso = 300` termina a luta antes de a vida zerar: use quando a história não deixa ninguém perder.

`J12(x, y, dir)` coloca o 17 com o visual novo e as pistolas douradas. **O dano 75% maior era só do EP 12**: nos outros, escreva `L.mult = 1` logo depois.

## 6. Cutscenes

A cena é uma função geradora, lida de cima para baixo. Cada `yield` espera o que foi pedido terminar. Número é espera em segundos.

```js
const eu = ator('l12o', 40, 300, 2), ele = ator('n13', 330, 300, 3);   // direções 2 e 3: um olha para o outro
cam(230, 290, 1.4, 1);                      // câmera vai devagar até o ponto: x, y, zoom, velocidade
yield abre(.8);                             // sai do preto
yield passos(eu, 210, 300, 60);             // anda até lá, com som de passo
yield fala('n13', 'Você se perdeu?', 'fa'); // espera o toque do jogador
ele.an = 'wi'; som('aviso'); yield .35;     // troca a pose
corta(300, 290, 2.2);                       // corte seco de câmera
yield some2(.4);                            // vai para o preto
```

| Quero | Uso |
| --- | --- |
| Duas coisas ao mesmo tempo | `yield junto(vai(a, …), move(1, k => …))` |
| Movimento livre | `yield move(segundos, k => { … })`, com `k` de 0 a 1, macio |
| Repetir poses | `rot(ator, ['fu0', 'fu1'], 9)` depois de `comVida()` |
| Rosto grande | `cena.tela = so7('fundoarm12', pessoa('l12o', { vira: 1, v: 1 }), 2.6, 3, 5)` |
| Dois rostos | `cena.tela = dupla7(fundo, daEsquerda, daDireita, segundos)` |
| Fala no rosto grande | `yield naTV(q, 'Texto', { olho: 'meio', sobr: 'franze' })`, passa sozinha |
| Desenhar no chão, por cima ou na tela toda | `cena.piso`, `cena.extra`, `cena.tela` |

No rosto grande, a boca acompanha as letras, e respirar e piscar são automáticos. Olhos: `frente lado meio fecha firme`. Sobrancelhas: `calma ergue franze`.

Para a cena ficar viva:

- **Toda fala tem um corpo.** Troque a pose, o olho ou a sobrancelha a cada frase.
- Mude o plano a cada uma ou duas falas: aberto, rosto, aberto.
- Silêncio também é fala. `yield .6` antes de uma resposta pesa mais do que outra frase.
- Quem fala pouco reage com o olho. O 17 quase não mexe o rosto, e os outros mexem bastante.
- Momento forte: corte a música um instante antes (`Som.musica(null)`), depois o som e o tremor.
- Não corte o gameplay toda hora. No EP 12 o autor pediu 80% de jogo e 20% de cena.

## 7. Gameplay dentro da cena

```js
J12(60, 300, 2); L.mult = 1; MODO = 'luta';
yield combate([ [['n13', 330, 290]], [['n13', 924, 116, [900, 190]]] ], 'GALPÃO');   // duas ondas; o último par é para onde ele entra andando
guardaEst(); ONDA = null;
yield chega(924, 150, 'ENTRAR', { x: 924, y: 110 }, 40);   // anda até a seta e aperta o botão
```

- `passa(x, y)` é só andar até um ponto. `abrePortao(p)` mostra o portão abrindo.
- `barril`, `carga` e `estante` são cenário que machuca inimigo.
- Parte jogável feita à mão usa `jogando(f, poeEm(x, y))`. O segundo valor diz onde o jogador terminaria, para o botão de rever cena funcionar.
- Quem perde volta ao começo do capítulo. Se antes da luta houver conversa, faça como `volta12` no EP 12 e volte direto para a luta.
- O fim do EP é `concluido10(1, 'EP. 13 — CONCLUÍDO.')`, depois `concluido10(0, …)` e `paraMenu()`. Só aí o jogo salva o episódio como concluído.

## 8. Mapa, som e fala

- **Mapa:** uma imagem e a lista `s` de retângulos que ninguém atravessa. Os dois saem do mesmo código, para o desenho e a parede baterem. O exemplo está em `atelie/epN.py`.
- **Móveis e caixas** são objetos à parte (`cena.obj`), desenhados pela ordem do `y`. Assim o boneco passa na frente e atrás.
- **Som:** `som('pancada')`. A lista está em `FX`, em `motor/som.js`. O segundo número muda o tom.
- **Música:** uma linha em `MUS`, com `bpm`, nota base `r`, acordes `ac`, melodia `m` e bateria `bat`. Copie uma parecida e mude.
- **Fala:** um timbre por personagem em `BIP`, em `motor/voz.js`. O do 17 nunca varia.

## 9. Teste de verdade

```bash
node ferramentas/robo.js 13 1                            # joga e tira uma foto a cada 3 s
node ferramentas/robo.js 13 0 --cada .2 --de 4 --ate 8   # uma animação de perto
node ferramentas/robo.js 13 1 --morre                    # perde e tenta de novo
node ferramentas/robo.js 13 1 --largura 640              # tela curta; teste também 800
node ferramentas/robo.js 13 1 --real                     # quadros por segundo e memória
node ferramentas/robo.js 3 1                             # um episódio antigo, para ver se nada quebrou
```

**Abra as fotos e olhe.** "Sem erros" não quer dizer que ficou bom. Procure:

- rosto tapado pela caixa de fala ou pelos botões;
- gente conversando de costas;
- pose que não combina com a fala;
- texto por cima de texto;
- móvel cobrindo o pé de alguém;
- o mesmo personagem duas vezes na tela;
- câmera mostrando chão vazio.

O alvo é 60 quadros por segundo e até 120 MB de imagens. O jogo já fechou sozinho uma vez, e a suspeita é memória.

## 10. Entrega

1. Aumente `versionCode` e `versionName` em `android/AndroidManifest.xml` e a versão em `motor/tela.js`.
2. Escreva a parte do EP em `atelie/NOTAS.md`: arquivos, limites do autor e o que foi inventado.
3. Personagem importante entra em `GENTE`, em `motor/galeria.js`, sem contar o que a história ainda não mostrou.
4. Monte o APK: `CHAVE=… SENHA=… bash android/montar.sh cao-de-caca.apk`.
5. Atualize os números de EP no README, na Academia e nas Anotações da galeria.
6. Na mensagem ao autor, diga o que foi inventado e o que não foi testado.

**A chave do APK não está no repositório e não pode entrar.** Só o dono pode passá-la. Com outra chave, o APK até monta, mas não instala por cima do jogo que a pessoa já tem. Desinstalar apaga o progresso. Sem a chave, deixe o código pronto e avise.

Alguns scripts antigos do ateliê salvam fotos de conferência em uma pasta que só existia no computador onde foram feitos. Se um deles reclamar de caminho, troque `/tmp/claude-0/…` por uma pasta sua. Os episódios novos não usam isso.
