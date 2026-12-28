function* dentroDaPrisao16() {
  if (!REVER && !Number.isFinite(valorRelogio16())) { comeca(2); return; }
  if (REVER) REVER.relogio ??= S.eps[16]?.relogio;
  ROT.semPular = 1;
  let amb = montaInterior16('entrada', 166, 169);
  const uniforme = ator('u16', 123, 222, 2, { an: 'parado:0' });
  yield junto(abre(.78), esperaInterior16(amb, .79));
  cam(281, 184, .92, 1.6);
  yield junto(passos16(uniforme, 310, 226, 2.3), esperaInterior16(amb, 2.3));
  yield junto(passos16(uniforme, 401, 243, 1.2), esperaInterior16(amb, 1.2));
  yield some2(.28);

  amb = montaInterior16('refeitorio', 263, 211, 1, false, true);
  // No refeitório, o futuro leitor aparece ao fundo, sem identificação.
  yield junto(abre(.32), esperaInterior16(amb, .34));
  cam(313, 232, .86, 1.12);
  yield esperaInterior16(amb, 2.4);
  yield some2(.28);

  amb = montaInterior16('galeria', 179, 253);
  const eu = ator('u16', 94, 310, 1, { an:'parado:0' });
  yield junto(abre(.38), esperaInterior16(amb, .39));
  cam(188, 238, .96, 2.8);
  yield junto(passos16(eu, 100, 288, .58), esperaInterior16(amb, .59));
  eu.an = 'atento:2';
  yield esperaInterior16(amb, .92);
  if (!REVER) salva();
}
