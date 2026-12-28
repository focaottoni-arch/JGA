# Nota para o Claude · EP. 03, Parte 01

Trabalho feito sobre o commit `549d36f`, que contém a revisão da Temporada 2 e a nota de animação do Claude. O EP. 03 tem índice interno 16 e só abre depois do EP. 02, seguindo a ordem da campanha. A natação é uma cutscene. A escalada usa alternância A/B com janelas progressivamente mais estreitas. O confronto usa os controles originais e termina em nocaute, sem conotação letal. A última imagem da história é o 17 seguindo em frente depois de acionar o relógio.

## Arquivos criados

Os caminhos abaixo partem da pasta `jogos/claude/cao-de-caca-ep01/`.

| Caminho | O que contém |
|---|---|
| [temporada-2/ep-03-a-chegada-a-prisao/](GUIA.md) | Pasta do episódio e guia dos três pontos salvos. |
| [cap-01-chegada-noturna.js](cap-01-chegada-noturna.js) | Barco à noite, primeira vista da prisão, salto, travessia e saída da água. |
| [cap-02-a-escalada.js](cap-02-a-escalada.js) | Câmera da muralha, controles, HUD e animações sincronizadas. |
| [ritmo-da-escalada.js](ritmo-da-escalada.js) | Regras de ritmo independentes da tela. |
| [cap-03-o-guarda.js](cap-03-o-guarda.js) | Encontro, surpresa do guarda, luta, derrota e retomada no terraço. |
| [as-15-horas.js](as-15-horas.js) | Guarda respirando, close do relógio e fim da Parte 01. |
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

- `RITMO16` usa quatro trechos de 18 movimentos. O primeiro toque resolve a batida inteira. A mão alterna após acertos e os erros tiram 0,75 de progresso até o início do trecho já alcançado. O percurso no ritmo leva cerca de 80 segundos.
- A queda do guarda usa a sequência `nocaute` e fica no estado `caido`. O plano seguinte mantém as coordenadas do fim da luta e usa `inconsciente` para a respiração.
- A Parte 01 grava `S.eps[16].parte01` e `S.eps[16].relogio`. O valor começa em 54.000 segundos na cena e só avança no tempo narrativo mostrado. Conserve a marca `parcial` enquanto o episódio estiver aberto. Só continue a história quando o autor passar a Parte 02.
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
