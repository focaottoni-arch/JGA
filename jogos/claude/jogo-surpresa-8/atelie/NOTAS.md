# Notas técnicas (tem spoiler!)

- O relógio do jogo é o do áudio (`AudioContext.currentTime` menos o atraso da saída). Nunca some `dt` para saber a hora da nota.
- Julgue o toque pela hora do evento (`timeStamp`), não pela hora do quadro.
- Meça a mediana dos acertos: se a pessoa acerta sempre atrasado, o ajuste de atraso está errado. O jogo corrige sozinho no fim.
- O mapa de notas sai da própria composição (`musica.py`), então nota e música nunca se separam.
- Cada música tem duas faixas de áudio: base e solo. Errar abaixa só o solo; a base nunca para.
- Janelas usadas: perfeito 48 a 75 ms, ótimo 115 a 165 ms, conforme o nível.
- Robô com erro humano: atraso aleatório de 30 e 50 ms e 2% a 10% de notas esquecidas. Bom para ver se o nível é justo.
