# Notas técnicas do Invoca TD

- `pixel.py` desenha formas e resolve sozinho luz, sombra e contorno. `chibi.py` monta o boneco (5 poses). `herois.py` tem um personagem por função, normal e evoluído.
- Personagem novo: função em `herois.py`, nome na lista `ORD` de `exporta.py` e de `js/dados.js`, ficha em `U` e um ataque em `ATQ` (`js/jogo.js`). Depois rode `python exporta.py`.
- Personagem que muda no mapa a cada melhoria: `guardiao.py` (Kaizen: kraken e bichos do mar) e `gelo.py` (Kryon: urso, lobos, boneco de neve, iglu). O jogo escolhe o desenho em `atras` (`js/desenho.js`).
- `mapas.py` gera o desenho e o caminho do mesmo dado, então o inimigo nunca anda fora da estrada.
- `js/jogo.js` não desenha nada: um robô joga a campanha inteira em cerca de um minuto.
- Equilíbrio medido em dano por segundo a cada $1000. Personagem raro entra barato e fica caro nas melhorias, senão um time só de raros não consegue começar.
- Dano contínuo multiplica pelo tamanho da fila. Meça com muitos inimigos, não com um só.
- Cada rodada tem um total fixo de vida e de dinheiro. Ajuste em `orca`, `bolsa` e `pesoMundo`.
- Inimigo invisível aparece de perto, para nenhum time ficar sem saída.
- Chefe nunca congela, só fica lento, para não travar para sempre.
