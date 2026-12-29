# Guia das pastas

O jogo está separado por temporada, episódio e capítulo. Cada pasta de episódio tem um `GUIA.md` com o que acontece em cada capítulo.

| Pasta ou arquivo | O que tem |
|---|---|
| [temporada-1/](temporada-1/GUIA.md) | EP 01 ao EP 13 |
| [temporada-2/](temporada-2/GUIA.md) | EP 01 ao EP 04, incluindo a prévia de A Fuga |
| [motor/](motor/GUIA.md) | O que serve para o jogo inteiro: luta, tela, som, menu, galeria e imagens divididas entre episódios |
| [atelie/](atelie/NOTAS.md) | Os programas em Python que desenham os personagens, mapas e objetos |
| ferramentas/ | `robo.js` joga um capítulo sozinho para testar, `novo_ep.py` cria a pasta de um episódio novo, `pastas.py` guarda as imagens no lugar, `confere.sh` procura erro de escrita |
| android/ | O que transforma o jogo em APK |
| fonte/ | As letras usadas no jogo e as licenças delas |
| `cao-de-caca.apk` | O jogo pronto para instalar |
| `index.html` | Abre o jogo no navegador e carrega os arquivos na ordem certa |
| [NOTAS-DE-ATUALIZACAO.md](NOTAS-DE-ATUALIZACAO.md) | O que mudou em cada versão |
| [Notas para o Claude do EP. 03](temporada-2/ep-03-a-chegada-a-prisao/NOTA-PARA-O-CLAUDE.md) | O que foi feito e onde ficam os arquivos da Parte 01 |
| [Guia e notas do EP. 04](temporada-2/ep-04-a-fuga/GUIA.md) | Capítulos, mapas, sprites, estado do pacote do autor e APK da prévia |
| [NOTA-PARA-O-CODEX.md](NOTA-PARA-O-CODEX.md) | Erros de animação já cometidos e como evitar |
| [COMO-FAZER-UM-EP.md](COMO-FAZER-UM-EP.md) | Passo a passo para criar um episódio |

## Dentro da pasta de um episódio

- `cap-01-….js`, `cap-02-….js`: um arquivo para cada capítulo, na ordem do jogo.
- `pecas.js`: cenários, objetos e animações que os capítulos do episódio usam.
- `dados.js`: medidas dos desenhos. É gerado, não se edita à mão.
- `img/`: as imagens que só aparecem naquele episódio.
- `GUIA.md`: o resumo e a lista dos capítulos.

No EP 01 da temporada 1 as peças ficam em `motor/roteiro.js` e `motor/encerramento.js`, porque o resto do jogo também usa.
