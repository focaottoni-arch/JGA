function* captura17() {
  palcoFuga17('galeria-fuga', 450, 225, 1.2);
  ator('l16', 450, 240, 2, { an:'defesa:1' });
  for (const [x,y,d] of [[366,238,2],[525,239,3],[444,201,0]]) {
    ator('guardaFuga17', x, y, d, { an:'reagir' });
  }
  yield abre(.45);
  yield 1.2;
  let sair = false;
  cena.frente = () => {
    txt('FUGA FRACASSADA', VW / 2, 96, { t:30, a:'center', c:'#ff9a98' });
    bot(VW/2 - 163, 261, 154, 38, 'TENTAR DE NOVO', () => {
      estadoFuga17().fugaT = PRAZO_FUGA17;
      comeca(CAP_FUGA17);
    }, {id:'reinicia-fuga17'});
    bot(VW/2 + 9, 261, 154, 38, 'MENU', () => { sair = true; }, {id:'menu-fuga17'});
  };
  yield { p: () => sair, fim() {} };
  paraMenu();
}
