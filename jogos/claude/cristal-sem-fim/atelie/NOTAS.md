# Notas técnicas do Cristal Sem Fim

- `js/regras.js` tem todas as contas e não desenha nada: um robô joga cinco horas em dois segundos. `js/tela.js` só mostra.
- Preço de personagem sobe 15% por cópia. Cada treino dobra a energia. O prêmio do cristal quebrado e do dourado é medido em segundos de produção, assim nunca fica pequeno.
- Aura: tenta da mais rara para a mais comum. Sorte multiplica a chance.
- Cenário em pontos de tamanho inteiro (`PX`), para o pixel sair igual em qualquer tela. A interface usa 360 de largura.
- No cristal vale cada dedo ao mesmo tempo. Nos botões, um só, com rolagem por arrasto.
- `corpo.py`: boneco com quadril, joelho e cotovelo. O corpo mais alto (uns quatro rostos e meio) deixa o personagem menos infantil que o boneco baixinho.
- Personagem novo: função em `herois.py`, linha em `P` (`js/regras.js`) e lugar em `LUG` (`js/tela.js`).
