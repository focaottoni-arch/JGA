function* dentroDaPrisao16() {
  if (!REVER && !Number.isFinite(valorRelogio16())) { comeca(2); return; }
  if (REVER) REVER.relogio ??= S.eps[16]?.relogio;
  ROT.semPular = 1;
  // Uma montagem só: o 17 anda da passarela até a galeria pela porta de verdade.
  const amb = montaInterior16(588, 690, 2);
  const eu = ator('u16', 516, 672, 2, { an: 'parado:0' });
  amb.foco = amb.anda = eu;
  yield junto(abre(.78), esperaInterior16(amb, .79));
  cam(668, 672, 1, 1.4);
  yield junto(passos16(eu, 620, 664, 2.1), esperaInterior16(amb, 2.1));
  yield junto(passos16(eu, 690, 640, 1.7), esperaInterior16(amb, 1.7));
  cam(690, 620, 1, 1.8);
  yield junto(passos16(eu, 690, 584, 1.1), esperaInterior16(amb, 1.1));
  yield some2(.28);

  // No refeitório, o futuro leitor aparece ao fundo, sem identificação.
  const surpresa = pessoaInterior16({ id: 'edgar16', x: 252, y: 441, d: 1, a: 'comendo' }, 'refeitorio');
  amb.gente.push(surpresa);
  amb.foco = { x: 184, y: 470 };
  corta(150, 474, 1);
  yield junto(abre(.32), esperaInterior16(amb, .34));
  cam(206, 452, 1, 1.12);
  yield esperaInterior16(amb, 2.4);
  yield some2(.28);
  amb.gente.splice(amb.gente.indexOf(surpresa), 1);

  amb.foco = eu;
  eu.x = 690; eu.y = 582; eu.d = 1;
  corta(690, 548, 1);
  yield junto(abre(.38), esperaInterior16(amb, .39));
  cam(646, 470, 1, 1.7);
  yield junto(passos16(eu, 690, 496, 1.6), esperaInterior16(amb, 1.6));
  eu.an = 'atento:2';
  yield esperaInterior16(amb, 1.1);
  if (!REVER) salva();
}
