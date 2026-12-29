# Estúdio de Geradores: onde parou

Trabalho interrompido a pedido do autor, antes de ficar utilizável. Hoje existem só três geradores em Python. **Ainda não há tela, servidor, instalador nem exportação para o jogo.** Nenhum arquivo do jogo foi alterado: tudo está em `estudio/`, pasta que os montadores de APK não incluem.

## Feito

| Arquivo | O que faz |
|---|---|
| `geradores/comum.py` | Paletas e pincéis oficiais, luz em degraus, limites de valores e gravação de PNG. |
| `geradores/personagens.py` | Ficha vira personagem no molde oficial `atelie/rig6.py`: 6 idades, 15 cabelos, 14 roupas, 4 partes de baixo, 4 calçados, 24 acessórios, 10 expressões, 7 jeitos e 10 modelos prontos. Aceita várias versões do mesmo personagem. |
| `geradores/animacoes.py` | 66 ações, com cada quadro desenhado de novo pelo esqueleto. Tem funções para editar pose, criar quadro de passagem, levar a mão a um ponto e montar a folha no formato `SPRITES16`/`RECORTE16`. |
| `geradores/objetos.py` | 66 modelos novos com cor, tamanho e texto à escolha, vários animados. Também usa os 113 objetos oficiais como estão. |

Imagens em `previas/`: `personagens.png`, `animacoes.png` (só o lado direito) e `objetos.png`.

## Conferido

- Os três geradores rodaram e as três folhas foram olhadas. Tempo no computador: 458 quadros em cerca de 6 s, mais 2 s para calcular as poses.
- **Não conferido:** funcionamento dentro do jogo, no Termux ou em celular; as funções de edição e a montagem da folha (`folha`, `mao`, `passagem`); os lados frente, costas e esquerda das animações. Não há testes automáticos.

## Defeitos conhecidos

- A placa de rua com o texto "RUA 17" sai como "RUA 1": falta investigar o algarismo 7 em `texto_`.
- A ação `subindo` muda pouco de um quadro para outro.

## Falta

- Geradores: mapas (nada escrito), diálogos, cutscenes, minigames, NPCs, efeitos, interfaces, missões e episódios.
- Central com a aba Geradores, editor de pixel art, biblioteca, prévia no motor, cópias de segurança e histórico, exportação, instalador do Termux, testes e guia de uso.

## Ideias já estudadas para continuar

- Prévia e exportação devem usar o mesmo pacote de arquivos, para a prévia ser igual ao resultado.
- `L.j.desenha` permite desenhar um protagonista novo sem mudar o motor. Um minigame que chama `direcional()` recebe toque, teclado e controle pelo `C.dx`, `C.dy` e `C.ok`.
- Para um episódio novo entrar no jogo é preciso mexer em `motor/episodios.js`, `motor/usos.js`, `motor/pastas.js` e `index.html`, como faz `ferramentas/novo_ep.py`.

## EP. 04

Esta branch saiu de `claude/ep04-reconstrucao`, onde estão os sprites e o consultório da nova consulta. Eles ainda não foram ligados ao jogo: `cap-02-exames.js` continua com a versão anterior.
