# A Fuga · EP. 04 · Temporada 2

Prévia jogável sobre a v3.5.3, commit `a350ecd`. Roteiro adaptado de `CAO_DE_CACA_T2_EP04_TERMUX.zip`. A abertura continua na mesa da biblioteca, logo depois do encontro silencioso do EP. 03. O desbloqueio usa a confirmação desse encontro no save.

## Arquivos e arte

- Os dez arquivos `cap-*.js` nesta pasta ligam conversa, exames, entrevista, alarme, travessia da galeria, crescimento do 17, natação, confronto, captura e conclusão.
- `pecas.js` mantém o relógio de 300 segundos, reconstrói o ponto da biblioteca e controla as janelas A/B. `motor/controles.js` usa o perfil de alternância existente. `motor/tela.js`, `motor/episodios.js`, `motor/pastas.js`, `motor/usos.js` e `index.html` registram e executam o episódio.
- `atelie/ep18.py` gera quatro mapas em `img/`: enfermaria dos exames, pátio dos flashbacks, galeria em emergência e cais. As colisões estão em `PALCOS_FUGA17` de `pecas.js`. A biblioteca usa o cenário original da Unidade 7.
- As nove folhas `img/elenco-fuga-*.png` são montadas com o rig pixel art existente. Têm frente, costas e lado, com quadros de movimento, exame e reação. As folhas de 0 a 3 distinguem as quatro idades do protagonista, e a folha `elenco-fuga-8.png` contém os braços alternados do nadador. As silhuetas de fundo compartilham uma folha. O 17 adulto, Edgar, o guarda do terraço e o barco reutilizam suas artes oficiais onde reaparecem.
- Regeração: `python3 atelie/ep18.py` a partir da pasta do jogo. A prévia Android usa o pacote de teste `jogo.caodecaca.introducaot2`.

## Jogabilidade e continuidade

- A entrevista usa as seis perguntas e os três resultados que vieram no ZIP. Para resolver a inconsistência entre código e comentário do ZIP, o cálculo usa as etapas 2 e 5, como indica a descrição escrita. O prazo de fuga vem do ZIP e fica salvo junto das escolhas.
- Com o prazo esgotado, a captura interrompe a cena e oferece recomeçar o relógio sem repetir os capítulos com Edgar. O guarda do confronto usa a regra de nocaute da Parte 01. A vitória leva à partida de barco e à tela de conclusão. Este é o último acontecimento da versão.
- Os exames usam etapas curtas de ritmo com aproximação e retorno à fila. A galeria é uma travessia contínua e os figurantes correm ao fundo; o tumulto é ambiental. A natação usa 16 braçadas alternadas. A direção, os materiais e a duração dos planos foram interpretados a partir do texto do ZIP.

## Verificação

- Conferência sintática e 125 folhas já registradas passaram em `ferramentas/confere.sh`.
- Percurso automatizado no Chromium em 640 × 360 e 800 × 360, com as seis respostas, natação, combate, conclusão, captura por tempo e reinício mantendo o diálogo. O robô usa entradas de jogo e ativa o multiplicador de força para chegar ao final.
- Instalação no Android e controles físicos ainda precisam de conferência em aparelho.
- Os três resultados da entrevista foram exercitados. A última rodada de ponta a ponta usou os arquivos extraídos do APK a 769 × 360 e voltou ao menu sem erro de JavaScript. A assinatura foi comparada à prévia Android anterior.
- APK desta entrega na pasta do jogo, `Cao-de-Caca-T2-v3.5.4-EP04-A-Fuga.apk`. Para abrir o capítulo em uma instalação de teste, escolha Temporada 2 e EP. 04 após encontrar Edgar no EP. 03, ou use Ajustes → Liberar capítulos.

## Sprites enviados pelo autor após a prévia

O pacote recebido é `sprites-ep18.tar.gz`. Em `ep18-export/` há 11 folhas PNG de 672 × 960, o índice `dados.json` e 924 PNGs individuais em `quadros/<personagem>/<ação>/`. Cada personagem tem quatro direções, com seis quadros de parado, oito de andando e sete de conversando por direção.

Identificadores do pacote: `c1-01-7`, `brayan-12-7`, `17-jovem`, `p17`, `t17`, `v17`, `instrutor`, `guarda`, `presidiario`, `c1-exame` e `edgar-jovem`.

Estado da entrega: pacote inventariado e integração pendente. O APK v3.5.4 usa as nove folhas anteriores da prévia. Para ligar o novo pacote, use os quadros individuais ou confira as linhas e sobreposições da folha contra `dados.json`, alinhe os pés ao motor e teste cada direção em cena. O pacote traz três ações por personagem. As animações de natação e luta continuam com os recursos da prévia até existir uma substituição específica.
