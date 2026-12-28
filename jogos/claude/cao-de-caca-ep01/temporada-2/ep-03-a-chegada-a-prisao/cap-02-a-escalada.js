function pintaEscalada16(r, quadro, dt) {
  const alvo = r.ponto * 19.5 + (r.fim ? 18 : 0);
  quadro.h += (alvo - quadro.h) * (1 - Math.exp(-5 * dt));
  quadro.t += dt;
  ceu16(168, quadro.t);
  paredao16(quadro.h, quadro.t);
  holofote16(VW * .87, 28, 304, quadro.t + 3, .51);
  const subida = cl(quadro.h / (72 * 19.5), 0, 1);
  const contato = r.ult ? r.t - r.ult.t : 1;
  const parado = quadroAcao16('l16', 'pausa', quadro.t, 5);
  let pose = parado;
  let espelho = false;
  let y = 310 - Math.min(81, subida * 143);
  let x = VW / 2;
  if (r.fim) {
    const k = cl(quadro.fim / 1.12, 0, 1);
    pose = 'borda:' + Math.min(8, Math.floor(k * 9));
    y = 229 - suave16(k) * 68;
    x += k * 7;
  } else if (r.ult && contato < .46) {
    const k = cl(contato / .46, 0, 1);
    espelho = r.ult.mao === 'B';
    x += (espelho ? -1 : 1) * Math.sin(k * Math.PI) * 6;
    if (r.ult.caiu) {
      pose = 'pausa:' + Math.min(5, Math.floor(k * 6));
      y += Math.sin(k * Math.PI) * 9;
    } else {
      if (k < .24) pose = 'bracos:' + Math.min(4, Math.floor(k / .24 * 5));
      else if (k < .47) pose = 'pernas:' + Math.min(4, Math.floor((k - .24) / .23 * 5));
      else pose = 'escalando:' + Math.min(6, 2 + Math.floor((k - .47) / .53 * 5));
      y += Math.min(22, (r.ponto * 19.5 - quadro.h) * .72) * -1;
    }
  } else if (!r.max && r.t < .65) {
    pose = 'parado:4';
  }
  sprite16(cx, 'l16', 1, pose, x, y, { zoom: 2.68, espelho });
}

function comandoEscalada16() {
  if (Entrada.toque()) return 'Alterne A e B quando o marcador passar no centro';
  return 'Alterne as duas mãos quando o marcador passar no centro';
}

function painelEscalada16(r, pulsa) {
  const w = Math.min(350, VW - 138);
  const x = (VW - w) / 2;
  txt('MURALHA', 24, 21, { t: 22, c: '#e9e4d7' });
  txt('TRECHO ' + (r.etapa + 1) + '/4', x + w, 20, { t: 17, a: 'right', c: '#d5dce0' });
  barra(x, 31, w, 8, r.ponto / RITMO16.alvo, '#a3c6c0', '#283748');
  for (const s of [.25, .5, .75]) ret16(x + w * s, 31, 2, 8, '#101824');
  const press = area(VW - 49, 5, 43, 37, () => { PAUSA = 'pausa'; som('menu'); }, 'pausa16');
  caixa(VW - 45, 8, 35, 31, '#3c3848', { press: press ? 2 : 0 });
  ret16(VW - 34, 16, 4, 14, '#f6f2ed');
  ret16(VW - 26, 16, 4, 14, '#f6f2ed');

  if (r.fim) return;
  const resto = r.alvo - r.t;
  const pausa = r.pausa && resto > .55;
  const janela = !r.resolvido && !pausa && Math.abs(resto) <= r.janela;
  const bw = Math.min(182, VW - 270);
  const bx = (VW - bw) / 2;
  const corJanela = janela ? '#c4e2cb' : '#78929c';
  const instrucao = !r.batidas && r.t < .64 ? comandoEscalada16() :
    pausa ? 'RESPIRA' : Entrada.toque() ? 'PRÓXIMA MÃO  ' + r.espera : 'PRÓXIMA MÃO';
  caixa(bx - 28, VH - 80, bw + 56, 57, '#1a2633', { a: .93 });
  txt(instrucao, VW / 2, VH - 68, { t: !r.batidas && r.t < .64 ? 13 : 16, a: 'center',
    w: bw + 40, c: '#e4e7dd' });
  ret16(bx, VH - 52, bw, 10, '#101923');
  const marca = bw * r.janela * .5;
  ret16(VW / 2 - marca, VH - 52, marca * 2, 10, janela ? '#365c56' : '#2e4350');
  ret16(VW / 2 - 1, VH - 55, 2, 16, '#c0cfc7');
  if (!pausa) {
    const px = bx + bw * cl(.5 - resto / 2, 0, 1);
    ret16(px - 3, VH - 53, 6, 12, corJanela);
  }
  if (r.ate > r.t) txt(r.resultado, VW / 2, VH - 31, {
    t: 17, a: 'center', c: /Perfeito|No ritmo/.test(r.resultado) ? '#bce2c9' : '#f6b198',
  });

  Entrada.usaDirecao();
  for (const [letra, cx0] of [['A', 76], ['B', VW - 76]]) {
    const ativo = letra === r.espera;
    if (!Entrada.toque()) {   // sem botões na tela: só o aviso da próxima mão, com o botão certo
      cx.globalAlpha = ativo ? 1 : .35;
      Entrada.glifo(Entrada.codigo('mao' + letra), cx0, VH - 52, ativo && janela ? 44 : 38, 1);
      cx.globalAlpha = 1;
      continue;
    }
    const pressionado = area(cx0 - 54, VH - 99, 108, 91, () => pulsa(letra), 'escalada-' + letra, { ja: 1 });
    const c = ativo ? (janela ? '#a4c6bb' : '#537575') : '#384755';
    caixa(cx0 - 47, VH - 85, 94, 66, c, { press: pressionado ? 3 : 0 });
    txt(letra, cx0, VH - 53 + (pressionado ? 2 : 0), { t: 40, a: 'center', c: '#f5f5e9' });
  }
}

function somRitmo16(r) {
  if (!r) return;
  if (r === 'Pulso') som('pulso16');
  else if (r === 'Perfeito' || r === 'No ritmo') som('apoio16', r === 'Perfeito' ? 1.16 : .91);
  else som('escorrega16');
}

function* muralha16() {
  cenario(null);
  Som.musica(null);
  Som.brisa(.58);
  Som.mar(.44);
  preto = 0;
  MODO = 'escalada16';
  const r = novaEscalada16();
  const quadro = { h: 0, t: 0, fim: 0 };
  const pulsa = letra => { if (!PAUSA) somRitmo16(tocaEscalada16(r, letra)); };
  cena.tela = dt => pintaEscalada16(r, quadro, dt);
  cena.frente = () => painelEscalada16(r, pulsa);
  const tarefa = jogando(dt => {
    if (r.fim) {
      quadro.fim += dt;
      if (quadro.fim > 1.34) return 1;
    } else {
      somRitmo16(passoEscalada16(r, dt));
      Som.mar(Math.max(.025, .44 - r.max * .006));
    }
  });
  tarefa.pulsa = pulsa;
  tarefa.ritmo = r;
  yield tarefa;
  cena.frente = null;
  Som.mar(.035);
  yield some2(.4);
}
