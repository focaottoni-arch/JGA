function* evolucao17() {
  palcoFuga17('patio-cca-fuga', 450, 216, 1.3);
  const idades = ['crianca17','pre17','adolescente17','jovem17'];
  for (const [i,nome] of idades.entries()) {
    const a = ator(nome, 356, 223, 2);
    yield abre(.35);
    yield move(1.4, (k,t) => {
      a.x = entre(356, 508, k);
      a.an = 'passo' + Math.floor(t * 9) % 8;
    });
    a.an = 'id';
    if (i === 3) yield .6;
    yield some2(.35);
    cena.at = [];
  }
}
