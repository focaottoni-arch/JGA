function* fuga17() {
  palcoFuga17('galeria-fuga', 310, 222);
  const s = estadoFuga17();
  if (!REVER && !Number.isFinite(s.fugaT)) { s.fugaT = PRAZO_FUGA17; salva(); }
  const eu = ator('u16', 324, 232, 2, { an:'parado:0' });
  som('estatica');
  cena.frente = () => txt('ALARME · SAÍDA PELO CAIS', VW / 2, 102, { t: 24, a:'center', c:'#ffaaaa' });
  yield abre(.45);
  yield passos16(eu, 438, 232, 1.15, true);
  yield some2(.35);
}
