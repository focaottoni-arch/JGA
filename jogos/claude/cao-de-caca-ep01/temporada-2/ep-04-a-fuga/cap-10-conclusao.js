function* conclusao17() {
  const s = estadoFuga17();
  s.final = s.dialogo?.resultado || 'desconfianca';
  salva();
  palcoFuga17(null);
  let saida = 0;
  cena.tela = dt => {
    saida += dt;
    const g = cx.createLinearGradient(0, 0, 0, VH);
    g.addColorStop(0, '#131c32');
    g.addColorStop(.55, '#25374d');
    g.addColorStop(1, '#122438');
    cx.fillStyle = g;
    cx.fillRect(0, 0, VW, VH);
    for (let i = 0; i < 54; i++) {
      const x = ((i * 73 - saida * (18 + i % 11)) % (VW + 30) + VW + 30) % (VW + 30) - 15;
      cx.fillStyle = i % 4 ? '#31495f' : '#638197';
      cx.fillRect(x, 132 + i*37%204, 6+i%18, 1);
    }
    barco16(VW * .47 + saida * 29, VH * .55, 1.08, saida, 'no_barco:0');
  };
  const nomes = { confianca:'CONFIANÇA', negocios:'APENAS NEGÓCIOS', desconfianca:'DESCONFIANÇA' };
  cena.frente = () => txt(nomes[s.final], VW / 2, 84, { t:24, a:'center', c:'#f0dbaf' });
  yield abre(.45);
  yield 1.6;
  yield some2(.55);
  yield telaFinal();
  paraMenu();
}
