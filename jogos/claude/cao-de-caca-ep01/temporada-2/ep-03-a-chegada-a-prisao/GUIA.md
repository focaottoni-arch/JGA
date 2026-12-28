# Temporada 2 · EP. 03 — A Chegada à Prisão

## Parte 01

| Arquivo | Cena ou sistema |
|---|---|
| `cap-01-chegada-noturna.js` | O 17 avista a prisão em alto-mar, para o barco, mergulha e atravessa o oceano em cutscene. |
| `cap-02-a-escalada.js` | O jogador alterna A e B no pulso para subir a muralha. Os mesmos botões funcionam no teclado. |
| `recortes.js` | Gerado por `ferramentas/recorta.py`: a parte de cada célula que as folhas guardam. |
| `ritmo-da-escalada.js` | Calcula janelas de acerto, pausas, penalidades e retomada por trecho. |
| `cap-03-o-guarda.js` | Confronto individual, corpo a corpo, no terraço. Uma derrota permite recomeçar neste ponto. |
| `acerto-do-relogio.js` | O guarda permanece vivo. O relógio parte de 01:30:00 quando o 17 o ativa. |
| `pecas.js` | Desenha as poses, o barco, o mar, a prisão e a iluminação. |
| `dados.js` e `img/` | Folhas de sprites, cenários e dimensões, gerados pelo ateliê. |

## Parte 02 — Dentro da prisão

| Arquivo | Cena ou sistema |
|---|---|
| `cap-04-dentro-da-prisao.js` | Continuação do terraço e apresentação do interior com o 17 uniformizado. |
| `cap-05-a-procura-de-edgar.js` | Exploração, pistas, identificação e encontro silencioso na biblioteca. |
| `interior-da-prisao.js` e `mapas-interior.js` | Montagem da Unidade 7, colisões, portas, iluminação e objetos. |
| `multidao-na-prisao.js` e `dados-multidao.js` | A lotação: 79 pessoas de fundo, com lugar, rotina e fala. |
| `pessoas-na-prisao.js` e `dados-interior.js` | Aparência, animações, falas e rotinas dos moradores da prisão. |
| `investigacao.js` | As cinco pistas, painel, dedução e cena do encontro. |
| `pistas-da-prisao.js` | As atividades: conversa com o Ivo, mesa, bilhete e fichas. |
| `basquete-regras.js`, `basquete-na-prisao.js` e `basquete-cenas.js` | Regras do X1, desenho e comandos da partida, e as cutscenes em volta dela. |
| `relogio-da-missao.js` | Contador único, persistência, migração de saves e HUD sincronizado com o pulso. |

O 17 encontra Edgar na biblioteca. O episódio segue em desenvolvimento. A missão tem 01:30:00 em tempo real, com o tempo restante salvo a cada transição e em intervalos durante a partida.

[Nota para o Claude](NOTA-PARA-O-CLAUDE.md)
