function* procuraEdgar16() {
  if (!REVER && !Number.isFinite(valorRelogio16())) { comeca(2); return; }
  ROT.semPular = 1;
  if (REVER) {   // rever: as cenas do capítulo, sem as partes jogáveis
    const t = S.eps[16]?.relogio;
    if (Number.isFinite(t)) REVER.relogio = t;
    const amb = montaInterior16(838, 850, 1, true);
    yield abre(.38);
    const preso = amb.gente.find(p => p.e === 'preso16'), eu = yield* aproxima16(amb, preso);
    yield* encontroNaQuadra16(amb, preso, eu);
    yield some2(.3);
    const final = montaInterior16(1359, 711, 2, true);
    yield* deduz16(final, progressoEdgar16());
    yield* encontraEdgar16(final, final.gente.find(p => p.e === 'edgar16'));
    return;
  }

  const busca = progressoEdgar16();
  const amb = montaInterior16(busca.x, busca.y, busca.d, true);
  atalhoRelogio16 = false;
  yield abre(.35);
  while (true) {
    if (investigacaoCompleta16(busca) && !busca.deduziu) yield* deduz16(amb, busca);
    MODO = 'anda';
    let pedido = null;
    const quadro = buscaFrame16(amb, busca, a => { pedido = a; });
    yield jogando(dt => {
      if (pedido) return true;
      quadro(dt);
      return !!pedido;
    });
    cena.acao = cena.frente = null;
    C.ok = 0;
    MODO = 'cut';
    L.j.mov = 0;

    if (pedido.tipo === 'pulso') yield* mostraPulsoDeNovo16(amb);
    else if (pedido.tipo === 'painel') yield* painelInvestigacao16(amb, busca);
    else if (pedido.tipo === 'edgar') {
      yield* encontraEdgar16(amb, pedido.ator);
      busca.achou = true;
      S.fita[ROT.k] = 1;
      cena.frente = () => txt('FIM DA PARTE 02', VW / 2, VH / 2, { t:32, a:'center', c:'#d5e0d9' });
      yield 1.4;
      salva();
      paraMenu();
      return;
    } else {
      const a = pedido.ator;
      if (a) {
        olha(L.j, a.x-L.j.x, a.y-L.j.y);
        cam((L.j.x+a.x)/2, (L.j.y+a.y)/2 - 4, 1, 4);
      }
      if (ATIVIDADES16[pedido.tipo]) {
        const [pista, faz] = ATIVIDADES16[pedido.tipo];
        const certo = yield* faz(amb, busca, a);
        if (certo) yield* confirmaPista16(amb, busca, pista);
      } else yield falaInterior16(amb, a, pedido.texto);
    }
  }
}
