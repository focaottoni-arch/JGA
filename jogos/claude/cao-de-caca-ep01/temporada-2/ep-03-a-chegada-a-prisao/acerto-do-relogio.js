function* acertaRelogio16(j, e) {
  const eu = ator('l16', j.x, j.y, j.dir);
  const guarda = ator('n16', e.x, e.y, e.dir);
  guarda.sobre = -6;

  L = null;
  FX.length = 0;
  eu.an = 'parado:0';
  guarda.an = 'inconsciente:0';
  const respira = () => { guarda.an = quadroAcao16('n16', 'inconsciente', guarda.t, 3); };
  cena.mais = [[0, respira]];
  const lado = eu.x < guarda.x ? -1 : 1;
  const distancia = Math.hypot(eu.x - guarda.x, eu.y - guarda.y);
  if (distancia < 67) {
    const recuo = 67 - distancia;
    const x = cl(eu.x + lado * recuo, 31, 828);
    const y = cl(eu.y + (eu.y < guarda.y ? -1 : 1) * (16 + recuo * .5), 142, 286);
    cam((x + guarda.x) / 2, (y + guarda.y) / 2, 1.11, 4);
    yield passos16(eu, x, y, .43);
  }
  const centro = (eu.x + guarda.x) / 2;
  eu.d = eu.x < guarda.x ? 2 : 3;
  cam(cl(centro, 90, 770), (eu.y + guarda.y) / 2 + 2, 1.19, 3.2);
  yield .83;
  eu.an = 'observando_relogio:1';
  yield .13;
  eu.an = 'observando_relogio:2';
  yield .17;
  eu.an = 'observando_relogio:4';
  yield .36;

  let tempoPlano = 0;
  cena.tela = dt => {
    tempoPlano += dt;
    pintaPulso16(2.42 + suave16(cl(tempoPlano / 1.9, 0, 1)) * .3);
  };
  yield .55;
  ativaRelogio16();
  som('relogio16');
  yield 2.55;
  cena.tela = null;
  eu.an = 'observando_relogio:2';
  yield .15;
  const dir = eu.x < 668 ? 2 : 3;
  eu.d = dir;
  eu.an = 'parado:4';
  yield .58;
  // Sai pelo lado, com os pés no terraço. A câmera deixa o guarda para trás.
  const x = dir === 2 ? Math.min(827, eu.x + 205) : Math.max(37, eu.x - 205);
  const destinoY = cl(guarda.y + (eu.y <= guarda.y ? -49 : 49), 140, 287);
  yield passos16(eu, eu.x, destinoY, .36);
  cam(cl(centro, 90, 770), (eu.y + guarda.y) / 2 - 3, 1.48, 1.1);
  yield junto(passos16(eu, x, destinoY, 1.72, true), depois(1.16, some2(.55)));
  cena.at = cena.at.filter(a => a !== eu);
  if (!REVER) {
    S.eps[16].parte01 = 1;
    salva();
  }
}
