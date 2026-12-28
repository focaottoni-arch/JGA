function* procuraEdgar16() {
  if (!REVER && !Number.isFinite(valorRelogio16())) { comeca(2); return; }
  ROT.semPular = 1;
  if (REVER) {
    const t = S.eps[16]?.relogio;
    if (Number.isFinite(t)) REVER.relogio = t;
    const amb = montaInterior16('biblioteca', 388, 301, 2, true);
    yield abre(.38);
    yield* encontraEdgar16(amb, amb.gente.find(p => p.e === 'edgar16'));
    return;
  }

  const busca = progressoEdgar16();
  const entrada = SETORES16[busca.local] ? busca.local : 'galeria';
  let amb = montaInterior16(entrada, busca.x, busca.y, busca.d, true);
  atalhoRelogio16 = false;
  yield abre(.35);
  while (true) {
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

    if (pedido.tipo === 'porta') {
      som('portaInterna16');
      yield some2(.19);
      const saida = SETORES16[pedido.alvo];
      const [x,y] = saida.portas[amb.chave];
      const d = y < saida.h / 2 ? 0 : 1;
      amb = montaInterior16(pedido.alvo, x, y + (d ? -16 : 17), d, true);
      Object.assign(busca, { local:amb.chave, x:L.j.x, y:L.j.y, d });
      salva();
      yield abre(.24);
    } else if (pedido.tipo === 'pulso') {
      yield* mostraPulsoDeNovo16(amb);
    } else if (pedido.tipo === 'edgar') {
      if (qtdPistas16(busca) < 2) {
        yield falaInterior16(amb, null, 'Falta confirmar que é o Edgar. Quem frequenta a galeria pode saber onde ele costuma ficar.');
        continue;
      }
      const deducao = yield falaInterior16(amb, null, 'Qual detalhe confirma que este é o Edgar?', [
        '1  ·  O caderno verde na mesa do fundo', '2  ·  A ficha junto ao balcão',
      ]);
      if (deducao !== 0) {
        yield falaInterior16(amb, null, 'A ficha é de devolução. As duas pistas apontam para a mesa do fundo.');
        continue;
      }
      cena.acao = null;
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
        cam((L.j.x+a.x)/2, (L.j.y+a.y)/2 - 4, 1.05, 4);
      }
      yield falaInterior16(amb, a, pedido.texto);
      if (pedido.pista && !busca.pistas[pedido.pista]) {
        busca.pistas[pedido.pista] = true;
        som('notaInterna16');
        salva();
        cena.frente = () => {
          caixa(VW/2-154, 53, 308, 39, '#263834');
          txt('PISTA ANOTADA', VW/2, 64, { t:15, a:'center', c:'#b7c9a7' });
          txt(OBJETIVO_INTERIOR16[pedido.pista], VW/2, 80, { t:20, a:'center', w:278, c:'#eee8cc' });
        };
        yield esperaInterior16(amb, .82);
        cena.frente = null;
      }
    }
  }
}
