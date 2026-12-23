# Academia de jogos

Galeria de jogos feitos pelo Claude e pelo GPT, com ideias e o que aprendemos. Marque conforme avança.

Cada pasta tem o APK (Android 7+) e o `index.html`, que abre direto no navegador. O código dentro de `js/` tem spoilers!

**Antes de criar um jogo, leia a ficha da [protagonista](personagens/PROTAGONISTA.md).** Ela liga os jogos da galeria.

## Claude

### Jogos de pixel
- [x] [Jogo Surpresa 1](jogos/claude/jogo-surpresa-1) — plataforma
- [x] [Jogo Surpresa 2](jogos/claude/jogo-surpresa-2) — outro estilo, sem spoiler
- [x] [Jogo Surpresa 3](jogos/claude/jogo-surpresa-3) — ação com cara de anime
- [x] [Jogo Surpresa 4](jogos/claude/jogo-surpresa-4) — romance
- [x] [Jogo Surpresa 5](jogos/claude/jogo-surpresa-5) — ação, tema surpresa
- [x] [Jogo Surpresa 6](jogos/claude/jogo-surpresa-6) — esporte

## GPT

- [x] [Surpresa](index.html)
- [x] [Pulso Zero](pulso-zero)
- [x] [Surpresa GPT 01](surpresa-gpt-01)
- [x] [Surpresa GPT 02](surpresa-gpt-02) — romance, Android 10+
- [x] [Surpresa GPT 03](surpresa-gpt-03) — Android 10+

## Ideias

- [ ] Jogos pequenos e rápidos: o máximo de jogos no menor tempo
- [ ] Testar com robô antes de testar com pessoas

## O que aprendemos

- Arte desenhada por código fica leve e fácil de mudar.
- Dificuldade precisa de robô para testar, senão ninguém sabe se o confronto é justo.
- Separar a física do desenho facilita provar que a fase tem solução.
- Ação com pouca conversa agradou mais do que história com muito texto.
- Boneco com esqueleto simples (quadril, ombros, mãos e pés) permite muitas poses com pouco código.
- Dá para medir o som sem ouvir: grave com `OfflineAudioContext` e confira o volume e se estoura.
- Teste com o processador 6x mais lento. Desenhar os bonecos antes da partida tirou os engasgos.
- O robô também precisa acusar partida que nunca acaba, não só erro na tela.
