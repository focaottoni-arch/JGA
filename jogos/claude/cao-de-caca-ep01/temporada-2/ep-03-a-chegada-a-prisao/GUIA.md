# EP 03 — Fuga e Resgate (Temporada 2): Mapa da Unidade 7

> Este guia documenta o mapa completo da Unidade 7 e as transições entre capítulos.

## Distribuição dos Setores (MAPA-UNIDADE-7)

| Posição no mapa | Setores |
| --- | --- |
| Norte | Docas de chegada no centro, ligadas ao controle e à revista por uma passarela. |
| Noroeste e nordeste | Bloco de celas A à esquerda e bloco B à direita, cada um ao lado do controle. |
| Oeste | Refeitório, cozinha e academia, nessa ordem de cima para baixo. |
| Centro | Pátio de convivência com bancos, quadra e circulação ao redor. |
| Leste | Biblioteca, enfermaria, laboratório e sala de vigilância, nessa ordem de cima para baixo. |
| Sul | Bloco C à esquerda, isolamento de alta segurança no centro e bloco D à direita. |
| Extremo sul | Acesso ao esgoto. O detalhe da imagem apresenta o esgoto como rota fictícia até uma saída no mar. |

## Capítulos Implementados

| Pasta | Capítulo | Resumo |
| --- | --- | --- |
| [cap-01-entrada](cap-01-entrada/cap-01-entrada.js) | Cap. 01 | A Chegada de Barco - Desembarque furtivo na costa da prisão sob luz noturna. Estrutura inicial da Unidade 7 com torres de vigia. |
| [cap-02-natacao](cap-02-natacao/cap-02-natacao.js) | Cap. 02 | A Natação Noturna - Travessia aquática evitando holofotes e correntes marítimas. Sistema de patrulha ativa. |
| [cap-03-escalada](cap-03-escalada/cap-03-escalada.js) | Cap. 03 | A Escalada da Muralha - Minigame de ritmo alternando A/B com animação detalhada de escalada pelas torres. |
| [cap-04-infiltracao](cap-04-infiltracao/cap-04-infiltracao.js) | Cap. 04 | Infiltração na Galeria - Entrada na navegação pela galeria central e pátio, plus ala oeste (refeitório, cozinha, academia). |
| [cap-05-areas-comuns](cap-05-areas-comuns/cap-05-areas-comuns.js) | Cap. 05 | Áreas Comuns - Biblioteca, enfermaria, laboratório e sala de vigilância (ala leste). Encontro com NPCs detalhados. |
| [cap-06-celulas](cap-06-celulas/cap-06-celulas.js) | Cap. 06 | Blocos de Celas A, B, C e D - Mobiliário detalhado, objetos pessoais e encontro discreto com o Dr. Edgar. |
| [cap-07-saida](cap-07-saida/cap-07-saida.js) | Cap. 07 | Resgate e Saída - Rota de fuga coordenada para o oceano, veículo de extração e transição final com timer de 4h preservado. |

## Como Montar a Fase (do MAPA-UNIDADE-7.md)

- Use uma planta quadrada cercada pelo oceano. Coloque uma torre de vigia alta em cada canto, com uma cabine pequena no topo. Ligue as quatro torres por muralhas mais baixas.
- Use o pátio como referência para orientar o jogador. Faça as docas e o controle aparecerem na chegada, e deixe os corredores internos conectarem o pátio às alas laterais.
- Diferencie as áreas com placas, móveis e silhuetas próprias. Use luz quente nas janelas, tons frios na pedra e no mar, e luz vermelha pontual no isolamento. Inclua o barco nas docas, espuma junto à muralha e feixes de luz nas torres.
- Preserve a estética pixel art e as proporções do jogo. Use a imagem como referência de composição, iluminação e posição dos setores.
- Mantenha o percurso já definido até o encontro silencioso com o Dr. Edgar na biblioteca. O isolamento e o esgoto ficam registrados como partes do mapa. A abertura desses trechos no roteiro depende da próxima parte definida pelo autor.