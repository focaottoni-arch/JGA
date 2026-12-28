// O 17 entra pelas docas, passa pelo controle e chega ao pátio. Ninguém é identificado nesta passagem.
function* dentroDaPrisao16() {
  if (!REVER && !Number.isFinite(valorRelogio16())) { comeca(2); return; }
  if (REVER) REVER.relogio ??= S.eps[16]?.relogio;
  ROT.semPular = 1;
  const amb = montaInterior16(700, 140, 2);
  const eu = ator('u16', 684, 176, 2, { an: 'parado:0' });
  const passo = (x, y, s) => junto(passos16(eu, x, y, s), esperaInterior16(amb, s));
  amb.foco = amb.anda = eu;
  corta(790, 96, 1);
  yield junto(abre(.78), esperaInterior16(amb, 1.1));
  cam(804, 150, 1, 1.1);
  yield passo(804, 170, 1.9);
  cam(804, 226, 1, 1.4);
  yield passo(804, 246, 1.2);
  cam(804, 372, 1, 1.6);
  yield passo(804, 352, 1.35);
  eu.an = 'atento:2';
  yield esperaInterior16(amb, .7);
  yield passo(804, 478, 1.6);
  cam(804, 610, 1, 1.5);
  yield passo(804, 604, 1.5);
  // o corredor se abre para o pátio e a quadra
  cam(700, 668, 1, 1.2);
  yield passo(556, 616, 2.5);
  cam(600, 860, 1, 1.1);
  yield passo(545, 900, 2.7);
  cam(720, 900, 1, 1.2);
  yield passo(640, 926, 1.3);
  cam(804, 860, 1, 1);
  yield passo(804, 930, 1.9);
  eu.d = 1;
  eu.an = 'atento:2';
  cam(804, 790, 1, 1);
  yield esperaInterior16(amb, 2);
  if (!REVER) {
    progressoEdgar16();
    salva();
  }
}
