// EP 03 · Capítulo 2: A nova ala
function* novaAla() {
  HEROI = 'd17g'; Som.musica('ala'); const [P, E] = montaAla(0); preto = 1; corta(90, 190, 1.4); const e = ator('d17g', 60, 104, 0); E.ele = e; yield abre(.4); som('porta'); yield vai(e, 60, 160, 66); e.d = 2; yield .4; cam(230, 210, 1, 2.2); yield fala('gua2', 'Ele entrou na ala nova! Todo mundo pra lá!', 'an'); cena.at = []; J(60, 160, 2); arma3(); [[250, 190], [340, 392], [604, 190], [706, 350], [716, 356]].forEach(b => barril(...b));
  yield* secao([[['gua1', 330, 250], sai('gua3', 230, 0), sai('gua2', 230, 2)], [sai('gua4', 230, 1), sai('gua2', 230, 0), sai('gua3', 230, 2)]], 'CORREDOR', 230); yield* abrePortao(P[0]); dica('Portão aberto. Siga em frente', 3); yield passa(478, 262);
  P[0].y = 300; som('pancada'); treme(4, .2); repoe(); yield* secao([[sai('gua3', 650, 0), sai('gua3', 650, 2), ['gua1', 800, 280], sai('gua2', 650, 1)], [sai('gua4', 650, 0), sai('gua4', 650, 2), sai('gua2', 650, 1)]], 'DEPÓSITO', 650); yield* abrePortao(P[1]); dica('Falta pouco', 3); yield passa(900, 262); yield some2(.25);
}
