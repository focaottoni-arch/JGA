function* as15Horas16(j, e) {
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

  const total = 15 * 60 * 60;
  const p = { ligado: false, inicio: 0 };
  let dtRelogio = 0;
  cena.tela = dt => {
    dtRelogio += dt;
    const z = 2.42 + suave16(cl(dtRelogio / 1.9, 0, 1)) * .3;
    ret16(0, 0, VW, VH, '#10151f');
    cx.drawImage(IMG.relogio16, Math.round(VW / 2 - z * 131), Math.round(VH / 2 - z * 63),
      262 * z, 126 * z);
    const texto = p.ligado ? textoRelogio16(total - Math.floor(dtRelogio - p.inicio)) : '--:--:--';
    const x = VW / 2 + z * 4, y = VH / 2 + z * .5;
    txt(texto, x, y, { t: 59, a: 'center', c: p.ligado ? '#d2f0ac' : '#628371',
      o: null, w: 94 * z });
  };
  yield .55;
  p.ligado = true;
  p.inicio = dtRelogio;
  som('relogio16');
  yield 2.55;
  cena.tela = null;
  const restante = total - Math.max(0, Math.floor(dtRelogio - p.inicio));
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
  cena.frente = () => txt('FIM DA PARTE 01', VW / 2, VH / 2, { a: 'center', t: 32, c: '#c4d4d3' });
  yield 1.65;
  if (!REVER) {
    S.eps[16] = { ...S.eps[16], parte01: 1, relogio: restante };
    S.fita[ROT.k] = 1;
  }
  paraMenu();
}

function textoRelogio16(total) {
  const t = Math.max(0, total);
  return [Math.floor(t / 3600), Math.floor(t / 60) % 60, t % 60].map(doisN).join(':');
}
