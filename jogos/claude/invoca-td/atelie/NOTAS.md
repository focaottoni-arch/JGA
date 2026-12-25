# Notas técnicas do Invoca TD

- `pixel.py` desenha formas e resolve sozinho luz, sombra e contorno. `chibi.py` monta o boneco (5 poses). `herois.py` tem um personagem por função, normal e evoluído.
- Personagem novo: função em `herois.py`, nome na lista `ORD` de `exporta.py` e de `js/dados.js`, ficha em `U` e um ataque em `ATQ` (`js/jogo.js`). Depois rode `python exporta.py`.
- Personagem que muda no mapa a cada melhoria: `guardiao.py` (Kaizen: kraken e bichos do mar) e `gelo.py` (Kryon: urso, lobos, boneco de neve, iglu). O jogo escolhe o desenho em `atras` (`js/desenho.js`).
- Os cinco de regra própria têm a lógica em `js/forcas.js` e o desenho em `js/forcas-arte.js`, com a arte em `cronos.py` (Chronos), `vitral.py` (Razek), `parque.py` (Capitão Caos), `porcelana.py` (General Breu) e `fornalha.py` (Pavio). `monstros.py` faz os Vultos e os chefes.
- Personagem com preço próprio usa `pr` na ficha, e com evolução própria usa `ev`. Sem isso, valem as contas gerais.
- Parada de tempo: `J.eter` segura a rodada inteira, `e.pa` segura um inimigo. As duas paradas do Chronos dividem a mesma recarga, senão dava para emendar uma na outra.
- Tropa do General: quem cai no alcance dele solta um fragmento, cinco viram soldado. Chefe solta fragmento enquanto apanha, senão a luta contra um chefe sozinho deixava o General sem exército.
- Colocar personagem no sorteio espalha as cópias e atrasa a evolução do time. Depois de adicionar vários, rode o robô na campanha inteira, não só a medição de dano.
- `mapas.py` gera o desenho e o caminho do mesmo dado, então o inimigo nunca anda fora da estrada.
- `js/jogo.js` não desenha nada: um robô joga a campanha inteira em cerca de um minuto.
- Equilíbrio medido em dano por segundo a cada $1000. Personagem raro entra barato e fica caro nas melhorias, senão um time só de raros não consegue começar.
- Dano contínuo multiplica pelo tamanho da fila. Meça com muitos inimigos, não com um só.
- Cada rodada tem um total fixo de vida e de dinheiro. Ajuste em `orca`, `bolsa` e `pesoMundo`.
- Inimigo invisível aparece de perto, para nenhum time ficar sem saída.
- Chefe nunca congela, só fica lento, para não travar para sempre.
- Peso na tela: carregue as imagens com `createImageBitmap` (já decodificadas). `LEVE` liga sozinho quando o quadro passa de 27 ms e corta partículas e o filtro cinza.
- Visual: poucas cores por personagem, tons sóbrios e um só brilho de destaque. Muitas cores juntas deixam o boneco com cara de infantil.
